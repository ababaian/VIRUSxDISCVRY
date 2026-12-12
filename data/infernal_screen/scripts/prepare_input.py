"""Prepare the exact BLAST no-hit subset and a portable handoff ZIP.

No third-party Python dependencies. FASTA may be plain text or gzip.
"""
import argparse
import csv
import gzip
import hashlib
import json
import statistics
import zipfile
from pathlib import Path

EXPECTED = 37359
ROOT = Path(__file__).resolve().parent


def fasta(path):
    opener = gzip.open if str(path).lower().endswith('.gz') else open
    with opener(path, 'rt', encoding='utf-8-sig') as handle:
        header, parts = None, []
        for line in handle:
            line = line.strip()
            if not line:
                continue
            if line.startswith('>'):
                if header is not None:
                    yield header, ''.join(parts).upper().replace('U', 'T')
                header, parts = line[1:].strip(), []
                if not header:
                    raise ValueError('Empty FASTA header')
            else:
                if header is None:
                    raise ValueError('Sequence before first FASTA header')
                parts.append(''.join(line.split()))
        if header is not None:
            yield header, ''.join(parts).upper().replace('U', 'T')


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        while block := f.read(1024 * 1024):
            h.update(block)
    return h.hexdigest()


def make_zip(ready):
    name = 'infernal_handoff_READY.zip' if ready else 'infernal_handoff_INSTRUCTIONS_ONLY.zip'
    destination = ROOT.parent / name
    with zipfile.ZipFile(destination, 'w', zipfile.ZIP_DEFLATED) as out:
        for name in ['AWS_INFERNAL_INSTRUCTIONS.md', 'prepare_input.py', 'pipeline.py',
                     'run_on_ec2.sh', 'no_hit_ids.txt', 'BLAST_RECORD.txt']:
            out.write(ROOT / name, 'infernal_handoff/' + name)
        if ready:
            for name in ['nohit_contigs.fa.gz', 'input_manifest.json']:
                out.write(ROOT / name, 'infernal_handoff/' + name)
    with zipfile.ZipFile(destination) as archive:
        if archive.testzip() is not None:
            raise RuntimeError('ZIP verification failed')
        for name in archive.namelist():
            original = ROOT / Path(name).name
            if hashlib.sha256(archive.read(name)).hexdigest() != sha(original):
                raise RuntimeError('ZIP member hash mismatch: ' + name)
    print('Verified handoff:', destination)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--export-ids', type=Path, help='Original query_summary.tsv')
    p.add_argument('--fasta', type=Path, help='Original 54,638-query FASTA, or the exact no-hit subset')
    p.add_argument('--instructions-only', action='store_true')
    a = p.parse_args()
    ids_file = ROOT / 'no_hit_ids.txt'
    if a.export_ids:
        with a.export_ids.open(encoding='utf-8', newline='') as f:
            wanted = [r['qseqid'] for r in csv.DictReader(f, delimiter='\t') if r['status'] == 'no_reported_hit']
        if len(wanted) != EXPECTED or len(set(wanted)) != EXPECTED:
            raise ValueError('Expected exactly 37,359 unique no-hit query IDs')
        text = '\n'.join(wanted) + '\n'
        if ids_file.exists() and ids_file.read_text(encoding='utf-8') != text:
            raise ValueError('Refusing to overwrite a different ID list')
        ids_file.write_text(text, encoding='utf-8', newline='\n')
    if a.instructions_only:
        make_zip(False)
    if not a.fasta:
        if not a.export_ids and not a.instructions_only:
            p.error('Provide --fasta PATH or --instructions-only')
        return
    wanted = ids_file.read_text(encoding='utf-8').splitlines()
    if len(wanted) != EXPECTED or len(set(wanted)) != EXPECTED:
        raise ValueError('No-hit ID list is incomplete or duplicated')
    wanted_set, found, seen = set(wanted), {}, set()
    total = 0
    for header, seq in fasta(a.fasta):
        total += 1
        key = header.split()[0]
        if key in seen:
            raise ValueError('Duplicate original FASTA ID: ' + key)
        seen.add(key)
        if key in wanted_set:
            if not seq or set(seq) - set('ACGTRYSWKMBDHVN'):
                raise ValueError('Empty sequence or non-IUPAC nucleotide characters: ' + key)
            found[key] = seq
    missing = wanted_set - found.keys()
    if missing:
        raise ValueError(f'{len(missing)} no-hit sequences missing; examples: {sorted(missing)[:5]}')
    target = ROOT / 'nohit_contigs.fa.gz'
    if target.exists() or (ROOT / 'input_manifest.json').exists():
        raise FileExistsError('Prepared FASTA already exists; retain it or choose a fresh copy of the handoff directory')
    with gzip.open(target, 'wt', encoding='ascii', newline='\n') as f:
        for key in wanted:
            f.write('>' + key + '\n')
            seq = found[key]
            for offset in range(0, len(seq), 80):
                f.write(seq[offset:offset + 80] + '\n')
    lengths = [len(found[key]) for key in wanted]
    manifest = {'query_count': len(wanted), 'total_nt_one_strand': sum(lengths),
                'topology': 'circular',
                'topology_source': 'Angel confirmed all contigs circular on 2026-12-04',
                'default_search_mode': 'circular',
                'circular_expansion': 'sequence + sequence[:-1]; performed by pipeline, not in prepared FASTA',
                'both_strand_search_mb_circular': 2 * sum(2 * length - 1 for length in lengths) / 1e6,
                'both_strand_search_mb_linear': 2 * sum(lengths) / 1e6,
                'length_min': min(lengths), 'length_median': statistics.median(lengths),
                'length_max': max(lengths), 'source_fasta_name': a.fasta.name,
                'source_fasta_records': total, 'source_fasta_sha256': sha(a.fasta),
                'prepared_fasta_sha256': sha(target), 'no_hit_ids_sha256': sha(ids_file),
                'normalization': 'Uppercase; U converted to T; original first-token IDs retained; no reverse-complement duplication'}
    (ROOT / 'input_manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(manifest, indent=2))
    make_zip(True)


if __name__ == '__main__':
    main()
