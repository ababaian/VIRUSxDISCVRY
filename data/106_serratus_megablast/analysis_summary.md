# MegaBLAST results for 106 Serratus contigs

Three contigs matched published database records end to end at 100% nucleotide identity. Ten more had non-exact Epsilon- or Zeta-virus alignments. The remaining 93 contigs had either a short bacterial or eukaryotic match (10) or no reported hit (83). The exact matches recover known sequence, and the non-exact matches show varying degrees of local nucleotide similarity. Two contigs illustrated as Zeta-like in the original Serratus paper returned no hit in this run, so the no-hit count cannot be used to estimate novelty. [Serratus paper, Extended Data Fig. 6](https://www.nature.com/articles/s41586-021-04332-2.pdf#page=20)

## Results by contig

| Best evidence in the archived run | Contigs | Share |
| --- | ---: | ---: |
| Exact Epsilon or Zeta match across the whole query and reference record | 3 | 2.8% |
| Non-exact Epsilon or Zeta match | 10 | 9.4% |
| Short bacterial or eukaryotic match | 10 | 9.4% |
| No hit reported | 83 | 78.3% |
| Total | 106 | 100% |

Overall, 23 of 106 queries had a reported hit (21.7%). The viral subjects were labeled Epsilon virus for 10 queries, all from `SRR6201737`, and Zeta virus for 3 queries, two from `SRR6201737` and one from `SRR5864109`. The counts are contigs across seven SRA runs. They do not measure independent genomes, samples, or prevalence. In particular, `SRR6201737` supplied 72 of 106 queries and 12 of the 13 viral matches.

## Viral alignments

Contig names are shortened below. The archived `best_hits.tsv` retains all full IDs. The metrics come from the first alignment segment reported for the first subject. Query coverage uses the span of that segment on the query. Alignment length includes gaps, so it can exceed the number of query bases. Accession versions come from the subject identifiers in `blast.json`.

| Contig | Query (nt) | Reference | Identity | Query coverage | E-value |
| --- | ---: | --- | ---: | ---: | ---: |
| `SRR5864109_24727` | 582 | Zeta `OV121031.14` | 100% | 100% | 0 reported |
| `SRR6201737_171868` | 483 | Zeta `OV121013.14` | 100% | 100% | 0 reported |
| `SRR6201737_8391` | 1,014 | Epsilon `OV121032.2` | 100% | 100% | 0 reported |
| `SRR6201737_8391b` | 510 | Epsilon `OV121032.2` | 87.04% | 100% | 1.76e-157 |
| `SRR6201737_138602` | 495 | Epsilon `OV121032.2` | 81.52% | 100% | 1.10e-104 |
| `SRR6201737_138627` | 495 | Epsilon `OV121032.2` | 91.30% | 45.86% | 1.47e-78 |
| `SRR6201737_145410` | 477 | Zeta `OV121013.14` | 79.31% | 71.49% | 1.13e-54 |
| `SRR6201737_162495` | 507 | Epsilon `OV121032.2` | 89.38% | 21.70% | 2.72e-26 |
| `SRR6201737_136244` | 492 | Epsilon `OV121032.2` | 75.44% | 63.41% | 9.46e-26 |
| `SRR6201737_122926` | 516 | Epsilon `OV121032.2` | 85.16% | 24.22% | 7.75e-22 |
| `SRR6201737_165486` | 447 | Epsilon `OV121032.2` | 95.95% | 16.33% | 2.39e-21 |
| `SRR6201737_141737` | 450 | Epsilon `OV121032.2` | 100% | 13.11% | 1.45e-18 |
| `SRR6201737_168535` | 444 | Epsilon `OV121032.2` | 98.28% | 13.06% | 2.39e-16 |

The exact matches cover all bases of both the query and the corresponding subject. Among the non-exact hits, `SRR6201737_8391b` and `SRR6201737_138602` align across their entire queries but cover only portions of the 1,014-nt Epsilon record in their top alignment segments. The two `8391` query labels also share the same original contig number, length and coverage annotation, so the curated entries should not be counted as independent observations. The other eight viral hits cover 13.06–71.49% of the query in the first alignment segment. Some have multiple overlapping segments against the same reference. For example, `SRR6201737_141737` has a 59-nt exact first segment, and the union of its three reported query spans covers 160 of 450 nt (35.56%). These alignments support local similarity. Genome completeness, circularity, host, infectivity and ribozyme activity are unresolved by this search.

The 10 bacterial or eukaryotic top hits span only 28–41 alignment columns and 4.69–9.62% of their queries, with E-values from 0.00145 to 0.335. Five had a tunicate chromosome as their top subject. These short matches are too limited to assign the contig to a host or classify it as contamination.

The no-hit queries include `SRR6201737_232426` (378 nt) and `SRR7286070_91126` (324 nt), whose IDs and lengths correspond to Zeta-like examples illustrated by Serratus. MegaBLAST uses a 28-base exact seed in this run and is designed for close nucleotide matches. Divergence, masking and reference representation can all affect detection. The archive does not establish why either example returned no hit. [Serratus paper, Extended Data Fig. 6](https://www.nature.com/articles/s41586-021-04332-2.pdf#page=20), [NCBI BLAST+ manual](https://www.ncbi.nlm.nih.gov/books/NBK279684/table/appendices.T.blastn_application_options/?report=objectonly)

## Reproducibility

The run log records completion on December 10, 2026, at 01:48 UTC. BLASTN 2.17.0+ ran MegaBLAST against NCBI nucleotide collection (`nt`), BLAST database version 5, with an October 16, 2026 database timestamp. The snapshot contained 132,337,244 sequences and 4,797,582,948,972 bases. The handoff script records word size 28, DUST filtering with soft masking, both strands, an E-value ceiling of 10, up to 100 reported subject sequences per query and JSON output. The run log records 16 threads. Exact reruns require the same database snapshot, which is not bundled. The retained archives reproduce the summary directly.

- [Results archive](sid/serratus-megablast-results.tar.gz) contains the full `blast.json`, the 106-row `best_hits.tsv`, `run-info.txt` and the original empty standard-error log.
- [Reproduction handoff](sid/serratus-megablast-gcp-handoff.zip) contains the exact input FASTA (`both_stop_free_106.fa`), run and summary scripts, and SHA-256 checksums. The original run log lists the FASTA under its prior name, `contigs.fasta`. The FASTA hash matches the run log, and the packaged summary script regenerated `best_hits.tsv` byte for byte from the archived JSON. The database search itself was not rerun.
