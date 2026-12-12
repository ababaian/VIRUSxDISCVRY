# Serratus stop-free circular ORF screen

EMBOSS `getorf` 6.6.0 screened all 358 records in the [Serratus wiki FASTA](https://raw.githubusercontent.com/wiki/ababaian/serratus/assets/ribozyviria.fa). The local input was recovered from the wiki mirror. Its SHA-256 is `292a0eed8ae554a6901118dc58203abcda44284f43186ee63ec1d996ae1e52b2`.

| Criterion | Records |
| --- | ---: |
| Stop-free on the forward strand | 192 |
| Stop-free on the reverse strand | 187 |
| Stop-free on either strand | 273 |
| Stop-free on both strands | 106 |

[both_stop_free_106.fa](both_stop_free_106.fa) contains the 106 records marked `both_stop_free = 1` in [getorf_results.tsv](getorf_results.tsv), with their original FASTA headers and sequences in source order.

[serratus_104_for_blastn.fa](serratus_104_for_blastn.fa) is the follow-up query file. It excludes the two contigs with significant local hits in the [ViroidDB comparison](../viroidDB_comparison/README.md).

## Reproduce

Run from this folder with Python 3 and EMBOSS `getorf` on your PATH.

```sh
python3 run_getorf.py ribozyviria.fa > rerun.tsv
diff -u getorf_results.tsv rerun.tsv
```

The script tests each complete circular codon cycle on the forward and reverse-complement strands. A cycle spans one lap when the length is divisible by three and three laps otherwise. The script brackets each cycle with in-frame stop codons and uses `getorf -find 2 -table 0` to report nucleotide regions between stops under the standard genetic code. A cycle qualifies when the returned region spans its entire length. This handles fully stop-free frames that EMBOSS's built-in circular mode can miss. The test does not require a start codon. [EMBOSS source](https://sources.debian.org/src/emboss/6.6.0%2Bdfsg-12/emboss/getorf.c/#L1210)

The TSV has one row per input FASTA record in input order. Each stop-free column uses `1` for a pass and `0` for a fail.
