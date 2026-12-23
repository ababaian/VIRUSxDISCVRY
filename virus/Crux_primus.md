# The Crux of Obelisk Diversity: Characterization of a Highly Divergent Obelisk Lineage in Human-Derived Samples
Written by: [Alena Qin](https://github.com/qinalena)

[YouTube/Video Link to your presentation video](https://youtu.be/J8DJci-Goa8)

### *Crux primus*
The name *Crux* is Latin for “cross”. I chose it since it was the closest representation to the sword-like structure of an Obelisk. The species epithets *primus*, *secundus*, *tertius*, and *quartus* are Latin for “first,” “second,” “third,” and “fourth,” respectively, distinguishing the four members. Notably SRR5892184\_2888 is *primus* since it is the centroid contig of the cluster. SRR23500229\_23015 is *secundus* since it shares greater homology to *primus* compared to the other two members of the cluster.


## Abstract

Obelisks are recently characterized circular, viroid-like RNA elements that encode highly divergent proteins, including Oblin-1. Here, I characterize cluster 480353, a group of four approximately 1,200-nt circular RNA sequences identified in human-derived sequencing datasets, three of which originated from individuals with disease or infection. Despite the absence of significant nucleotide-level similarity to sequences in a curated Obelisk database, the primary open reading frames (ORFs) of all four sequences showed strong protein-level similarity to known Oblin-1 proteins, supporting their classification as a previously uncharacterized Obelisk lineage. I designated these sequences *Crux primus*, *Crux secundus*, *Crux tertius*, and *Crux quartus*. All four sequences folded into stable, rod-like RNA structures characteristic of Obelisks, and multiple sequence alignment revealed conservation of their nucleotide sequences and predicted secondary structures. However, their putative Oblin-1 proteins lacked the previously described domain-A and associated GYxDxG motif. Instead, sequence alignment revealed a conserved C-terminal motif, designated YxGWxxH. Phylogenetic analysis grouped the four *Crux* sequences together, with *C. primus* and *C. secundus* forming a distinct subclade. Additional ORFs showed only weak similarity to known Oblin-2 proteins, leaving their functional assignments uncertain. Related Oblin-1 sequences were identified in animal gut and environmental metagenomes, suggesting that this lineage may have a broader distribution beyond human-associated samples. Collectively, these findings support the identification of *Crux* as a candidate novel Obelisk lineage with distinctive sequence and structural features.


## Results

### Ecological characterization of the *Crux* family of Obelisks

| *Crux* species | SRA run | BioSample | BioProject | Source | Publication | Sample Description |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| *Crux primus* | SRR5892184 | SAMN07440164 | PRJNA396840 | Metatranscriptomic | Belstrøm et al. 2017 | Saliva from a healthy control |
| *Crux secundus* | SRR23500229 | SAMN33328301 | PRJNA935801 | Metatranscriptomic | Chan et al. 2023 | Nasal swab from a SARS-CoV-2-positive patient  |
| *Crux tertius* | SRR12205450 | SAMN15515264 | PRJNA645724 | Transcriptomic | No associated publication found | Blood from a 60-year-old male volunteer |
| *Crux quartus* | SRR17551591 | SAMN24839556 | PRJNA796293 | Transcriptomic | Zhang et al. 2024, Zhang et al. 2022 | Gastric tumour tissue from a 75-year-old patient |

**Table 1\.** Summary of SRA runs and associated BioProjects for contigs assigned to cluster 480353\. 

#### The *Crux* family is enriched in human-derived samples

My assigned element is cluster 480353. Its centroid contig, originally named `SRR5892184_2888`, is referred to here as *Crux primus*. Each of the four SRA runs in the cluster is likewise referred to by a species name, as listed below.

The cluster contains four contigs from four different NCBI SRA runs, each from a different BioProject. All four runs come from human-derived samples.

Only two of the four come from people with a disease or infection. *Crux quartus* is a gastric tumour from a 75-year-old patient (stage T2N1M0), one of three tumour and adjacent-normal tissue pairs sequenced in that study. *Crux secundus* is a nasal swab from a patient who tested positive for SARS-CoV-2 in the USA in 2020, with a viral Ct value of 23.99.

The other two are not from diseased individuals. *Crux primus* is saliva from an orally healthy control collected in Copenhagen in 2015. It comes from a study of 30 people, 10 with periodontitis, 10 with dental caries and 10 healthy controls, but this particular sample is from one of the healthy ones. *Crux tertius* is blood from a 60-year-old male volunteer labelled "Normal-2". He was not identified as having a particular disease and is probably a control, though the project has no publication to confirm this. Its metadata also lists the isolate as a "cell line", which contradicts the blood annotation and is likely a submitter template default.

Since two of the four datasets come from healthy or control donors, the metadata does not clearly support a disease association for this element. Its presence in these datasets alone does not establish a causal or even a direct association with disease.

*Crux primus* is associated with a publication investigating disease-associated microbiota in patients with periodontitis and dental caries [Belstrøm et al., 2017]. *Crux secundus* is associated with a publication on a CRISPR-enhanced metagenomic sequencing test for pandemic preparedness [Chan et al., 2023]. That study sequenced nasopharyngeal swabs with and without CRISPR-based rRNA depletion, and this run is the depleted library. *Crux quartus* is associated with two publications. One investigates the role of CircGLIS3 in gastric cancer progression through the miR-1343-3p/PGK1 pathway [Zhang et al., 2024], while the other identifies metabolism-related genes as potential therapeutic targets for gastric cancer [Zhang et al., 2022]. *Crux tertius* does not appear to be associated with a publication.

There is also an inconsistency in the sequencing metadata for Crux primus. The SRA record designates the sequencing strategy as WGS, despite listing the library source as metatranscriptomic. The associated publication reports that both metagenomic and metatranscriptomic libraries were prepared from each saliva sample, suggesting that the WGS designation may reflect a metadata misclassification. This interpretation is further supported by the detection of sequences assigned to an RNA virus in the SRA taxonomic analysis.

Based on the metadata and publications, *Crux tertius* and *Crux quartus* are transcriptomic datasets: human RNA from blood and gastric tissue. The *Crux quartus* library is a circular RNA preparation, in which linear RNA is digested away. *Crux secundus* and *Crux primus* are metatranscriptomic datasets from a nasal swab and saliva, containing a mix of human and microbial RNA.

#### Initial characterization identifies the *Crux* family as a candidate Obelisk family

Initial BLASTn and BLASTp searches using default parameters against standard databases did not return any significant hits.

I began considering the possibility that this element was an Obelisk based on its sequence characteristics and sample origins. Obelisks are small, circular, viroid-like RNA elements characterized by highly structured, rod-like RNA molecules and the presence of an encoded protein. The sequences in my cluster are approximately 1,200 nt long, have a GC content of approximately 36%, and are reported as circular. These characteristics are consistent with those described for Obelisks. Furthermore, the human-associated sample metadata made an Obelisk a plausible candidate.

The absence of significant hits in the initial BLAST searches was also consistent with this possibility. Obelisks are a recently characterized group of RNA elements, and their encoded proteins can be highly divergent from proteins represented in conventional sequence databases. For example, the Logan study tested 117,838 Oblin-1 proteins against the NCBI non-redundant protein database (`nr`) and reported no significant hits [Chikhi et al., 2025].

To investigate this possibility further, I performed BLASTn searches using the nucleotide sequences of the *Crux* family against the Obelisk nucleotide database (`s3://logan-pub/paper/Obelisk/Obelisk_DB_v1.1b_clean_nt.fasta`), using an E-value cutoff of `1e-5`. No members of the family returned significant hits. This suggests that the nucleotide sequences may be substantially divergent from those of currently catalogued Obelisks, although the absence of significant hits does not by itself establish the extent of their evolutionary divergence.

I then performed BLASTp searches using the primary ORFs of the family members against the Oblin-1 protein database (`s3://logan-pub/paper/Obelisk/12_Obelisk_Logan_Run2/Obelisk_DB_v1.1_Logan_Run_2_Oblin1.fa`), using an E-value cutoff of `1e-3`. For each cluster member, BLAST returned multiple high-scoring hits with E-values below `1e-20`. These alignments covered almost the entire length of the query protein.

The strong protein-level similarity, despite the absence of detectable nucleotide-level similarity, suggests that the primary ORF encodes an Oblin-1-like protein. Together, these results provide strong evidence that the *Crux* family represents a previously uncharacterized Obelisk lineage.

#### Related Obelisk sequences have been identified in diverse animal and environmental samples

To investigate the potential host range and distribution of this element, I extracted the top-scoring nonredundant BLAST hits. I cross-referenced the Obelisk IDs of these hits using `s3://logan-pub/paper/Obelisk/Obelisk_DB_v1.1_Logan_Run_2.csv` and `s3://logan-pub/paper/Obelisk/Obelisk_DB_v1.1b_clean.tsv`, and then linked them to `Obelisk_v1.1b.SraRunInfo`, a dataset generated by Dr. Babaian.

I manually checked the validity of the corresponding SRA metadata. Some entries were labelled as `TRANSCRIPTOMIC`; however, inspection of the NCBI SRA database indicated that these were actually metatranscriptomic datasets derived from fecal samples.

Interestingly, all Obelisk hits associated with an identifiable animal host originated from gut metagenomes. These hosts included monkeys, chickens, horses, porcupines, and termites. No hits were associated with human hosts. In addition to animal-associated sequences, other hits originated from environmental metagenomes, including wastewater, activated sludge, freshwater, and soil samples. The sequences were also geographically diverse, with datasets originating from the USA, Brazil, China, and Malaysia.

#### Hypothesis

I hypothesize that the *Crux* family represents a relatively divergent Obelisk lineage associated with the human microbiome. Its detection in multiple human-derived datasets, together with the strong similarity of its primary ORFs to Oblin-1 proteins, supports its classification as a candidate Obelisk.

Furthermore, given the similarity of its encoded protein to those of other Obelisks identified in animal gut metagenomes, I hypothesize that related members of this Obelisk lineage may also occur in the gut microbiomes of other animals. 

### Virus Genome

![First genome map showing predicted ORFs and Shine-Dalgarno sequences](img/Crux_primus/genome_map1.png)

![Second genome map showing predicted ORFs and Shine-Dalgarno sequences](img/Crux_primus/genome_map2.png)

**Figure 1 A-D.** Genomic maps annotated with predicted ORFs and Shine Dalgarno sequences using Snapgene. Predicted secondary structure folding using RNAfold and coloured using base-pair probabilities. 

### Analysis of the *Crux* family

#### Identification of ORFs and Shine-Dalgarno sequences

Open reading frames (ORFs) were identified using Assiniboine Sunburst Explorer.

ORF1 of *Crux primus* belongs to a separate 7-member cluster (246215), which includes all members of the original cluster (480353), including SRR15242183\_25088, SRR26268142\_26544, and SRR14354345\_13065. The new cluster is represented by the centroid ORF *Crux secundus*\_orf3.

I hypothesized that the ORFs in this cluster encode Oblin-2. To investigate this, BLASTp searches were performed using ORFs from all members of the original cluster against an Oblin-2 database (`s3://logan-pub/paper/Obelisk/01diamond_hmm/Round1_Oblin2_sig.fasta`). 

*Crux primus*\_orf1 and *Crux tertius*\_orf5 returned numerous weak-scoring hits (`E-value < 1 × 10⁻²`), with alignments covering less than half of the query sequence. *Crux quartus*\_orf2 also returned multiple very weak-scoring hits (`E-value < 1`), with alignments covering less than half of the query sequence. Similarly, *Crux secundus*\_orf3 returned numerous extremely weak-scoring hits (`E-value < 5`), with alignments covering only 19 aa of the query sequence. Overall, these results provide only weak evidence that the ORFs in this cluster encode Oblin-2, and this assignment remains uncertain.

ORF7 of *Crux primus*, designated ORF5 in Sunburst Explorer, formed a separate 2-member cluster (1337053) with *Crux secundus*. *Crux primus*\_orf5 was designated as the centroid ORF.

BLASTp searches of both ORFs against the Oblin-2 database revealed that *Crux primus*\_orf5 returned no significant hits, whereas *Crux secundus*\_orf5 returned several low-scoring hits (`E-value < 0.01`). This provides weak evidence that the latter may encode an antisense Oblin-2-like protein, although this assignment remains uncertain. Since the two ORFs cluster together, *Crux primus*\_orf5 may also encode a related protein despite the absence of significant BLASTp hits.

Shine-Dalgarno sequences were identified and annotated using Prodigal in metagenomic mode, as the sequences were shorter than 20,000 nt \[Hyatt et al. 2010\]. The contigs were doubled before input to identify ribosome-binding site (RBS) motifs associated with ORFs that cross the circular junction.

Genomic maps were annotated in SnapGene (**Figure 1**).

#### *Crux* family possesses the characteristic Obelisk secondary structure

MFE RNA folds were generated using default parameters with the `--circ` option \[Gruber et al. 2008\]. All members of the cluster fold into stable rod-like structures, characteristic of Obelisks. All contigs except *Crux tertius* have a small branched structure that overlaps with the putative Oblin-2 ORF. *Crux primus* and *Crux secundus* have very similar branching patterns, whereas *Crux quartus* has a larger branched structure.

I then investigated the conservation of secondary structures within the cluster.

First, a circular-aware multiple sequence alignment (MSA) of the cluster's nucleotide sequences was generated using MUSCLE with default parameters. The origin of each contig was set at the start of the Oblin-1 coding sequence. The alignment showed high nucleotide-level conservation within the cluster.

RNAlifold was then run on the alignment using default parameters to generate a consensus secondary structure (**Figure 2**). Overall, the secondary structure was well conserved. The consensus secondary structure did not contain any branched structures, likely because *Crux tertius* lacks a branched structure. 

![Consensus RNA secondary structure of the four Crux sequences](img/Crux_primus/rod_fold.png)  
**Figure 2**. Consensus RNA secondary structure of *Crux primus*, *Crux secundus*, *Crux tertius*, and *Crux quartus*. Hue encodes the number of distinct canonical base-pair types (1–6, red to violet; greater covariation toward violet), and saturation encodes compatibility across aligned sequences (full saturation \= 0 incompatible sequences; paler \= 1–2; uncolored \= \>2).

#### No identifiable RNA motifs

All contigs from the cluster were screened using Infernal against the ribozyme covariance model database `dvr5.cm` \[Forgia et al., 2023\]. No significant hits were identified (`E-values > 0.1`).

Ribozymes have previously been identified in a subset of Obelisks, specifically variants of the hammerhead type-III self-cleaving ribozyme (ObV-HHR3) \[Zhuledev et al. 2024\]. These catalytic RNA structures mediate self-cleavage and may play a role in RNA processing during viroid-like replication. 

#### Deep dive into Oblin-1

In the original Obelisk paper, the largest conserved region was designated *domain-A* and predicted to have an RNA-binding function. This domain is reported to contain a “GYxDxG” motif. I wanted to investigate whether this domain and motif were conserved in my cluster. 

I performed a hmmsearch of the cluster's putative Oblin-1 proteins against `s3://logan-pub/paper/Obelisk/06_Obelisk_DB_Ground_Up/Domain_A.hmm`, but no significant hits were detected. The “GYxDxG” motif was also absent from the sequences. Interestingly, domain-A is not well conserved across all Obelisks and is notably diverged in the ObV-HHR3 class \[Zhuledev et al. 2024\].

I then sought to align the putative Oblin-1 proteins from my cluster with my top-scoring BLASTp hits. The alignment was performed using MUSCLE with default parameters and visualized in Jalview (**Figure 3A**).

I noticed a conserved region near the C-terminus and generated a sequence logo representing this motif, which I refer to as “YxGWxxH” (**Figure 3B**).

I then attempted to identify additional motifs by submitting the putative Oblin-1 proteins from my cluster, along with their top-scoring BLASTp Oblin-1 hits, to HHpred, ScanProsite, NCBI CD-Search, and InterProScan. None of these tools returned significant hits \[de Castro et al. 2006; Zimmermann et al. 2018; Wang et al. 2023; Blum et al. 2026\].

I generated a maximum-likelihood (ML) tree of my Oblin-1 alignment using IQ-TREE 3 with 1,000 bootstrap replicates and visualized it using iTOL (**Figure 3C**). The four contigs from my cluster grouped together, consistent with their high sequence similarity. *Crux primus* and *Crux secundus* formed a distinct clade, suggesting that they are more closely related to each other than to the other members of the cluster. This is consistent with their more similar genome organization and RNA secondary structures. Environmental and gut metagenomes were distributed throughout the tree, with no clear clustering pattern. In particular, gut metagenomes from species more closely related to humans, such as monkeys, did not consistently cluster more closely with my human-derived sequences. 

AlphaFold3 predictions were generated for Oblin-1 from all four Crux sequences (**Figure 4**). Overall, the predicted structures had very low confidence (`pLDDT < 50`). Notably, the structures possess a globule of variable numbers of alpha helices clasped by a beta sheet, along with a C-terminal alpha helix, in line with known Oblin-1 proteins \[Zhuledev et al. 2024\]. In my predictions, the C-terminal alpha helix generally had low confidence (`50 < pLDDT < 70`).

![Oblin-1 multiple sequence alignment, conserved motif, and maximum-likelihood tree](img/Crux_primus/oblin1_alignment.png)

**Figure 3**. **A)** Jalview of Oblin-1 alignment. Coloured using Clustal with a Conservation Colour Increment of 25\. Conserved sequence motif underlined in yellow. **B)** Sequence logo of motif “YxGWxxH”. C) ML tree of Oblin-1 alignment. *Crux* Obelisk clade highlighted in blue.

#### Deep dive into Oblin-2

Putative Oblin-2 proteins from all four *Crux* sequences were folded using AlphaFold3 (**Figure 5**). The predicted structures consisted of three alpha helices, with mostly high (`pLDDT 70–90`) or very high (`pLDDT > 90`) confidence. This differs from the previously reported Oblin-2 structure, which consists of a single alpha helix. This may suggest structural variation among Oblin-2 proteins or limitations in the structure predictions. 

Running Foldseek with default parameters did not return any significant hits (`E-value > 1`).

#### Deep dive into the antisense ORF of *Crux primus* and *Crux secundus*

The antisense ORFs of *Crux primus* and *Crux secundus* were folded using AlphaFold3 (**Figure 6**). The antisense ORF of *Crux primus* folded into a single alpha helix with mostly high confidence (`pLDDT 70–90`) and a substantial unfolded C-terminal region with low confidence (`pLDDT 50–70`). The antisense ORF of *Crux secundus* folded into two alpha helices, both with mostly low confidence. 

Foldseek searches with default parameters did not return any significant hits for either protein (`E-value > 1`). 

![AlphaFold3 predictions of the four Crux Oblin-1 proteins](img/Crux_primus/protein_fold1.png)  
**Figure 4 A-D.** Alphafold3 predictions of Oblin-1 protein.  
![AlphaFold3 predictions of the four Crux Oblin-2 proteins](img/Crux_primus/protein_fold2.png)  
**Figure 5 A-D.** Alphafold3 predictions of Oblin-2 proteins.

![AlphaFold3 predictions of antisense ORFs in Crux primus and Crux secundus](img/Crux_primus/protein_fold3.png)  
**Figure 6 A-B.** Alphafold3 predictions of antisense ORF in *Crux primus* and *Crux secundus.*

## Discussion

Characterizing the *Crux* family suggests that this family represents a potentially novel Obelisk class. Despite sharing hallmark Obelisk features, including circular RNA genomes, stable rod-like structures, and an Oblin-1-like protein, it is highly divergent at the nucleotide level from previously catalogued Obelisks. Particularly interesting is that its Oblin-1 proteins lack the conserved domain-A and associated GYxDxG motif. The genome also contains putative Oblin-2 and antisense ORFs, suggesting potentially uncharacterized coding capacity. All four identified sequences originated from human-derived samples, two of which were collected from individuals with disease or infection. Although this raises interesting questions about a possible association with human disease, causality remains unestablished. Related Oblin-1 sequences in diverse animal gut microbiomes also raise the possibility of a broader host distribution.

## References

Belstrøm D et al. 2017\. Metagenomic and metatranscriptomic analysis of saliva reveals disease-associated microbiota in patients with periodontitis and dental caries. NPJ Biofilms Microbiomes. 3:23. [https\://doi.org/10.1038/s41522-017-0031-4](https://doi.org/10.1038/s41522-017-0031-4)

Blum M, Hobbs E, Florentino L, Bateman A. 2026\. InterProScan 6: a modern large-scale protein function annotation pipeline. Bioinformatics Advances. 6(1):vbag141. [https\://doi.org/10.1093/bioadv/vbag141](https://doi.org/10.1093/bioadv/vbag141)

de Castro E et al. 2006\. ScanProsite: detection of PROSITE signature matches and ProRule-associated functional and structural residues in proteins. Nucleic Acids Res. 34(Web Server issue):W362-365. [https\://doi.org/10.1093/nar/gkl124](https://doi.org/10.1093/nar/gkl124)

Chan AP et al. 2023\. A CRISPR-enhanced metagenomic NGS test to improve pandemic preparedness. Cell Reports Methods. 3(5) [accessed 2026 Dec 22]. [https://www.cell.com/cell-reports-methods/abstract/S2667-2375(23)00082-6](https://doi.org/10.1016/j.crmeth.2023.100463)

Chikhi R et al. 2025\. Logan: Planetary-Scale Genome Assembly Surveys Life’s Diversity. bioRxiv. 2024.07.30.605881. [https\://doi.org/10.1101/2024.07.30.605881](https://doi.org/10.1101/2024.07.30.605881)

CircGLIS3 promotes gastric cancer progression by regulating the miR-1343-3p/PGK1 pathway and inhibiting vimentin phosphorylation \- PMC. \[accessed 2026 Nov 27\]. [https\://pmc.ncbi.nlm.nih.gov/articles/PMC10921581/](https://pmc.ncbi.nlm.nih.gov/articles/PMC10921581/)

Dr Andrew Varble \- NEB Unorthodox Genomes Symposium 2026 \| NEB. \[accessed 2026 Dec 4\]. [https\://www\.neb.com/en-ca/tools-and-resources/video-library/dr-andrew-varble---neb-unorthodox-genomes-symposium-2026](https://www.neb.com/en-ca/tools-and-resources/video-library/dr-andrew-varble---neb-unorthodox-genomes-symposium-2026)

Edgar RC. 2004\. MUSCLE: multiple sequence alignment with high accuracy and high throughput. Nucleic Acids Res. 32(5):1792–1797. [https\://doi.org/10.1093/nar/gkh340](https://doi.org/10.1093/nar/gkh340)

Forgia M et al. 2023\. Hybrids of RNA viruses and viroid-like elements replicate in fungi. Nat Commun. 14(1):2591. [https\://doi.org/10.1038/s41467-023-38301-2](https://doi.org/10.1038/s41467-023-38301-2)

Gruber AR et al. 2008\. The Vienna RNA Websuite. Nucleic Acids Res. 36(suppl\_2):W70–W74. [https\://doi.org/10.1093/nar/gkn188](https://doi.org/10.1093/nar/gkn188)

Hyatt D et al. 2010\. Prodigal: prokaryotic gene recognition and translation initiation site identification. BMC Bioinformatics. 11:119. [https\://doi.org/10.1186/1471-2105-11-119](https://doi.org/10.1186/1471-2105-11-119)

van Kempen M et al. 2024\. Fast and accurate protein structure search with Foldseek. Nat Biotechnol. 42(2):243–246. [https\://doi.org/10.1038/s41587-023-01773-0](https://doi.org/10.1038/s41587-023-01773-0)

Steinegger M, Söding J. 2017\. MMseqs2 enables sensitive protein sequence searching for the analysis of massive data sets. Nat Biotechnol. 35(11):1026–1028. [https\://doi.org/10.1038/nbt.3988](https://doi.org/10.1038/nbt.3988)

Urayama S et al. 2026\. Identification of hot spring Obelisk-like RNA replicons and expanded diversity of the Obelisk superfamily. Nat Commun. 17(1):3041. [https\://doi.org/10.1038/s41467-026-71096-6](https://doi.org/10.1038/s41467-026-71096-6)

Wang J et al. 2023\. The conserved domain database in 2023\. Nucleic Acids Res. 51(D1):D384–D388. [https\://doi.org/10.1093/nar/gkac1096](https://doi.org/10.1093/nar/gkac1096)

Zhang Y et al. 2022\. Identification of 14 Differentially-Expressed Metabolism-Related Genes as Potential Targets of Gastric Cancer by Integrated Proteomics and Transcriptomics. Front Cell Dev Biol. 10:816249. [https\://doi.org/10.3389/fcell.2022.816249](https://doi.org/10.3389/fcell.2022.816249)

Zheludev IN et al. 2024\. Viroid-like colonists of human microbiomes. Cell. 187(23):6521-6536.e18. [https\://doi.org/10.1016/j.cell.2024.09.033](https://doi.org/10.1016/j.cell.2024.09.033)

Zimmermann L et al. 2018\. A Completely Reimplemented MPI Bioinformatics Toolkit with a New HHpred Server at its Core. Journal of Molecular Biology. 430(15):2237–2243 (Computation Resources for Molecular Biology). [https\://doi.org/10.1016/j.jmb.2017.12.007](https://doi.org/10.1016/j.jmb.2017.12.007)

