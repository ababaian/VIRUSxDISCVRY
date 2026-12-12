# Zeta Infernal ribozyme screen

Infernal 1.1.5 screened 37,359 contigs from the preceding `core_nt` BLAST search against 37 Rfam 15.1 ribozyme and catalytic-intron covariance models. All 296 full-search tasks completed. The screen reported 49 loci across 33 contigs at model-specific Rfam gathering (GA) thresholds.

| Rfam family | Loci | Contigs |
| --- | ---: | ---: |
| RNase MRP (RF00030) | 37 | 26 |
| Nuclear RNase P (RF00009) | 6 | 5 |
| Hairpin-meta1 (RF04190) | 5 | 4 |
| Hammerhead II (RF02276) | 1 | 1 |

The loci are candidate homologues. Overlapping calls from different models were retained. Functional validation and Rfam clan-level resolution were outside the scope of this screen.

## Retained files

- [results/](results/) contains the hit table, per-contig results, family counts, positive-contig FASTA, model list and run summary.
- [input/](input/) contains the exact prepared FASTA and the ordered no-hit ID list.
- [provenance/](provenance/) records the preceding BLAST run, input and reference hashes, download URLs and Infernal settings.
- [scripts/](scripts/) contains the original search and input-preparation code. The pipeline imports the FASTA parser and checksum function from `prepare_input.py`.

## Reproduce the screen from the retained input

Use Python 3.9 or newer and put Infernal 1.1.5's `cmsearch` and `cmfetch` on your PATH. Download Rfam 15.1's `Rfam.cm.gz` and `Rfam.seed.gz` using the pinned URLs in [reference_urls.txt](provenance/reference_urls.txt). Match their SHA-256 values against [rfam_downloads.sha256](provenance/rfam_downloads.sha256). Use a fresh scratch directory with this layout.

```text
nohit_contigs.fa.gz  (from input/)
no_hit_ids.txt      (from input/)
input_manifest.json (from provenance/)
work/Rfam.cm        (decompressed from Rfam.cm.gz)
work/Rfam.seed.gz   (kept compressed)
```

From the scratch directory run `python3 /absolute/path/to/infernal_screen/scripts/pipeline.py --work work --circular --workers 16`. The script verifies the two input files against the manifest, then runs a pilot and the full search. Compare the resulting model list, hit table and per-contig results with the retained tables. Compare counts in the run summaries independently of the wall time.

The pipeline searches both strands of each contig expanded across its circular origin (`sequence + sequence[:-1]`), with the total search space set to 47.416758 Mb. It retains GA-threshold covariance-model hits, maps coordinates back to the original contig and deduplicates hits at the same mapped locus for the same model and strand.
