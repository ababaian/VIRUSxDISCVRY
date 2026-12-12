#!/usr/bin/env python3
"""Score complete pairs and fill Rfam coverage gaps that can change the combined call."""

import argparse
from collections import Counter, defaultdict
from decimal import Decimal
import gzip
import json
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory

sys.dont_write_bytecode = True
import rfam_io

ROOT = Path(__file__).resolve().parent.parent
RFM = Path(__file__).resolve().parent / 'results'
DVR = ROOT / 'dvr5-benchmark-results'
INPUTS = ROOT / 'dvr5-benchmark-runner' / 'inputs'
RFAM_INPUTS = ROOT / 'Infernal_3' / 'inputs'
DVR_CUTOFFS = (Decimal('0.25'), Decimal('0.48'))
RFAM_CUTOFFS = (Decimal('0.01'), Decimal('0.22'))


def known_pairs(hits, cutoffs, key, score, accept=None):
    stronger, weaker = cutoffs
    strands = defaultdict(dict)
    for hit in hits:
        evalue = Decimal(hit[score])
        if evalue < weaker and (accept is None or accept(hit)):
            best = strands[hit[key]]
            strand = hit['strand']
            best[strand] = min(evalue, best.get(strand, weaker))
    return {record for record, best in strands.items()
            if best.keys() == {'+', '-'} and min(best.values()) < stronger}


def matches_site(hit, key, kind, length, expected):
    site = expected[key, hit['strand']]
    if kind != site['expected_class']:
        return False
    a, b = int(site['start']), int(site['end'])
    lo, hi = sorted((int(hit['start']), int(hit['end'])))
    intervals = [(1, lo), (hi, length)] if hit['wraps_origin'] in ('1', 'true') else [(lo, hi)]
    covered = sum(max(0, min(end, b) - max(start, a) + 1) for start, end in intervals)
    width = sum(end - start + 1 for start, end in intervals)
    return 2 * covered >= max(width, b - a + 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--cmsearch', default='cmsearch')
    parser.add_argument('--workers', type=int, default=8)
    parser.add_argument('--reuse', type=Path, help='Replay with the supplemental Rfam hit cache')
    args = parser.parse_args()
    if args.out.exists() or args.workers < 1:
        parser.error('Specify a new output directory and a positive worker count')

    read = rfam_io.read_tsv
    digest = rfam_io.hash_file
    dsummary = json.loads((DVR / 'summary.json').read_text())
    rsummary = json.loads((RFM / 'summary.json').read_text())
    vsummary = json.loads((RFM / 'validation/summary.json').read_text())
    scope = RFAM_INPUTS / 'model_scope.tsv'
    sequences = INPUTS / 'ribozyviria.fa'
    sites = INPUTS / 'forgia_expected_sites.tsv'
    inputs = {
        DVR / 'calls.tsv': dsummary['output_sha256']['calls.tsv'],
        DVR / 'hits.tsv.gz': dsummary['output_sha256']['hits.tsv.gz'],
        RFM / 'reported_hits.tsv.gz': rsummary['reported_hits_sha256'],
        RFM / 'panel_calls.tsv': None,
        RFM / 'validation/hits.tsv.gz': vsummary['output_sha256']['hits.tsv.gz'],
        RFM / 'validation/calls.tsv': vsummary['output_sha256']['calls.tsv'],
        sequences: dsummary['input_sha256']['ribozyviria.fa'],
        sites: dsummary['input_sha256']['forgia_expected_sites.tsv'],
        scope: rsummary['input_sha256']['model_scope'],
    }
    checksums = {}
    for path, expected_hash in inputs.items():
        got = digest(path)
        if expected_hash is not None and got != expected_hash:
            raise ValueError(f'Input checksum mismatch: {path}')
        checksums[path.relative_to(ROOT).as_posix()] = got
    if rsummary['cmsearch_options'] != vsummary['cmsearch_options']:
        raise ValueError('Saved Rfam searches used different options')

    models = {row['accession']: row for row in read(scope) if row['eligible'] == 'true'}
    if set(models) != set(vsummary['models']) or set(models) != set(rsummary['models']):
        raise ValueError('Unexpected Rfam model set')
    dvr_hits = read(DVR / 'hits.tsv.gz')
    positive_groups = {'known_zeta', 'archive_positive', 'serratus_ribozyviria'}
    dvr_records = {r['record']: r for r in read(DVR / 'calls.tsv')}
    records = {key: r for key, r in dvr_records.items() if r['group'] in positive_groups}
    dvr_pair = known_pairs(dvr_hits, DVR_CUTOFFS, 'record', 'evalue')
    panel = {r['contig_id']: r for r in read(RFM / 'panel_calls.tsv')}
    validation = {r['contig_id']: r for r in read(RFM / 'validation/calls.tsv')}
    archive = {key: r for key, r in validation.items() if r['group'] != 'fresh_shuffle'}
    source = rfam_io.read_fasta(sequences)
    # Preserve the historical supplemental cohort selected at E < 0.25 on both DVR5 strands.
    dvr_strong_pairs = known_pairs(dvr_hits, (DVR_CUTOFFS[0], DVR_CUTOFFS[0]),
                                  'record', 'evalue')
    missing = {
        r['source_id']: source[r['source_id']] for key, r in records.items()
        if r['group'] == 'serratus_ribozyviria' and key not in dvr_strong_pairs and r['source_id'] not in panel
    }

    with TemporaryDirectory(prefix='rfam_serratus_') as temp:
        work = Path(temp)
        if args.reuse is None:
            binary = shutil.which(args.cmsearch)
            if binary is None or digest(Path(binary)) != rsummary['cmsearch_sha256']:
                parser.error('Use the cmsearch 1.1.5 binary from the original Rfam search')
            extra_hits = rfam_io.search_circular(models, binary, rsummary['cmsearch_options'],
                                                missing, args.workers, work,
                                                RFAM_INPUTS / 'self_cleaving.cm')
        else:
            saved = json.loads((args.reuse / 'summary.json').read_text())
            path = args.reuse / 'serratus_supplemental_hits.tsv.gz'
            if (saved['input_sha256'] != checksums or
                    saved['supplemental_search_ids'] != list(missing) or
                    saved['output_sha256'][path.name] != digest(path)):
                raise ValueError('Supplemental Rfam hits or inputs do not match the saved run')
            extra_hits = read(path)

    panel_pair = known_pairs(read(RFM / 'reported_hits.tsv.gz') + extra_hits,
                            RFAM_CUTOFFS, 'contig_id', 'evalue_reference_Z')
    validation_hits = read(RFM / 'validation/hits.tsv.gz')
    expected = {(r['record_id'], r['strand']): r for r in read(sites)}
    archive_pair = known_pairs(
        validation_hits, RFAM_CUTOFFS, 'contig_id', 'evalue_reference_Z',
        lambda hit: hit['contig_id'] in archive and matches_site(
            hit, hit['contig_id'], models[hit['rfam_accession']]['class_or_exclusion'],
            int(archive[hit['contig_id']]['length_nt']), expected),
    )
    dvr_archive_pair = known_pairs(
        dvr_hits, DVR_CUTOFFS, 'record', 'evalue',
        lambda hit: hit['record'] in records
        and records[hit['record']]['group'] == 'archive_positive' and matches_site(
            hit, records[hit['record']]['source_id'], hit['class'],
            int(records[hit['record']]['length_nt']), expected),
    )
    rows = []
    totals = defaultdict(Counter)
    for key, r in records.items():
        name, group = r['source_id'], r['group']
        if group == 'archive_positive':
            if name not in archive or r['length_nt'] != archive[name]['length_nt']:
                raise ValueError(f'Archive record missing or length mismatch: {name}')
            dvr, rfam, checked = key in dvr_archive_pair, name in archive_pair, True
        else:
            dvr = key in dvr_pair
            checked = name in panel or name in missing
            rfam = panel.get(name, {}).get('scored_as', name) in panel_pair
        combined = dvr or rfam
        if not combined and not checked:
            raise ValueError(f'Unresolved combined call: {name}')
        rows.append(dict(record=key, source_id=name, group=group, dvr5_pair=int(dvr),
                         rfam_pair=int(rfam) if checked else '', combined_pair=int(combined)))
        totals[group].update(records=1, dvr5_pair=dvr, rfam_checked=checked, rfam_pair=rfam,
                             combined_pair=combined, rfam_rescue=rfam and not dvr)
    args.out.mkdir(parents=True)
    tsv = args.out / 'calls.tsv'
    rfam_io.write_tsv(tsv, list(rows[0]), rows)
    hits = args.out / 'serratus_supplemental_hits.tsv.gz'
    with TemporaryDirectory(prefix='rfam_serratus_output_') as temp:
        raw = Path(temp) / 'hits.tsv'
        rfam_io.write_tsv(raw, rfam_io.HIT_FIELDS, extra_hits)
        hits.write_bytes(gzip.compress(raw.read_bytes(), mtime=0))
    dvr_negatives = {key for key, r in dvr_records.items() if r['group'].endswith('_shuffle')}
    archive_negatives = {key for key, r in validation.items() if r['group'] == 'fresh_shuffle'}
    panel_negatives = {key for key, r in panel.items() if r['group'] == 'negative_shuffle'}
    archive_negative_pairs = known_pairs(
        validation_hits, RFAM_CUTOFFS, 'contig_id', 'evalue_reference_Z',
        lambda hit: hit['contig_id'] in archive_negatives,
    )
    summary = dict(dvr5_evalue_exclusive=dict(zip(('stronger', 'weaker'), map(str, DVR_CUTOFFS))),
                   rfam_evalue_exclusive=dict(zip(('stronger', 'weaker'), map(str, RFAM_CUTOFFS))),
                   archive_minimum_reciprocal_overlap=0.5, cmsearch_options=rsummary['cmsearch_options'],
                   cmsearch_sha256=rsummary['cmsearch_sha256'], supplemental_search_ids=list(missing),
                   input_sha256=checksums, groups=totals,
                   negative_controls={
                       'dvr5': {'records': len(dvr_negatives), 'pairs': len(dvr_pair & dvr_negatives)},
                       'rfam': {'records': len(archive_negatives | panel_negatives),
                                'pairs': len(archive_negative_pairs | (panel_pair & panel_negatives))},
                   },
                   output_sha256={p.name: digest(p) for p in (tsv, hits)})
    (args.out / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps(totals, indent=2), flush=True)


if __name__ == '__main__':
    main()
