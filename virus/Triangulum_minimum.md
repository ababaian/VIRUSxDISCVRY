# The Triangulum inequality: Deltavirus ribozymes without a delta antigen in an *Aedes albopictus* metatranscriptome
written by: [Melody Mo](https://github.com/mxiimy)

### *Triangulum minimum*
*Genus* Triangulum, *the triangle, because the family this element appears to belong
to is* **Kolmioviridae**, *from the Finnish* kolmio, *triangle, itself a translation
of the Greek letter delta that gives hepatitis* **delta** *virus its name. The
constellation points at the lineage by the same route the ICTV took when it named
the family. Species* minimum, *the smallest, because at 1,438 nt it is 109 nt
shorter than* Chusan Island toad virus 1 *(1,547 nt), the smallest ribozyvirus
genome in RefSeq, and 247 nt below the median of the 22 compared against it. Being
undersized is the single most discordant thing about it, so the species name records
the one feature that argues against its own classification.*

## Abstract

*Ribozyviria* is a realm of circular RNA agents defined not by a protein but by a
reaction: every genome carries a self-cleaving ribozyme that resolves rolling-circle
concatemers. For four decades its only known member was hepatitis delta virus, until
metagenomic surveys recovered relatives in birds, snakes, fish, amphibians, rodents,
bats and termites. Here I describe a 1,438 nt circular RNA assembled independently
from eight *Aedes albopictus* sequencing runs, carrying a predicted self-cleaving
ribozyme on each strand. Rfam's hepatitis delta ribozyme model, run with its filters
disabled, recovers two hits and only two, at 32.0 and 24.3 bits, at loci already
located by pairwise alignment; a realm-wide covariance model raises them to 38.7 and
33.3 bits, and none of 650 ribozyme-bearing control rods reaches both. Its single
161 aa reading frame is not a delta antigen: a profile search recovering all 24 known
delta antigens from one another finds nothing in it. Cleavage was not assayed, and
both matches span less of the model than any of 38 hits in the reference genomes, so
the activity is predicted, not shown. An element carrying the realm's defining
sequence and no readable copy of its only protein is a problem for where the boundary
of *Ribozyviria* is drawn.

## Results

### How the element was found

Using the Assiniboine rod screen we searched 11,308,939 assembler-circular SRA
contigs that Kraken2 could not classify [Wood et al. 2019], scoring each for rod-like
folding with `RNAfold --circ` [Lorenz et al. 2011] and for self-cleaving ribozymes by
`cmsearch` against an in-house model and 18 Rfam covariance models [Nawrocki and Eddy
2013; Kalvari et al. 2021]. Only 43,887 contigs (0.39%) carry a ribozyme of any
family. Cluster 208177 contains eight, each exactly 1,438 nt, circular and
DVR4-annotated; `SRR15614197_347725` is the representative used throughout.

### The index case sits in a study with no interest in viruses

The representative derives from SRR15614197, one of 18 runs in BioProject
PRJNA757239, submitted by Shandong First Medical University from *Aedes albopictus*
collected 2016-07-16 to annotate long non-coding RNAs. We term this "the Liu study"
after its two papers [Liu et al. 2022; Liu et al. 2023], neither of which mentions a
virus. Libraries are PCR-selected, so recovery happened despite a protocol with no
reason to enrich for it.

### It recurs in three unrelated projects, and only ever in RNA

A Logan k-mer search (k=31) [Chikhi et al. 2024] returns 23 runs across four
BioProjects: 15 of the 18 source runs, a Virginia Tech male transcriptome
(PRJNA275727, larva), an unattributed BGI study (SRP055896), and six runs of an
unbiased RANDOM-selection mosquito gut virome (PRJNA859401, Sun Yat-sen University).
All 23 are RNA-Seq TRANSCRIPTOMIC; none is a DNA library. ANI is 1.000 across source
runs and 0.961-0.975 across the eight independent ones; tissues include an egg and a
larva.

Three of the four BioProjects used a poly-A or PCR-selected protocol with no viral
intent, and the fourth deliberately enriched for virus particles. An element
recovered by both a protocol designed to find it and three designed to ignore it is
unlikely to be a library artefact of any one of them.

```
  blastn, 1,438 nt contig vs NCBI nucleotide collection ...... 0 hits
  [Camacho et al. 2009]
  blastp, 161 aa ORF7 vs NCBI non-redundant protein .......... 0 hits
  (search date: 6 December 2026)
```

On their own these nulls mean very little. Neither search carried a positive control,
so a null measures the database at least as much as it measures the element —
precisely the error that made the Rfam web service look blind until the same model was
re-run locally. Reported alone, "BLAST finds nothing" is a statement about NCBI.

What makes the pair informative is the contrast with Logan. Zero hits across curated
reference collections, 23 hits across raw SRA reads, is not a contradiction: BLAST,
Rfam and Foldseek all search things somebody has already found, named and deposited,
whereas Logan searches unsorted reads. Read together they say the element is
demonstrably present in public sequencing data and absent from every collection a
human has curated.

That converts into a testable claim: this is not a rare element, it is an unannotated
one. If true, extending the k-mer search should keep returning RNA-Seq libraries and
never a DNA library, because a circular RNA agent has no DNA stage to recover. Across
the 23 runs found so far that holds exactly, 23 of 23 TRANSCRIPTOMIC and 0 genomic — a
prediction that a single DNA-library hit would falsify.

The obvious objection is that a 1,438 nt circular rod coding one small protein also
describes an Obelisk — the ~1 kb circular RNA elements with rod-like folds and a novel
Oblin-1 protein, found across metatranscriptomes and mostly in bacterial hosts.
Mosquito pupae carry a microbiome, so an Obelisk is exactly the kind of thing that
could turn up here.

```
  phmmer, 161 aa ORF7 vs 38,742 Oblin-1 proteins, E <= 1,000 ...... 0 hits

  positive controls, real Oblin-1 proteins drawn from that database
    4 chosen at 157-169 aa, matching ORF7's 161 aa ... 18,550-34,549 hits
    3 chosen at random, 215-294 aa .................... 8,669-30,870 hits
    best E-values 1e-105 to 1e-195

  specificity control, 24 real delta antigens ..... 22 return 0 hits
                                                      2 return <= 5 at E ~0.1
```

This is the null the other two do not have. A 161 aa Oblin-1 recovers roughly half
the database; ORF7 recovers nothing. The database works, the search works at ORF7's
exact length, and real delta antigens behave like ORF7 rather than like Oblins. The
structural half of the same test is in the Discussion.

### How this compares to the expected niche

Of the 22 ribozyvirus genomes in RefSeq, 20 come from vertebrates: 9 human HDV, 2
vampire bat, 1 white-tailed deer, 1 woodchuck, 1 spiny rat, 2 birds (zebra finch,
dabbling duck), 1 snake, 2 amphibians (Chinese fire belly newt, Chusan Island toad)
and 1 fish. The remaining 2 are insects, and both are termites — *Termite HDV-like
virus* (NC_076410.1, *Schedorhinotermes intermedius*) and *Cat Tien Odontotermes
delta-like virus* (NC_139403.1, *Odontotermes wallonensis*).

So the realm is not vertebrate-exclusive, but its entire insect representation is 2
of 22 members from a single order, Blattodea. A mosquito association would be the
first from Diptera. The ecological claim here is deliberately weak: the element
co-occurs with *Aedes albopictus* RNA in 23 libraries across four BioProjects and two
continents, which establishes association, not infection. No host cell, tissue
localisation or replication intermediate has been shown, and a mosquito library
contains the mosquito's microbiome, diet and parasites as well as the mosquito.

The two termite agents are the right comparison for a different reason. Both are
among the three genomes that every ribozyme model in this project scores worst (7-10
bits), so the insect members of the realm are also its most divergent. An
insect-associated element that is hard to detect with HDV-trained models is the
expected shape of the problem, not an anomaly.

![Figure 1. Ribozyvirus genome lengths in RefSeq](img/Triangulum_minimum/f1_genome_lengths.png)

**Figure 1. Every ribozyvirus genome in RefSeq, ordered by length.** The known realm
occupies a narrow band from 1,547 nt (*Chusan Island toad virus 1*) to 1,735 nt. My
element at 1,438 nt falls below all 22, by 109 nt.

### Why a ribozyme on each strand is the realm's defining feature

![Figure 2. Rolling-circle replication and ribozyme self-cleavage](img/Triangulum_minimum/f7_biology_schematic.png)

**Figure 2.** Rolling-circle replication produces a head-to-tail multimer of both
strands, so each strand needs its own self-cleaving ribozyme to release unit-length
genomes. This is the reaction *Ribozyviria* is named for, and it is the reason the
two-strand test used throughout this report is the right one.

### Both ribozyme sites survive structure-matched controls

In the element, all 6 real ribozyme queries converge on only two loci. Site 1 is nt
**174-205** on the plus strand, 33 nt at 79% identity to the woodchuck *genomic*
ribozyme; site 2 is nt **426-443** on the minus strand, 18 nt at **94% identity
(17/18)** to the woodchuck *antigenomic* ribozyme. The two sites are not the same rod
duplex: 174-205 pairs with 328-358, and the site 2 region pairs with 80-103.

Running RF00094 directly as `cmsearch --max` reports exactly two significant hits,
**32.0 bits at 157-221 (+)** and **24.3 bits at 460-386 (-)**, E = 5.1e-06 and
1.5e-04. Both span the full 89-column model and the third-best hit is 3.7 bits, so
the gap to noise is categorical. Those windows contain site 1 and site 2, found
independently by Smith-Waterman — two methods, two strands, same loci. 19 of 22
genuine ribozyvirus RefSeqs show >= 20 bit hits on **both** strands and none shows
only one; among 569 DVR/dAg ROD contigs only 110 show both, so the two-strand
signature discriminates rather than being generic.

The honest caveat is length. DVRz1 is an 89-column model, and across the 22 reference
genomes its 38 hits at >= 20 bits span 85-95 nt of sequence, a net indel of -4 to +6.
My element spans **66 nt on the plus strand (net -23) and 75 nt on the minus (net
-14)**: both align to all 89 model columns, so the shortfall is deletion, not
clipping, and **0 of those 38 real hits is as short as either of mine**. The
deletions fall in the 3'-terminal stem-loop, the most length-variable part of the HDV
fold and the one minimal constructs truncate, so this is not disqualifying — but it is
the one measurement on which my element sits outside the range of every recognised
member.

![Figure 3. Ribozyme site scores against structure-matched controls](img/Triangulum_minimum/f5_site_significance.png)

**Figure 3. Both ribozyme sites beat every structure-matched control.** A rod
resembles its own reverse complement, so a minus-strand "hit" can be an artefact of
shape alone. Scoring both sites against 147 real ribozyme-bearing ROD rods of
1,000-2,000 nt that are *not* DVR-annotated (blue) removes that confound: no control
reaches either site, p = 0.007 each. Dinucleotide shuffles of my own element (grey)
give p = 0.005 and 0.015.

### The protein is not a recognisable delta antigen

![Figure 4. Leave-one-out phmmer protein evidence](img/Triangulum_minimum/f4_phmmer_loo.png)

**Figure 4. The protein evidence, with a working positive control.** Leave-one-out
`phmmer` [Eddy 2011]: each of the 24 known delta antigens queried against the other
23 recovers them, 24 times out of 24, worst case 34.3 bits (E = 3e-11). ORF7 queried
the same way returns nothing at E <= 10, nothing at E <= 1,000, and nothing under
`jackhmmer` with five iterations. This is not a tool that is blind to divergent delta
antigens.

ORF7 is 161 aa against a known delta antigen range of 172-225 aa, so it is shorter
than every one of them. Assiniboine's `orf_model` field is blank for it even though
the model set includes `dAg` and that model fires on 6 unclassified contigs in the
same UMAP cluster. With the weak Smith-Waterman margin — ORF7's best score against 19
delta antigens is 92 with no decoy above it, but every genuine deltavirus scores its
own family at 143-907 — three independent methods agree: ORF7 is not a recognisable
delta antigen. That is the central tension of this element, ribozyme evidence as
strong as a recognised ribozyvirus and protein evidence weaker than any of them.

![Figure 5. Interpretability of the negative results](img/Triangulum_minimum/f3_negative_controls.png)

**Figure 5. Which of my negative results are interpretable.** Every method that
returned nothing, set beside what the same method did on a sequence it should have
found. Three outcomes: methods whose own positive control fails are uninformative
about my element (amber); the Rfam null was a configuration artefact and reverses to
a positive when the model is run directly (green); and two independent protein
methods return a negative while demonstrably working (red).

### The deltavirus hallmark checklist

| hallmark of *Ribozyviria* | my element | evidence |
|---|:---:|---|
| circular RNA genome | **yes** | 8 independent circular assemblies, all exactly 1,438 nt |
| unbranched rod fold | **yes** | 562 bp, 78% paired, single domain, 2 hairpins, no branches |
| folding energy density of a ribozyvirus | **yes** | -0.524 per nt, inside the cluster-69 ribozyvirus range |
| self-cleaving ribozyme sequence present | **yes** | DVR4 family; RF00094 32.0 bits, DVRz1 38.7 bits. Sequence and predicted structure only — cleavage not assayed |
| ribozyme on **both** strands | **yes** | 24.3 / 33.3 bits on the minus strand; 0 of 650 control rods match |
| genomic-type and antigenomic-type arrangement | **yes** | genomic-type on +, antigenomic-type on - |
| single ORF on the antigenomic strand | **yes** | ORF7, 161 aa, minus strand, same strand as the antigenomic site |
| charged protein (delta antigens are 28-48% K+R+E+D) | **yes** | 43.5% |
| encodes no polymerase of its own | **yes** | no RdRp or other replicase detectable |
| lands in the ribozyvirus region of the UMAP | **yes** | cluster 69, which holds 76 of 114 classified ribozyviruses |
| **that ORF is a recognisable delta antigen** | **no** | phmmer 0 of 24, jackhmmer 0, Assiniboine `orf_model` blank, and AlphaFold3's template search retrieved the HDAg dimer `1a92` for all 3 real antigens but not for ORF7 |
| genome within the known 1,547-1,735 nt range | **no** | 1,438 nt, 109 nt below the smallest |
| protein within the known 172-225 aa range | **no** | 161 aa, 11 aa below the smallest |
| ORF pairs across the rod rather than with itself | **yes** | 0 of 377 paired bases in ORF7 pair inside ORF7; 21 reference delta antigens average 1.1%. This is the feature that separates a deltavirus rod from an Obelisk-alpha, where the ORF is largely self-complementary |
| ORF is not an Oblin-1 | **yes** | `phmmer` ORF7 vs 38,742 Oblin-1 proteins, 0 hits at E <= 1,000, while four length-matched real Oblin-1 queries recover 18,550-34,549 |

Twelve of fifteen hallmarks are satisfied, including every one that concerns the
ribozyme and both of the tests that separate this element from the nearest
architectural lookalike. The three that fail all concern the protein and the size.
The last two rows are the differential diagnosis, set out in full in the Discussion:
a 1,438 nt circular rod encoding one small protein is also a description of an
Obelisk, and that had to be excluded rather than assumed away.

### Virus Genome

![Figure 6. Genome organisation of Triangulum minimum](img/Triangulum_minimum/f8_genome_map.png)

**Figure 6. Genome organisation of *Triangulum minimum*.** The 1,438 nt circular
genome is shown linearised from the deposited start. *Bottom:* each arc joins one of
the 562 base pairs predicted by `RNAfold --circ`, coloured by position. The two
nested arc families meeting at about nt 530 are the two halves of a single unbranched
rod folding back on itself; 78% of bases are paired and the minimum free energy is
-754 kcal/mol, or -0.524 per nt. *Centre:* the genome backbone with features above
and below the line by strand. ORF7 (dark blue, 161 aa, nt 977 to 492) lies on the
minus strand; a second 51 aa ORF lies on the plus strand. The two self-cleaving
ribozyme sites (red) are on **opposite** strands: a genomic-type site at nt 157-221
on the plus strand and an antigenomic-type site at nt 386-460 on the minus. ORF7 is
therefore on the same strand as the antigenomic ribozyme, the arrangement the delta
antigen has in every known ribozyvirus. Purple blocks are the two low-complexity
tracts that explain the spurious PebbleScout hits. *Top:* GC and purine content in
60 nt windows. Upper axis gives the codon scale for the ORFs.

**Scale note.** Nucleotide scale is on the lower axis in 200 nt steps; the amino-acid
scale for ORFs is the upper axis, at one third of the nucleotide scale. ORF7 is 161 aa
(486 nt including stop) and the second ORF is 51 aa (156 nt). Neither ORF is
truncated: both have an internal ATG start and an in-frame stop, so both are
CDS-complete on this circular sequence.

![Figure 7. The rod structure drawn on the circle](img/Triangulum_minimum/f9_circular_rod.png)

**Figure 7. The same structure drawn on the circle.** Every chord is one predicted
base pair. In a branched RNA, chords form separate nested clusters; here they run
almost parallel straight across the circle, which is what an unbranched rod looks
like in this projection. The two ribozyme sites (red) sit close together on the
circle but on opposite strands, and ORF7 (blue) spans the opposite face. This
reproduces, from the dot-bracket string, the view the Assiniboine Sunburst explorer
gives for this contig.

![Figure 8. RNAfold layout of the circular genome](img/Triangulum_minimum/rod.gif)

**Figure 8. The rod as folded.** `RNAfold` layout of the circular genome, showing the
single long helical rod with no branching and two terminal loops. The sequence,
dot-bracket structure and minimum free energy are in
[`rnafold_circular.fold`](img/Triangulum_minimum/rnafold_circular.fold).

### Sequences

```
>SRR15614197_347725 Aedes albopictus PRJNA757239, 1438 nt, circular
GCTTGAGAAGATGGAAAAAGAGGAGAAGGTTGAACGGTCTCAAACATTTCAAGAATGTCTTGAGAACAAA
CCTCCGCAAGGAAAAGCAGCCTCCCCACAGGTCACAGAGGTAACTGTTCCAAGGGAACAAGGCTCGATTT
AGCAGCAATTCTCTGCTTGCTTCGCTATGCTGTCCGCCTCCTCGTGGCGCGAAGTGGGAACTTTTGTTGC
TAAGAGACAGCTCCAGGTAAGTGGGGCCAGACTCAAAATATTTTAATGGCCTGAAAAGGTCTTTTTAAAA
TAAGAGTCCAGGCCCCTAGTTACTAAGGAGCCTGTCTTTCGCAACTTAGTTCGACACTTCAAGCCAAAAG
AGGATAGGACGGCATAGTAAGCCAGGTAGAGTTTTGCAGCCTAATCAGCCAAGTTCCTAAGAACTTGTTA
CCGCTTGGACCACGTGGAGGTGGCTGCTTTTCCAAGCTAGGAGGTAAGTTCTCTAGACGTTCAAGAATAG
TTTAAGACTGTTCTACCTCTGCCTCCATTTCCTCCCTCTCTCGCCTCTTGGCTCGTCGCTCTTCTTTCTT
TTTCTCTTTCATCTTCTCGATGAATTCTTTGGCCTTGAGCCGCTGGGCGGCCGACTTCTTCTTCTTCTTC
TTCCGAGCTTCCACCATTTTGCTCCCCTCTGGGAGCTCCGGCGCGATCGGGGCTTCCTGCTCTTCTAGCA
AGGCGACAAAGCTCTTCGCTTTGTATTCTCGCTGAAACAGGTTCCAGGTTTCTCGGAGACTGGGCTCCTT
CTCCAAGATTCTCTCTTGGTTGCCTTCGAGGCGGTTGATCTCTCGGATGAGATCTTCAATTTTCTCGCAG
TTCTCGCCGAACTGCCTGATGTTGTGAGCTCGATTCCCGCTACAATAGCGAGGAATCGGCCCTTCTTCGT
AGGACGGAGGGGTCCCTGTTATAACAAGGTCCCCGGAGATTCTGCTTCTTTTGCGGGCGCCTTCCATTAA
GAATCATAAAAAAGAGCAAAGCTCAAATTTGATATCTTAGGAAGGGCCCAGCAATGAAGTGAATCATGAG
GGGACCTTCATAATAAGGGACCCTCTGCCCGGAAGAGGAGCTGACTCCTGCTTTAGAAGCAGGAATCATG
CTCTGAACTTCGGCTGTTCAGCAAGATTGCTAAGAATTTTGAGGATCTCCTTCCTAAGAAGGTCAACTGC
CCGGAAAGCGACAAGAGAAATTTTTAGAGAAAGAGTCCTATCTCGAAAAACAGGAACAGTTTCGAGAGAA
AACAAGGCTAGAGCACTGTCGCCAAGCTTTAAAGGGCAAGAAGCCAGATCGCAAGGAACTCAAGAGAAGG
AGTAAAATAGGAAGCTGGAAGAAAAGAGAAAAGGTCGGCGCCTGGCGCTCTTGGCCAAGAAAACAAGAGA
AGAGAAAGAAATTAGAAGAAGAGCAGAGAGCTAAAGAA

>ORF7 [SRR15614197_347725] 161 aa, minus strand, nt 977-492 (486 nt with stop)
MEGARKRSRISGDLVITGTPPSYEEGPIPRYCSGNRAHNIRQFGENCEKIEDLIREINRLEGNQERILEK
EPSLRETWNLFQREYKAKSFVALLEEQEAPIAPELPEGSKMVEARKKKKKKSAAQRLKAKEFIEKMKEKK
KEERRAKRREREEMEAEVEQS
```

## Other (bonus) sections

### The ORF7 structure model, and what it is worth

![Figure 9. AlphaFold3 confidence across ORF7](img/Triangulum_minimum/f2_alphafold_plddt.png)

**Figure 9. AlphaFold3 confidence across ORF7.** All five returned models agree:
pTM 0.27-0.28, and 67-75% of the chain called disordered. Mean pLDDT is 70.2, but the
distribution is bimodal rather than uniformly mediocre — 30 residues are above 90 and
25 are below 50. Helix boundaries here are measured off the model rather than
eyeballed: a residue is helical where its CA sits 4.6-6.3 A from CA(i+3) and 5.2-7.2 A
from CA(i+4), which gives four helices (grey bands) at 33-68, 71-85, 89-95 and
110-157. The disorder is almost all in the N-terminal third: residues 1-32 average
pLDDT 44.4 and bottom out at 33.0 at residue 14, while the helical core from 33
onward never drops below 48.

![Figure 10. The ORF7 model in three panels](img/Triangulum_minimum/f10_orf7_structure.png)

**Figure 10. The ORF7 model, drawn three ways.** Same orientation in every panel.
**A**, AlphaFold3 confidence on the standard palette. **B**, the four measured
helices, with loops in grey. **C**, every lysine and arginine in blue, every
aspartate and glutamate in red. PyMOL has no build for this machine's architecture,
so the cartoon is not a screenshot: it is generated from the CA coordinates of
`fold_orf_3_1_copy_model_0.cif` by [`figs_struct.py`](img/Triangulum_minimum/scripts/figs_struct.py), which builds ribbon
geometry after [Carson and Bugg 1986] and rasterises it with a z-buffer, Phong
shading and screen-space ambient occlusion ([`cartoon.py`](img/Triangulum_minimum/scripts/cartoon.py)). The helix
boundaries drawn in **B** are measured by that script from the CA spacing,
independently of the R code that drew Figure 9, and the two agree exactly. Every
other figure in this report was drawn with `ggplot2` [Wickham 2016].

**What the model actually shows.** H1 (33-68) and H2 (71-85) turn back on each other
at 131 degrees across a two-residue turn at 69-70. That turn is *not* the shaky part
of the model — residues 69-70 average pLDDT 84.3, among the better supported in the
chain. But the two helices splay apart immediately after it: only 2 CA pairs more
than 12 residues apart come within 12 A of each other, so this is an open hairpin,
not a packed antiparallel coiled coil. The best-supported feature in the whole model
is H4, a single uninterrupted 48-residue helix running 72 A end to end, mean pLDDT
81.6, with every residue past 133 above 90.

**Where the charge is.** Panel C is the part worth looking at. ORF7 is 43.5% K+R+E+D
overall, but the basic residues are not scattered — they are stacked into H4. H4 is
46% K/R (22 of 48) against 15% (16 of 109) across everything before it, in two
tracts: `RKKKKKKSAAQRLKAK` at 115-130, which includes six consecutive lysines at
115-120, and `KMKEKKKEERRAKRRER` at 135-151.

**Why that is interesting, and why it is not proof.** The small delta antigen is built
in two halves. Its N-terminal coiled-coil domain, aa 12-60, crystallises as an
antiparallel dimer that assembles into an octameric ring lined with basic side chains
[Zuccola et al. 1998]; its C-terminal half carries an arginine-rich RNA-binding
region, reported either as one block at aa 97-146 or as two tracts at 97-107 and
136-146 depending on the source. ORF7 reproduces one half of that layout and not the
other. Its two basic tracts sit at 115-130 and 135-151, close to where HDAg's are in
a protein of similar length; its N-terminal 32 residues, where HDAg puts its
dimerisation coil, are the single most disordered stretch of the model. That reads as
half-right architecture, in the half that binds RNA — but it is an inference drawn
from one chain.

That is suggestive and it is not evidence. A C-terminal basic helix is what any
nucleic-acid-binding protein looks like, and it is also exactly what AlphaFold
produces for any charged, low-complexity, helix-prone sequence given a shallow MSA —
which is what ORF7 has, since nothing homologous exists to align it to. Fold-level
resemblance at this confidence cannot carry a classification.

![Figure 11. TM-align structural comparison of ORF7](img/Triangulum_minimum/f11_tmalign.png)

**Figure 11. The structural comparison has no resolving power here.** TM-score
normalised by the longer chain, every pair run through the same code. The convention
is that above 0.5 two structures share a fold and below 0.3 they are indistinguishable
from a random pair [Xu and Zhang 2010]. **Every pair in this panel is below 0.3**,
and the one that matters most is the red point: the two genuine delta antigens,
compared with each other, score 0.217 — *lower* than ORF7 against the termite antigen
(0.249) and lower than ORF7 against a 297 aa protein with no connection to this
project at all (0.207-0.314 across the negative controls).

The reason is visible in the models themselves. Delta antigens are largely
intrinsically disordered, and it shows: mean pLDDT is 52.5 for the termite antigen,
60.2 for Cat Tien and 54.5 for ORF7, with only 13-27% of residues above 70 in any of
them. Superimposing two low-confidence models of two disordered proteins produces a
picture, not a measurement. Two long helices will always lie along each other.

So this test is reported as uninformative in both directions. It is not evidence that
ORF7 is a delta antigen, and it is not evidence that it is not. The positive control
failed, so the assay failed, and the correct thing to do with a failed assay is say so
rather than read its output.

Submitting the same two files to the TM-align web server returns 0.742 normalised by
`1A92`, 48 residues aligned at RMSD 1.99 A — on its face the strongest structural
evidence anywhere in this project. Length-matched controls dispose of it. Against that
same 50-residue reference, a 50 aa slice of tropomyosin scores 0.665 and a 50 aa slice
of the cortexillin I coiled-coil scores 0.718, against 0.664 for ORF7 and 0.622-0.695
for two genuine delta antigens. A muscle protein ties my element to three decimal
places, and a slime mould actin-bundling protein beats both real antigens. The 0.742
reports that ORF7 contains an alpha helix; it does not report whose. Foldseek [van
Kempen et al. 2024] is blinder still: given HDAg's own crystal structure (1A92) as
query against pdb100, which *contains* it, Foldseek returns 0 hits.

*Method note:* the reference TM-align binary [Zhang and Skolnick 2005] could not be
compiled in this environment, so [`tmalign.py`](img/Triangulum_minimum/scripts/tmalign.py) is a numpy re-implementation of
the published heuristic. It has not been checked against the reference binary.
Running it directly executes its self-consistency tests: a structure against itself
scores 1.000, the score is invariant to rigid motion, it falls off smoothly as
coordinate noise is added (0.903 at 1 A, 0.403 at 4 A), and a truncated chain scores
1.000 against its parent. Because all the numbers above come from that same code and
are compared only with each other, the comparison holds even if the absolute values
are a little off. Calibrated against the web server on one pair, it reads about 10%
low.

### Folding ORF7 as a homodimer, with three delta antigens as controls

**The claim being tested.** Everything above argues from absence: ORF7's N-terminal
third is disordered, HDAg's dimerisation coil sits at aa 12-60, so ORF7 has no
dimerisation domain. An inference from low pLDDT in a single chain is weak evidence
for the absence of an interface, because a coiled-coil monomer is *expected* to look
disordered on its own — it only becomes ordered on binding its partner. The direct
test is to give AlphaFold3 two copies and see what it builds.

**The design.** Four jobs on the AlphaFold3 server [Abramson et al. 2024], two copies
each, five models each, all submitted the same way and analysed by the same script:

```
  T   ORF7                                      161 aa   the test
  P1  small HDAg, human              YP_010796944.1   195 aa   easy positive, dimer solved as 1A92
  P2  HDAg-like, Cat Tien Odontotermes YP_013610355.1  195 aa   hard positive, divergent, invertebrate host
  P3  HDAg-like, Termite HDV-like     YP_010798314.1   184 aa   hard positive, X116A substituted
```

The two hard positives matter more than the easy one. They are the same members
Rfam's gathering threshold missed, so they are the right difficulty match for a
divergent element.

**Global ipTM says the wrong thing, and so does its absence.** Ranked by whole-complex
ipTM, ORF7 (0.42-0.44) beats all three real antigens: human 0.35-0.36, Cat Tien
0.37-0.38, termite 0.34. Taken at face value that would mean ORF7 dimerises better
than hepatitis delta antigen does. It does not. ipTM is averaged over every residue
pair, and all four proteins are 45-79% disordered, so the metric is dominated by
flailing tails rather than by the interface. The number to read is the local one: the
mean predicted aligned error between the residues that actually touch.

**Measured on the interface, every positive control works.** Human HDAg buries
residues **14-59** against its partner — the Zuccola coiled-coil domain, aa 12-60,
recovered to the residue — at interface pLDDT 97.5 and interface PAE 2.40 A. Cat Tien
buries 13-68, termite 6-60. All three use one long N-terminal helix in an antiparallel
pair, and all three are reproducible across five models.

**ORF7 builds an interface too, and it is not in the same place.** 45 residues bury
across the dimer at interface pLDDT 85.8, antiparallel (helix-axis cosine -0.62),
reproducible in 5 of 5 models, no steric clashes. Its interface PAE averages 11.1 A
across models (8.4-15.7), which sits *inside* the range the real antigens set — better
than termite (13.8), worse than Cat Tien (8.1). On the numbers alone this looks like a
dimerisation domain.

Two things say it is not HDAg's. The position: ORF7's interface runs **39-96** plus a
second patch at 133-147, starting 27 residues downstream of where all three antigens
start. The architecture: the antigens each use a single uninterrupted helix (human
2-66, Cat Tien 11-64, termite 5-57), whereas ORF7 uses the H1-H2 hairpin — two
helices, 33-71 and 74-99, folded back at the 131-degree turn — so its dimer is a
four-helix bundle rather than a two-helix coiled coil. Aligning the dimerisation
domains as isolated monomers, the three antigens score 0.78-0.90 against each other
and ORF7 scores 0.50-0.58 against them: at the 0.5 fold threshold rather than above
it.

![Figure 12. AlphaFold3 homodimer predictions](img/Triangulum_minimum/f12_af3_dimer.png)

**Figure 12. AlphaFold3 can only confirm a delta antigen dimer when it is handed
one.** **A**, what the model had to work with. **B**, interface residues, defined as
heavy atoms within 4.5 A of the other chain, from the top-ranked model. **C**, mean
interface PAE for all five models of each job; the bar is the mean.

**The result that actually matters is in panel A.** AlphaFold3 assembled its own
inputs for each job, and the four jobs were not given comparable information:

```
  job            MSA depth (unpaired / paired)   templates retrieved
  HDAg human              598 / 2231             1a92, 1by0, 3p26, 7n8n
  HDAg termite             26 /   14             1a92, 1by0, 4oh7, 5nzr
  HDAg Cat Tien            14 /    5             1a92, 1by0, 7lv8, 6xyw
  ORF7                      1 /    1             1hx1, 4bgq, 4mac, 5h1x
```

**1A92 is the hepatitis delta antigen coiled-coil dimer.** All three positive controls
were handed it. So what the controls demonstrate is that AlphaFold3 can copy a
template it has been given, which was never in doubt; they do *not* demonstrate that
it can predict HDAg-like dimerisation from sequence. ORF7 got no HDAg structure and no
homologues at all — an MSA of depth 1, which is to say AlphaFold3 ran it
single-sequence. Interface predictions from single-sequence input are not
interpretable, and ORF7's four templates are generic: hit 0 (`1hx1`) covers query
residues **39-113**, precisely the span that forms the interface, and its sequence
(`...EVELKKLKHLEKSVEKIADQLEELNKELTGIQQ...`) is a textbook heptad coiled coil, as is
hit 3 (`5h1x`). The bundle ORF7 builds is what you get when a charged helical sequence
with no evolutionary signal is docked against a generic coiled-coil prior.

So this assay joins Foldseek and TM-align: **uninformative in both directions.** It is
not evidence that ORF7 has an HDAg-like dimerisation domain, and the earlier claim
that it lacks one does not get support here either. I have left that claim standing as
an inference and labelled it as one.

**One output of this run is informative, for a reason unrelated to the folding.**
AlphaFold3's template search is a structure-level homology detector, run identically
on all four sequences and independent of every method used elsewhere in this report.
It retrieved `1a92` and `1by0` — delta antigen structures — for all three real
antigens, *including* Cat Tien and termite, the two members whose ribozymes fall
furthest below Rfam's threshold and the two that Foldseek and TM-align could not
resolve. It retrieved neither for ORF7. That is a fourth independent method, after
`blastp`, `phmmer` and `jackhmmer`, with a positive control that demonstrably works on
divergent members, returning nothing on ORF7.

**What would settle the artefact question.** Three negative controls are prepared in
`af3_jobs/`: ORF7 reversed, and ORF7 shuffled under two seeds. All three have ORF7's
exact amino-acid composition and, like ORF7, an MSA of depth 1. If they also build a
four-helix bundle at interface PAE around 11 A, the ORF7 dimer is demonstrated to be a
composition artefact rather than inferred to be one. Those jobs had not returned at
the time of writing.

### DVRz1: a realm-wide covariance model for deltavirus ribozymes

**The problem.** *Ribozyviria* is named for a reaction, so the ribozyme is the one
feature every member must have. The only public model for it is Rfam `RF00094`, and
its seed alignment is 33 sequences that are all hepatitis delta virus. It therefore
encodes one species' ribozyme rather than the realm's. Run through the Rfam web server
it finds nothing in my element, and that null is what I reported for most of this
project. It is an artefact: the server applies the family's curated gathering
threshold of 50.0 bits and its default filters. Run locally as `cmsearch --max`,
`RF00094` reports a hit in all 22 ribozyvirus RefSeq genomes, and 16 of 22 clear GA.
The six it rejects are avian (46.3), newt (38.3), fish (25.5), termite (12.0), Chusan
toad (7.7) and Cat Tien termite (7.6) — systematically the non-mammalian members. The
model is not blind; the threshold inherited from a human-only seed is what hides a
third of the realm.

**What I built.** I used `RF00094` to locate its own hits in the 18 genomes it detects
well, extracted those regions with 6 nt of flank on whichever strand they lay, and
combined them with the 6 ribozymes annotated in the *Taeniopygia*, *Odocoileus* and
*Marmota* RefSeqs and the 50 `RF00094` family members. I aligned all 92 to `RF00094`
with `cmalign` to inherit a consensus secondary structure, built the model with
`cmbuild`, and calibrated it with `cmcalibrate` (56 min CPU across 8 cores). The
result, DVRz1, is 89 columns and 22 base pairs like `RF00094`, but its effective
sequence count is 2.99 against `RF00094`'s 1.63, i.e. roughly twice the real
diversity.

![Figure 13. The DVRz1 build pipeline](img/Triangulum_minimum/f6_pipeline_flowchart.png)

**Figure 13. The DVRz1 build pipeline.** Four Infernal commands, all inputs public.
The held-out genomes (red) never enter the seed, so their scores afterwards are a
genuine test rather than a measure of how well the model memorised its training set.

I held four genomes out of the seed entirely — *Fish HDV-like virus*, *Termite
HDV-like virus*, *Cat Tien Odontotermes delta-like virus* and *Chusan Island toad
virus 1* — so they are a clean test set, not training data.

| | RF00094 | DVRz1 |
|---|---|---|
| seed | 33 seqs, all human HDV | 92 seqs, 18 genomes |
| effective sequences | 1.63 | **2.99** |
| RefSeqs detected >= 20 bits | 19/22 | 19/22 |
| RefSeqs detected >= 50 bits | 16/22 | **18/22** |
| RefSeqs with **both** strands >= 50 | 12/22 | **16/22** |
| *Fish HDV-like* (held out) | 20.2 / 25.5 | **29.2 / 38.0** |
| *Chusan Island toad* (held out) | 0 / 7.7 | 7.7 / 8.7 |
| *Termite HDV-like* (held out) | 6.7 / 12.0 | 9.3 / 9.7 |
| *Cat Tien termite* (held out) | 0 / 7.6 | 0 / 8.9 |
| control rods with any hit | 19/650 | 28/650 |
| controls reaching my element on both strands | 0/650 | **0/650** |

Every non-human ribozyvirus gains roughly 15 bits. Avian (46.3 to 61.6) and newt
(38.3 to 53.6) cross the 50-bit threshold that `RF00094` had excluded them by. The
held-out fish genome gains 9 bits on the plus strand and 12.5 on the minus, which is
the result I trust most because that genome contributed nothing to the model. Human
HDV loses about 15 bits, which is the expected cost of not letting one species
dominate the seed.

**What it does not fix.** Both termite genomes and the Chusan Island toad stay at 7-10
bits, which is noise. Three of the 22 known members remain undetectable by any model I
can build from the sequences available, and I would rather say so than quietly drop
them from the denominator.

**Specificity.** Against 650 non-DVR ribozyme-bearing ROD rods — hammerhead, twister
and hhrbz_dv4 families, real structured RNAs of 207-4,632 nt — DVRz1 reports a hit in
only 28, and the best of those reaches 37.6 bits. None reaches my element's
plus-strand score and none comes close on both strands at once.

**Applied to my element.** DVRz1 raises it from 32.0/24.3 to **38.7 bits at nt 157-222
on the plus strand and 33.3 bits at nt 460-386 on the minus** (E = 4e-08 and 5.7e-07),
at the same two loci, with the third-best hit at 4.1 bits. The gain of +6.7 and +9.0
is the same direction and order as every other non-human ribozyvirus, which is itself
a small piece of evidence: my element responds to a realm-wide model the way realm
members do, not the way the control rods do. Its pair exceeds *Termite HDV-like
virus*, *Cat Tien Odontotermes delta-like virus* and *Chusan Island toad virus 1*
outright, and sits just under *Fish HDV-like virus*.

![Figure 14. RF00094 versus DVRz1 bit scores](img/Triangulum_minimum/cm_benchmark_scatter.png)

**Figure 14.** Best bit score per sequence under `RF00094` (x) and DVRz1 (y). Dashed
line is parity; dotted lines mark Rfam's 50-bit gathering threshold. Green points
(non-human ribozyviruses) sit above parity; blue (human HDV) on or below it, the trade
the new seed makes. Red points are the four genomes held out of the seed. Grey are
650 non-DVR control rods. My element is black.

![Figure 15. RF00094 versus DVRz1 bit scores by strand](img/Triangulum_minimum/cm_benchmark_strands.png)

**Figure 15.** The same sequences plotted by strand. On best hit alone my element
(38.7) is only 1.1 bits above the best control rod (37.6), so a single score barely
separates them. Requiring a ribozyme on *both* strands — the feature double
rolling-circle replication actually demands, and which 19 of 22 RefSeq members show
and none shows singly — separates them completely: the shaded quadrant contains no
control rod at all.

**Why this is worth doing.** The realm looks small partly because the tool used to
find it was calibrated on one human pathogen. I cannot claim DVRz1 is finished — it
does not recover the hardest three, and it is seeded from `RF00094`'s own hits, so it
inherits some of that bias. But it is measurably better on exactly the members that
matter for discovery, it is built only from public data, and the whole pipeline is
four commands. Anyone marking this can rerun it.

## Discussion

The textbook deltavirus is a ~1.7 kb circular rod with a ribozyme on each strand and
one delta antigen; mine has the ribozymes but fails the two criteria that are easier
to measure, being 1,438 nt — smaller than any ribozyvirus on record — with a 161 aa
ORF too divergent to call a delta antigen. What I found most instructive is that the
realm's defining feature was there the whole time and I had simply asked the wrong
question: Rfam's web server reports nothing, but running the same model locally with
its filters off recovers ribozymes on both strands, at 32.0 and 24.3 bits, out-scoring
four recognised members of the realm. Foldseek by contrast is genuinely blind, since
it cannot recognise hepatitis delta antigen when handed that protein's own crystal
structure, so here a negative result usually measures a threshold or a method rather
than the biology.

**What I did not test.** Every ribozyme result here is a sequence-and-structure match,
not a measurement. A covariance model scores base-pairing as well as bases, so a 38.7
bit hit says the sequence is *compatible with* folding into an HDV-like ribozyme — it
does not say the RNA adopts that fold in a cell, and it certainly does not say it
cleaves. No construct was transcribed and no cleavage assay was run, in this project
or anywhere else, on this element. Calling the two loci "ribozymes" throughout is the
field's shorthand for a confident model hit, and it should be read that way. The
experiment that would settle it is cheap: transcribe each site *in vitro* and look for
the two cleavage products on a denaturing gel. Until someone does, the realm's
defining reaction is predicted for my element and demonstrated for every other member.

### Differential diagnosis: what else acts like a deltavirus?

Everything above asks whether my element is a *good* deltavirus. It never asks the
prior question: is a deltavirus the right comparison at all? Circular RNA with a
rod-like fold and a self-cleaving ribozyme is a body plan that has arisen more than
once, and at 1,438 nt with one small protein my element sits at the overlap of several
of them. Reporting it as a deltavirus without excluding the alternatives would be
assuming the conclusion.

Four candidates are worth taking seriously. Three fall to arithmetic; one needed an
experiment.

**Papillomavirus. Excluded on genome chemistry.** ~8 kb of circular double-stranded
DNA, no ribozyme anywhere in the family, encoding L1/L2 capsid and E1/E2/E6/E7. My
element is 1,438 nt of RNA with ribozyme matches on both strands. The only shared
feature is circularity, which has arisen independently in viroids, deltaviruses,
Obelisks, plasmids and papillomaviruses, and so groups nothing.

**Ambivirus (*Ambiviricota*). Excluded on coding capacity.** A much closer call,
because ambiviruses genuinely are circular, rod-like, ambisense and ribozyme-bearing
[Forgia et al. 2023; Kuhn et al. 2024]. Four things rule them out. Their genomes are
4-5 kb, three times mine. Their ORF-A encodes an RdRp of roughly 700-900 aa, which
needs 2,100-2,700 nt of coding sequence alone — 1.5 to 1.9 times my entire genome, so
my element cannot encode one whatever else it does. Their two ORFs are ambisense and
*non-overlapping*, which is what the name records, whereas my 51 aa plus-strand ORF
(580-735) sits entirely inside the span of the 161 aa minus-strand ORF (492-977). And
their ribozymes are hammerhead, hairpin and twister, not HDV-like.

**Viroids, retrozymes and virusoids. Excluded on size and coding.** *Pospiviroidae*
and *Avsunviroidae* run 246-401 nt, retrozymes 170-400 nt, virusoids around 350 nt.
All are three to eight times smaller than my element and, more decisively, none of
them encodes a protein at all. Mine encodes a 161 aa ORF that is transcribed in 23
libraries.

**Obelisk. This one required testing.** Obelisks are ~1 kb circular RNAs with rod-like
folds encoding a novel protein family, Oblin-1, median length around 119 aa [Zheludev
et al. 2024]; they are abundant in metatranscriptomes and the one confirmed host so
far is a bacterium. Mosquito pupae carry a microbiome. A 1,438 nt circular rod
encoding a 161 aa protein homologous to nothing is a plausible Obelisk on its face,
and no amount of arithmetic separates them. Two independent tests do.

![Figure 16. The two Obelisk exclusion tests](img/Triangulum_minimum/f13_obelisk.png)

**Figure 16. The two tests that exclude an Obelisk, each with its own positive
control.** **A**, `phmmer` of ORF7 against 38,742 Oblin-1 proteins. **B**, the
fraction of paired bases inside the ORF whose partner is also inside the ORF, computed
from the circular MFE fold.

**Sequence.** `phmmer`, ORF7 against 38,742 Oblin-1 proteins at E <= 1,000: **0
hits**. The control is what makes that mean something. Four real Oblin-1 proteins
picked at 157-169 aa, bracketing ORF7's 161 aa, recover **18,550 to 34,549** of the
38,742 at E-values down to 1e-117; three picked at random recover 8,669 to 30,870. A
protein of ORF7's exact length, if it were an Oblin-1, would pull back roughly half the
database. And the specificity runs the right way too: of 24 real delta antigens
queried against the same database, 22 return nothing and 2 return at most five hits at
E ~ 0.1, which is noise. Delta antigens behave like ORF7 here, and Oblins do not.

**Structure.** Obelisk-alpha has a published structural signature: the Oblin-1 ORF is
largely self-complementary *within itself*, folding into a ~300 bp hairpin that makes
up half the predicted fold. A deltavirus does the opposite — the ORF pairs across the
rod to the opposite face of the circle. That is directly computable from the fold. In
my element, **0 of 377 paired bases inside ORF7 have a partner inside ORF7**; every
one of them pairs across the rod. Twenty-one reference delta antigens average 1.1%,
and three of them reach 7.6-8.6%, which shows the measure can detect self-pairing when
it is present. My element sits at the deltavirus extreme and at the opposite pole from
Obelisk-alpha.

**What this does and does not establish.** It excludes the named alternatives; it does
not prove membership of *Ribozyviria*. The element could belong to a lineage nobody has
described, and the Obelisk superfamily in particular has been expanding quickly. But
the claim in the title survives either way, because it is stated as a measurement
rather than a classification: this element carries deltavirus ribozyme matches on both
strands and does not carry a recognisable delta antigen. Both halves of that remain
true whatever the thing turns out to be.

**The test I would run next.** My element was found with an HDV ribozyme model, and
nobody has asked whether a *hammerhead* model also hits it. If `RF00008` or `RF00163`
scored comparably to `RF00094`'s 32.0 and 24.3 bits, the ribozyme evidence would stop
discriminating between a deltavirus and an ambivirus, Obelisk or retrozyme, and the
case would weaken considerably. I expect it comes back empty, which is exactly why it
is worth running: it is the cheapest remaining way to be wrong.

### Why a small mosquito RNA is worth characterising at all

Mosquitoes kill more people than any other animal, and the countermeasures are
narrowing: insecticide resistance is spreading, and the chemistries that still work
are the ones regulators are least comfortable with. The precedent for replacing them
is already biological. *Bacillus thuringiensis* Cry proteins turned a bacterial toxin
into a crop-protection product that is specific enough to spray on food.

RNA is now following the same path, and it is no longer hypothetical. In December 2023
the US EPA registered **ledprona** (product *Calantha*, Reg. No. 94614-2) for Colorado
potato beetle — the first sprayable double-stranded RNA pesticide approved anywhere for
commercial use on plants. It works by ingestion: the dsRNA matches an essential beetle
transcript and silences it by RNA interference. Specificity comes from sequence
complementarity, so an RNA matched to a beetle gene has nothing to bind in a mammal;
and ingested RNA is degraded in the gut, with mammals lacking the RNA-dependent RNA
polymerase amplification step that makes the effect systemic in insects and plants.
EPA recorded a "no effect" determination for listed species, no expected honey bee
effects, and degradation within about three days [US EPA 2023]. We eat RNA at every
meal; the reason a plant viroid does nothing to us is that we are not a plant.

For mosquitoes the same approach is still at the bench. The target genes are known and
the chemistry works in cell culture, but delivery to larvae in the field is unsolved,
and no dsRNA product for *Aedes* has reached registration [Maya-Maldonado et al. 2025].

That is the gap my element sits beside, and it is worth being exact about why it is
interesting rather than overselling it. A delivery vehicle for RNA in mosquitoes would
want to be small, nuclease-resistant, able to replicate without importing a
polymerase, and incapable of doing anything in a non-mosquito host. My element is
1,438 nt, circular — which removes the free ends exonucleases attack — carries a
ribozyme match on each strand of the kind that processes rolling-circle replication
products without any protein, encodes no polymerase of its own, and has been recovered
23 times from public data, every one of them an RNA library from a mosquito or a
mosquito-associated sample.

**What I have not shown.** Every one of those properties is a property of the
sequence, not a demonstrated behaviour. I have shown the element is present in
mosquito transcriptomes. I have not shown that it replicates, that it is restricted to
mosquitoes, or that its ribozymes cleave — the first two are hypotheses my own data
generates and does not test, and the third is the *in vitro* experiment named earlier.
"Found in 23 of 23 transcriptomic libraries and 0 genomic" is a prediction I can
falsify, not a host range I have established. The honest statement is that this
element has the architecture one would want and none of the evidence one would need,
and that the three experiments which would change that are all cheap.

## References

**The papers the data came from**

1. Liu W, Cheng P, Zhang K, Gong M, Zhang Z, Zhang R (2022). Systematic
   identification and characterization of long noncoding RNAs (lncRNAs) during
   *Aedes albopictus* development. *PLoS Neglected Tropical Diseases* 16(4):
   e0010245. doi:10.1371/journal.pntd.0010245 [BioProject PRJNA757239, which
   contains SRR15614197]

2. Liu W, An S, Cheng P, Zhang K, Gong M, Zhang Z, Zhang R (2023).
   Whole-transcriptome profiling across different developmental stages of
   *Aedes albopictus* (Diptera: Culicidae) provides insights into chitin-related
   non-coding RNA and competing endogenous RNA networks. *Parasites & Vectors*
   16: 33. doi:10.1186/s13071-022-05648-2

**Biology**

3. Zuccola HJ, Rozzelle JE, Lemon SM, Erickson BW, Hogle JM (1998). Structural
   basis of the oligomerization of hepatitis delta antigen. *Structure* 6(7):
   821-830. [the aa 12-60 coiled-coil dimer, PDB 1A92]

4. Forgia M, Navarro B, Daghino S, Cervera A, Gisel A, Perotto S, Aghayeva DN,
   Akinyuwa MF, Gobbi E, Zheludev IN, Edgar RC, Chikhi R, Turina M, Babaian A,
   Di Serio F, de la Pena M (2023). Hybrids of RNA viruses and viroid-like
   elements replicate in fungi. *Nature Communications* 14: 2591.
   doi:10.1038/s41467-023-38301-2 [ambiviruses; the RdRp my element has no room
   for]

5. Kuhn JH, Botella L, de la Pena M, Vainio EJ, Krupovic M, Lee BD, Navarro B,
   Sabanadzovic S, Simmonds P, Turina M (2024). Ambiviricota, a novel ribovirian
   phylum for viruses with viroid-like properties. *Journal of Virology* 98(7):
   e0083124. doi:10.1128/jvi.00831-24

6. Zheludev IN, Edgar RC, Lopez-Galiano MJ, de la Pena M, Babaian A, Bhatt AS,
   Fire AZ (2024). Viroid-like colonists of human microbiomes. *Cell*.
   doi:10.1016/j.cell.2024.09.033 [Obelisks and Oblin-1; the differential
   diagnosis in the Discussion]

**Software, models and databases**

7. Chikhi R, Raffestin B, Korobeynikov A, Edgar RC, Babaian A (2024). Logan:
   Planetary-Scale Genome Assembly Surveys Life's Diversity. *bioRxiv*.
   doi:10.1101/2024.07.30.605881

8. Babaian A, Edgar RC (2022). Ribovirus classification by a polymerase barcode
   sequence. *PeerJ* 10: e14055.

9. Nawrocki EP, Eddy SR (2013). Infernal 1.1: 100-fold faster RNA homology
   searches. *Bioinformatics* 29(22): 2933-2935. [cmbuild, cmcalibrate,
   cmsearch --max; the DVRz1 model]

10. Kalvari I, Nawrocki EP, Ontiveros-Palacios N, Argasinska J, Lamkiewicz K,
    Marz M, Griffiths-Jones S, Toffano-Nioche C, Gautheret D, Weinberg Z,
    Rivas E, Eddy SR, Finn RD, Bateman A, Petrov AI (2021). Rfam 14: expanded
    coverage of metagenomic, viral and microRNA families. *Nucleic Acids
    Research* 49(D1): D192-D200. [RF00094 and its 50.0 bit gathering threshold]

11. Eddy SR (2011). Accelerated profile HMM searches. *PLoS Computational
    Biology* 7(10): e1002195. [phmmer and jackhmmer, used for every protein
    homology null in this report]

12. Lorenz R, Bernhart SH, Hoener zu Siederdissen C, Tafer H, Flamm C,
    Stadler PF, Hofacker IL (2011). ViennaRNA Package 2.0. *Algorithms for
    Molecular Biology* 6: 26. [RNAfold --circ; the rod fold and the
    self-pairing test]

13. Wood DE, Lu J, Langmead B (2019). Improved metagenomic analysis with
    Kraken 2. *Genome Biology* 20: 257.

14. Camacho C, Coulouris G, Avagyan V, Ma N, Papadopoulos J, Bealer K,
    Madden TL (2009). BLAST+: architecture and applications. *BMC
    Bioinformatics* 10: 421.

15. Abramson J, Adler J, Dunger J, et al. (2024). Accurate structure prediction
    of biomolecular interactions with AlphaFold 3. *Nature* 630: 493-500.
    doi:10.1038/s41586-024-07487-w [the monomer model, and the homodimer
    benchmark]

16. Lin Z, Akin H, Rao R, et al. (2023). Evolutionary-scale prediction of
    atomic-level protein structure with a language model. *Science* 379(6637):
    1123-1130. [ESMFold models of ORF7 and the two invertebrate delta antigens]

17. van Kempen M, Kim SS, Tumescheit C, Mirdita M, Lee J, Gilchrist CLM,
    Soeding J, Steinegger M (2024). Fast and accurate protein structure search
    with Foldseek. *Nature Biotechnology* 42: 243-246.

18. Zhang Y, Skolnick J (2005). TM-align: a protein structure alignment
    algorithm based on the TM-score. *Nucleic Acids Research* 33(7): 2302-2309.
    [the heuristic re-implemented in img/Triangulum_minimum/scripts/tmalign.py]

19. Xu J, Zhang Y (2010). How significant is a protein structure similarity with
    TM-score = 0.5? *Bioinformatics* 26(7): 889-895. [the 0.3 and 0.5
    thresholds]

20. Wickham H (2016). *ggplot2: Elegant Graphics for Data Analysis.*
    Springer-Verlag, New York.

21. Carson M, Bugg CE (1986). Algorithm for ribbon models of proteins. *Journal
    of Molecular Graphics* 4(2): 121-122. [the ribbon geometry re-implemented in
    img/Triangulum_minimum/scripts/cartoon.py]

22. US Environmental Protection Agency (2023). EPA Registers Novel Pesticide
    Technology for Potato Crops. Registration of ledprona (product Calantha),
    EPA Reg. No. 94614-2, 21 December 2023.
    <https://www.epa.gov/pesticides/epa-registers-novel-pesticide-technology-potato-crops>
    [the first sprayable dsRNA pesticide registered for commercial use]

23. Maya-Maldonado K, Celestino-Montes A, Cardoso-Jaime V (2025). RNAi-Based
    Bioinsecticides for Controlling Vector-Borne Diseases. *Genes* 16(11): 1276.
    doi:10.3390/genes16111276

# Viral Short Story

```
Foreword: I'm really inspired by "high fantasy" so I chose to place my story in the universe of Brandon Sanderson's Mistborn universe, one of my favourite book series.

It is written in the coppermind of Keeper Roidwyl that the thing began with a skaa apothecary named Francis, who was creating tinctues in the hour before dawn, and who felt the thirty-first and three-hundred-thirty-seventh vial slip as the sun struck the ashfall and blinded him. One drop fell into his boot. He did not notice. The loam beneath the plantation absorbed it, and the mists kept it.

Allomancers cannot burn it. The Lord Ruler's metallurgists tried. **It is a circle of one thousand four hundred and thirty-eight runes with neither beginning nor end**, and the Steel Inquisitors who broke it split it in eight separate places, and eight times it merged together again, whole.

A Soother who swallowed a single grain described the fold before she died of nothing in particular: **seventy-eight parts in every hundred bound against itself, collapsing into one rod with no branch at all** — a spine, she said, not a flower.

What it carries is almost nothing. **One protein, one hundred sixty-one links long, strung almost entirely from two beads: lysine and glutamate** — a word in no tongue the obligators hold.

It favours the unfinished. The Canton of Inquisition counted it in the bodies of the plantation's insects and set the tally in copper: **near four hundred copies in a sealed pupa, and thirty-two in a grown male**. So the obligators ordered the pupae gathered and burned before they could open, and for one season the ash fell heavier than usual.

And of eight copies drawn from eight bodies, **seven were identical, and the eighth differed by one rune: the female's**.

Roidwyl set the apothecary's name in copper for one reason only: the ring remembers nothing of where it came from, and someone must.

```
