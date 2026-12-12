#!/usr/bin/env python3
"""Report stop-free circular reading frames from EMBOSS getorf calls."""

import argparse
import csv
from collections import defaultdict
from math import gcd
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


def fasta_records(path):
    header = None
    chunks = []
    with path.open() as stream:
        for line in stream:
            line = line.strip()
            if line.startswith(">"):
                if header is not None:
                    yield header, "".join(chunks)
                header, chunks = line[1:], []
            elif line:
                if header is None:
                    raise ValueError(f"Sequence before FASTA header in {path}")
                chunks.append(line)
    if header is not None:
        yield header, "".join(chunks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fasta", type=Path)
    args = parser.parse_args()
    records = list(fasta_records(args.fasta))
    complement = str.maketrans("ACGT", "TGCA")
    frames = {}
    passing = defaultdict(set)

    with TemporaryDirectory(prefix="ribozyviria-getorf-") as scratch:
        input_path = Path(scratch) / "cycles.fa"
        output_path = Path(scratch) / "orfs.fa"
        with input_path.open("w") as stream:
            for index, (header, sequence) in enumerate(records, 1):
                sequence = sequence.upper().replace("U", "T")
                if not (header and sequence) or set(sequence) - set("ACGT"):
                    raise ValueError(f"Expected a named, unambiguous sequence at record {index}")
                length = len(sequence)
                frame_count = gcd(length, 3)
                period = 3 * length // frame_count
                reverse = sequence.translate(complement)[::-1]
                for strand, oriented in (("plus", sequence), ("minus", reverse)):
                    extended = oriented * (period // length + 1)
                    for offset in range(frame_count):
                        label = f"{index}.{strand}.{offset}"
                        cycle = extended[offset:offset + period]
                        frames[label] = (index, strand, cycle)
                        # Bound the candidate cycle with stops for linear, stop-to-stop calling.
                        stream.write(f">{label}\nTAA{cycle}TAA\n")

        subprocess.run(
            ["getorf", "-sequence", str(input_path), "-outseq", str(output_path),
             "-table", "0", "-find", "2", "-minsize", "3", "-circular", "N",
             "-reverse", "N", "-auto"],
            check=True,
        )
        for header, orf in fasta_records(output_path):
            label = header.split()[0].rsplit("_", 1)[0]
            index, strand, cycle = frames[label]
            if f"[4 - {len(cycle) + 3}]" in header and orf.upper() == cycle:
                passing[index].add(strand)

    table = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    table.writerow(["record", "contig_id", "length_nt", "plus_stop_free",
                    "minus_stop_free", "both_stop_free"])
    for index, (header, sequence) in enumerate(records, 1):
        plus = "plus" in passing[index]
        minus = "minus" in passing[index]
        table.writerow([index, header.split()[0], len(sequence),
                        int(plus), int(minus), int(plus and minus)])


if __name__ == "__main__":
    main()
