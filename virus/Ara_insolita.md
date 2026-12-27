# Fifteen ORFs and an Identity Crisis: Meet *Ara insolita*
written by:"Alisha B" (https://github.com/alishab441). Generative AI disclosure: ChatGPT was used for writing assistance, editing, and organization of the report. Google Gemini was used to assist with formatting the AlphaFold figure images and generating the cover art. The author reviewed the final content and is responsible for the scientific analyses and interpretations.

Video Link to your presentation video; I would also like this video to be posted on the channel and github.
https://drive.google.com/drive/folders/18806iXQdNeQw2C4onYieBkOc8OnFe56d?usp=sharing

### *Ara insolita*

**Ara** refers to a constellation, while *insolita* is a feminine Latin adjective meaning unusual or strange. The name reflects the unusual and still poorly characterized nature of this candidate genetic element.

![Cover art for Ara insolita](img/Ara_insolita/cover_art.png)

*Cover artwork generated with AI assistance (Gemini).*

## Abstract (Q1c)
Circular RNAs and other small genetic elements are increasingly detected in microbial and environmental sequencing datasets, although many remain poorly characterized and have no confirmed biological function (Zheludev et al., 2024). Here, we characterize Cluster 240857, represented by the 525-nucleotide (55.62% GC) index contig SRR18360455_212297, which was detected across seven sequencing runs from four BioProjects associated with anaerobic digestion and wastewater-treatment environments. K-mer coverage varied across runs, reaching 162.198x in SRR18360455 and ranging from 10.734x to 40.547x in the other six runs; however, these unnormalized values cannot establish relative abundance or biological activity. Computational analysis identified 15 predicted open reading frames under genetic code 11, including three boundary-incomplete predictions (ORF8, ORF4, and ORF7), alongside an RNAfold-predicted rod-like secondary structure with a minimum free energy of −252.70 kcal/mol. Despite these features, BLASTn, BLASTp, Rfam, and RNAcentral searches yielded no convincing matches to known sequences or RNA families, while AlphaFold predictions for ORF4 and ORF8 produced low-confidence structural models. Thus, these findings describe the sequence, predicted coding potential, and secondary structure of *Ara insolita* (Cluster 240857), while its biological identity, host, and function remain unresolved.

## Results

### Digital Ecology (Q2)

#### 1. K-mer Coverage Distribution and BioProject Mapping
To investigate the ecological distribution of Cluster 240857, we retrieved associated sequence records from 26seq_clusters by filtering for Protein_Cluster30_id = 240857 and joined them to 26seq_sraRunInfo using SRA run accessions to gather sample and sequencing metadata. This identified seven unique SRA runs distributed across four BioProjects: PRJNA816630, PRJEB20771, PRJEB28737, and PRJNA365428. All seven sequences range from 525 to 531 nucleotides in length and come from RNA-Seq metatranscriptomic datasets (MGY441 course-provided cluster dataset, 2026).

Across the seven runs, k-mer coverage spans from 10.734x to 162.198x, with a mean of approximately 45.14x and a median of 36.111x. The distribution is heavily skewed toward the index run SRR18360455 (162.198x), which is roughly four times higher than the next-highest run, ERR1960625 (40.547x), and about fifteen times higher than the lowest-coverage run, ERR2809083 (10.734x). The three Hong Kong runs sit in an intermediate band (ERR1960625 at 40.547x, ERR1960624 at 39.131x, and ERR1960626 at 36.111x), the United States run SRR5466728 has a lower value of 16.440x, and the two Swiss runs ERR2809126 and ERR2809083 have the lowest values at 10.818x and 10.734x, respectively.

Because k-mer coverage depends on both biological representation and technical factors such as sequencing depth, library preparation, and bioinformatic processing, these values represent relative coverage observations rather than direct measurements of organismal abundance, RNA expression, or viral load. Confidence is high for the seven identified SRA runs, four BioProjects, sequence lengths, and recorded k-mer coverage values, whereas the biological reason for the coverage differences remains inconclusive without normalization for sequencing depth and methodological differences.

#### 2. Index Case and Ecological Distribution Across Datasets

##### Index Case: China, PRJNA816630

The index sequence SRR18360455_212297 comes from an RNA-Seq metatranscriptomic dataset under BioProject PRJNA816630 (BioSample SAMN26686465, SRA run SRR18360455, sequenced as paired-end reads on an MGISEQ-2000RS platform) and has the highest k-mer coverage at 162.198x. The sample was collected in Guangdong, China, on September 1, 2020, and annotated as an anaerobic digester metagenome. The associated study by Zhao et al. (2023) examined microbial interactions and methane production with conductive carbon cloth in a thermophilic anaerobic digester, describing microbial groups including *Clostridium*, Thermotogaceae, *Syntrophomonas*, and Rhodocyclaceae (Zhao et al., 2023). While this study provides the anaerobic digester context for the index sample, it did not specifically examine Cluster 240857 and does not establish the host organism or biological function of the RNA element. Confidence is moderate for the broad anaerobic digester ecological context and low or inconclusive for host identity and biological function.

##### Hong Kong, PRJEB20771

Three additional matching records, ERR1960624 (39.131x), ERR1960625 (40.547x), and ERR1960626 (36.111x), were identified in BioProject PRJEB20771, associated with Xia et al. (2018) in Hong Kong. The study investigated microbial communities during anaerobic sludge digestion using metagenomic and metatranscriptomic approaches (Xia et al., 2018). Although the sequencing records list *Clostridium beijerinckii* NCIMB 8052 in their organism metadata, this annotation does not establish it as the host of Cluster 240857. Because the dataset metadata does not provide evidence physically linking the element to this bacterium, and the study investigated microbial communities rather than establishing a host relationship for this particular sequence, its host remains unresolved. These findings nevertheless demonstrate the detection of related sequences in another anaerobic sludge-digestion dataset.

##### Switzerland, PRJEB28737

Two additional detections, ERR2809083 (10.734x) and ERR2809126 (10.818x), belong to BioProject PRJEB28737, associated with Ju et al. (2019). This study investigated microbial communities across 12 wastewater treatment plants in Switzerland, sampling different stages of treatment, including influent, denitrifying and nitrifying bioreactors, and secondary effluent. The study combined metagenomic, metatranscriptomic, and 16S rRNA-based analyses to characterize microbial communities [Ju et al. 2019]. Although these detections connect Cluster 240857 to municipal wastewater treatment environments, the exact treatment plant and sampling compartment associated with each sequence have not yet been confirmed from the available metadata.

##### United States, PRJNA365428

The remaining record, SRR5466728 (BioSample SAMN06265056, 16.440x), comes from BioProject PRJNA365428 from a sample collected in Illinois, United States, on May 1, 2015, annotated as an activated sludge microbial community from a municipal wastewater-treating anaerobic digester and sequenced as paired-end RNA-Seq metatranscriptomic data on an Illumina HiSeq 2500 platform. This adds a North American wastewater-associated anaerobic digestion detection, though a confirmed linked publication and detailed reactor parameters remain to be verified. Confidence is moderate for the wastewater-associated anaerobic digestion context and low or inconclusive for detailed operational conditions.


#### 3. Shared Ecological Patterns, Next Steps, and Falsifiable Hypothesis

Across Asia, Europe, and North America, Cluster 240857 repeatedly appears in microbially dense, organic-rich, and redox-structured environments linked to wastewater treatment, sludge processing, and anaerobic digestion rather than being confined to a single sample. At the same time, coverage is much higher in the Chinese anaerobic digester run SRR18360455 (162.198x) than in the other six runs (10.734x to 40.547x), which could reflect strong enrichment in that system or differences in sequencing depth, library preparation, and bioinformatic processing.

To test these possibilities, we would normalize k-mer coverage by total library read depth, compare normalized coverage across habitat categories, and map SAMEA4935596 and SAMEA4935639 to their specific Swiss wastewater compartments (INF, DNF, NFC, or EFF) using Dataset S1 [Ju et al. 2019]. Our falsifiable hypothesis is that Cluster 240857 may be associated with microbial communities in organic-rich wastewater-treatment and anaerobic-digestion environments. If its distribution reflects an ecological preference for anaerobic or anoxic conditions rather than differences in sequencing depth or technical methods, its normalized sequence representation should be higher in anaerobic or anoxic samples than in appropriate oxic controls. This prediction could be tested by normalizing sequence coverage against total library read depth and comparing samples across environmental and treatment categories.

### Genome Characterization (Q3)
**Assigned element**: SRR18360455_212297
**Cluster**: 240857
**Sequence length**: 525 nt

The assigned sequence was characterized using nucleotide composition analysis, open reading frame (ORF) prediction, sequence similarity searches, protein-domain searches, and computational RNA secondary-structure prediction. The findings are summarized below. All computational predictions are interpreted cautiously and do not independently establish biological function.

#### Part A: Sequence Characterization and Computational Analysis

##### Sequence Identity and Nucleotide Composition
The assigned element, SRR18360455_212297, is the 525-nucleotide index sequence associated with Cluster 240857 in the MGY441 course-provided cluster dataset (2026). The cluster contains seven related sequence records. Nucleotide composition analysis identified a GC content of 55.62%, with guanine and cytosine together accounting for slightly more than half of the sequence.

**Table 1. Sequence identity and nucleotide composition of the assigned element.**
| Characteristic | Result |
|---|---|
| Sequence ID | `SRR18360455_212297` |
| Cluster ID | 240857 |
| Sequence length | 525 nt |
| Cluster records | 7 |
| Adenine (A) | 116 (22.10%) |
| Thymine (T) | 117 (22.29%) |
| Guanine (G) | 141 (26.86%) |
| Cytosine (C) | 151 (28.76%) |
| GC content | 55.62% |

*Source: MGY441 course-provided cluster dataset (2026); nucleotide composition calculated directly from the assigned sequence.*

##### Repetitive Features and Sequence Motifs
Sequence inspection identified several short repetitive features, including an overlapping TCCTCCTCCT motif beginning at positions 87 and 90, a five-nucleotide adenine run, and a six-nucleotide guanine run. Short inverted-repeat examples were also identified. However, no exact direct repeats of 12 nucleotides or longer, or exact inverted repeats of 10 nucleotides or longer, were detected under the criteria tested.

**Table 2. Repetitive sequence features identified in the assigned element.**
| Feature | Sequence or position |
|---|---|
| Overlapping motif | `TCCTCCTCCT` (starts at 87 and 90) |
| Poly-A run | `AAAAA` (positions 45–49) |
| Poly-G run | `GGGGGG` (positions 375–380) |
| Inverted-repeat example | `AAAATCACA` (positions 46–54) and its reverse complement (positions 350–358) |
| Longer exact repeats | No direct repeats ≥12 nt or inverted repeats ≥10 nt detected under tested criteria |

*Source: sequence inspection and repeat/motif analysis performed on the assigned sequence.*

##### Open Reading Frames and Coding Potential
NCBI ORFfinder predicted 15 candidate open reading frames (ORFs) in the original sequence using genetic code 11 and ATG and alternative initiation codons (Rombel et al., 2002). Seven predicted ORFs occur on the positive strand, while eight occur on the negative strand. ORF4 was the longest positive-strand candidate, with a predicted length of 486 nucleotides (161 amino acids). ORF8 was a negative-strand prediction spanning 525 nucleotides and corresponding to 174 amino acids. The distribution of predicted ORFs across the 525-nt sequence is illustrated in Figure 3A.

**Table 3. Summary of predicted open reading frames in the assigned element.**
| Characteristic | Result |
|---|---|
| Total predicted ORFs | 15 |
| Positive-strand ORFs | 7 |
| Negative-strand ORFs | 8 |
| Longest positive-strand candidate | ORF4 (486 nt; 161 aa) |
| Negative-strand candidate | ORF8 (525 nt; 174 aa) |

*Source: NCBI ORFfinder analysis using genetic code 11 (Rombel et al., 2002). These values represent computational predictions and do not establish protein expression or function.*


##### ORF Boundaries and Sequence Organization
ORFfinder identified several candidate ORFs that extended beyond the boundaries of the submitted linear sequence. ORF4 and ORF8 were both boundary-incomplete predictions, while ORF7 was another boundary-incomplete candidate, with a reported length of 81 nucleotides (26 amino acids) (Rombel et al., 2002). To investigate whether sequence circularization could affect ORF prediction, the assigned sequence was repeated in tandem before being resubmitted for analysis. This generated additional long ORFfinder predictions, including translations extending across repeated sequence copies. However, this computational approach does not independently establish the existence of a functional circular-junction ORF or demonstrate protein translation.

##### Nucleotide Sequence Similarity and RNA Family Classification
Sequence similarity searches were performed to investigate whether the assigned element had previously characterized nucleotide sequences or belonged to a known RNA family. BLASTn searches against the NCBI nucleotide collection (nt) returned no significant similarity under the selected search settings (Altschul et al., 1990). Similarly, Rfam classification did not identify a matching RNA family (Kalvari et al., 2021). An RNAcentral/nhmmer local alignment attempt returned an error and therefore produced no interpretable result (Sweeney et al., 2021; Eddy, 2011). RNAcentral secondary-structure visualization also did not identify a matching template. Importantly, the absence of database matches does not establish that the sequence is novel or biologically inactive.

**Table 4. Summary of nucleotide similarity and RNA family searches.**
| Database or tool | Result |
|---|---|
| NCBI BLASTn (`nt`) | No significant similarity detected |
| Rfam | No matching RNA family identified |
| RNAcentral/nhmmer | Search returned an error; no interpretable result |
| RNAcentral secondary-structure visualization | No matching template identified |

*Sources: Altschul et al. (1990); Kalvari et al. (2021); Sweeney et al. (2021); Eddy (2011). Negative search results do not establish sequence novelty or absence of biological function.*

##### Protein Similarity and Conserved Domain Analysis
To investigate the potential functions of the predicted proteins, ORF4 and ORF8 were translated and independently submitted to NCBI BLASTp searches against the Swiss-Prot database (Altschul et al., 1990). Neither candidate produced a convincing protein match that supported a reliable identity or functional assignment. Both predicted proteins were also independently analyzed using NCBI Conserved Domain Search (CD-Search), which returned no reported conserved domain hits (Marchler-Bauer & Bryant, 2004; Wang et al., 2023). Together, these results indicate that neither candidate could be assigned a recognizable protein identity or conserved-domain annotation using the searches performed. However, the absence of database matches does not establish that either predicted protein is non-functional. The AlphaFold structural predictions for ORF4 and ORF8 are presented in Figures 3D and 3E, respectively.

**Table 5. Summary of protein similarity and conserved domain searches for ORF4 and ORF8.**
| Analysis | ORF4 | ORF8 |
|---|---|---|
| BLASTp against Swiss-Prot | No convincing or statistically significant match | No convincing protein match |
| NCBI CD-Search | No reported conserved domain hits | No reported conserved domain hits |
| Functional annotation | No reliable identity or function assigned | No reliable identity or function assigned |

*Sources: Altschul et al. (1990); Marchler-Bauer & Bryant (2004); Wang et al. (2023). The absence of database matches does not establish that either predicted protein is non-functional.*

##### Predicted RNA Secondary Structure
RNAfold was used to predict the secondary structure of the assigned nucleotide sequence. The resulting prediction showed an elongated, rod-like structure. The minimum free energy (MFE) was −252.70 kcal/mol, while the predicted ensemble free energy was −259.85 kcal/mol, with an ensemble diversity of 44.32 (Lorenz et al., 2011). The predicted minimum-free-energy RNA secondary structure is shown in Figure 3B. The base-pair probability plot and dot plot illustrate regions with differing predicted pairing probabilities and alternative possible pairing interactions (Lorenz et al., 2011; Hofacker, 1994). The predicted base-pairing probabilities across the RNA structural ensemble are illustrated in Figure 3C. These results represent computational predictions and do not demonstrate that the predicted structure exists in vivo or establish a particular replication mechanism.

**Table 6. RNAfold-predicted secondary structure measurements for the assigned element.**
| Measurement | Result |
|---|---|
| Predicted secondary structure | Elongated, rod-like |
| Minimum free energy (MFE) | −252.70 kcal/mol |
| Ensemble free energy | −259.85 kcal/mol |
| Ensemble diversity | 44.32 |

*Sources: Lorenz et al. (2011); Hofacker (1994). All values represent computational predictions and have not been experimentally validated.*

    
##### Cluster Distribution and Sequencing Coverage
The seven sequence records assigned to Cluster 240857 were distributed across four BioProjects, providing evidence of their occurrence in multiple sequencing datasets. Five cluster members were 525 nucleotides long, while two were 531 nucleotides long. The index run, SRR18360455, had the highest reported k-mer coverage at 162.198×. Three additional runs annotated as Clostridium beijerinckii NCIMB 8052 had coverage values ranging from 36.111× to 40.547×. Another cluster member, SRR5466728, was annotated as an activated-sludge metagenome and had a reported coverage of 16.440×. These annotations describe the source datasets and do not independently establish the biological host of the element. Furthermore, k-mer coverage values are not direct measurements of organism abundance or gene expression.

**Table 7. Summary of cluster distribution and k-mer coverage.**
| Characteristic | Result |
|---|---|
| Total cluster members | 7 |
| Number of BioProjects | 4 |
| Sequences of 525 nt | 5 |
| Sequences of 531 nt | 2 |
| Index run | `SRR18360455` |
| Index run k-mer coverage | 162.198× |
| *Clostridium beijerinckii* NCIMB 8052 runs | 3 |
| Coverage of these three runs | 36.111×–40.547× |
| Activated-sludge metagenome run | `SRR5466728` |
| Activated-sludge run coverage | 16.440× |

*Source: MGY441 course-provided cluster dataset (2026). Organism annotations describe the source records and do not independently establish the biological host of the element.*


##### Ruled-Out or Unsupported Hypotheses
Several interpretations remain unsupported by the available computational evidence. The absence of significant database matches does not establish that the sequence is novel or that it lacks biological function. Similarly, predicted open reading frames do not demonstrate that the corresponding proteins are expressed or functional. The long ORFs produced through tandem duplication of the sequence do not confirm the existence of a functional circular-junction protein, and the proposed 40-amino-acid circular-junction candidate remains unverified.

The predicted RNA secondary structure also requires cautious interpretation. A negative minimum free energy and rod-like predicted structure do not demonstrate that the structure exists in vivo, establish that the element is a viroid, or confirm rolling-circle replication. Likewise, restriction enzyme recognition sites alone cannot establish that the sequence is a plasmid. Finally, the absence of long exact direct or inverted repeats under the tested criteria does not support assigning a specific stable hairpin structure based on repeat analysis alone.

Thus, these limitations mean that the sequence's biological identity, coding potential, and mechanism of replication cannot be confidently established from the analyses performed.

**Overall interpretation:** The assigned element is a 525-nt, moderately GC-rich sequence in which 15 open reading frames (ORFs) were computationally predicted. RNAfold analysis also predicted a rod-like RNA secondary structure. However, searches against nucleotide, RNA-family, protein-similarity, and conserved-domain databases did not identify convincing matches that establish the sequence's identity or biological function. The predicted ORFs and RNA structure therefore remain computational observations rather than confirmation of biological activity. Its coding potential, biological role, and replication mechanism remain unresolved.

#### Part B: Visualization of Genomic Features
To further characterize the assigned element, its predicted open reading frames and RNA secondary structure were examined using computational tools. The following figures summarize the predicted genomic organization and RNA structural features of the 525-nt sequence.

**Figure 3A. Predicted open reading frames and restriction sites across Cluster 240857.**
![Predicted open reading frames and restriction sites across Cluster 240857](img/Ara_insolita/figure3A_ORF_map.png)

Linear computational map of the 525-nt assigned sequence, `SRR18360455_212297` (55.62% GC), showing the 15 candidate open reading frames (ORFs) predicted using NCBI ORFfinder (Genetic Code 11, with ATG and alternative start codons; Rombel et al., 2002). Green bars indicate predictions on the positive (+) strand, while blue bars indicate predictions on the negative (−) strand. Single restriction sites for StuI (211–216 nt), KpnI (388–393 nt), and AvrII (494–499 nt) are also indicated. ORF4, ORF7, and ORF8 extend beyond the submitted sequence boundaries and are classified as boundary-incomplete predictions. These computational predictions do not establish in vivo protein expression or biological function.

*Visualization disclosure: The initial design was created using Scigraphy and subsequently adapted into the displayed visualization using Google Gemini (AI-assisted).*

**Table 8. Summary of all 15 ORFs predicted by NCBI ORFfinder.**
Summary of the 15 candidate ORFs identified in Cluster 240857 index contig SRR18360455_212297 (525 nt, 55.62% GC), using Genetic Code 11 (Rombel et al., 2002). The table reports strand orientation (+ or −), reading frame, nucleotide coordinates, predicted nucleotide and amino-acid lengths, and sequence-boundary status. Coordinates on the negative strand are indicated using complement notation. Boundary markers (< or >) indicate predictions extending beyond the submitted sequence boundaries. These are computational predictions and do not confirm in vivo translation or biological function.
| ORF | Strand | Frame | Coordinates (525-nt contig) | Length (nt) | Length (aa) | Boundary status |
|---|---|---|---|---:|---:|---|
| ORF8 | − | 1 | <525..>1 (complement) | 525 | 174 | Boundary-incomplete |
| ORF4 | + | 2 | 38..>523 | 486 | 161 | Boundary-incomplete |
| ORF5 | + | 3 | 135..293 | 159 | 52 | Complete within contig |
| ORF11 | − | 2 | complement(75..182) | 108 | 35 | Complete within contig |
| ORF6 | + | 3 | 342..440 | 99 | 32 | Complete within contig |
| ORF15 | − | 3 | complement(170..265) | 96 | 31 | Complete within contig |
| ORF2 | + | 1 | 106..195 | 90 | 29 | Complete within contig |
| ORF7 | + | 3 | 444..>524 | 81 | 26 | Boundary-incomplete |
| ORF14 | − | 3 | complement(275..355) | 81 | 26 | Complete within contig |
| ORF10 | − | 2 | complement(207..278) | 72 | 23 | Complete within contig |
| ORF12 | − | 3 | complement(437..502) | 66 | 21 | Complete within contig |
| ORF9 | − | 2 | complement(360..404) | 45 | 14 | Complete within contig |
| ORF3 | + | 1 | 418..453 | 36 | 11 | Complete within contig |
| ORF1 | + | 1 | 4..36 | 33 | 10 | Complete within contig |
| ORF13 | − | 3 | complement(365..397) | 33 | 10 | Complete within contig |

##### Predicted RNA Secondary Structure

**Figure 3B. Predicted RNA secondary structure of Cluster 240857.**
![Predicted RNA secondary structure of Cluster 240857](img/Ara_insolita/figure3B_RNAfold_structure.png)

The 525-nt sequence was analysed using RNAfold (ViennaRNA; Lorenz et al., 2011). The predicted minimum free energy (MFE) was −252.70 kcal/mol, with an ensemble free energy of −259.85 kcal/mol and ensemble diversity of 44.32. The predicted structure displays an elongated, rod-like arrangement of paired and unpaired regions. This is an in silico thermodynamic prediction and does not confirm the RNA's structure in vivo or establish its biological function.

**Figure 3C. RNAfold base-pairing probability dot plot for Cluster 240857.**
![RNAfold base-pairing probability dot plot for Cluster 240857](img/Ara_insolita/figure3C_RNAfold_dotplot.png)

The RNAfold dot plot displays predicted base-pairing interactions across nucleotide positions 1–525, representing alternative pairing possibilities within the predicted RNA structural ensemble. The plot complements the minimum-free-energy structure by illustrating variation in predicted base-pairing probabilities (Lorenz et al., 2011; Hofacker, 1994). These interactions are computational predictions and have not been experimentally validated.

##### Additional Protein Structure Predictions (AlphaFold)
*AI visualization disclosure: Protein structure predictions and associated confidence metrics for ORF4 and ORF8 were generated using the AlphaFold Server (AlphaFold 3; Abramson et al., 2024). Google Gemini was subsequently used to create the visual presentation of these results using the AlphaFold outputs and my own design instructions and image title.*

**Figure 3D. AlphaFold-predicted protein structure of ORF4.**
![AlphaFold-predicted protein structure of ORF4](img/Ara_insolita/figure3D_ORF4_AlphaFold.png)

AlphaFold Server prediction for ORF4 (161 amino acids), showing the predicted three-dimensional protein structure coloured by per-residue predicted Local Distance Difference Test (pLDDT) confidence (left) and the corresponding Predicted Aligned Error (PAE) plot (right; Abramson et al., 2024). The reported pTM score was 0.15, indicating low confidence in the overall predicted fold. The PAE plot shows substantial uncertainty in the relative positioning of residues across the protein. ORF4 is also boundary-incomplete in the original sequence. This computational prediction is inconclusive and does not establish in vivo protein folding or biological function.

**Figure 3E. AlphaFold-predicted protein structure of ORF8.**
![AlphaFold-predicted protein structure of ORF8](img/Ara_insolita/figure3E_ORF8_AlphaFold.png)

AlphaFold Server prediction for ORF8 (174 amino acids), showing the predicted three-dimensional protein structure coloured by per-residue pLDDT confidence (left) and the corresponding PAE plot (right; Abramson et al., 2024). The reported pTM score was 0.24, indicating low confidence in the overall predicted fold. Although some regions show higher local confidence, substantial uncertainty remains in the relative positioning of residues across the protein. ORF8 is also boundary-incomplete in the original sequence. This computational prediction is inconclusive and does not establish in vivo protein folding or biological function.

## Discussion
Cluster 240857 is a 525-nucleotide candidate genetic element identified across seven sequencing runs from four BioProjects associated with anaerobic digestion and wastewater-treatment environments. Reported k-mer coverage was highest in SRR18360455 (162.198x), followed by ERR1960625 (40.547x), ERR1960624 (39.131x), ERR1960626 (36.111x), SRR5466728 (16.440x), ERR2809126 (10.818x), and ERR2809083 (10.734x). However, these values are not normalized and cannot establish relative abundance or biological activity. RNAfold predicted an elongated, rod-like secondary structure (MFE −252.70 kcal/mol; ensemble free energy −259.85 kcal/mol; ensemble diversity 44.32), while ORFfinder identified 15 candidate ORFs, including three extending beyond the submitted sequence boundaries (ORF8, ORF4, and ORF7). BLASTn, BLASTp, Rfam, and RNAcentral searches did not identify convincing matches. AlphaFold predictions for ORF4 and ORF8 also had low reported pTM scores (0.15 and 0.24, respectively). Overall, the sequence displays interesting structural and coding features, but its biological identity, host, and function remain unresolved.

## References

Abramson, J., Adler, J., Dunger, J., Evans, R., Green, T., Pritzel, A., Ronneberger, O., Willmore, L., Ballard, A. J., Bambrick, J., Bodenstein, S. W., Evans, D. A., Hung, C.-C., O'Neill, M., Reiman, D., Tunyasuvunakool, K., Wu, Z., Žemgulytė, A., Arvaniti, E., ... Jumper, J. M. (2024). Accurate structure prediction of biomolecular interactions with AlphaFold 3. *Nature, 630*(8016), 493–500. https://doi.org/10.1038/s41586-024-07487-w

Altschul, S. F., Gish, W., Miller, W., Myers, E. W., & Lipman, D. J. (1990). Basic local alignment search tool. *Journal of Molecular Biology, 215*(3), 403–410. https://doi.org/10.1016/S0022-2836(05)80360-2

Camacho, C., Coulouris, G., Avagyan, V., Ma, N., Papadopoulos, J., Bealer, K., & Madden, T. L. (2009). BLAST+: Architecture and applications. *BMC Bioinformatics, 10*, 421. https://doi.org/10.1186/1471-2105-10-421

Eddy, S. R. (2011). Accelerated profile HMM searches. *PLoS Computational Biology, 7*(10), e1002195. https://doi.org/10.1371/journal.pcbi.1002195

Google. (2026). *Gemini* [Generative AI tool]. https://gemini.google.com/

Hofacker, I. L., Fontana, W., Stadler, P. F., Bonhoeffer, L. S., Tacker, M., & Schuster, P. (1994). Fast folding and comparison of RNA secondary structures. *Monatshefte für Chemie, 125*, 167–188. https://doi.org/10.1007/BF00818163

Ju, F., Beck, K., Yin, X., Maccagnan, A., McArdell, C. S., Singer, H. P., Johnson, D. R., Zhang, T., & Bürgmann, H. (2019). Wastewater treatment plant resistomes are shaped by bacterial composition, genetic exchange, and upregulated expression in the effluent microbiomes. *The ISME Journal, 13*, 346–360. https://doi.org/10.1038/s41396-018-0277-8

Kalvari, I., Nawrocki, E. P., Ontiveros-Palacios, N., Argasinska, J., Lamkiewicz, K., Marz, M., Griffiths-Jones, S., Toffano-Nioche, C., Gautheret, D., Weinberg, Z., Rivas, E., Eddy, S. R., Finn, R. D., Bateman, A., & Petrov, A. I. (2021). Rfam 14: Expanded coverage of metagenomic, viral and microRNA families. *Nucleic Acids Research, 49*(D1), D192–D200. https://doi.org/10.1093/nar/gkaa1047

Leinonen, R., Sugawara, H., & Shumway, M. (2011). The Sequence Read Archive. *Nucleic Acids Research, 39*(Database issue), D19–D21. https://doi.org/10.1093/nar/gkq1019

Lorenz, R., Bernhart, S. H., Höner zu Siederdissen, C., Tafer, H., Flamm, C., Stadler, P. F., & Hofacker, I. L. (2011). ViennaRNA Package 2.0. *Algorithms for Molecular Biology, 6*, 26. https://doi.org/10.1186/1748-7188-6-26

Marchler-Bauer, A., & Bryant, S. H. (2004). CD-Search: Protein domain annotations on the fly. *Nucleic Acids Research, 32*(Web Server issue), W327–W331. https://doi.org/10.1093/nar/gkh454

National Center for Biotechnology Information. (n.d.). *ORFfinder: Open Reading Frame Finder*. https://www.ncbi.nlm.nih.gov/orffinder/

The RNAcentral Consortium. (2021). RNAcentral 2021: Secondary structure integration, improved sequence search and new member databases. *Nucleic Acids Research, 49*(D1), D212–D220. https://doi.org/10.1093/nar/gkaa921

University of Toronto, MGY441. (2026). *Course-provided sequencing and cluster datasets: 26seq_assignments.csv, 26seq_clusters.csv, 26seq_sraRunInfo.csv, and Name Registration.csv* [Course materials].

Wang, J., Chitsaz, F., Derbyshire, M. K., Gonzales, N. R., Gwadz, M., Lu, S., Marchler, G. H., Song, J. S., Thanki, N., Yamashita, R. A., Yang, M., Zhang, D., Zheng, C., Lanczycki, C. J., & Marchler-Bauer, A. (2023). The Conserved Domain Database in 2023. *Nucleic Acids Research, 51*(D1), D384–D388. https://doi.org/10.1093/nar/gkac1096

Xia, Y., Yang, C., & Zhang, T. (2018). Microbial effects of part-stream low-frequency ultrasonic pretreatment on sludge anaerobic digestion as revealed by high-throughput sequencing-based metagenomics and metatranscriptomics. *Biotechnology for Biofuels, 11*, 47. https://doi.org/10.1186/s13068-018-1042-y

Zhao, B., Chen, L., Zhang, M., Nie, C., Yang, Q., Yu, K., & Xia, Y. (2023). Electric-inducive microbial interactions in a thermophilic anaerobic digester revealed by high-throughput sequencing of micron-scale single flocs. *Environmental Science & Technology, 57*(10), 4367–4378. https://doi.org/10.1021/acs.est.2c08833

Zheludev, I. N., Edgar, R. C., Lopez-Galiano, M. J., de la Peña, M., Babaian, A., Bhatt, A. S., & Fire, A. Z. (2024). Viroid-like colonists of human microbiomes. *Cell, 187*(23), 6521–6536.e18. https://doi.org/10.1016/j.cell.2024.09.033

# Viral Short Story

```
### 240,857: A Dostoevskian Psychological Drama

The researcher sits alone in a café, laptop open. An old project folder fills the screen. Their phone lights up.

**MESSAGE:** Hope you're doing well. Can I call you quickly?

The researcher types *Of course!* They pause, delete the exclamation mark, and send:

**Of course.**

**COLLEAGUE:** Hey! How are you doing?

**RESEARCHER:** I'm okay. It's been a bit of an adjustment, but… yeah. Thanks for checking in. I appreciate it.

**COLLEAGUE:** Of course. Everyone misses you at the lab.

**RESEARCHER:** Mm. How's everyone doing?

**COLLEAGUE:** Good, good. We've actually been going back through the project recently.

**RESEARCHER:** Right.

**COLLEAGUE:** Yeah. That's actually why I'm also calling.(*Pause, waiting for response*) Since you worked on it for so long, we thought you might have some information that could help us...

**RESEARCHER:** All the stuff is shared with you guys.

**COLLEAGUE:** I know. I just thought you have something we missed.

The researcher turns back to the laptop.

**RESEARCHER:** The sample came from an *anaerobic digester in Guangdong, China.* The study was looking at *thermophilic anaerobic digestion* and the effects of *carbon cloth on microbial interactions, including direct interspecies electron transfer (DIET).* We had *metatranscriptomic RNA sequencing* data. The contig was *525 nucleotides long.*

**COLLEAGUE:** Did you ever figure out what it was?

**RESEARCHER:** Not conclusively. We were still investigating.

**COLLEAGUE:** Oh. I see. We were hoping there might be a little more to go on by now. It's not particularly useful to us at the moment.

A pause.

**RESEARCHER:** Particularly useful.

**COLLEAGUE:** Yeah, I mean, I didn't mean it like that. I just… I just thought maybe you had something else. I'm sorry.

**RESEARCHER:** No, it's okay.

**COLLEAGUE:** Well, unless you have any other information…

**RESEARCHER:** No. That's all I have.

**COLLEAGUE:** Okay. Well, then I guess take care of yourself. I've gotta get back to the lab.

**RESEARCHER:** Yeah. You too.

The call ends.

The researcher sits quietly. They look at the empty tea bag inside their cup, then back at the cup. They pick up the cup and throw it away.

They return to the table.

The laptop is still open.

```
