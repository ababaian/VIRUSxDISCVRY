#!/usr/bin/env python3
"""Screen the pinned circular contig cohort with the six DVR5 models."""

import argparse
import csv
import fcntl
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from decimal import Decimal
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory
from time import monotonic

ROOT = Path(__file__).resolve().parent
INPUTS = ROOT / "inputs"
CUTOFFS = {"original": Decimal("0.001"), "exploratory": Decimal("0.25")}
OPTIONS = ["--max", "--cpu", "0", "--noali", "-E", "10000", "-Z", "47.416758"]
MODEL_CLASSES = {
    "DVR4": "delta-like", "hairpin-meta": "hairpin", "hhrbz_dv4": "hammerhead",
    "twister-P1": "twister", "VS": "Varkud Satellite", "S299": "unassigned",
}
HIT_FIELDS = [
    "record", "model", "class", "strand", "start", "end", "wraps_origin",
    "model_start", "model_end", "bits", "evalue", "passes_original", "passes_exploratory",
]


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_fasta(path):
    records = {}
    name, fragments = None, []

    def save_record():
        sequence = "".join(fragments).upper().replace("U", "T")
        if name in records or not re.fullmatch("[ACGTRYMKSWBDHVN]+", sequence):
            raise ValueError(f"Invalid sequence or duplicate ID: {name}")
        records[name] = sequence

    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8-sig") as stream:
        for line in stream:
            line = line.strip()
            if line.startswith(">"):
                if name is not None:
                    save_record()
                header = line[1:].split()
                if not header:
                    raise ValueError("Empty FASTA header")
                name, fragments = header[0], []
            elif line:
                if name is None:
                    raise ValueError("Sequence before first FASTA header")
                fragments.append(line)
    if name is None:
        raise ValueError("Empty FASTA")
    save_record()
    return records


def prepare_tasks(work, records, workers):
    model_source = (INPUTS / "dvr5.cm").read_bytes()
    models = {}
    for block in re.split(rb"(?m)(?=^INFERNAL1/)", model_source)[1:]:
        name = re.search(rb"(?m)^NAME\s+(\S+)", block)[1].decode()
        if name not in MODEL_CLASSES or name in models:
            raise ValueError(f"Unexpected or duplicate model: {name}")
        models[name] = work / f"{name}.cm"
        models[name].write_bytes(block)
    if models.keys() != MODEL_CLASSES.keys():
        raise ValueError("DVR5 library does not contain the six expected models")

    batch_count = min(workers, len(records))
    ordered = sorted(records, key=lambda key: len(records[key]), reverse=True)
    batches = []
    for index in range(batch_count):
        path = work / f"batch_{index:03d}.fa"
        with path.open("w", encoding="ascii") as stream:
            for record in ordered[index::batch_count]:
                sequence = records[record]
                stream.write(f">{record}\n{sequence}{sequence[:-1]}\n")
        batches.append(path)
    return [(model, batch) for model in sorted(models.values(), key=lambda p: -p.stat().st_size)
            for batch in batches]


def run_task(binary, work, model, batch):
    stem = f"{model.stem}_{batch.stem}"
    table = work / f"{stem}.tbl"
    log = work / f"{stem}.log"
    if not table.is_file():
        with TemporaryDirectory(prefix=f"{stem}-", dir=work) as scratch:
            temp_table = Path(scratch) / "out.tbl"
            temp_log = Path(scratch) / "out.log"
            subprocess.run(
                [binary, *OPTIONS, "--tblout", temp_table, "-o", temp_log, model, batch],
                check=True,
            )
            read_cpu_time(temp_log)
            temp_log.replace(log)
            temp_table.replace(table)
    return model.stem, read_cpu_time(log), table


def read_cpu_time(log):
    tail = log.read_text(encoding="utf-8")[-1200:]
    timing = re.search(r"CPU time: ([0-9.]+)u ([0-9.]+)s", tail)
    if "[ok]" not in tail or timing is None:
        raise ValueError(f"Incomplete Infernal job: {log}")
    return sum(map(float, timing.groups()))


def read_hits(model, table, records):
    hits = {}
    with table.open(encoding="utf-8") as stream:
        for line in stream:
            if not line.strip() or line.startswith("#"):
                continue
            key, _, name, _, score_type, mstart, mend, start, end, strand, *stats = line.split(maxsplit=17)
            if name != model or score_type != "cm" or strand not in ("+", "-"):
                raise ValueError(f"Unexpected model, score type, or strand in {table}")
            length = len(records[key])
            start, end = int(start), int(end)
            low, high = sorted((start, end))
            if not 1 <= low <= high <= 2 * length - 1:
                raise ValueError(f"Invalid alignment extent in {table}")
            if high - low + 1 > length:
                continue
            wrap = (low - 1) // length != (high - 1) // length
            start, end = (start - 1) % length + 1, (end - 1) % length + 1
            bits, raw_evalue = stats[4:6]
            evalue = Decimal(raw_evalue)
            identity = key, start, end, strand
            row = dict(zip(HIT_FIELDS, (
                key, name, MODEL_CLASSES[name], strand, start, end, int(wrap),
                mstart, mend, bits, raw_evalue,
                int(evalue < CUTOFFS["original"]), int(evalue < CUTOFFS["exploratory"]),
            )))
            old = hits.get(identity)
            if old is None or (evalue, -Decimal(bits)) < (Decimal(old["evalue"]), -Decimal(old["bits"])):
                hits[identity] = row
    return hits.values()


def write_calls(path, records, hits):
    by_record = defaultdict(list)
    for hit in hits:
        by_record[hit["record"]].append(hit)
    totals = {tier: Counter(any_hit=0, paired_any_model=0, paired_same_model=0) for tier in CUTOFFS}
    fields = ["record", "source_id", "length_nt", "best_plus_evalue", "best_minus_evalue"]
    metrics = ["any_hit", "paired_any_model", "paired_same_model", "same_models"]
    fields.extend(f"{tier}_{metric}" for tier in CUTOFFS for metric in metrics)
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for key, (source, sequence) in records.items():
            rows = by_record[key]
            call = dict(record=key, source_id=source, length_nt=len(sequence))
            for strand, label in (("+", "plus"), ("-", "minus")):
                call[f"best_{label}_evalue"] = next((h["evalue"] for h in rows if h["strand"] == strand), "")
            for tier in CUTOFFS:
                plus = {h["model"] for h in rows if h[f"passes_{tier}"] and h["strand"] == "+"}
                minus = {h["model"] for h in rows if h[f"passes_{tier}"] and h["strand"] == "-"}
                same = plus & minus
                for metric, flag in zip(metrics, (bool(plus or minus), bool(plus and minus), bool(same))):
                    call[f"{tier}_{metric}"] = int(flag)
                    totals[tier][metric] += flag
                call[f"{tier}_same_models"] = ",".join(sorted(same))
            writer.writerow(call)
    return totals


def run(args, out, started):
    reference = json.loads((INPUTS / "selection_manifest.json").read_text())
    fasta_path = INPUTS / "contigs.fa.gz"
    fasta_sha = sha256(fasta_path)
    if fasta_sha != reference["outputs"]["both_strands_contigs.fa.gz"]:
        raise ValueError("Contig FASTA checksum differs from the selection manifest")
    fasta = read_fasta(fasta_path)
    full_bases = sum(map(len, fasta.values()))
    if len(fasta) != reference["selected_count"] or full_bases != reference["total_nt"]:
        raise ValueError("Contig counts or bases differ from the selection manifest")

    items = list(fasta.items())
    if args.pilot:
        items.sort(key=lambda item: len(item[1]))
        sample_count = min(32, len(items))
        items = [items[(2*i + 1) * len(items) // (2 * sample_count)] for i in range(sample_count)]
    records = {f"R{i:05d}": item for i, item in enumerate(items, 1)}
    sequences = {key: item[1] for key, item in records.items()}

    binary = shutil.which(args.cmsearch)
    if binary is None:
        raise ValueError("cmsearch is unavailable. Install Infernal 1.1.5.")
    version = subprocess.check_output([binary, "-h"], text=True).splitlines()[1]
    if "INFERNAL 1.1.5 " not in version:
        raise ValueError(f"Expected Infernal 1.1.5, found {version}")
    identity = dict(
        pilot=args.pilot, workers=args.workers, cmsearch_version=version,
        cmsearch_sha256=sha256(Path(binary)), options=OPTIONS,
        input_sha256=fasta_sha, model_sha256=sha256(INPUTS / "dvr5.cm"),
        runner_sha256=sha256(Path(__file__)),
    )
    identity_file = out / "run_identity.json"
    if identity_file.exists():
        if json.loads(identity_file.read_text()) != identity:
            raise ValueError("Run settings changed. Use the original settings or a new --out directory.")
    else:
        if any(path.name not in {".lock", "run_identity.tmp"} for path in out.iterdir()):
            raise ValueError(f"Output directory is not empty: {out}")
        write_json(identity_file, identity)
    complete = out / "summary.json"
    if complete.exists():
        for name, checksum in json.loads(complete.read_text())["output_sha256"].items():
            if sha256(out / name) != checksum:
                raise ValueError(f"Completed run output has changed: {out / name}")
        print(f"Verified completed run: {out}", flush=True)
        return

    work = out / "work"
    work.mkdir(exist_ok=True)
    tasks = prepare_tasks(work, sequences, args.workers)
    print(f"Searching {len(records):,} contigs with {args.workers} workers ({len(tasks)} batches across all models)", flush=True)
    hits, cpu_seconds = [], Counter()
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = [pool.submit(run_task, binary, work, *task) for task in tasks]
        try:
            for count, future in enumerate(as_completed(futures), 1):
                model, seconds, table = future.result()
                cpu_seconds[model] += seconds
                hits.extend(read_hits(model, table, sequences))
                if count % 8 == 0 or count == len(tasks):
                    print(f"Finished {count}/{len(tasks)} model batches", flush=True)
        except BaseException:
            for future in futures:
                future.cancel()
            raise

    hits.sort(key=lambda row: (row["record"], Decimal(row["evalue"]), row["model"],
                              row["strand"], row["start"], row["end"]))
    with gzip.open(out / "hits.tsv.gz", "wt", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=HIT_FIELDS, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(hits)
    totals = write_calls(out / "calls.tsv", records, hits)
    bases = sum(map(len, sequences.values()))
    summary = dict(
        **identity, records=len(records), one_strand_bases=bases,
        searched_bases_both_strands=2 * (2 * bases - len(records)),
        cutoff_evalue_exclusive={tier: str(value) for tier, value in CUTOFFS.items()},
        reporting_hits=len(hits), calls=totals, cpu_seconds_by_model=cpu_seconds,
        elapsed_seconds_this_invocation=round(monotonic() - started, 2),
        output_sha256={name: sha256(out / name) for name in ("calls.tsv", "hits.tsv.gz")},
    )
    if args.pilot:
        summary["rough_full_run_core_hours"] = round(sum(cpu_seconds.values()) * full_bases / bases / 3600, 1)
    write_json(complete, summary)
    print(json.dumps(summary, indent=2), flush=True)


def write_json(path, value):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")
    temp.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("results"))
    parser.add_argument("--workers", type=int, default=32)
    parser.add_argument("--cmsearch", default="cmsearch")
    parser.add_argument("--pilot", action="store_true", help="Search 32 length-stratified contigs")
    args = parser.parse_args()
    if not 1 <= args.workers <= len(os.sched_getaffinity(0)):
        parser.error("Worker count must be between 1 and the number of available vCPUs")
    args.out.mkdir(parents=True, exist_ok=True)
    with (args.out / ".lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            parser.error(f"A runner already owns {args.out}")
        run(args, args.out, monotonic())


if __name__ == "__main__":
    main()
