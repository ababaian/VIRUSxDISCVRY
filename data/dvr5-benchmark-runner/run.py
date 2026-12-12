#!/usr/bin/env python3
"""Search the DVR5 comparison panel and grade prespecified controls."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
import csv
from decimal import Decimal
import gzip
import hashlib
import json
import os
from pathlib import Path
import random
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
INPUTS = ROOT / 'inputs'
SEED = 351210
CUTOFF = Decimal('0.001')
MODEL_CLASSES = {'DVR4': 'delta-like', 'hairpin-meta': 'hairpin',
                 'hhrbz_dv4': 'hammerhead', 'twister-P1': 'twister',
                 'VS': 'Varkud Satellite', 'S299': 'unassigned'}
COMPLEMENT = str.maketrans('ACGTRYMKSWBDHVN', 'TGCAYRKMSWVHDBN')
HIT_FIELDS = ['record', 'model', 'class', 'strand', 'start', 'end', 'wraps_origin',
              'model_start', 'model_end', 'score_type', 'bits', 'evalue', 'passes_e_cutoff']


def fasta(path):
    records = {}
    for block in path.read_text(encoding='utf-8-sig').strip().lstrip('>').split('>'):
        title, *lines = block.splitlines()
        name = title.split()[0]
        sequence = ''.join(line.strip() for line in lines).upper().replace('U', 'T')
        if name in records or not re.fullmatch('[ACGTRYMKSWBDHVN]+', sequence):
            raise ValueError(f'Invalid or duplicate FASTA record {name} in {path}')
        records[name] = sequence
    return records


def write_fasta(path, records):
    path.write_text(''.join(f'>{key}\n{sequence}\n' for key, sequence in records.items()),
                    encoding='utf-8')


def write_tsv(stream, fields, rows):
    writer = csv.DictWriter(stream, fieldnames=fields, delimiter='\t', lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_panel(known_path, smoke):
    candidate = fasta(INPUTS / 'proposed_zeta.fa')
    known = fasta(known_path)
    positive = fasta(INPUTS / 'forgia_positive.fa')
    serratus = fasta(INPUTS / 'ribozyviria.fa')
    expected = defaultdict(dict)
    with (INPUTS / 'forgia_expected_sites.tsv').open() as stream:
        for row in csv.DictReader(stream, delimiter='\t'):
            key, strand = row['record_id'], row['strand']
            if key not in positive or strand not in '+-' or strand in expected[key]:
                raise ValueError('Unexpected record or strand in archive labels')
            row['start'], row['end'] = int(row['start']), int(row['end'])
            if not 1 <= row['start'] <= row['end'] <= len(positive[key]):
                raise ValueError(f'Invalid expected coordinates for {key}')
            expected[key][strand] = row
    if len(candidate) != 1 or len(known) != 17 or len(positive) != 616:
        raise ValueError('The run needs one proposed Zeta, 17 Zeta references and 616 archive controls')
    if len(serratus) != 358:
        raise ValueError('The run needs all 358 records from ribozyviria.fa')
    if set(expected) != set(positive) or any(set(sites) != {'+', '-'} for sites in expected.values()):
        raise ValueError('Published sites must cover both strands of every archive record')

    rows, targets, shuffles = {}, {}, {}

    def add(source, sequence, group, matched=''):
        record = f'R{len(rows)+1:05d}'
        rows[record] = dict(record=record, source_id=source, group=group,
                            length_nt=len(sequence), matched_record=matched)
        targets[record] = sequence
        return record

    for group, records in [('proposed_zeta', candidate), ('known_zeta', known),
                           ('archive_positive', positive), ('serratus_ribozyviria', serratus)]:
        for index, (source, sequence) in enumerate(records.items()):
            if smoke and index >= 1:
                break
            add(source, sequence, group)
    rng = random.Random(SEED)
    used = defaultdict(list)
    for sequence in (*candidate.values(), *known.values(), *positive.values(), *serratus.values()):
        used[len(sequence)].append(sequence)
    for record, row in list(rows.items()):
        source = targets[record]
        letters = list(source)
        repeats = (2 if smoke else 100) if row['group'] == 'proposed_zeta' else 1
        for offset in range(repeats):
            for _ in range(100):
                rng.shuffle(letters)
                shuffle = ''.join(letters)
                reverse = shuffle.translate(COMPLEMENT)[::-1]
                if all(shuffle not in original + original and reverse not in original + original
                       for original in used[len(shuffle)]):
                    break
            else:
                raise ValueError(f'Could not generate a distinct shuffle for {record}')
            used[len(shuffle)].append(shuffle)
            group = row['group'] + '_shuffle'
            key = add(f"{row['source_id']}__shuffle_{offset+1}", shuffle, group, record)
            shuffles[key] = shuffle
    return rows, targets, shuffles, expected


def scan(binary, targets, workers, options, work):
    models = {}
    model_source = (INPUTS / 'dvr5.cm').read_bytes()
    for block in re.split(rb'(?m)(?=^INFERNAL1/)', model_source)[1:]:
        name = re.search(rb'(?m)^NAME\s+(\S+)', block)[1].decode()
        path = work / f'{name}.cm'
        path.write_bytes(block)
        models[name] = path
    if set(models) != set(MODEL_CLASSES) or len(re.findall(rb'(?m)^INFERNAL1/', model_source)) != len(models):
        raise ValueError('DVR5 library does not contain the six expected models')
    ordered = sorted(targets, key=lambda key: len(targets[key]), reverse=True)
    batch_count = min(workers, len(targets))
    batches = []
    for index in range(batch_count):
        path = work / f'batch_{index:03d}.fa'
        write_fasta(path, {key: targets[key] + targets[key][:-1] for key in ordered[index::batch_count]})
        batches.append(path)

    def search(model, batch):
        prefix = work / f'{model.stem}_{batch.stem}'
        table, log = prefix.with_suffix('.tbl'), prefix.with_suffix('.log')
        subprocess.run([binary, *options, '--tblout', str(table), '-o', str(log),
                        str(model), str(batch)], check=True)
        report_tail = log.read_text()[-1000:]
        if '[ok]' not in report_tail:
            raise ValueError(f'Incomplete search for {prefix.name}')
        cpu_time = re.search(r'CPU time: ([0-9.]+)u ([0-9.]+)s', report_tail)
        if cpu_time is None:
            raise ValueError(f'Missing CPU time for {prefix.name}')
        found = {}
        with table.open() as stream:
            for line in stream:
                if not line.strip() or line.startswith('#'):
                    continue
                key, _, name, _, score_type, mstart, mend, start, end, strand, *stats = line.split(maxsplit=17)
                if name != model.stem or score_type != 'cm' or strand not in ('+', '-'):
                    raise ValueError('Unexpected model, scoring mode, or strand in cmsearch output')
                length = len(targets[key])
                lo, hi = sorted((int(start), int(end)))
                if not 1 <= lo <= hi <= 2 * length - 1:
                    raise ValueError(f'Invalid alignment extent for {key}')
                if hi - lo + 1 > length:
                    continue
                start, end = (int(start)-1) % length + 1, (int(end)-1) % length + 1
                wrap = (lo-1)//length != (hi-1)//length
                bits, evalue = stats[4:6]
                row = dict(zip(HIT_FIELDS, (key, name, MODEL_CLASSES[name], strand, start, end,
                                           int(wrap), mstart, mend, score_type, bits, evalue,
                                           int(Decimal(evalue)<CUTOFF))))
                identity = key, start, end, strand
                old = found.get(identity)
                if old is None or (Decimal(evalue), -Decimal(bits)) < (
                        Decimal(old['evalue']), -Decimal(old['bits'])):
                    found[identity] = row
        return model.stem, sum(map(float, cpu_time.groups())), found.values()

    hits = []
    timings = Counter()
    with ThreadPoolExecutor(max_workers=workers) as pool:
        tasks = [pool.submit(search, model, batch)
                 for model in sorted(models.values(), key=lambda p: -p.stat().st_size)
                 for batch in batches]
        try:
            for index, task in enumerate(as_completed(tasks), 1):
                name, elapsed, batch_hits = task.result()
                timings[name] += elapsed
                hits.extend(batch_hits)
                if index == len(tasks) or index % batch_count == 0:
                    print(f'Finished {index}/{len(tasks)} search batches', flush=True)
        except BaseException:
            for task in tasks:
                task.cancel()
            raise
    hits.sort(key=lambda row: (row['record'], Decimal(row['evalue']), row['model'],
                              row['strand'], row['start'], row['end']))
    return hits, timings


def matches(hit, expected, length):
    lo, hi = sorted((hit['start'], hit['end']))
    intervals = [(1, lo), (hi, length)] if hit['wraps_origin'] else [(lo, hi)]
    span = sum(end-start+1 for start, end in intervals)
    a, b = expected['start'], expected['end']
    overlap = sum(max(0, min(end, b)-max(start, a)+1) for start, end in intervals)
    return hit['class'] == expected['expected_class'] and 2*overlap >= min(span, b-a+1)


def grade(rows, hits, expected):
    by_record = defaultdict(list)
    for hit in hits:
        if hit['passes_e_cutoff']:
            by_record[hit['record']].append(hit)
    totals = defaultdict(Counter)
    calls = []
    for key, row in rows.items():
        positives = by_record[key]
        strands = {hit['strand'] for hit in positives}
        same_model = {hit['model'] for hit in positives if hit['strand'] == '+'} & {
            hit['model'] for hit in positives if hit['strand'] == '-'}
        source, group = row['source_id'], row['group']
        count = totals[group]
        count['records'] += 1
        count['any_hit'] += bool(strands)
        count['paired_any_model'] += len(strands) == 2
        count['paired_same_model'] += bool(same_model)
        recovered, archive_panel = '', ''
        if group == 'archive_positive':
            called = {hit['strand'] for hit in positives
                      if matches(hit, expected[source][hit['strand']], row['length_nt'])}
            recovered = len(called)
            archive_panel = expected[source]['+']['panel']
            count['expected_sites'] += recovered
            count['expected_pairs'] += recovered == 2
            count[archive_panel + '_records'] += 1
            count[archive_panel + '_expected_pairs'] += recovered == 2
        calls.append(dict(**row, qualifying_strands=len(strands), same_model_pair=','.join(sorted(same_model)),
                          archive_panel=archive_panel, expected_strands_recovered=recovered,
                          best_plus_evalue=next((hit['evalue'] for hit in positives if hit['strand']=='+'), ''),
                          best_minus_evalue=next((hit['evalue'] for hit in positives if hit['strand']=='-'), '')))
    return calls, totals


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--known', type=Path, default=INPUTS / 'known_zeta.fa')
    parser.add_argument('--cmsearch', default='cmsearch')
    parser.add_argument('--workers', type=int, default=len(os.sched_getaffinity(0)))
    test = parser.add_mutually_exclusive_group()
    test.add_argument('--smoke-test', action='store_true')
    test.add_argument('--timing-test', action='store_true', help='Time a median-length archive record and its shuffle')
    parser.add_argument('--search-mode', choices=('exact', 'filtered'), default='exact')
    args = parser.parse_args()
    if args.out.exists() or args.workers < 1:
        parser.error('Provide a new output directory and a positive worker count')
    binary = shutil.which(args.cmsearch)
    if binary is None:
        parser.error('Install Infernal 1.1.5 or provide --cmsearch')
    version = subprocess.check_output([binary, '-h'], text=True).splitlines()[1]
    if 'INFERNAL 1.1.5' not in version:
        parser.error(f'Expected Infernal 1.1.5; found {version}')
    options = ['--mid', '--Fmid', '0.2'] if args.smoke_test or args.search_mode == 'filtered' else ['--max']
    options += ['--cpu', '0', '--noali', '-E', '10000', '-Z', '47.416758']
    with TemporaryDirectory(prefix='dvr5_') as scratch:
        work = Path(scratch)
        known_path = args.known
        if not known_path.is_file():
            parser.error('The 17-record reference FASTA was not found')
        rows, targets, shuffles, expected = load_panel(known_path, args.smoke_test)
        full_length = sum(2*len(sequence)-1 for sequence in targets.values())
        if args.timing_test:
            archive_records = sorted((key for key, row in rows.items() if row['group'] == 'archive_positive'),
                                     key=lambda key: len(targets[key]))
            source = archive_records[len(archive_records)//2]
            match = next(key for key in shuffles if rows[key]['matched_record'] == source)
            rows = {key: rows[key] for key in (source, match)}
            targets = {key: targets[key] for key in rows}
            shuffles = {match: shuffles[match]}
        print(f'Searching {len(targets)} targets with {args.workers} workers', flush=True)
        hits, timings = scan(binary, targets, args.workers, options, work)
        calls, totals = grade(rows, hits, expected)
        args.out.mkdir(parents=True)
        with gzip.open(args.out / 'hits.tsv.gz', 'wt', encoding='utf-8', newline='') as stream:
            write_tsv(stream, HIT_FIELDS, hits)
        with (args.out / 'calls.tsv').open('w', encoding='utf-8', newline='') as stream:
            write_tsv(stream, list(calls[0]), calls)
        write_fasta(args.out / 'negative_controls.fa', shuffles)
        shutil.copyfile(known_path, args.out / 'known_used.fa')
        files = ['proposed_zeta.fa', 'forgia_positive.fa', 'forgia_expected_sites.tsv',
                 'ribozyviria.fa', 'dvr5.cm']
        summary = dict(smoke_test=args.smoke_test, timing_test=args.timing_test,
                       cmsearch_version=version, cmsearch_sha256=sha256(Path(binary)),
                       cmsearch_options=options, workers=args.workers, shuffle_seed=SEED,
                       cpu_seconds_by_model=dict(timings),
                       cutoffs=dict(evalue_exclusive=str(CUTOFF)), model_classes=MODEL_CLASSES,
                       input_sha256={name: sha256(INPUTS/name) for name in files} |
                                    {'known_zeta': sha256(known_path)},
                       output_sha256={p.name: sha256(p) for p in args.out.iterdir()}, groups=totals)
        if args.timing_test:
            sample_length = sum(2*len(sequence)-1 for sequence in targets.values())
            hours = sum(timings.values()) * full_length / sample_length / 3600
            summary['rough_full_run_core_hours'] = round(hours, 1)
            print(f'Rough full-run estimate: {hours:.1f} core-hours', flush=True)
        (args.out / 'summary.json').write_text(json.dumps(summary, indent=2)+'\n')
    print(json.dumps(totals, indent=2))


if __name__ == '__main__':
    main()
