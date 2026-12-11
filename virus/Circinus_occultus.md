
# The Curious Case of *Circinus occultus*: When a Shorter Genome Encodes a Longer Predicted Protein

Written by [Basma Oulidi](https://github.com/oulidiba)

## Name and Etymology

*Circinus occultus*

Circinus is a constellation representing a drawing compass, reflecting the predicted circular organization of the element. Occultus means hidden in Latin and refers to its unknown biological identity.

The title is inspired by *The Curious Case of Benjamin Button*, in which aging occurs in reverse. Similarly, *Circinus occultus* presents an unexpected reversal: a shorter nucleotide sequence encodes a longer predicted protein.

![Circinus occultus dating profile](img/Circinus_occultus/cover.png)

*Cover illustration: A creative dating profile highlighting the ecological and genomic characteristics of Circinus occultus. The illustration was created using AI-assisted image generation based on my scientific findings and original R figures. It is an artistic representation rather than an exact molecular model.*

# Abstract

Viroid-like elements represent a poorly understood group of genetic elements whose discovery challenges our understanding of microbial diversity. Recently characterized Obelisks exhibit circular RNA genome organization, extensive RNA secondary structure and previously unknown protein-coding potential [1]. However, the diversity, evolutionary relationships and biological functions of these elements remain largely unexplored.

Here, I characterize *Circinus occultus*, a candidate circular genetic element identified across 59 contigs from 10 BioProjects. The 802-nucleotide representative exhibits a predicted rod-like RNA structure, with 78.55% of its nucleotides participating in base pairing. Analysis of the cluster revealed two conserved predicted protein variants of 219 and 250 amino acids. Unexpectedly, all nine sequences encoding the longer protein were only 801 nucleotides long. Despite the absence of significant BLASTp matches, all 59 predicted proteins contained a conserved GYRDKG motif resembling that of Oblin-1. Structural comparison of selected N-terminal regions further revealed partial similarity to Oblin-1, with a reference-normalized TM-score of 0.563.

Together, these findings suggest that *Circinus occultus* may represent a previously uncharacterized Obelisk-like element associated with human microbiomes. This study highlights how combining sequence analysis, structural predictions and ecological metadata can reveal unexpected coding diversity and potential evolutionary relationships among poorly characterized genetic elements.

# Results

## 1. Digital Ecology

### Origin of the representative element

The representative contig, SRR6885499_328439, was identified in a human stool metatranscriptomic sample (SAMN07960189) from BioProject PRJNA407499 [13–15].

The associated study investigated the relationship between human gut microbiome composition and clinical outcomes following exposure to *Salmonella Typhi* [2].

The sequencing library was generated using paired-end Illumina HiSeq 4000 sequencing and contained approximately 43.8 million spots and 13.2 billion bases.

The element was therefore detected in a complex microbial ecosystem rather than an isolated organism. Its presence in a human stool sample does not establish humans as its cellular host.

### Ecological and geographical distribution

Using R, I extracted all 59 contigs belonging to cluster 25541 from the course dataset and matched their SRA run accessions to the corresponding sequencing metadata [22,24].

The contigs were distributed across 10 BioProjects.

| BioProject | Number of contigs | Country |

|---|---:|---|

| PRJNA407499 | 21 | Unknown |

| PRJEB62473 | 14 | United Kingdom |

| PRJEB51894 | 5 | Spain |

| PRJNA188481 | 5 | Unknown |

| PRJNA354235 | 5 | USA |

| PRJNA289586 | 3 | Luxembourg |

| PRJNA890008 | 3 | Luxembourg |

| PRJNA528960 | 1 | USA |

| PRJNA812699 | 1 | USA |

| PRJNA895487 | 1 | Unknown |

Of the 59 contigs, 33 were associated with human gut metagenomes, 22 with Homo sapiens, three with unspecified metagenomes and one with a feces metagenome. Overall, 93.2% had explicitly human-associated organism labels.

Geographical metadata were available for 32 contigs. Among these, 25 originated from Europe (78.1%) and seven from North America (21.9%). However, differences in sampling effort and missing geographical information prevent conclusions regarding geographical enrichment.

The element was detected across six Illumina instrument models. Of the 59 libraries, 35 were labelled RNA-Seq and 24 were labelled WGS.

Library source metadata classified 43 libraries as metatranscriptomic, 11 as metagenomic and five as transcriptomic. Interestingly, 14 WGS-labelled libraries were classified as metatranscriptomic. These inconsistencies prevent definitive determination of whether the element exists exclusively as RNA or also has a DNA form.

![Ecological distribution](img/Circinus_occultus/ecological_distribution.png)

**Figure 1. Ecological distribution of Circinus occultus.** Sequencing metadata associated with the 59 contigs were analyzed in R. The organism labels describe the source of the sequencing samples rather than the confirmed cellular host of the element. Visualization was performed using ggplot2 [11].

### Repeated detection within an individual

To investigate whether the element could persist within individuals, I examined the BioSample metadata associated with PRJNA407499.

Two contigs, SRR6760326_450298 and SRR6760327_80533, originated from separate stool samples collected from the same participant at different study time points (SAMN07960031 and SAMN07960032).

Both sequences were 802 nucleotides long. BLASTn identified two non-overlapping alignment regions, suggesting that the sequences differed in their starting positions. Following circular rotation in R, the sequences shared 99.875% nucleotide identity, with only one nucleotide mismatch.

This finding suggests possible short-term persistence within an individual, although continuous persistence cannot be established.

The predominantly human-associated distribution and repeated detection within an individual resemble ecological characteristics reported for previously characterized Obelisks [1].

I hypothesize that *Circinus occultus* is associated with microorganisms found in the human gut microbiome. Its cellular host remains unknown, and the available data do not establish disease association or host specificity.

## 2. Genome Organization and Coding Potential

### Representative sequence characteristics

| Genomic property | Value |

|---|---|

| Representative contig | SRR6885499_328439 |

| Cluster identifier | 25541 |

| Genome length | 802 nt |

| Cluster size | 59 contigs |

| Cluster length range | 800–804 nt |

| GC content | 43.02% |

| AT content | 56.98% |

| GC skew | 0.0029 |

| AT skew | −0.116 |

| Keto skew | 0.0673 |

| Shannon nucleotide entropy | 1.9803 bits |

| K-mer coverage | 275.543 |

| Predicted minimum free energy | −350.40 kcal/mol |

| Predicted paired nucleotides | 78.55% |

| Longest predicted ORF | 219 aa |

The sequence is AT-rich, with thymine representing the most abundant nucleotide. Genome length is highly conserved across the cluster, with a standard deviation of approximately 0.85 nucleotides.

The representative nucleotide sequence is available here:

[Representative nucleotide sequence (FASTA)](img/Circinus_occultus/data/representative.fasta)

### Open reading frames

NCBI ORFfinder identified four potential ORFs using the standard genetic code and ATG start codons [12]. All four predicted ORFs were located on the negative strand.

The longest ORF initially appeared incomplete under a linear genome assumption. To investigate whether circular organization could restore the missing stop codon, I concatenated two copies of the reverse-complemented sequence in R.

This recovered an in-frame TAG stop codon across the proposed circular junction, revealing a complete predicted ORF encoding 219 amino acids.

The reconstructed coding region is 660 nucleotides long, including the stop codon, and occupies approximately 82.3% of the representative genome.

| ORF | Predicted protein length | Strand |

|---|---:|---|

| ORF1 | 40 aa | Negative |

| ORF2 | 219 aa | Negative |

| ORF3 | 36 aa | Negative |

| ORF4 | 63 aa | Negative |

![Genome organization](img/Circinus_occultus/genome_ORF_map_final.png)

**Figure 2. Predicted genome organization of SRR6885499_328439.** The 802-nt candidate circular element contains four predicted ORFs on the negative strand. ORF2 appears incomplete under a linear genome assumption but becomes complete when circular organization is assumed. The conserved GYRDKG motif and restored TAG stop codon are highlighted. The figure was generated using ggplot2 in R [11].

### RNA secondary structure

RNA secondary structure was predicted using ViennaRNA RNAfold v2.6.3 with the parameters `-p -d2 --noLP --circ` [3,4].

Circular folding predicted an elongated, rod-like RNA structure containing 315 base pairs. Approximately 78.55% of the nucleotides participated in predicted base pairing.

| Property | Linear folding | Circular folding |

|---|---:|---:|

| MFE (kcal/mol) | −350.40 | −350.40 |

| Base pairs | 311 | 315 |

| Paired nucleotides | 622 | 630 |

| Unpaired nucleotides | 180 | 172 |

| Percentage paired | 77.56% | 78.55% |

| Centroid energy (kcal/mol) | −345.30 | −344.00 |

The circular structure contained 161 A-U, 132 G-C and 22 G-U base pairs. Canonical Watson–Crick base pairs accounted for 93.02% of predicted interactions.

![Circular RNA base-pairing map](img/Circinus_occultus/circular_RNA_arc_plot.png)

**Figure 3. Circular representation of predicted RNA base-pairing interactions.** The 802 nucleotides were arranged around a circle, with internal connections representing the 315 predicted base pairs. Blue, green and orange connections represent G-C, A-U and G-U base pairs, respectively. Extensive complementarity between opposing regions is consistent with the predicted rod-like architecture. The visualization was generated using ggplot2 [11].

Extensive RNA base pairing resembles the architecture of previously characterized Obelisks [1]. However, computational folding alone cannot establish physical circularity.

### Protein composition and potential function

The complete predicted 219-aa protein was analyzed for amino acid composition and sequence similarity.

Lysine and arginine represented 20.55% of the protein, while aspartate and glutamate represented 11.87%. The C-terminal third contained the highest proportion of lysine and arginine residues (24.66%).

The enrichment in basic residues suggests possible RNA-binding activity, although experimental validation is required.

BLASTp searches against the nr database did not identify significant sequence similarity to a characterized protein [7].

[Representative 219-aa protein sequence (FASTA)](img/Circinus_occultus/data/ORF2_protein.fasta)

### Investigation of a potential cellular DNA origin

Nucleotide BLAST searches against the WGS database, including bacterial taxonomic restrictions, were attempted to investigate whether the candidate could originate from a cellular DNA genome.

Technical errors prevented successful completion of these searches. Consequently, a cellular DNA origin cannot currently be excluded.

## 3. Additional Discoveries

### Discovery 1: A shorter genome encodes a longer predicted protein

To investigate conservation of coding capacity, I extracted the longest complete predicted ORF from each of the 59 contigs under a circular genome assumption.

Two distinct protein variants were identified.

| Property | 219-aa variant | 250-aa variant |

|---|---:|---:|

| Number of contigs | 50 | 9 |

| Percentage of cluster | 84.75% | 15.25% |

| Genome length | 800, 802–804 nt | 801 nt |

| N-terminal extension | Absent | 31 aa |

| Conserved motif | GYRDKG | GYRDKG |

| Motif position | 158–163 | 189–194 |

Unexpectedly, all nine sequences encoding the 250-aa variant were exactly 801 nucleotides long. The longer protein is therefore encoded by a shorter genome than the 802-nt representative.

The longer variant contained a 31-aa N-terminal extension. The shared protein region displayed 96.8–100% amino acid identity relative to the representative across the cluster.

The two representative proteins shared 97.72% amino acid identity within their common region, with only five amino acid substitutions.

![Protein variant comparison](img/Circinus_occultus/protein_variant_comparison.png)

**Figure 4. Protein conservation and N-terminal extension across cluster 25541.** Two predicted protein variants of 219 and 250 amino acids were identified. The green region represents the 31-aa N-terminal extension, the blue region represents the shared protein sequence and the orange region highlights the conserved GYRDKG motif. The figure was generated using ggplot2 [11].

To investigate the origin of the extension, I reverse-complemented and circularly rotated the two representative genomes to begin at their shared ORF start codon. Nucleotide alignment using Clustal Omega v1.2.4 revealed a single-nucleotide gap within the region associated with the extension [21].

The corresponding upstream region of the shorter variant contained two in-frame stop codons, whereas the longer variant contained an upstream ATG start codon and no internal stop codons.

These findings suggest that an insertion or deletion may have altered the upstream reading frame and contributed to the difference in predicted protein length. However, the effects of the indel and individual nucleotide substitutions require further investigation.

### Discovery 2: A potential relationship with Oblin proteins

All 59 predicted proteins contained the exact GYRDKG motif. This resembles the GYKDHG motif found in published Obelisk-α Oblin-1 [1,16].

Both motifs share the GYxDxG pattern and occur at similar relative positions within the proteins.
The biological function of this motif remains unknown. Its conservation provides a reason for further investigation but does not establish Oblin identity or evolutionary homology.

Global protein sequence alignments were performed using EMBOSS Needle with the EBLOSUM62 substitution matrix, a gap opening penalty of 10 and a gap extension penalty of 0.5 [8,9].

| Reference protein | Sequence identity | Sequence similarity | Alignment gaps |

|---|---:|---:|---:|

| HsOblin-Oi | 17.8% | 32.6% | 36.4% |

| Obelisk-α Oblin-1 | 14.8% | 22.8% | 54.8% |

The low sequence identities prevented confident classification based on global sequence alignment alone.

I therefore hypothesized that structural similarities with known Oblin proteins might be detectable despite substantial sequence divergence.

Protein structures were predicted using AlphaFold3 [5].

![AlphaFold predicted structure](img/Circinus_occultus/AlphaFold_candidate_structure.png)

**Figure 5. AlphaFold3-predicted structure of the representative 219-aa protein.** The structure is coloured according to per-residue prediction confidence (pLDDT). A compact, predominantly alpha-helical region displays higher local prediction confidence than the extended linker. The structure was visualized using Mol* [23].

Structural comparisons were performed using TM-align (version 20190822) [6].

Both full-length proteins and selected N-terminal regions were compared. Residues 1–140 of the candidate protein and residues 1–150 of each reference protein were retained for the core comparisons based on visual inspection of predicted structures and PAE plots.

| Reference | Region | Aligned residues | RMSD (Å) | Reference-normalized TM-score |

|---|---|---:|---:|---:|

| HsOblin-Oi | Full | 118 | 4.56 | 0.370 |

| HsOblin-Oi | Core | 110 | 4.10 | 0.472 |

| Oblin-1 | Full | 128 | 4.16 | 0.452 |

| Oblin-1 | Core | 122 | 3.71 | 0.563 |

![Structural comparison](img/Circinus_occultus/Oblin_structural_comparison.png)

**Figure 6. Structural comparison with known Oblin proteins.** AlphaFold3-predicted structures were compared using TM-align. Restricting comparisons to selected N-terminal regions increased the reference-normalized TM-scores. The highest score (0.563) was obtained for the comparison with Oblin-1. The dashed line indicates a TM-score of 0.5, a commonly used heuristic for structural fold similarity.

Despite only 14.8% global amino acid sequence identity with Oblin-1, the candidate displayed partial structural similarity within selected N-terminal regions.

Together with the conserved GYxDxG motif, these findings support further investigation of a potential relationship with Oblin proteins.

However, full-length structural comparisons did not provide strong evidence of a shared overall fold. Uncertainty in predicted structures, selective comparison of structural regions and low sequence identity prevent confirmation of evolutionary homology.

### Discovery 3: Robustness of RNA folding to sequence rotation

I hypothesized that changing the starting position of the circular sequence would not affect its predicted minimum free energy.

The representative sequence was rotated by 200, 400 and 600 nucleotides in R. Each sequence was analyzed using identical circular RNAfold parameters [3,4].

| Rotation (nt) | MFE (kcal/mol) | Centroid energy | Ensemble energy | Ensemble diversity |

|---:|---:|---:|---:|---:|

| 0 | −350.40 | −344.00 | −361.49 | 46.43 |

| 200 | −350.40 | −344.00 | −361.23 | 45.62 |

| 400 | −350.40 | −344.00 | −361.49 | 46.43 |

| 600 | −350.40 | −344.00 | −361.49 | 46.43 |

All four sequences produced identical minimum free energies and centroid structure energies. Minor differences in ensemble free energy and ensemble diversity were observed following the 200-nucleotide rotation.

These results support the robustness of predicted RNA folding energy to changes in the sequence starting position. However, rotation invariance is an expected property of circular RNA folding and does not independently establish physical circularity or demonstrate that all predicted base-pairing arrangements are identical.

## 4. Exploratory Phylogenetic Analysis

To investigate potential evolutionary relationships with other candidate circular elements, I extracted 50 unique representative contigs from the course dataset.

The longest complete circular ORF was identified on either strand and translated using the standard genetic code. Predicted proteins were recovered for 48 representatives and aligned using Clustal Omega v1.2.0 through the R package msa [21,25].

The initial alignment contained 1,751 columns and 85.63% gaps. No alignment position contained amino acids in at least half of the proteins. A phylogenetic tree based on this broad alignment was therefore not considered reliable.

Six of the 48 predicted proteins (12.5%) contained the GYxDxG motif, including the representative of *Circinus occultus*.

A focused alignment of these six proteins contained 371 columns, 40.93% gaps and 74 gap-free positions.

An exploratory neighbour-joining tree was constructed using amino acid distances estimated under the JTT substitution model with the R packages ape and phangorn [17–20].

![Exploratory phylogenetic tree](img/Circinus_occultus/Oblin_like_phylogenetic_tree.png)

**Figure 7. Exploratory neighbour-joining tree of six motif-containing proteins.** The representative of *Circinus occultus* (cluster 25541) is highlighted in red. Branch lengths represent estimated amino acid substitutions per site. The tree is unrooted.

*Circinus occultus* shared between 13.77% and 21.35% amino acid sequence identity with the five other motif-containing proteins when positions containing gaps in either sequence were excluded.

The highest identity was observed with SRR13300860_1228 (cluster 12962), which also displayed the smallest estimated pairwise distance to *Circinus occultus*.

The presence of a similar motif in several candidate elements suggests that this pattern is not unique to *Circinus occultus*. However, low overall sequence identities and substantial alignment gaps prevent confident conclusions regarding evolutionary relationships.

This analysis used representative sequences available in the course dataset rather than a verified complete collection of Logan Circle sequences.

# Discussion

The most unexpected finding from the characterization of *Circinus occultus* was the relationship between genome length and predicted coding capacity. All nine 801-nt contigs encoded a 250-aa protein, whereas the 802-nt representative encoded a 219-aa protein. Despite this difference, the shared protein region remained highly conserved across the cluster.

These observations suggest that small nucleotide changes may substantially alter the coding capacity of compact circular genetic elements.

*Circinus occultus* also shares several characteristics with previously characterized Obelisks, including extensive predicted RNA base pairing, rod-like RNA architecture and association with human microbiome samples. The conserved GYRDKG motif and partial structural similarity to Oblin-1 provide additional reasons to investigate a possible evolutionary relationship.

However, low amino acid sequence identities and inconclusive phylogenetic relationships prevent confident classification.

Repeated detection of nearly identical sequences in separate samples from the same individual suggests possible short-term persistence. Nevertheless, the cellular host, molecular nature and biological function remain unknown.

### Confidence in the main findings

**High confidence**

- Two distinct predicted protein-length variants occur within the analyzed cluster.

- The exact GYRDKG motif is conserved across all 59 predicted proteins.

- The element was detected across 10 BioProjects.

**Moderate confidence**

- The sequence is predicted to form an extensively base-paired, rod-like RNA structure.

- Sequence organization is consistent with a potentially circular genetic element.

- Repeated detection suggests possible short-term persistence within an individual.

**Low confidence**

- The predicted protein may have RNA-binding activity.

- The N-terminal extension may result from an indel-associated change in coding capacity.

- The predicted protein may represent a divergent Oblin-like protein.

### Future directions

Future investigations should:

1. Experimentally confirm physical circularity and molecular nature.

2. Determine whether the predicted proteins are expressed.

3. Identify the cellular host.

4. Investigate the effects of the indel and nucleotide substitutions on coding capacity.

5. Compare the predicted protein structure with additional Oblin proteins and unrelated structural controls.

6. Complete searches against assembled cellular DNA genomes.

Overall, this study demonstrates how combining ecological metadata, sequence analysis and structural predictions can reveal unexpected biological features in previously uncharacterized genetic elements, even when conventional sequence similarity searches are inconclusive.

# Data Availability

Representative contig: SRR6885499_328439

Cluster identifier: 25541

Supporting sequences and analysis outputs:

- [Representative nucleotide sequence](img/Circinus_occultus/data/representative.fasta)

- [Representative protein sequence](img/Circinus_occultus/data/ORF2_protein.fasta)

- [All 59 cluster nucleotide sequences](img/Circinus_occultus/data/cluster25541.fasta)

- [All 59 predicted protein sequences](img/Circinus_occultus/data/all_59_proteins.fasta)

- [Cluster protein analysis](img/Circinus_occultus/data/cluster_protein_analysis.csv)

- [Structural comparison results](img/Circinus_occultus/data/structural_comparison.csv)

- [RNA folding rotation results](img/Circinus_occultus/data/circular_rotation_results.csv)

- [Focused protein multiple sequence alignment](img/Circinus_occultus/data/Oblin_like_protein_alignment.fasta)

- [Exploratory phylogenetic tree in Newick format](img/Circinus_occultus/data/Oblin_like_tree.nwk)

The original sequence cluster assignments and sequencing metadata were provided through MGY441 at the University of Toronto [24]. Additional sequencing metadata are available through the NCBI Sequence Read Archive [10].

### Representative sequence information

- Contig: SRR6885499_328439
- Cluster: 25541
- Genome length: 802 nt
- Predicted protein length: 219 aa

Representative nucleotide sequence:
[Download FASTA](img/Circinus_occultus/data/representative.fasta)

### Predicted representative protein

```fasta
>SRR6885499_328439_ORF2_219aa
MIDSRLYKNEILASYIRACGIVHRDVLRELESRRSQVSKAPLGFLGIFPRKFRSRNHFLRVKMFLDYERINPTSDEELRTYILLLNDEYQKQNKTVKFKEPYNFIVQVPVTQWIRYKSQFFPKRRILPQILEDASHGKIWIAPKNPQARVPKKSRVRGYRDKGSALSEDTKARREANRQAANEEAERFLLRTALALAHRMRVLPTEDDYREAVRLVLQR
```

# References

[1] Zheludev, I. N., et al. (2024). Viroid-like colonists of human microbiomes. Cell, 187(23), 6521–6536.e18. https://doi.org/10.1016/j.cell.2024.09.033

[2] Zhang, Y., et al. (2018). Compositional and functional differences in the human gut microbiome correlate with clinical outcome following infection with wild-type Salmonella enterica serovar Typhi. mBio, 9(3), e00686-18. https://doi.org/10.1128/mBio.00686-18

[3] Lorenz, R., et al. (2011). ViennaRNA Package 2.0. Algorithms for Molecular Biology, 6, 26. https://doi.org/10.1186/1748-7188-6-26

[4] Gruber, A. R., et al. (2008). The Vienna RNA Websuite. Nucleic Acids Research, 36, W70–W74. https://doi.org/10.1093/nar/gkn188

[5] Abramson, J., et al. (2024). Accurate structure prediction of biomolecular interactions with AlphaFold 3. Nature, 630, 493–500. https://doi.org/10.1038/s41586-024-07487-w

[6] Zhang, Y., & Skolnick, J. (2005). TM-align: A protein structure alignment algorithm based on the TM-score. Nucleic Acids Research, 33(7), 2302–2309. https://doi.org/10.1093/nar/gki524

[7] Altschul, S. F., et al. (1997). Gapped BLAST and PSI-BLAST: A new generation of protein database search programs. Nucleic Acids Research, 25(17), 3389–3402. https://doi.org/10.1093/nar/25.17.3389

[8] Rice, P., Longden, I., & Bleasby, A. (2000). EMBOSS: The European Molecular Biology Open Software Suite. Trends in Genetics, 16(6), 276–277. https://doi.org/10.1016/S0168-9525(00)02024-2

[9] Needleman, S. B., & Wunsch, C. D. (1970). A general method applicable to the search for similarities in the amino acid sequence of two proteins. Journal of Molecular Biology, 48(3), 443–453. https://doi.org/10.1016/0022-2836(70)90057-4

[10] Leinonen, R., Sugawara, H., & Shumway, M. (2011). The Sequence Read Archive. Nucleic Acids Research, 39, D19–D21. https://doi.org/10.1093/nar/gkq1019

[11] Wickham, H. (2016). ggplot2: Elegant Graphics for Data Analysis. Springer. https://doi.org/10.1007/978-3-319-24277-4

[12] NCBI. ORFfinder. https://www.ncbi.nlm.nih.gov/orffinder/

[13] NCBI. Sequence Read Archive, SRR6885499. https://www.ncbi.nlm.nih.gov/sra/SRR6885499

[14] NCBI. BioProject PRJNA407499. https://www.ncbi.nlm.nih.gov/bioproject/PRJNA407499

[15] NCBI. BioSample SAMN07960189. https://www.ncbi.nlm.nih.gov/biosample/SAMN07960189

[16] Stanford Digital Repository. Supporting data for Viroid-like colonists of human microbiomes. https://purl.stanford.edu/wb363nt3637

[17] Paradis, E., & Schliep, K. (2019). ape 5.0: an environment for modern phylogenetics and evolutionary analyses in R. Bioinformatics, 35(3), 526–528. https://doi.org/10.1093/bioinformatics/bty633

[18] Schliep, K. P. (2011). phangorn: phylogenetic analysis in R. Bioinformatics, 27(4), 592–593. https://doi.org/10.1093/bioinformatics/btq706

[19] Jones, D. T., Taylor, W. R., & Thornton, J. M. (1992). The rapid generation of mutation data matrices from protein sequences. Computer Applications in the Biosciences, 8(3), 275–282. https://doi.org/10.1093/bioinformatics/8.3.275

[20] Saitou, N., & Nei, M. (1987). The neighbor-joining method: a new method for reconstructing phylogenetic trees. Molecular Biology and Evolution, 4(4), 406–425. https://doi.org/10.1093/oxfordjournals.molbev.a040454

[21] Sievers, F., et al. (2011). Fast, scalable generation of high-quality protein multiple sequence alignments using Clustal Omega. Molecular Systems Biology, 7, 539. https://doi.org/10.1038/msb.2011.75

[22] R Core Team. (2026). R: A language and environment for statistical computing. R Foundation for Statistical Computing. https://www.R-project.org/

[23] Sehnal, D., et al. (2021). Mol* Viewer: Modern web app for 3D visualization and analysis of large biomolecular structures. Nucleic Acids Research, 49(W1), W431–W437. https://doi.org/10.1093/nar/gkab314

[24] University of Toronto. (2026). MGY441 Final Project: Sequence cluster assignments, nucleotide sequences and SRA metadata. Unpublished course datasets.

[25] Bodenhofer, U., et al. (2015). msa: An R package for multiple sequence alignment. Bioinformatics, 31(24), 3997–3999. https://doi.org/10.1093/bioinformatics/btv494

# AI Disclosure

ChatGPT was used to help troubleshoot portions of the R code when I encountered difficulties during my analyses. 
The dating profile cover image was generated using AI based on my scientific findings and original figures.

# Viral Short Story

## The Burden of Discovery

**Genre: Dostoevskian psychological drama**

Months later, Francis was still unable to sleep peacefully, recalling the uncertainty felt that morning. How could something so insignificant disturb his peace so deeply? The element was only **802 nucleotides long**, and yet he could no longer sleep without thinking about it.

He had discovered that **77.56% of its nucleotides were predicted to pair**, forming an unusual elongated structure. **A potential open reading frame encoded 218 amino acids**.

Could it be an Obelisk? He desperately wanted to believe so. Would he have been equally satisfied if this was discovered by somebody else, or did he want to be known as the first one to unravel its mysteries?

He returned to his analysis. **Fifty nine related sequences had been identified across ten BioProjects.** This surely meant something.

Then came subject 2008. Two sequences collected at different times appeared different until he rotated one of them. **Only one nucleotide differed out of 802.**

Circularity?!

Yet, immediately his doubts resurfaced. Had he discovered evidence of a circular element, or was he merely interpreting results in a way that satisfied his ambitions?

He looked down at his Converse and remembered the spilled sample. How innocent his curiosity had been that morning.

Finally, he wrote a single sentence in his notebook:

*The evidence is promising, but the truth remains unknown.*

---

*Note: This short story reflects the initial stage of my investigation. Subsequent circular folding predicted 78.55% nucleotide pairing, and circular ORF reconstruction recovered a complete predicted protein of 219 amino acids.*

