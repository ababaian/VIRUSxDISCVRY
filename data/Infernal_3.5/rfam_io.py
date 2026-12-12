"""Read benchmark inputs and normalize Infernal Rfam hits."""

from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
import csv
from decimal import Decimal
import gzip
import hashlib
import re
import subprocess


HIT_FIELDS = ['contig_id', 'rfam_accession', 'family', 'strand', 'start', 'end',
              'wraps_origin', 'model_start', 'model_end', 'bit_score',
              'evalue_reference_Z', 'GA_cutoff', 'passes_GA']


def read_tsv(path):
    opener = gzip.open if path.suffix == '.gz' else open
    with opener(path, 'rt', encoding='utf-8', newline='') as handle:
        return list(csv.DictReader(handle, delimiter='\t'))


def write_tsv(path, fields, rows):
    with path.open('w', encoding='utf-8', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def read_fasta(path):
    records = {}
    for record in path.read_text().lstrip().split('>'):
        if not record.strip():
            continue
        header, *lines = record.splitlines()
        key = header.split()[0]
        sequence = ''.join(line.strip() for line in lines).upper()
        if key in records or not re.fullmatch('[ACGTURYSWKMBDHVN]+', sequence):
            raise ValueError(f'Invalid or duplicate FASTA record {key} in {path}')
        records[key] = sequence
    return records


def write_fasta(path, records):
    path.write_text(''.join(f'>{key}\n{sequence}\n' for key, sequence in records.items()))


def hash_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def meets_ga(hit):
    return Decimal(hit['bit_score']) >= Decimal(hit['GA_cutoff'])


def best_hit_key(hit):
    return (Decimal(hit['evalue_reference_Z']), -Decimal(hit['bit_score']),
            hit['rfam_accession'], int(hit['start']), int(hit['end']))


def control_hits(raw_table, targets, circular, models):
    best_loci = {}
    for line in raw_table.read_text().splitlines():
        if not line.strip() or line.startswith('#'):
            continue
        fields = line.split(maxsplit=17)
        key, family, accession = fields[0], fields[2], fields[3]
        start, end = int(fields[7]), int(fields[8])
        length = len(targets[key])
        lo, hi = sorted((start, end))
        is_circular = key in circular
        if not 1 <= lo <= hi <= length * (2 if is_circular else 1) - int(is_circular):
            raise ValueError(f'Out-of-bounds hit for {key}')
        if hi - lo + 1 > length:
            continue
        wraps = is_circular and (lo - 1) // length != (hi - 1) // length
        start, end = (start - 1) % length + 1, (end - 1) % length + 1
        hit = dict(contig_id=key, rfam_accession=accession, family=family,
                   strand=fields[9], start=start, end=end, wraps_origin=str(wraps).lower(),
                   model_start=fields[5], model_end=fields[6], bit_score=fields[14],
                   evalue_reference_Z=fields[15], GA_cutoff=models[accession]['GA_cutoff'])
        hit['passes_GA'] = str(meets_ga(hit)).lower()
        identity = key, accession, hit['strand'], start, end
        if identity not in best_loci or best_hit_key(hit) < best_hit_key(best_loci[identity]):
            best_loci[identity] = hit
    return sorted(best_loci.values(), key=lambda hit: (hit['contig_id'], best_hit_key(hit)))


def search_circular(models, binary, options, records, workers, work, library):
    batches = []
    ordered = sorted(records, key=lambda key: len(records[key]), reverse=True)
    for index in range(min(workers, len(ordered))):
        subset = {key: records[key] for key in ordered[index::workers]}
        fasta = work / f'archive_{index:02}.fa'
        write_fasta(fasta, {key: seq + seq[:-1] for key, seq in subset.items()})
        batches.append((fasta, subset))

    model_paths = []
    model_data = library.read_bytes()
    for block in re.split(rb'(?m)(?=^INFERNAL1/)', model_data)[1:]:
        accession = re.search(rb'(?m)^ACC\s+(RF\d+)', block)[1].decode()
        model = work / f'{accession}.cm'
        model.write_bytes(block)
        if hash_file(model) != models[accession]['infernal_2_sha256']:
            raise ValueError(f'Model checksum mismatch for {accession}')
        model_paths.append(model)
    if {path.stem for path in model_paths} != set(models) or len(model_paths) != len(models):
        raise ValueError('Unexpected covariance model set')
    model_paths.sort(key=lambda path: (path.stem != 'RF04191', -path.stat().st_size))

    def scan(model, fasta, subset):
        prefix = work / f'{model.stem}__{fasta.stem}'
        table, log = prefix.with_suffix('.tblout'), prefix.with_suffix('.log')
        subprocess.run([binary, *options, '--tblout', str(table), '-o', str(log),
                        str(model), str(fasta)], check=True)
        if '[ok]' not in log.read_text()[-1000:]:
            raise ValueError(f'Incomplete cmsearch for {prefix.name}')
        return control_hits(table, subset, subset, models)

    hits = []
    print(f'Scanning {len(records)} circular contigs', flush=True)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        tasks = {pool.submit(scan, model, fasta, subset): (model.stem, fasta.stem)
                 for model in model_paths for fasta, subset in batches}
        completed = Counter()
        for future in as_completed(tasks):
            hits.extend(future.result())
            model, _ = tasks[future]
            completed[model] += 1
            if completed[model] == len(batches):
                print(f'Completed {model} ({sum(completed.values())}/{len(tasks)} batches)', flush=True)
    hits.sort(key=lambda hit: (hit['contig_id'], best_hit_key(hit)))
    return hits
