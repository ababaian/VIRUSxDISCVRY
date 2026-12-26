# The Triangulum inequality: a deltavirus ribozyme in a mosquito, with no delta antigen

### Video Thumbnail

![Video thumbnail](../img/Triangulum_minimum/thumbnail.png)


### Video Description

presented by: [Melody Mo](https://github.com/mxiimy)
project link: [project link](https://github.com/ababaian/VIRUSxDISCVRY/blob/main/virus/Triangulum_minimum.md)


Every member of *Ribozyviria* carries a self-cleaving ribozyme and exactly one
protein. I found something in a mosquito with the ribozymes and no readable copy of
the protein.

{ ---- Text Fold ---- }

*Ribozyviria* is a realm of circular RNA agents defined not by a protein but by a
reaction: every genome carries a self-cleaving ribozyme that resolves rolling-circle
concatemers. For four decades its only known member was hepatitis delta virus, until
metagenomic surveys recovered relatives in birds, snakes, fish, amphibians, rodents,
bats and termites.

Here I describe *Triangulum minimum*, a 1,438 nt circular RNA assembled independently
from eight *Aedes albopictus* sequencing runs, carrying a predicted self-cleaving
ribozyme on each strand. Rfam's hepatitis delta ribozyme model, run with its filters
disabled, recovers two hits and only two, at 32.0 and 24.3 bits, at loci already
located by pairwise alignment. A realm-wide covariance model I built from public data
(DVRz1, 92 seed sequences across 18 genomes) raises them to 38.7 and 33.3 bits, and
none of 650 ribozyme-bearing control rods reaches both.

Its single 161 aa reading frame is not a delta antigen. A profile search that recovers
all 24 known delta antigens from one another — including the divergent termite and fish
members — finds nothing in it at E <= 1,000, nothing under jackhmmer, and nothing when
AlphaFold3's template search is used as an independent structural homology detector.

Cleavage was not assayed, and both ribozyme matches span less of the model than any of
38 hits in the reference genomes, so the activity is predicted, not shown. At 1,438 nt
the genome is 109 nt shorter than the smallest ribozyvirus on record, and at 161 aa the
protein is 11 aa shorter than the smallest delta antigen. Twelve of fifteen
*Ribozyviria* hallmarks are satisfied; the three that fail all concern the protein and
the size.

The talk is also about how to read a negative result. BLAST returns nothing, Foldseek
returns nothing, the Rfam web server returns nothing — but hand Foldseek hepatitis
delta antigen's own crystal structure and search a database that contains it, and it
also returns nothing. Run Rfam's model locally with its filters off and the null
reverses into two ribozymes on opposite strands. Most of the negatives in this project
measure a threshold or a tool rather than the biology, and separating the ones that
don't is most of the work.

An element carrying the realm's defining sequence and no readable copy of its only
protein is a problem for where the boundary of *Ribozyviria* is drawn.

Element: SRR15614197_347725, ROD cluster 208177, 1,438 nt circular, found in 23 SRA
runs across 4 BioProjects — all 23 RNA-Seq, none a DNA library.

Course: MGY441, University of Toronto.
