# Combined DVR5 and Rfam paired-site benchmark

The paired rule recovered **911 of 991 benchmark records (91.9%)**. It retains the original, stricter cutoff for the better-scoring strand and allows a weaker hit on the opposite strand. The original Infernal scores and exact controls are retained for reproducing the benchmark.

### Search and scoring

The benchmark rescores whole-circle results from Infernal 1.1.5. The search used the [six DVR5 models](../dvr5-benchmark-runner/inputs/dvr5.cm) and the [22 Rfam 15.1 self-cleaving ribozyme models](../Infernal_3/inputs/self_cleaving.cm) in separate runs. Both used `cmsearch --max --cpu 0 --noali -E 10000 -Z 47.416758`. The search ran on both strands with the unfiltered algorithm, a reporting ceiling of 10,000 and a fixed 47.416758 Mb E-value search space. Inputs were expanded as `sequence + sequence[:-1]` to cover the circular join. Hits were mapped to the original 1-based coordinates, with duplicate loci collapsed and hits spanning more than one lap removed.

| Library | Better-scoring strand | Other strand |
| --- | ---: | ---: |
| DVR5 | E < 0.25 | E < 0.48 |
| Rfam | E < 0.01 | E < 0.22 |

A contig passes when **one library independently calls a complete pair**, one qualifying hit on each strand. Either strand may supply the better-scoring hit, and the two models within that library may differ. Rfam uses the E-value alone. For the Forgia archive, each hit must also have the published ribozyme class and at least 50% reciprocal overlap with its published interval. The overlap must cover at least half of both the reported hit and the published interval. The known Zeta and Serratus panels require paired strands without a coordinate check.

The weaker-hit cutoffs were tuned on the saved benchmark. With the better-hit cutoffs fixed, letting both libraries accept a weaker hit at E < 0.5 recovered the same 911 records. The final cutoffs retain all those calls at lower E-values.

### Benchmark panels and recovery

| Positive panel | Scoring criterion | Recovered |
| --- | --- | ---: |
| Forgia archive, 616 records | Both published sites | 566/616 |
| Known Zeta, 17 records | Hits on both strands | 15/17 |
| Serratus Ribozyviria, 358 records | Hits on both strands | 330/358 |

The Forgia results break down to **20/45 hammerhead–hammerhead pairs** and **546/571 hairpin–hammerhead pairs**. DVR5 recovered **887/991** on its own. Rfam added 22 Forgia and two known Zeta records. The weaker-hit cutoff recovered **28 additional records** compared with applying the better-hit cutoff to both strands in each library.

The [Forgia subset](../dvr5-benchmark-runner/inputs/forgia_positive.fa) contains 45 predicted hammerhead–hammerhead records and 571 predicted hairpin–hammerhead records after deduplication. The [site table](../dvr5-benchmark-runner/inputs/forgia_expected_sites.tsv) records both published sites for each. The other panels contain the [17 public known Zeta references](../dvr5-benchmark-runner/inputs/known_zeta.fa) and all 358 Serratus Ribozyviria records. The denominator counts panel entries, including some repeated sequences across or within panels. The proposed Zeta contig was excluded from positive recovery and cutoff selection as a positive. The archive annotations are published computational predictions. [Forgia et al.](https://www.nature.com/articles/s41467-023-38301-2)

The [DVR5 negatives](../dvr5-benchmark-results/negative_controls.fa) contain one shuffle for each of the 991 positive-panel entries plus 100 shuffles of the proposed contig, generated with seed `351210`. The Rfam negatives contain [616 archive shuffles](results/validation/fresh_shuffles.fa) made with seed `351209` and [22 public-panel shuffles](../Infernal_3/results/scrambled_zetas.fa) made with seed `441`. Each shuffle preserves sequence length and counts of individual bases. The DVR5 and Rfam control sets have no overlapping sequences even after accounting for circular rotation and reverse complements.

Under this rule, DVR5 made **zero paired calls on its 1,091 shuffles** and Rfam made **zero paired calls on its 638 shuffles**. These are retrospective control results. A shared-panel false-positive count remains unmeasured. Rfam scores are missing for the 1,091 DVR5 shuffles and DVR5 scores are missing for the 638 Rfam shuffles.

### Replay from saved scores

Run from the project root. The [primary calls](results/combined_pair_benchmark/calls.tsv) and [primary summary](results/combined_pair_benchmark/summary.json) document scoring at the paired cutoffs above. A supplemental Rfam scan of 29 Serratus records resolved all combined calls that could not be decided from the original caches.

```bash
replay_dir=$(mktemp -d /tmp/combined-dvr5-rfam.XXXXXX)
python3 Infernal_3.5/score_combined.py \
  --reuse Infernal_3.5/results/combined_pair_benchmark --out "$replay_dir/primary"
```

The replay reads the [Rfam panel hits](results/reported_hits.tsv.gz), [archive and shuffle hits](results/validation/hits.tsv.gz), and [DVR5 hits](../dvr5-benchmark-results/hits.tsv.gz). It uses the original Rfam panel and archive call files to identify scored sequences, lengths, and reference aliases. Their historical pass/fail fields are not used to score the current rule.
