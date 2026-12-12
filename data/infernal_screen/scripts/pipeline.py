"""Rfam ribozyme model selection, checkpointed searches, and result tables."""
import argparse
import concurrent.futures
import csv
import gzip
import hashlib
import json
import os
import random
import subprocess
import time
from collections import Counter
from pathlib import Path
from prepare_input import fasta, sha


def table(path, fields, rows):
    with path.open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def select_models(work):
    directory = work / 'models'
    directory.mkdir(exist_ok=True)
    selected, info = [], {}
    with gzip.open(work / 'Rfam.seed.gz', 'rt', encoding='utf-8', errors='replace') as f:
        for line in f:
            if line.startswith('#=GF '):
                parts = line.rstrip().split(maxsplit=2)
                if len(parts) == 3:
                    info[parts[1]] = info.get(parts[1], '') + ' ' + parts[2]
            if line.strip() == '//':
                acc = info.get('AC', '').strip()
                # Group I/II catalytic introns are not necessarily typed as ribozymes.
                if 'ribozyme' in info.get('TP', '').lower() or acc in {'RF00028', 'RF00029'}:
                    selected.append({'accession': acc, 'name': info.get('ID', '').strip(),
                                     'type': info.get('TP', '').strip(), 'description': info.get('DE', '').strip()})
                info = {}
    if not selected or not {'RF00028', 'RF00029'}.issubset({r['accession'] for r in selected}):
        raise RuntimeError('Rfam selection failed: missing ribozymes or catalytic intron controls')
    subprocess.run(['cmfetch', '--index', str(work / 'Rfam.cm')], check=True) if not (work / 'Rfam.cm.ssi').exists() else None
    for r in selected:
        dest = directory / (r['accession'] + '.cm')
        if not dest.exists():
            subprocess.run(['cmfetch', '-o', str(dest), str(work / 'Rfam.cm'), r['accession']], check=True)
    table(work / 'selected_models.tsv', ['accession', 'name', 'type', 'description'], selected)
    return selected


def shard(records, directory, count):
    directory.mkdir(exist_ok=True)
    bins = [[] for _ in range(count)]
    sizes = [0] * count
    for key, seq in sorted(records, key=lambda r: (-len(r[1]), r[0])):
        i = min(range(count), key=lambda j: sizes[j])
        bins[i].append((key, seq))
        sizes[i] += len(seq)
    paths = []
    for i, entries in enumerate(bins):
        if entries:
            path = directory / f'part_{i:02d}.fa'
            content = ''.join(f'>{key}\n{seq}\n' for key, seq in entries)
            if not path.exists() or path.read_text() != content:
                path.write_text(content, encoding='ascii')
            paths.append(path)
    return paths


def search_task(task):
    model, seqfile, outdir, z, cmsearch_version = task
    prefix = outdir / (model.stem + '__' + seqfile.stem)
    tbl, log, done = [Path(str(prefix) + suffix) for suffix in ['.tblout', '.log', '.done.json']]
    command = ['cmsearch', '--cpu', '1', '--cut_ga', '--nohmmonly', '-Z', str(z),
               '--tblout', str(tbl), str(model), str(seqfile)]
    identity = {'command': command, 'model_sha256': sha(model), 'sequence_sha256': sha(seqfile),
                'cmsearch_version': cmsearch_version}
    if done.exists() and tbl.exists() and log.exists():
        receipt = json.loads(done.read_text())
        if all(receipt.get(k) == v for k, v in identity.items()) and receipt.get('tblout_sha256') == sha(tbl) and receipt.get('log_sha256') == sha(log):
            return 0.0
    start = time.monotonic()
    with log.open('w') as handle:
        subprocess.run(command, stdout=handle, stderr=subprocess.STDOUT, check=True)
    if '[ok]' not in log.read_text(errors='replace')[-1000:]:
        raise RuntimeError('Infernal did not report successful completion: ' + str(log))
    elapsed = time.monotonic() - start
    identity.update({'elapsed_seconds': elapsed, 'tblout_sha256': sha(tbl), 'log_sha256': sha(log)})
    done.write_text(json.dumps(identity, indent=2) + '\n')
    return elapsed


def search(work, records, models, phase, z, workers, version):
    outdir = work / phase
    outdir.mkdir(exist_ok=True)
    pieces = shard(records, outdir / 'shards', 8)
    tasks = [(work / 'models' / (m['accession'] + '.cm'), part, outdir, z, version)
             for m in models for part in pieces]
    started = time.monotonic()
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(search_task, task) for task in tasks]
        for i, future in enumerate(concurrent.futures.as_completed(futures), 1):
            future.result()
            if i % 16 == 0 or i == len(tasks):
                print(f'{phase}: {i}/{len(tasks)} model-shard tasks complete', flush=True)
    return time.monotonic() - started


def merge(work, records, circular):
    lengths = {k: len(s) for k, s in records}
    hits = {}
    fields = ['contig_id', 'rfam_accession', 'family', 'model_start', 'model_end',
              'start', 'end', 'strand', 'wraps_origin', 'truncated', 'bit_score', 'evalue',
              'gc', 'bias', 'inclusion', 'original_length', 'search_start', 'search_end', 'source_tblout']
    for path in sorted((work / 'full').glob('*.tblout')):
        with path.open() as f:
            for line in f:
                if line.startswith('#') or not line.strip():
                    continue
                v = line.split(maxsplit=17)
                if len(v) < 17:
                    raise ValueError('Unexpected cmsearch tblout format: ' + line)
                key, acc, family = v[0], v[3], v[2]
                if key not in lengths:
                    raise ValueError('Unexpected target ID: ' + key)
                start, end, length = int(v[7]), int(v[8]), lengths[key]
                lo, hi = sorted((start, end))
                if circular and hi - lo + 1 > length:
                    continue  # More than one revolution is not a unique contig locus.
                mapped_start, mapped_end = (start - 1) % length + 1, (end - 1) % length + 1
                wraps = circular and (lo - 1) // length != (hi - 1) // length
                row = dict(zip(fields, [key, acc, family, v[5], v[6], mapped_start, mapped_end,
                                       v[9], str(wraps).lower(), v[10], v[14], v[15], v[12], v[13], v[16],
                                       length, start, end, path.name]))
                identity = (key, acc, v[9], mapped_start, mapped_end)
                if identity not in hits or float(row['bit_score']) > float(hits[identity]['bit_score']):
                    hits[identity] = row
    rows = sorted(hits.values(), key=lambda r: (r['contig_id'], float(r['evalue']), -float(r['bit_score'])))
    table(work / 'ribozyme_hits.tsv', fields, rows)
    by_query = {}
    for row in rows:
        by_query.setdefault(row['contig_id'], []).append(row)
    summary = [{'contig_id': key, 'length': len(seq), 'status': 'GA_hit' if key in by_query else 'no_GA_hit',
                'hit_count': len(by_query.get(key, [])),
                'families': ';'.join(sorted({r['family'] for r in by_query.get(key, [])})),
                'strands': ';'.join(sorted({r['strand'] for r in by_query.get(key, [])}))} for key, seq in records]
    table(work / 'contig_summary.tsv', ['contig_id', 'length', 'status', 'hit_count', 'families', 'strands'], summary)
    family_stats = {}
    for row in rows:
        item = family_stats.setdefault(row['rfam_accession'], {'accession': row['rfam_accession'],
                                       'family': row['family'], 'hits': 0, 'contigs': set()})
        item['hits'] += 1
        item['contigs'].add(row['contig_id'])
    table(work / 'family_counts.tsv', ['accession', 'family', 'hits', 'contigs'],
          [{**v, 'contigs': len(v['contigs'])} for _, v in sorted(family_stats.items())])
    with gzip.open(work / 'ribozyme_positive_contigs.fa.gz', 'wt') as f:
        for key, seq in records:
            if key in by_query:
                f.write(f'>{key}\n{seq}\n')
    return {'tested_contigs': len(records), 'contigs_with_GA_hit': len(by_query), 'reported_loci': len(rows),
            'coordinate_mode': 'circular, deduplicated modulo original length' if circular else 'linear',
            'note': 'All GA-passing model hits retained, including overlapping homologous family calls; no clan resolution performed.'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--work', type=Path, default=Path('work'))
    p.add_argument('--circular', action=argparse.BooleanOptionalAction, default=True,
                   help='Default: all contigs confirmed circular by Angel; search sequence plus sequence[:-1]. '
                        '--no-circular is only for separate confirmed-linear input.')
    p.add_argument('--workers', type=int, default=16)
    a = p.parse_args()
    if not 1 <= a.workers <= 16:
        p.error('Use 1 to 16 workers (each uses --cpu 1: one worker plus one master thread)')
    work = a.work.resolve()
    work.mkdir(exist_ok=True)
    source = Path('nohit_contigs.fa.gz').resolve()
    manifest = json.loads(Path('input_manifest.json').read_text())
    expected = Path('no_hit_ids.txt').read_text().splitlines()
    if sha(source) != manifest['prepared_fasta_sha256'] or sha('no_hit_ids.txt') != manifest['no_hit_ids_sha256']:
        raise RuntimeError('Input checksum mismatch')
    records = [(h.split()[0], s) for h, s in fasta(source)]
    if [k for k, _ in records] != expected or len(records) != 37359:
        raise RuntimeError('Expected exactly the 37,359 original no-hit queries in ID-list order')
    version = subprocess.check_output(['cmsearch', '-h'], text=True).splitlines()[1]
    models = select_models(work)
    search_records = [(k, s + s[:-1] if a.circular else s) for k, s in records]
    z = 2 * sum(len(s) for _, s in search_records) / 1e6
    config = {'input_sha256': sha(source), 'circular': a.circular, 'Z_megabases_both_strands': z,
              'version': version, 'workers': a.workers,
              'rfam_cm_sha256': sha(work / 'Rfam.cm'), 'rfam_seed_sha256': sha(work / 'Rfam.seed.gz')}
    config_file = work / 'search_config.json'
    if config_file.exists() and json.loads(config_file.read_text()) != config:
        raise RuntimeError('Work directory has different inputs/settings; use a new --work directory')
    config_file.write_text(json.dumps(config, indent=2) + '\n')
    # Random sample, fixed seed; includes the longest sequences as a conservative check.
    longest = sorted(search_records, key=lambda r: (-len(r[1]), r[0]))[:20]
    sample = random.Random(441).sample(search_records, min(1000, len(search_records)))
    pilot = list(dict(longest + sample).items())
    elapsed = search(work, pilot, models, 'pilot', z, a.workers, version)
    ratio = sum(len(s) for _, s in search_records) / sum(len(s) for _, s in pilot)
    estimate = {'pilot_wall_seconds': elapsed, 'full_to_pilot_nt_ratio': ratio,
                'rough_full_wall_seconds': elapsed * ratio,
                'caution': 'Pilot includes longest targets; startup, model/length-dependent filtering, and cached checkpoints can distort extrapolation.'}
    (work / 'pilot_estimate.json').write_text(json.dumps(estimate, indent=2) + '\n')
    print(json.dumps(estimate), flush=True)
    elapsed = search(work, search_records, models, 'full', z, a.workers, version)
    result = merge(work, records, a.circular)
    result['full_search_wall_seconds_this_invocation'] = elapsed
    result['selected_model_count'] = len(models)
    (work / 'run_summary.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
