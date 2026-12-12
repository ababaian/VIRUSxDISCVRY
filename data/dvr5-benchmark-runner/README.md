# DVR5 benchmark runner

This package compares the proposed Zeta contig `SRR18804340_61017_circle_61017` with all 17 Zeta references previously scored as public positives, 616 published predicted-positive controls, and all 358 records from the Serratus `ribozyviria.fa` panel. It uses all six covariance models from Forgia and colleagues' published DVR5 library. [Forgia et al.](https://www.nature.com/articles/s41467-023-38301-2) · [Published DVR5 library](https://github.com/ababaian/serratus/wiki/ambivirus_extended_data)

The exact 17-record FASTA is included as `inputs/known_zeta.fa` and selected by default.

## Copy the package to an existing Linux VM

From the directory containing `dvr5-benchmark-runner`, set the VM name and zone and run these commands. If the VM uses IAP, add `--tunnel-through-iap` to the Google Cloud commands. [Google Cloud file transfer documentation](https://docs.cloud.google.com/compute/docs/instances/transfer-files)

```bash
VM=your-instance-name
ZONE=your-instance-zone
gcloud compute scp --recurse dvr5-benchmark-runner "${VM}:~/" --zone "$ZONE"
gcloud compute ssh "$VM" --zone "$ZONE"
```

On the VM, open the runner directory and verify the supplied files.

```bash
cd dvr5-benchmark-runner
sha256sum -c SHA256SUMS
```

Use Python 3.10 or later and Infernal 1.1.5. If Infernal is already installed, `cmsearch -h | head -n 3` should show its version. Otherwise, with Conda available, create this environment. [Bioconda Infernal package](https://bioconda.github.io/recipes/infernal/README.html)

```bash
conda create -y -n zeta-dvr5 --override-channels --strict-channel-priority \
  -c conda-forge -c bioconda python=3.13 infernal=1.1.5
conda activate zeta-dvr5
```

## Test and run

The smoke test checks input handling, model execution, output parsing, and file generation with nine selected records using faster filters. Its scores are for testing the pipeline. The full run uses `--max`. If connecting over SSH, run the full command inside `tmux` to keep it running when disconnected. The script runs one single-threaded Infernal process per worker. Adjust `--workers` downward if the VM shares its CPUs or runs short of memory.

```bash
python3 run.py --smoke-test --workers 4 --out smoke_results
python3 -u run.py --workers "$(nproc)" --out dvr5_results > dvr5_run.log 2>&1
```

To estimate runtime on this VM, time a median-length archive record and its matched shuffle using all six models. The test reports estimated core-hours for the full panel. Divide by the number of available workers for an approximate wall time. Allow for differences in sequence length, CPU speed, and how evenly batches finish.

A local exact pilot on a median-length archive record and a matched shuffle extrapolates to about 61 core-hours for the expanded panel based on the total bases searched. At similar per-worker speed, that works out to roughly 4 hours at 16 workers, 2 hours at 32 workers, or 1 hour at 64 workers, before scheduling and VM overhead. The S299 model accounted for roughly three quarters of the pilot's CPU time.

```bash
python3 run.py --timing-test --workers 12 --out timing_results
```

For a faster exploratory run, use `--search-mode filtered` with a separate output directory. This uses `--mid --Fmid 0.2`, which can miss hits recovered by the default `--max` search. For a faster exact run, use a CPU VM with more available vCPUs and set the worker count to the number of vCPUs available to the run. The runner splits each model's workload into that many length-balanced batches. Infernal uses CPU workers here.

```bash
python3 -u run.py --search-mode filtered --workers "$(nproc)" --out dvr5_filtered > dvr5_filtered.log 2>&1
```

Use a new output directory for any rerun. From another session, check progress with `tail -f dvr5_run.log`. The full run is complete when the command exits successfully and `dvr5_results/summary.json` exists. Bundle the result directory and the log for the project owner.

```bash
tar -czf dvr5-results.tar.gz dvr5_results dvr5_run.log
```

On your local computer, retrieve the bundle from the VM.

```bash
gcloud compute scp "${VM}:~/dvr5-benchmark-runner/dvr5-results.tar.gz" . --zone "$ZONE"
```

## Methods and output

| Group | Records |
| --- | ---: |
| Proposed Zeta | 1 |
| Known Zeta references | 17 |
| Forgia predicted positives | 616 |
| Serratus Ribozyviria test cohort | 358 |
| Shuffled archive controls | 616 |
| Shuffled known-Zeta controls | 17 |
| Shuffled Serratus cohort controls | 358 |
| Shuffles matched to the proposed contig | 100 |

The archive panel comes from the exact-deduplicated Infernal 3.5 benchmark and contains 45 hammerhead/hammerhead records and 571 hairpin/hammerhead records. Each negative preserves the length and individual base counts of its source. The runner uses seed `351210` and rejects exact circular copies and reverse complements of source records and other shuffles. These controls estimate chance matches in randomized sequence.

The Serratus cohort is searched in full. Paired ribozymes are the expected result to test, and its calls are summarized separately from the site-annotated archive controls. The source record IDs are preserved, including any records also present in another group.

The full scan searches 2,083 targets, including 1,091 matched shuffles. Each target is searched on both strands and extended across its circular join. Every batch uses a fixed 47.416758 Mb reference search space. Hit coordinates are 1-based on the supplied input origin. Alignments longer than one lap are discarded and duplicate hits from the two copies of a circle are collapsed. The reporting ceiling is 10,000. The prespecified summary threshold is **E < 0.001**, using the numeric threshold stated in the source paper. The paper's full discovery procedure used additional criteria and a different search context. All reported hits are retained so they can be inspected without another scan.

The report counts paired calls under two definitions, one hit per strand across any models and one hit per strand from the same model. It also grades the archive predictions by class, strand, and overlap of at least half the shorter interval. The model named `S299` remains unassigned for expected-site grading. The existing Rfam 250/31 acceptance rule is specific to the Rfam panel. DVR5 results and shuffle call counts should be compared using the prespecified DVR5 analysis. A model hit alone cannot establish cleavage activity or taxonomic identity.

- `summary.json` gives record counts, hit summaries, settings, and file checksums.
- `calls.tsv` lists all records, their original IDs, and their qualifying-strand and expected-site counts. Filter `group` to `proposed_zeta` for the candidate.
- `hits.tsv.gz` gives per-hit model, strand, coordinates, bit score, and E-value. Join on `record` in the call table.
- `negative_controls.fa` and `known_used.fa` retain the resulting negative inputs and the exact reference panel used.
