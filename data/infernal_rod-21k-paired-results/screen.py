#!/usr/bin/env python3
"""Apply the benchmark's paired DVR5 and Rfam rule to completed ROD searches."""

import argparse
from collections import Counter
import csv
from decimal import Decimal
import gzip
import hashlib
from io import StringIO
import json
from pathlib import Path
import sys
from tarfile import open as tar_open

ROOT = Path(__file__).resolve().parent.parent
RFAM_RUN = ROOT / 'infernal_2' / 'INFERNAL search 2' / 'infernal_search_2_results'
DVR5_PACKAGE = ROOT / 'dvr5-21kcontigs-gcp' / 'dvr5-contigs-gcp'
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / 'Infernal_3.5'))
from rfam_io import read_tsv, write_tsv
from score_combined import DVR_CUTOFFS, RFAM_CUTOFFS, known_pairs


def sha(data):
    return hashlib.sha256(data).hexdigest()


def tsv(data):
    return list(csv.DictReader(StringIO(data.decode()), delimiter='\t'))


def read_sources(dvr5_path):
    with tar_open(dvr5_path, 'r:gz') as archive:
        source = {name: archive.extractfile(name).read() for name in (
            'results/summary.json', 'results/calls.tsv', 'results/hits.tsv.gz',
            'inputs/selection_manifest.json',
        )}
    dv = json.loads(source['results/summary.json'])
    for filename in ('calls.tsv', 'hits.tsv.gz'):
        if sha(source[f'results/{filename}']) != dv['output_sha256'][filename]:
            raise ValueError(f'DVR5 output checksum mismatch: {filename}')
    selection_bytes = (RFAM_RUN / 'input/selection_manifest.json').read_bytes()
    selection = json.loads(selection_bytes)
    if (source['inputs/selection_manifest.json'] != selection_bytes
            or dv['input_sha256'] != selection['outputs']['both_strands_contigs.fa.gz']
            or sha((DVR5_PACKAGE / 'inputs/contigs.fa.gz').read_bytes()) != dv['input_sha256']
            or sha((DVR5_PACKAGE / 'inputs/dvr5.cm').read_bytes()) != dv['model_sha256']
            or sha((DVR5_PACKAGE / 'run.py').read_bytes()) != dv['runner_sha256']
            or dv['pilot']):
        raise ValueError('DVR5 run does not match the full Rfam input cohort or DVR5 package')

    rf = json.loads((RFAM_RUN / 'results/run_summary.json').read_text())
    identity = json.loads((RFAM_RUN / 'work/run_identity.json').read_text())
    software = json.loads((RFAM_RUN / 'provenance/software.json').read_text())
    if (rf['status'] != 'COMPLETED' or dv['cmsearch_version'] != identity['infernal_version']
            or dv['cmsearch_sha256'] != software['binary_sha256']
            or Decimal(dv['options'][dv['options'].index('-Z') + 1]) != Decimal(str(rf['reference_Z_Mb']))
            or not set(identity['flags']) <= set(dv['options'])
            or Decimal(str(rf['report_E'])) < RFAM_CUTOFFS[1]
            or Decimal(dv['options'][dv['options'].index('-E') + 1]) < DVR_CUTOFFS[1]):
        raise ValueError('The saved searches do not have compatible Infernal settings')

    representative_bytes = (RFAM_RUN / 'input/representative_map.tsv').read_bytes()
    selected_bytes = (RFAM_RUN / 'input/selected_contigs.tsv').read_bytes()
    for filename, data in (('representative_map.tsv', representative_bytes), ('selected_contigs.tsv', selected_bytes)):
        if sha(data) != selection['outputs'][filename]:
            raise ValueError(f'Cohort manifest checksum mismatch: {filename}')
    representatives = {r['contig_id']: r for r in tsv(representative_bytes)}
    selected = {r['contig_id']: r['length_nt'] for r in tsv(selected_bytes)}
    dcalls = tsv(source['results/calls.tsv'])
    ids = {r['record']: r['source_id'] for r in dcalls}
    dlengths = {r['source_id']: r['length_nt'] for r in dcalls}
    if (dlengths != selected or set(selected) != representatives.keys()
            or len(dcalls) != len(ids) or len(ids) != len(selected)
            or len(selected) != selection['selected_count'] or dv['records'] != rf['selected_contigs']
            or len({r['representative_id'] for r in representatives.values()}) != rf['unique_sequences_searched']):
        raise ValueError('Incomplete or mismatched contig coverage')

    scope_path = ROOT / 'Infernal_3' / 'inputs/model_scope.tsv'
    scope = {r['accession']: r for r in read_tsv(scope_path) if r['eligible'] == 'true'}
    pins = {r['accession']: r['sha256'] for r in json.loads((RFAM_RUN / 'provenance/pinned_models.json').read_text())}
    if len(scope) != 22 or any(pins.get(k) != r['infernal_2_sha256'] for k, r in scope.items()):
        raise ValueError('The Rfam model panel differs from calibration')
    d_hits = tsv(gzip.decompress(source['results/hits.tsv.gz']))
    r_path = RFAM_RUN / 'results/all_sensitive_hits.tsv'
    r_bytes = r_path.read_bytes()
    retained = (RFAM_RUN / 'RETAINED_FILES.sha256').read_text().splitlines()
    expected_rfam_hash = next(
        (line.split()[0] for line in retained if line.endswith('  results/all_sensitive_hits.tsv')),
        None,
    )
    if sha(r_bytes) != expected_rfam_hash:
        raise ValueError('Rfam source hit table checksum differs from the retained full run')
    r_hits = tsv(r_bytes)
    if (len(d_hits) != dv['reporting_hits'] or any(h['record'] not in ids for h in d_hits)
            or len(r_hits) != rf['reported_loci_after_expanding_duplicate_IDs']
            or any(h['representative_id'] != representatives[h['contig_id']]['representative_id']
                   or h['original_length'] != selected[h['contig_id']] for h in r_hits)):
        raise ValueError('Incomplete or mismatched hit tables')
    checksums = dict(dvr5_archive=sha(dvr5_path.read_bytes()), dvr5_hits=dv['output_sha256']['hits.tsv.gz'],
                     rfam_hits=sha(r_bytes), rfam_model_scope=sha(scope_path.read_bytes()),
                     contig_fasta=dv['input_sha256'], representative_map=sha(representative_bytes))
    d_hits = [dict(h, contig_id=ids[h['record']]) for h in d_hits]
    r_hits = [dict(h, model=h['rfam_accession'], **{
        'class': scope[h['rfam_accession']]['class_or_exclusion'],
        'evalue': h['evalue_reference_Z'], 'bits': h['bit_score'],
    }) for h in r_hits if h['rfam_accession'] in scope]
    return selected, representatives, d_hits, r_hits, checksums


def supporting_hits(hits, calls, library):
    best = {}
    for hit in hits:
        name, strand = hit['contig_id'], hit['strand']
        if name in calls:
            rank = (Decimal(hit['evalue']), -Decimal(hit['bits']), hit['model'],
                    int(hit['start']), int(hit['end']))
            key = name, strand
            if key not in best or rank < best[key][0]:
                best[key] = (rank, hit)
    fields = ['contig_id', 'strand', 'model', 'class', 'start', 'end', 'wraps_origin', 'bits', 'evalue']
    output = []
    for name in sorted(calls):
        plus, minus = (best[name, strand][1] for strand in '+-')
        for hit, opposite in ((plus, minus), (minus, plus)):
            evalue, other = Decimal(hit['evalue']), Decimal(opposite['evalue'])
            role = 'tied' if evalue == other else 'stronger' if evalue < other else 'weaker'
            output.append(dict(library=library, hit_role=role, **{field: hit[field] for field in fields}))
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('dvr5_archive', type=Path)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    selected, reps, d_hits, r_hits, checksums = read_sources(args.dvr5_archive)
    d = known_pairs(d_hits, DVR_CUTOFFS, 'contig_id', 'evalue')
    r = known_pairs(r_hits, RFAM_CUTOFFS, 'contig_id', 'evalue')
    previous = (known_pairs(d_hits, (DVR_CUTOFFS[0],)*2, 'contig_id', 'evalue')
                | known_pairs(r_hits, (RFAM_CUTOFFS[0],)*2, 'contig_id', 'evalue'))
    groups = {'dvr5_only': d-r, 'rfam_only': r-d, 'both': d&r}
    outcomes = {record: group for group, records in groups.items() for record in records}
    calls = [dict(contig_id=identifier, length_nt=length,
                  representative_id=reps[identifier]['representative_id'],
                  call=outcomes.get(identifier, 'no_pair'),
                  new_under_asymmetric_rule=int(identifier in outcomes and identifier not in previous))
             for identifier,length in selected.items()]
    evidence = supporting_hits(d_hits,d,'DVR5') + supporting_hits(r_hits,r,'Rfam')
    model_pairs = {}
    for library, callset in (('DVR5',d),('Rfam',r)):
        models = {(h['contig_id'],h['strand']): h['model'] for h in evidence if h['library']==library}
        model_pairs[library] = dict(sorted(Counter(' + '.join(sorted(models[k,st] for st in '+-'))
                                                   for k in callset).items()))
    groups['combined'] = d | r
    groups['dvr5_total'] = d
    groups['rfam_total'] = r
    groups['neither'] = set(selected) - (d | r)
    summary = dict(contig_records=len(selected), unique_sequences=len({r['representative_id'] for r in reps.values()}),
                   cutoffs_exclusive={
                       'DVR5': dict(zip(('stronger','weaker'),map(str,DVR_CUTOFFS))),
                       'Rfam': dict(zip(('stronger','weaker'),map(str,RFAM_CUTOFFS))),
                   },
                   record_counts={key:len(group) for key,group in groups.items()},
                   distinct_representatives={key:len({reps[k]['representative_id'] for k in group})
                                             for key,group in groups.items()},
                   prior_symmetric_pair_calls=len(previous), additional_pair_calls=len((d|r)-previous),
                   best_model_pairs=model_pairs, input_sha256=checksums,
                   dvr5_archive=str(args.dvr5_archive.resolve()))
    args.out.mkdir(parents=True,exist_ok=True)
    for name, rows in (('calls.tsv',calls),('paired_hits.tsv',evidence)):
        write_tsv(args.out/name,list(rows[0]),rows)
    (args.out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))


if __name__ == '__main__':
    main()
