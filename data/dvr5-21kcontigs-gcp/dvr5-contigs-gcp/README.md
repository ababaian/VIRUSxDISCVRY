# DVR5 screen of 21,795 circular contigs

Run this package on a regular 32-vCPU Google Compute Engine VM and return `dvr5-contig-results.tar.gz`. The archive includes the exact 21,795 selected contigs from the earlier Infernal Search 2 handoff, the six-model DVR5 library used in the benchmark, and the runner. The original selection manifest identifies the cohort. All original FASTA IDs are retained, including records that share a sequence. [Published DVR5 model source](https://github.com/ababaian/serratus/wiki/ambivirus_extended_data)

## 1. Create the VM and upload the ZIP

Use Google Cloud Shell or a local Bash shell with the Google Cloud CLI authenticated to your project. Put `dvr5-contigs-gcp.zip` in the current directory. The project needs billing, the Compute Engine API, permission to create and connect to a VM, and enough regional C4 CPU and Hyperdisk quota. This example uses a regular `c4-standard-32` VM with Debian 13 and a 50 GB boot disk. Check pricing for the chosen region before creating it. [VM creation](https://docs.cloud.google.com/compute/docs/instances/create-start-instance) · [C4 machine types](https://docs.cloud.google.com/compute/docs/general-purpose-machines) · [Pricing calculator](https://cloud.google.com/products/calculator)

```bash
PROJECT=YOUR_PROJECT_ID
ZONE=us-central1-a
VM=dvr5-contigs

gcloud services enable compute.googleapis.com --project="$PROJECT"
gcloud compute instances create "$VM" --project="$PROJECT" --zone="$ZONE" \
  --machine-type=c4-standard-32 \
  --image-family=debian-13 --image-project=debian-cloud \
  --boot-disk-type=hyperdisk-balanced --boot-disk-size=50GB

gcloud compute scp dvr5-contigs-gcp.zip "$VM:~/" --project="$PROJECT" --zone="$ZONE"
gcloud compute ssh "$VM" --project="$PROJECT" --zone="$ZONE"
```

You can reuse an existing x86 Linux VM with 32 available vCPUs and Infernal 1.1.5. If the example zone has no capacity, use another zone offering `c4-standard-32` and keep that zone in every command. If your project uses IAP for SSH, add `--tunnel-through-iap` to the `ssh` and `scp` commands. The VM needs outbound access to the Debian package mirrors for installation. [File transfer](https://docs.cloud.google.com/compute/docs/instances/transfer-files) · [IAP setup](https://docs.cloud.google.com/iap/docs/using-tcp-forwarding)

## 2. Install and verify on the VM

```bash
sudo apt-get update
sudo apt-get install -y infernal python3 tmux unzip
unzip ~/dvr5-contigs-gcp.zip -d "$HOME"
cd ~/dvr5-contigs-gcp
sha256sum -c SHA256SUMS
nproc
cmsearch -h | head -n 4
```

Continue once the checksums pass, `nproc` reports 32 available vCPUs, and `cmsearch` reports Infernal 1.1.5. Debian 13 supplies Infernal 1.1.5. If reusing a VM with a different OS, an existing Conda installation can supply it with `conda create -n dvr5 --override-channels --strict-channel-priority -c conda-forge -c bioconda infernal=1.1.5`. Activate that environment in the same shell as the runner. [Debian Infernal package](https://packages.debian.org/trixie/infernal) · [Bioconda Infernal package](https://bioconda.github.io/recipes/infernal/README.html)

## 3. Run in tmux

On the VM, start a session with `tmux new -s dvr5`. Use **Ctrl+B**, then **D** to detach. Reconnect over SSH and run `tmux attach -t dvr5` to return to the session.

Inside tmux, an optional pilot runs the exact search on 32 length-stratified contigs. Its `rough_full_run_core_hours` entry is a CPU-time estimate. Divide by 32 for an approximate wall-time estimate before batching and scheduling overhead. Use the VM’s pilot for budgeting since local performance and batch runtimes vary.

```bash
cd ~/dvr5-contigs-gcp
set -o pipefail
python3 -u run.py --pilot --workers 32 --out pilot |& tee -a pilot.log
```

Run the full screen inside tmux.

```bash
cd ~/dvr5-contigs-gcp
set -o pipefail
python3 -u run.py --workers 32 --out results |& tee -a run.log
```

The runner uses up to 32 independent single-threaded searches. From another SSH shell, follow `tail -f ~/dvr5-contigs-gcp/run.log`. If interrupted, rerun the same command with the same output directory and software. Completed batches are reused. `results/summary.json` is written after the final tables. The runner verifies final table checksums if invoked again after completion.

## 4. Return the results and stop the VM

On the VM, after the runner exits successfully, bundle the final outputs and provenance. The raw search checkpoints in `results/work/` stay on the VM.

```bash
cd ~/dvr5-contigs-gcp
test -s results/summary.json && \
  tar -czf ~/dvr5-contig-results.tar.gz \
    results/calls.tsv results/hits.tsv.gz results/summary.json \
    results/run_identity.json inputs/selection_manifest.json SHA256SUMS run.log
```

From the shell where `PROJECT`, `ZONE`, and `VM` were set, download the bundle and verify that it opens. If you started a fresh Cloud Shell, set those variables again first.

```bash
gcloud compute scp "$VM:~/dvr5-contig-results.tar.gz" . --project="$PROJECT" --zone="$ZONE"
tar -tzf dvr5-contig-results.tar.gz
```

Send back `dvr5-contig-results.tar.gz`. After confirming the downloaded bundle, stop the VM with `gcloud compute instances stop "$VM" --project="$PROJECT" --zone="$ZONE"`. Stopped VMs retain their disks, which can continue to incur charges. Delete the dedicated VM and its disk through the console when you no longer need its checkpoints.

## How to read the results

- `calls.tsv` has one row per contig. Use `source_id` for the original FASTA ID and `record` to join to the hit table. At each cutoff it reports whether any hit passed, whether both strands have passing hits, and whether the same model passed on both strands.
- `hits.tsv.gz` retains reported single-locus results and flags both thresholds. Coordinates use the original 1-based FASTA origin. `wraps_origin=1` marks a hit spanning the circular join.
- `summary.json` records the search options, threshold counts, CPU time by model, and checksums.

The search uses `cmsearch --max`, both strands, circular expansion across the input join, a fixed **47.416758 Mb** E-value search space for comparability with the earlier benchmark, and a reporting ceiling of **E = 10,000**. It reports the original **E < 0.001** rule and the exploratory **E < 0.25** rule from the retrospective comparison. In the exploratory rule, a contig counts as a hit if any one model passes on either strand. Paired calls remain available as separate columns. The exploratory cutoff was selected using the earlier benchmark and its shuffled controls. Its false-positive rate on these contigs is unknown. Hits are computational motif predictions.
