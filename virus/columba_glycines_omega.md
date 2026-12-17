# Columba glycines omega: A Non-Coding, Hammerhead-Ribozyme-Bearing 526-Nucleotide Circular RNA Recurrent in Soybean and Phyllosphere Transcriptomes

written by: [Cheryl Tong](https://github.com/Cheryltyt)

*Coming Full Circle: Soybean Spills the Beans on Columba glycines omega, a 526-Nucleotide Circular RNA with Hammerhead-Ribozyme Motifs on Both Strands.*

[Video: The Case of the Silent Circle](https://youtu.be/IFPDi3HrihI)

### Columba glycines omega

*Name etymology: "Columba" is the constellation of the Dove (Latin); "glycines" comes from the most prevalent host, Glycine max (soybean); "omega" is the Greek letter for the closed, end-to-end circular topology of the element. It was assigned from cluster 81944 (centroid `SRR14614706_33101`, 525 nt, from index run `SRR14614706`); the 526-nt consensus is built from the 20 members.*

![Generative AI Cover-art](img/columba_glycines_omega/ai_cover_image.jpeg)

## Abstract

Small circular RNAs and virus-like agents found by mining public sequencing archives lie outside established viral taxonomy (Edgar et al. 2022; Zheludev et al. 2024), and some of them replicate by rolling circles using self-cleaving hammerhead ribozymes (Hutchins et al. 1986; Flores et al. 2014). Therefore, sequence clusters first flagged as candidate papillomavirus accessory genes need to be tested for coding capacity before being interpreted as viral genes.

Here cluster 81944 is characterized, consisting of 20 complete circular assemblies of 525-526 nucleotides recovered from 20 Sequence Read Archive (SRA) RNA-seq runs in 10 BioProjects, with a contig depth of 5.7-154.6x. The element spans three plant families: 13 are *Glycine max* (soybean) leaf transcriptomes from Iowa, Indiana and Alabama, 6 are *Panicum virgatum* (switchgrass) phyllosphere metatranscriptomes from Michigan, and 1 is a *Solanum viarum* RNA library from South Africa. The members are 98.9-100% identical (5 haplotypes, 6 variable positions) and the three haplotypes seen in more than one run occur in both soybean and switchgrass data. The longest open reading frame is 60 amino acids and is no longer than expected in shuffled sequence. BLASTn finds its closest relatives among clones of citrus transiently-associated hammerhead viroid-like RNA1, a 550-nt element (66.9-70.8% identity over 26-43% of the query, best E = 5e-5), and less significantly, a segment of Diaporthe helianthi ambivirus 1 (81.7% identity over 11% of the query, best E = 0.024). Both strands carry a `CUGAUGAG` hammerhead-ribozyme core followed by `GAAA`, and Infernal covariance models match Rfam hammerhead type III (`RF00008`) on both strands, supporting a hammerhead-like fold, and the circular fold is highly paired.

This element is therefore named as *Columba glycines omega* and can be concluded that it is most consistent with a non-coding, ribozyme-bearing viroid-like circular RNA instead of a papillomavirus gene. Although its closest relative has been proposed to be associated with fungus, its cellular host remains unresolved.

## Results

### Ecology of the 20 datasets

Cluster 81944 holds 20 complete-circular contigs, one from each of the 20 SRA runs. The index run `SRR14614706` is a *Glycine max* cDNA library (sample `31-S31`, Iowa; BioProject `PRJNA730918`; Iowa State University; HiSeq 3000, paired-end).

The three Iowa State BioProjects are described by Elmore et al. (2022): individual strand-specific, ribosome-depleted total-RNA libraries from soybean plants with virus-like symptoms.

The six Michigan runs match the switchgrass leaf-surface metatranscriptomes from the Kellogg Biological Station bioenergy site of Howe et al. (2023) by site, plant and years.

`PRJNA743714` is recorded in ENA as a survey of viruses of wild *Solanum* species in South Africa, which fits Mahlanza et al. (2022) from the same institute.

The following table comprises of rows by organism, BioProject, centre and location:

| Group | Runs | BioProjects | Place, Date | Platform |
|---------------|---------------|---------------|---------------|---------------|
| Soybean *Glycine max* transcriptomes | 13 | 3 (PRJNA730918 x4, PRJNA730888 x8, PRJNA731151 x1) | Iowa 5, Indiana 5, Alabama 3 (released 2021-06-30) | Iowa State, HiSeq 3000 |
| Switchgrass (*Panicum virgatum*) phyllosphere metatranscriptomes | 6 | 6 | Michigan (Kellogg Biological Station), 2016-09 to 2017-09 | JGI, NovaSeq 6000 |
| *Solanum viarum* RNA library (SRA label: plant metagenome) | 1 | 1 (PRJNA743714) | Bela Bela, South Africa, 2018-09-17 | ARC-PHP, NovaSeq 6000, single-end |

In total there are 10 BioProjects, 19 of 20 runs are from the USA, and the BioSample records show all 20 runs are RNA extractions from leaves or the leaf surface of the three plant families (Fabaceae, Poaceae, Solanaceae). Cross-checking BioSample records against Table S5 of Elmore et al. (2022) shows that SRA geo_loc_name tags encode internal field-plot codes (State-PlotNumber, except SAMN19271367, USA: Iowa-7-S7, which maps directly to S7, positive for Clover yellow vein virus), and partitioning Table S5 by state reveals zero viral overlap between Alabama/Indiana samples (exclusively Soybean vein necrosis virus) and Iowa samples (TSV, AMV, SbDV, BPMV, TRSV, ClYVV, and SIlV1), ruling out dependence on a single catalogued plant helper virus across the 13 soybean libraries.

The contig depth is 5.7-154.6x, with the median as 24.2x and the three highest found in soybeans. Depth is not explained by the library size (Spearman rho = -0.08, p = 0.74), but per Gb sequenced soybean libraries carry about 20x more (median 7.8 vs 0.4x/Gb). The three haplotypes found in more than a run (H1-H3, 18 of 20 runs) each occur in both soybean and switchgrass data, so no host-specific lineage is visible.

*Hypothesis:*

The element is carried by something common to leaves of soybean, switchgrass and *S. viarum* (a broad-host plant agent or a generalist leaf-associated microbe) instead of a single plant species. It would be falsified if its abundance across libraries tracked one plant's reads but no shared microbial taxon. That test (read counts per million against host-genome reads and a Kraken2 PlusPFP profile) was not run because the raw reads and database did not fit the available storage and runtime, and six switchgrass libraries would only give an exploratory result. Thus, a close relative, CtaHVd-LR1, was proposed to be associated with a fungus and not with its citrus tree (Navarro et al. 2022), which raises the prior for a microbial host here; cross-library contamination is the main alternative.

### Virus Genome

![Figure 1. Genome map of Columba glycines omega](img/columba_glycines_omega/fig1_omega.png)

**Figure 1. Columba glycines omega (cluster 81944).** (A) Linear map of the 526-nt circular consensus (plus polarity of centroid `SRR14614706_33101`; 100-nt and 30-aa scale bars). All three ORFs of at least 25 aa predicted by ORFfinder are shown (ORF3, 60 aa, minus strand; ORF1, 36 aa, plus strand; and ORF2, 28 aa, plus strand); none exceed shuffled length expectations and a BLASTp search of all four candidate peptides (\>20 aa) found only marginal, local similarity (\~19 aa) to bacterial glycosylhydrolases rather than viral domains. Red and orange boxes mark the `CUGAUGAG` and `GAAA` elements of hammerhead-like cores on the plus and minus strands; green lollipops mark variable positions, with height proportional to the number of members (n/20) carrying the change. (B) Arc diagram of the circular minimum-free-energy structure (ViennaRNA 2.8.0, -211.1 kcal/mol, 71.9% of nt paired) with the same marks; the purple triangles mark the A510-U522 pair swapped to U510-A522 in three members. (C) Contig depth in each of the 20 datasets, coloured by sample group. Infernal `RF00008` hits span 327–370 nt (plus strand) and 124–181 nt (minus strand, plus-strand coordinates). Ribozyme self-cleavage and the RNA secondary structures beyond the MFE were not experimentally validated.

**Key sequences** (consensus numbering; T shown as U for RNA elements):

```         
>Columba_glycines_omega_526nt (plus polarity of centroid SRR14614706_33101; numbering starts at centroid position 1)
TGGGCGGTCAATCCCTTGCTAACTGCAAGGTGTCCTTTCTCCTGACTTAGAGACACAGCG
TCCTCTGTTTAGGTAGAAAAGTTTCCCCGGTTTACTGGCGAGTCAGAGTGTCTAGCCCCC
AGTACGGTGTTTCGGCATGCCATTGCCTCATCAGGTGCCCGGCTCCAGAGCACTACACCC
GTCCAACCTCAGCTTGAATCAAGCGACGGGCGATACGGAGGGTTCGACCTGGAACTTTTC
GGTTTAACAAATTTAATTTGATTTAACCAGAGTTCCTGGTTTCGACCTCCCGCTCCGCAA
CTCGAAACGAGCGTTGGTCGGGCGGATAGGCGCCTGGAGCTGGCGTCCTGATGAGGTTAG
CAAACCGAAATCCGCTACAGAGGAGTTTCGATCACTTCTGGCCAAGTTCTCCCGGGATCT
CTCTTCCAAAACCATGAGACCGCGGTGGATCAAAGGTTAAGTGAATGGATTATCCAAGCG
AAGCAAGCGGGTAAAACCGGCCCCACTTAATCTTTTCAGAATTAAA
```

```         
ORF3 (minus strand, nt 435-253; 60 aa)
MVLEERSRENLARSDRNSSVADFGLLTSSGRQLQAPIRPTNARFELRSGRSKPGTLVKSN
 
Minus-strand hammerhead element (58 nt, Infernal RF00008 hit)
CGGGUGUAGUGCUCUGGAGCCGGGCACCUGAUGAGGCAAUGGCAUGCCGAAACACCGU
 
Plus-strand hammerhead element (44 nt, partial RF00008 hit)
UAGGCGCCUGGAGCUGGCGUCCUGAUGAGGUUAGCAAACCGAAA
```

**Haplotypes:** Twenty members fall into five haplotypes at six variable positions:

| Haplotype | Runs | Representative run | A57U (57) | G80A (80) | +G (444) | C466U (466) | A510U (510) | U522A (522) |
|--------|--------|--------|--------|--------|--------|--------|--------|--------|
| H1 | 10 | `SRR14615481` | A | A | G | U | A | U |
| H2 | 6 | `SRR10376313` | U | A | G | U | A | U |
| H3 | 2 | `SRR14614678` | A | A | G | U | U | A |
| H4 (centroid) | 1 | `SRR14614706` | A | G | \- | C | A | U |
| H5 | 1 | `SRR14615443` | U | A | G | U | U | A |

(Positions in consensus numbering; the centroid lacks the G at 444.)

Read pileups of SRR14615443 across both copies of the dimer reference reveal mixed alleles at five of the six polymorphic sites (minor-allele frequencies 12.8–44.4%), while the 1-nt deletion at position 444 is absent (100% G). Single-read phasing across linked positions 510 and 522 shows 100% cis-coupling across 53 spanning reads (34 T–A [64.2%] and 19 A–T [35.8%], with zero T–T or A–A pairs), demonstrating co-circulation of distinct haplotypes within the same host.

### Other (bonus) sections

#### Hammerhead Structure Models (AlphaFold 3)

After running three RNAs through AlphaFold Server: the 58-nt minus-strand hammerhead element (with one Mg2+ ion), the 44-nt plus-strand hammerhead element, and the full 526-nt RNA. In the 58-nt model, all 15 canonical base pairs annotated by Infernal (stems III, I and II) are formed, and the conserved `CUGAUGAG`/`GAAAC` core is the best-scored region (mean pLDDT = 89 vs 81.5 overall). The 44-nt plus-strand model is less confident (mean pLDDT = 72.1) and forms 9 of 11 annotated pairs, as expected for a partial hit with no stem III. The 526-nt model has no confident fold (mean pLDDT = 33.4, pTM = 0.15), so it is not shown and the minimum-free-energy structure (Figure 1B) remains the best whole-molecule model.

These models agree with the covariance-model structure, but both come from the same sequence signals, so this is not independent evidence. pLDDT does not validate RNA models or catalytic geometry, pTM is low for such short chains (0.48 & 0.28), and the geometry at the cleavage site was not checked.

![Figure 2. AlphaFold 3 models of the hammerhead-like regions](img/columba_glycines_omega/fig2_af3.png)

**Figure 2. AlphaFold 3 models of the hammerhead-like regions of Columba glycines omega.** (A) Minus-strand 58-nt element coloured by the Infernal-annotated stems and the conserved core, with mean pLDDT = 81.5 and pTM = 0.48. (B) Plus-strand 44-nt element (partial model, no stem III), with mean pLDDT = 72.1 and pTM 0.28. (C, D) Per-residue pLDDT (dashed line = 70, dotted line = 50). The full 526-nt model is not shown.

#### The Case of the Silent Circle

A list of observations hides the real question about this element: who is it, and who is it hiding in? Thus, I turned the evidence into a detective case, which is also the plot of my video. The detective story is a framing device only: every fact on the case board comes from the analyses in this report, and the stamps are the confidence labels used throughout this report.

![Figure 3. The Case Board](img/columba_glycines_omega/fig3_case_board.png)

**Figure 3. The Case Board.** Suspects (hosts or associates; left) and clues (right) pinned around *Columba glycines omega*, each with the confidence stamp used in this report. Numbers are extracted from this report, and the detective framing is fictional.

| Suspect | What the data say | Verdict (confidence) |
|------------------------|------------------------|------------------------|
| Soybean (*Glycine max*) | Present in 13 of 20 runs (Iowa, Indiana, Alabama), but 7 runs come from other plants | Present, not the only one (moderate) |
| Switchgrass (*Panicum virgatum*) | 6 Michigan leaf-surface metatranscriptomes, where plant cells are scarce | At the scene (moderate) |
| *Solanum viarum* | 1 run, South Africa | At the scene (low; n = 1) |
| A shared leaf fungus | The closest relative, `CtaHVd-LR1`, was proposed to be associated with another organism such as a fungus (Navarro et al. 2022); the ambivirus hit is weak (E = 0.024) | Person of interest (low) |
| A helper virus | Partitioning Elmore et al. (2022) Table S5 by state shows zero viral overlap between Alabama/Indiana samples (exclusively SVNV) and Iowa samples (7 other viruses), so no single catalogued plant virus is shared across the positive soybean libraries | Ruled out for catalogued plant viruses (moderate) |
| Contamination | Near-identical sequence on 2 continents and 3 sequencing centres | Not ruled out (low) |

The verdict is the element is most likely a non-coding, hammerhead-ribozyme-bearing, viroid-like circular RNA. Who hosts it remains unsolved: soybean, switchgrass, *S. viarum*, a shared leaf fungus and contamination cannot be separated without read-level host linkage, which was not run because the raw reads and the `Kraken2` database exceeded the available storage and running time. The case stays open.

#### The Closest Relative: Alignment and Tree

The 20 members fall into five haplotypes. The element was reverse-complemented and rotated to the start of `CtaHVd-LR1` (the two groups are homologous on opposite strands and the circular sequences have different start points), aligned with `MAFFT v7` (`--auto`), and a maximum-likelihood tree was inferred with `IQ-TREE 2` (ModelFinder, SYM+G4; 1,000 ultrafast bootstraps) from one sequence per haplotype and the eight `CtaHVd-LR1` clones. Omega and clone 14 are 61.1% identical over about 501 alignment columns, and the `CUGAUGAG` cores of both polarities and the `GAAAC` motifs fall in the same columns in both elements, where windowed identity reaches 80-90% (40-60% elsewhere). The omega haplotypes differ by under 1% and the clones separate from omega on a long, 100%-supported branch; the tree is unrooted, so it shows two distinct lineages and no direction of ancestry. An earlier alignment with the two groups in opposite orientations gave only 41% identity.

![Figure 4. Relationship to CtaHVd-LR1](img/columba_glycines_omega/fig4_phylo.png)

**Figure 4. Relationship of Columba glycines omega to CtaHVd-LR1.** (A) Maximum-likelihood tree (midpoint-rooted; node labels show ultrafast bootstrap support). *Columba glycines omega* haplotypes `H1`–`H5` are coloured orange and `CtaHVd-LR1` clones are coloured green; the long branch separating the two lineages is compressed. (B) Percent identity between *omega* and `CtaHVd-LR1` clone 14 in 25-column windows, highlighting the aligned `CUGAUGAG` hammerhead cores (red) and `GAAAC` motifs (orange).

#### Tweet-torials

1.  A 526-nt circular RNA flagged as a possible papillomavirus gene is probably not a gene. Columba glycines omega is in 20 SRA runs. Its longest ORF, 60 aa, is no better than a shuffled sequence #viroid

2.  Both strands carry a `CUGAUGAG` hammerhead-ribozyme core, and the circular fold is 7.8 SD more stable than shuffles. 98.9-100% identical across continents. A tiny non-coding self-cutting circle? Soybean spills the beans.

## Discussion

*Columba glycines omega* is a tiny (526 nt) circular RNA that was flagged as a candidate papillomavirus accessory gene but looks non-coding: its longest ORF is no longer than in shuffled sequence, and both strands carry hammerhead-ribozyme-like cores, a signature of viroid-like agents. Its near-identity (98.9-100%) across soybean, Michigan phyllosphere and South African plant data shows a stable, widely distributed element, though its host stays unresolved.

The most fascinating trait is the missing protein: unlike obelisks, it appears to encode nothing, BLAST places it near `CtaHVd-LR1`, a 550-nt citrus hammerhead viroid-like RNA thought to be fungus-associated, so read-level host linkage is the next step.

## References

- Altschul SF, Gish W, Miller W, Myers EW, Lipman DJ (1990) Basic local alignment search tool. *J Mol Biol* 215:403-410.

- Babaian A, Edgar RC (2022) Ribovirus classification by a polymerase barcode sequence. *PeerJ* 10:e14055.

- Barrett T, et al. (2012) BioProject and BioSample databases at NCBI. *Nucleic Acids Res* 40:D57-D63.

- Edgar RC (2010) Search and clustering orders of magnitude faster than BLAST. *Bioinformatics* 26:2460-2461.

- Edgar RC, et al. (2022) Petabase-scale sequence alignment catalyses viral discovery. *Nature* 602:142-147.

- Elmore MG, Groves CL, Hajimorad MR, Stewart TP, Gaskill MA, Wise KA, Sikora E, Kleczewski NM, Smith DL, Mueller DS, Whitham SA (2022) Detection and discovery of plant viruses in soybean by metagenomic sequencing. *Virol J* 19:149. <doi:10.1186/s12985-022-01872-5>.

- Flores R, et al. (2014) Viroids: survivors from the RNA world? *Annu Rev Microbiol* 68:395-414.

- Forster AC, Symons RH (1987) Self-cleavage of plus and minus RNAs of a virusoid and a structural model for the active sites. *Cell* 49:211-220.

- Hoang DT, Chernomor O, von Haeseler A, Minh BQ, Vinh LS (2018) UFBoot2: improving the ultrafast bootstrap approximation. *Mol Biol Evol* 35:518-522.

- Howe A, Stopnisek N, Dooley SK, Yang F, Grady KL, Shade A (2023) Seasonal activities of the phyllosphere microbiome of perennial crops. *Nat Commun* 14:1039. <doi:10.1038/s41467-023-36515-y>.

- Hutchins CJ, et al. (1986) Self-cleavage of plus and minus RNA transcripts of avocado sunblotch viroid. *Nucleic Acids Res* 14:3627-3640.

- Kalyaanamoorthy S, Minh BQ, Wong TKF, von Haeseler A, Jermiin LS (2017) ModelFinder: fast model selection for accurate phylogenetic estimates. *Nat Methods* 14:587-589.

- Katoh K, Standley DM (2013) MAFFT multiple sequence alignment software version 7. *Mol Biol Evol* 30:772-780.

- Langmead B, Salzberg SL (2012) Fast gapped-read alignment with Bowtie2. *Nat Methods* 9:357-359.

- Leinonen R, et al. (2011) The Sequence Read Archive. *Nucleic Acids Res* 39:D19-D21.

- Lorenz R, et al. (2011) ViennaRNA Package 2.0. *Algorithms Mol Biol* 6:26.

- Mahlanza T, Pierneef RE, Makwarela L, Roberts R, van der Merwe M (2022) Metagenomic analysis for detection and discovery of plant viruses in wild *Solanum* spp. in South Africa. *Plant Pathol* 71:1633-1644. <doi:10.1111/ppa.13585>.

- Minh BQ, et al. (2020) IQ-TREE 2: new models and efficient methods for phylogenetic inference in the genomic era. *Mol Biol Evol* 37:1530-1534.

- Navarro B, Li S, Gisel A, Chiumenti M, Minutolo M, Alioto D, Di Serio F (2022) A novel self-cleaving viroid-like RNA identified in RNA preparations from a citrus tree is not directly associated with the plant. *Viruses* 14:2265. <doi:10.3390/v14102265>.

- Nawrocki EP, Eddy SR (2013) Infernal 1.1: 100-fold faster RNA homology searches. *Bioinformatics* 29:2933-2935.

- Paradis E, Schliep K (2019) ape 5.0: an environment for modern phylogenetics and evolutionary analyses in R. *Bioinformatics* 35:526-528.

- Wright ES (2016) Using DECIPHER v2.0 to analyze big biological sequence data in R. *R J* 8:352-359.

- Wu CF, Regedanz E, Mathew F, Kashyap R, Mohan K, Marzano SL (2024) Mycovirome of *Diaporthe helianthi* and *D. gulyae*, causal agents of Phomopsis stem canker of sunflower. *Virus Res* 351:199521.

- Zheludev IN, et al. (2024) Viroid-like colonists of human microbiomes. *Cell* 187:6521-6536.

# Viral Short Story

```         
THE CASE OF THE SILENT CIRCLE

The rain has stopped, but the servers kept humming. Twenty datasets, ten BioProjects, one circle. It had been filed under "papillomavirus accessory gene". Wrong drawer.

I questioned the open reading frame. Sixty amino acids, and two hundred shuffled sequences did just as well. A silent witness. The kind that says nothing and means it.

Then I checked its pockets: two hammers, one on each strand, both stamped CUGAUGAG. A weapon, maybe. I never saw it swing.

It has a cousin in a citrus tree, 550 letters long, who "was not directly associated with the plant". Everyone in this business has a cousin like that.

I wanted to know who was housing it: the soybean, the switchgrass, the soda apple, a fungus in a trench coat. I needed the raw read. The raw reads needed disk space. Nobody ever solved a case on full hard drive.

The circle stayed where circles stay: going nowhere, in good company. Case status: open.
```
