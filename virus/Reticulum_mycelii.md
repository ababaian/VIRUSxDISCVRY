# Slipping Through the Net: Uncovering a conserved Ambivirus protein with a Polymerase-Palm-like Fold

[Jean Jung](https://github.com/jevanretias)
ChatGPT was used to help generate the illustrations, analyse the data, and debugging.

![Cover illustration showing oyster mushrooms beneath the stars of Reticulum.](img/Reticulum_mycelii/report_cover.png)

[Watch the symposium talk](https://gitlab.ccbr.utoronto.ca/jungjea1/final-project/-/blob/dd2c0d513c9283e752f3f03f92c449e70b9e4592/video/Screen%20%26%20Camera%20Recording%20-%20Dec%2011%2C%202026.mp4) or [read the video abstract](vid/Reticulum_mycelii_desc.md).

*Reticulum mycelii* is the name I gave CK1. *Reticulum*, the constellation named for a net, recalls both fungal mycelial networks and a gene that slipped through the net of a database annotation.

## Abstract

Ambiviruses carry two large genes on opposite strands of their RNA genomes. One encodes an RNA polymerase, while the function of the protein encoded by the second gene, ORF B, remains unclear. CK1, an ambivirus sequence from a study of oyster mushroom cap colour, shares a conserved ORF B with the related virus PoAV3-SBX. Although the original study of PoAV3-SBX described both genes, its GenBank record lists only the polymerase. The ORF B proteins of CK1 and PoAV3-SBX were identical at 589 of 651 aligned amino acid positions (90.5%). Comparison of their coding sequences gave a dN/dS estimate of 0.12, consistent with selection against amino acid changes. One region of the predicted CK1 ORF B structure resembled a polymerase palm but lacked the usual catalytic residues. A second region partly resembled an RNA recognition motif, raising the possibility that ORF B binds RNA. In a test of 12 complexes with known partners, however, backbone similarity correctly classified only two of the six RNA-bound complexes. Together, sequence comparisons suggest that selection has helped preserve ORF B in these two viruses. What the protein binds and how it contributes to the viral life cycle remain unresolved.

## Results

### An oyster mushroom cap-colour study yielded CK1

I traced the contig `SRR24892153_880` to RNA from a young fruiting body of the oyster mushroom *Pleurotus ostreatus*. The untreated control was collected in Taigu, Shanxi, China, on 10 December 2021. Hou et al. (2023) sequenced the RNA to investigate how hydrogen peroxide affects cap colour. This sample establishes where CK1 was detected. Its effect on the mushroom remains unknown. [Sequencing run](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24892153), [BioSample](https://www.ncbi.nlm.nih.gov/biosample/SAMN35710347), [BioProject](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA982556)

Protein cluster `24156` contained 13 reference records and 48 assembled sequences from 43 sequencing runs, 39 BioSamples and 28 BioProjects. Of those 48 sequences, 33 came from samples labelled as basidiomycete fungi, 11 from root, soil or rhizosphere metagenomes, and four from plant-labelled samples. Three of the plant records contained the same RNA sequence and traced to a single peach-root sample from an *Armillaria* root-rot study. Either the tree or an associated fungus could account for RNA in that sample. The fungal association across the cluster is consistent with reports of ambiviruses in fungi (Chong and Lauber, 2023).

### Two long open reading frames lie on opposite strands

The original Logan contig was 4868 nucleotides (nt) long, with a 30-nt overlap between its ends (Chikhi et al., 2025). Counting that overlap once gave a 4838-nt sequence with 48.64% GC. I searched both strands, including reading frames crossing the assembly boundary. The two longest open reading frames (ORFs) lie on opposite strands, which is typical in ambiviruses (Forgia et al., 2023). ORF A encodes a predicted 720 amino-acid RNA-dependent RNA polymerase. ORF B encodes a predicted 651 amino-acid protein of unknown function. Two shorter ORFs overlap ORF B on the opposite strand, and their expression remains unconfirmed (Figure 1).

A candidate RNA structure on the minus strand folds into a short hairpin in `RNAfold` (Gruber et al., 2008; Lorenz et al., 2011). Self-cleaving ribozymes occur in related ambiviruses, but whether this CK1 region cleaves RNA remains an open question (Hammann et al., 2012; Forgia et al., 2023).

![Figure 1. CK1 genome and predicted RNA structure](img/Reticulum_mycelii/Figure1_genome.png)

**Figure 1. Genome organisation and predicted RNA structure.** (A) Arrows mark the predicted coding directions. The inner tracks show sequencing depth and GC content. (B) The predicted - strand hairpin has a 4 base pair stem and a 7 nucleotide loop. (C) Among CK1 base pairs whose two positions align to PoAV3-SBX, 68.6% on the plus strand and 70.0% on the minus strand also pair in the predicted SBX folds.

### Exact sequence matches distinguish the SBX comparison
The closest match to CK1 was Pleurotus ostreatus ambivirus 3 isolate SBX (PoAV3-SBX), reported by Gao et al. (2026). Its genome is 4836 nucleotides long, just 2 nucleotides shorter than CK1. To compare sequence similarity, CK1 was checked for exact matches on either strand with PoAV3-SBX and with each of the 60 other sequences in cluster 24156. 
All 60 cluster sequences shared at least one exact 12-mer match with CK1. Only two shared a 15-mer match, and none shared a match of 16-mer or longer. By comparison, CK1 and PoAV3-SBX shared 587 distinct 20-mer sequences (Figure 2). [Counts by sequence and match length](img/Reticulum_mycelii/kmer_counts.tsv)

![Figure 2. Exact sequence matches to CK1](img/Reticulum_mycelii/Figure2_kmer.png)

**Figure 2. Exact matches across sequence lengths.** (A) Each bar counts cluster records with at least one match of the indicated length. (B) The curves compare the number of distinct matches in PoAV3-SBX with the highest count for any one of the 60 other cluster records. At 20-mer, the counts are 587 and zero, respectively.

### Reads span the assembly junction
I mapped fragments from the original library with `minimap2` (Li, 2018). Every position had coverage, with a mean depth of 23.1 fragments and a median of 20. 17 fragments crossed the junction between positions 4838 and 1, with 15 distinct combinations of fragment endpoints (Figure 3). Sequencing reads spanned the junction between the end and the beginning of the CK1 sequence. This pattern is consistent with either a circular RNA molecule or linear RNA copies joined end to end. The read data also revealed 5 candidate single-nucleotide variants. [Alternate and total fragment counts](img/Reticulum_mycelii/candidate_variants.tsv)

![Figure 3. Junction-spanning fragments and candidate variants](img/Reticulum_mycelii/Figure3_read_evidence.png)

**Figure 3. Read evidence for the CK1 junction and 5 candidate variants.** (A) Fragments span the end-to-start junction. (B) Each point shows the percentage reads that support the alternate allele at that position. Labels give the allele count and depth.

### The ORF B model offers two structural clues

I used AlphaFold 3 to predict the structure of ORF B and Mol* to visualise it (Abramson et al., 2024; Sehnal et al., 2021). I mapped four regions described for the related *Fusarium graminearum* ambivirus 1 (FgAV1) onto CK1. The model had a predicted TM-score of 0.63. Local confidence was higher through much of the folded core and lower in the extended tail (Figure 4).

| A Regions mapped from FgAV1 | B Local confidence | C Predicted aligned error |
| --- | --- | --- |
| ![Figure 4A. ORF B regions](img/Reticulum_mycelii/ORFB_regions.png) | ![Figure 4B. Local model confidence](img/Reticulum_mycelii/ORFB_confidence.png) | ![Figure 4C. Predicted aligned error](img/Reticulum_mycelii/ORFB_aligned_error.png) |

**Figure 4. Predicted CK1 ORF B structure and model confidence.** (A) Colours mark X (teal), Y (orange), W (purple) and Z (green), corresponding to regions described in FgAV1 by Guo et al. (2026). Grey marks the remaining residues. (B) Blue indicates higher local confidence and orange lower confidence. (C) Dark green indicates lower expected positional error. The pale band near the end of the sequence indicates uncertainty in the position of the tail relative to the core.

I compared the predicted structure with reference protein backbones using `TM-align`, including models from BFVD (Zhang and Skolnick, 2005; Kim et al., 2025). One region resembled a viral polymerase palm, but the usual catalytic residues were absent at the corresponding positions. A second region partly resembled an RNA recognition motif (RRM). The strength of that match depended on where I placed the region boundaries.

To test whether the RRM-like shape could identify a binding partner, I compared 12 reference complexes whose partners were already known. I held out each complex in turn and used backbone similarities to predict the partner observed in that structure. The method classified two of six RNA partners and five of six protein partners correctly. Always predicting a protein partner would have given six correct answers, just one fewer. This small test leaves the binding partner of CK1 ORF B unresolved.

### ORF A and ORF B give different placements for CK1

The 61 cluster records encoded 40 distinct ORF A protein sequences. I chose one contig per distinct ORF A sequence and used the same 40 contigs for the ORF B comparison. The alignments contained 679 and 574 amino acid positions, respectively. I inferred maximum-likelihood trees with `IQ-TREE 2`. ModelFinder selected LG+F+G4 for both alignments, and I estimated branch support with 1000 ultrafast bootstrap replicates (Minh et al., 2020; Kalyaanamoorthy et al., 2017; Hoang et al., 2018).

The trees shared 25 of their 37 internal splits. In the ORF B tree, CK1 paired with a contig from a *Suillus pseudogranulatus* sample (`SRR12604682_1785`), with 97% bootstrap support. The two contigs appeared on separate branches in the ORF A tree (Figure 5). [ORF A alignment, 61 records](img/Reticulum_mycelii/ORFA_cluster24156_61.fa), [ORF A alignment, 40 representatives](img/Reticulum_mycelii/ORFA_40.fa), [ORF B alignment, same representatives](img/Reticulum_mycelii/ORFB_40.fa), [Alignment identifiers and contigs](img/Reticulum_mycelii/tip_to_contig.tsv)

![Figure 5. ORF A and ORF B phylogenies](img/Reticulum_mycelii/ORFA_ORFB_course_trees.png)

**Figure 5. ORF A and ORF B phylogenies of cluster 24156.** Trees were plotted with the R package `ape` (Paradis and Schliep, 2019). Red identifies CK1. Black dots mark branches with at least 95% ultrafast bootstrap support. The scale bar represents 0.2 amino acid substitutions per site.

## Discussion

The PoAV3-SBX paper describes both ORFs, while its GenBank record lists a coding feature only for the polymerase (Gao et al., 2026; Figure 6). ORF A matched at 673 of 720 aligned amino acids and ORF B at 589 of 651. Shared ancestry can produce high sequence identity. To ask whether amino acid changes also accumulated more slowly than synonymous changes, I used FAMSA protein alignments and estimated pairwise dN/dS with `CODEML` (Deorowicz et al., 2016; Yang, 2007). The estimated ratios were 0.0605 for ORF A and 0.12 for ORF B. Both are consistent with purifying selection in this pair. These are point estimates, and RNA-level constraints may also affect synonymous changes.

![Figure 6. SBX annotation and ORF B conservation](img/Reticulum_mycelii/Figure6_ORFB_conservation.png)

**Figure 6. Two descriptions of the SBX genome and a comparison with CK1.** (A) The published genome map includes the second ORF. The corresponding interval lacks a CDS feature in GenBank record `PV524681.1`. (B) Bars show protein identity along CK1 ORF B in the MAFFT alignment (Katoh and Standley, 2013). The dashed line marks overall identity, 589/651 (90.48%). [PoAV3-SBX sequence record](https://www.ncbi.nlm.nih.gov/nuccore/PV524681.1)

A reader relying on the SBX coding annotation alone could easily overlook this second protein. Its conservation in CK1 and SBX makes its function worth investigating. The structural comparisons narrow the question: the palm-like region lacks features expected of a conventional polymerase, and the RRM-like region leaves RNA binding as a hypothesis that needs direct evidence.

## References

1. Abramson J et al. (2024). [Accurate structure prediction of biomolecular interactions with AlphaFold 3](https://doi.org/10.1038/s41586-024-07487-w). *Nature*. [AlphaFold Server](https://alphafoldserver.com/).
2. Barrett T et al. (2012). [BioProject and BioSample databases at NCBI: facilitating capture and organization of metadata](https://doi.org/10.1093/nar/gkr1163). *Nucleic Acids Research*. [CK1 BioSample](https://www.ncbi.nlm.nih.gov/biosample/SAMN35710347), [Source BioProject](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA982556).
3. Chikhi R et al. (2025). [Logan: Planetary-Scale Genome Assembly Surveys Life’s Diversity](https://www.biorxiv.org/content/10.1101/2024.07.30.605881v2.full). *bioRxiv*, preprint, version 2.
4. Chong LC and Lauber C. (2023). [Viroid-like RNA-dependent RNA polymerase-encoding ambiviruses are abundant in complex fungi](https://pubmed.ncbi.nlm.nih.gov/37275138/). *Frontiers in Microbiology*.
5. Deorowicz S, Debudaj-Grabysz A and Gudyś A. (2016). [FAMSA: Fast and accurate multiple sequence alignment of huge protein families](https://pmc.ncbi.nlm.nih.gov/articles/PMC5037421/). *Scientific Reports*.
6. Forgia M et al. (2023). [Hybrids of RNA viruses and viroid-like elements replicate in fungi](https://pubmed.ncbi.nlm.nih.gov/37147358/). *Nature Communications*.
7. Gao J et al. (2026). [Deep sequencing of single *Pleurotus ostreatus* strain revealed mixed infection of seven RNA viruses](https://pubmed.ncbi.nlm.nih.gov/42469623/). *BMC Genomics*. [PoAV3-SBX GenBank record](https://www.ncbi.nlm.nih.gov/nuccore/PV524681.1).
8. Gruber AR et al. (2008). [The Vienna RNA Websuite](https://doi.org/10.1093/nar/gkn188). *Nucleic Acids Research*. [RNAfold web server](https://rna.tbi.univie.ac.at/cgi-bin/RNAWebSuite/RNAfold.cgi).
9. Guo Y et al. (2026). [A newly established reverse genetic system for a circular RNA virus reveals new requirements for infection and its biocontrol potential](https://doi.org/10.1126/sciadv.aed1511). *Science Advances*.
10. Hammann C, Lupták A, Perreault J and de la Peña M. (2012). [The ubiquitous hammerhead ribozyme](https://doi.org/10.1261/rna.031401.111). *RNA*.
11. Hoang DT et al. (2018). [UFBoot2: Improving the ultrafast bootstrap approximation](https://doi.org/10.1093/molbev/msx281). *Molecular Biology and Evolution*.
12. Hou L et al. (2023). [Transcriptome analysis revealed that hydrogen peroxide-regulated oxidative phosphorylation plays an important role in the formation of *Pleurotus ostreatus* cap color](https://doi.org/10.3390/jof9080823). *Journal of Fungi*.
13. Kalyaanamoorthy S et al. (2017). [ModelFinder: Fast model selection for accurate phylogenetic estimates](https://doi.org/10.1038/nmeth.4285). *Nature Methods*.
14. Katoh K and Standley DM. (2013). [MAFFT multiple sequence alignment software version 7: improvements in performance and usability](https://doi.org/10.1093/molbev/mst010). *Molecular Biology and Evolution*.
15. Kim RS et al. (2025). [BFVD—a large repository of predicted viral protein structures](https://doi.org/10.1093/nar/gkae1119). *Nucleic Acids Research*.
16. Leinonen R, Sugawara H and Shumway M. (2011). [The Sequence Read Archive](https://doi.org/10.1093/nar/gkq1019). *Nucleic Acids Research*. [CK1 run SRR24892153](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24892153).
17. Li H. (2018). [Minimap2: pairwise alignment for nucleotide sequences](https://doi.org/10.1093/bioinformatics/bty191). *Bioinformatics*.
18. Lorenz R et al. (2011). [ViennaRNA Package 2.0](https://doi.org/10.1186/1748-7188-6-26). *Algorithms for Molecular Biology*.
19. Minh BQ et al. (2020). [IQ-TREE 2: New models and efficient methods for phylogenetic inference in the genomic era](https://doi.org/10.1093/molbev/msaa015). *Molecular Biology and Evolution*.
20. Paradis E and Schliep K. (2019). [ape 5.0: an environment for modern phylogenetics and evolutionary analyses in R](https://doi.org/10.1093/bioinformatics/bty633). *Bioinformatics*.
21. Sehnal D et al. (2021). [Mol\* Viewer: Modern web app for 3D visualization and analysis of large biomolecular structures](https://pmc.ncbi.nlm.nih.gov/articles/PMC8262734/). *Nucleic Acids Research*. [Mol\* Viewer](https://molstar.org/viewer/).
22. Tatusova TA and Madden TL. (1999). [BLAST 2 Sequences, a new tool for comparing protein and nucleotide sequences](https://doi.org/10.1111/j.1574-6968.1999.tb13575.x). *FEMS Microbiology Letters*. [NCBI BLAST](https://blast.ncbi.nlm.nih.gov/Blast.cgi).
23. Yang Z. (2007). [PAML 4: phylogenetic analysis by maximum likelihood](https://doi.org/10.1093/molbev/msm088). *Molecular Biology and Evolution*.
24. Zhang Y and Skolnick J. (2005). [TM-align: a protein structure alignment algorithm based on the TM-score](https://doi.org/10.1093/nar/gki524). *Nucleic Acids Research*.
25. Zheludev IN et al. (2024). [Viroid-like colonists of human microbiomes](https://doi.org/10.1016/j.cell.2024.09.033). *Cell*.

## Viral Short Story

### The Paper from 2126

*Genre: Time-travel science fiction with academic satire*

Three months after a drop of Sample 31337 landed on Artem’s sneaker, the laboratory printer, which had been broken for two weeks, suddenly came to life.

Jean picked up the manuscript.

Publication date: December 11, 2126.

Authors: Jean Jung, Artem Babaian, et al.

She immediately called Artem.

“Our paper got published!”

“Which one?”

“The one we haven't written yet.”

Ten minutes later, Artem was standing beside her.

**CK1 was discovered in RNA sequencing data from a study of oyster mushroom cap colour.**

“Well,” Artem said, “at least nobody scooped us.”

Jean continued reading.

**The CK1 sequence was 4838 nucleotides long.**

**Its two large open reading frames, ORF A and ORF B, lay on opposite strands.**

The acknowledgements occupied seven pages, thanking the University of Mars, the Lunar Genome Institute, and several generations of graduate students.

“Looks like we got funding,” Artem said.

Jean turned to the results.

**The original publication describing PoAV3-SBX reported both genes, but its GenBank record annotated only the polymerase.**

**The ORF B proteins of CK1 and PoAV3-SBX shared identical amino acids at 589 of 651 aligned positions.**

Jean skipped to the conclusion.

A century of scientific progress. Humanity had colonized Mars, commercialized nuclear fusion, and resurrected the woolly mammoth.

Yet the conclusion read:

*The molecular function of ORF B remains unknown.*

In the supplementary materials, Jean discovered that 47 PhD students had worked on ORF B over the past century.

“What happened to them?”

Artem checked the list.

“They're all working on ORF C now.”

“There's an ORF C?”

“No. That's the next grant.”

![Illustrated poster for The Paper from 2126](img/Reticulum_mycelii/short_story_2126.png)
