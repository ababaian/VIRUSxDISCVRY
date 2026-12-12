# Reproduce the 550 unique ROD hits

The paired screen combines the saved Rfam and DVR5 searches of 21,795 ROD contigs. The final rule returned 555 passing records representing 550 unique sequences. Each library is evaluated independently, and a contig passes when either library finds a qualifying hit on each strand.

| Library | Better-scoring strand | Opposite strand |
| --- | --- | --- |
| DVR5 | E < 0.25 | E < 0.48 |
| Rfam | E < 0.01 | E < 0.22 |

The original searches and their provenance are retained with the [Rfam results](../infernal_2/INFERNAL%20search%202/infernal_search_2_results/), [Rfam handoff package](../infernal_2/INFERNAL%20search%202/infernal_search_2_handoff.zip), [DVR5 results archive](dvr5-contig-results.tar.gz), and [DVR5 handoff package](../dvr5-21kcontigs-gcp/dvr5-contigs-gcp/README.md). The [final benchmark](../Infernal_3.5/README.md) records how the paired thresholds were selected.

From the project root, replay the screen against the saved search outputs. Python 3 is sufficient for this step.

~~~bash
replay=$(mktemp -d)
python3 rod-21k-paired-results/screen.py rod-21k-paired-results/dvr5-contig-results.tar.gz --out "$replay"
cmp "$replay/calls.tsv" rod-21k-paired-results/calls.tsv
cmp "$replay/paired_hits.tsv" rod-21k-paired-results/paired_hits.tsv
~~~

The [summary](summary.json) records cutoff values, counts, and input checksums. The [550-sequence FASTA](rod_paired_550_unique_hits.fa) uses the representative IDs from passing rows of [calls.tsv](calls.tsv), with original headers and sequences taken from the DVR5 handoff FASTA.
