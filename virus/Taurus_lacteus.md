# A viral milk run: recurrent bovine papillomavirus-like sequences in dairy-associated metagenomes
written by: [Cissy Liu](https://github.com/CissyLiu-liulufe2)

### *Taurus lacteus*

*Provisional name for the bovine papillomavirus-like sequence cluster
g02_sf4.*\
*Taurus* refers to the bovine associations suggested by the sequence
matches, while *lacteus* refers to the predominance of milk-associated
detections.

![Tutorial 2 Generative AI Cover-art](img/Taurus_lacteus/cover_Taurus_lacteus.png)

## Abstract

Papillomaviruses are non-enveloped viruses with circular double-stranded
DNA genomes that encode proteins involved in viral replication,
regulation, and capsid formation [Doorbar et al. 2015]. Here, we characterized the
genomic and ecological features of the papillomavirus-like sequence
cluster g02_sf4, provisionally named *Taurus lacteus*. The cluster
comprised 18 contigs detected across 17 SRA runs and six BioProjects; 13
contigs (72.2%) originated from milk-associated samples, with additional
detections in bovine skin, bovine-associated samples, and sediment.
BLASTX and predicted-ORF BLASTP analyses identified similarities to
multiple papillomavirus proteins, including E1, E2, E6, E7, L1, and L2 
[Altschul et al. 1990] [Shen et al. 2026].
In a representative 4,739-nt contig, the predicted E1 protein shared
82.10% amino-acid identity with bovine papillomavirus 43 (BPV43), and
the candidate E1 clustered closest to BPV43 in a reference phylogeny.
These findings support a recurring bovine-associated papillomavirus-like
sequence cluster, although its complete genome, biological identity, and
host association remain to be established.

## Results

### Ecology of the g02_sf4 sequence cluster

The ecological distribution of g02_sf4 was examined by grouping the 18
contigs according to SRA run, BioProject, and annotated sample source.

The associated SRA metadata span 17 paired-end Illumina metagenomic runs
across six BioProjects, including Irish raw milk microbiota
(PRJEB55911; ERP140858) [Yap et al. 2024], additional milk metagenomes
(PRJEB38099; ERP121482), dairy-cow colostrum and milk (PRJNA945243;
SRP427708) [Patangia et al. 2023], bovine skin/dermatitis metagenomes
(PRJNA636289; SRP265725), the bovine teat-apex metagenome (PRJNA984925;
SRP444541) [Dean et al. 2024], and a single sediment metagenome
(SRR25655902; BioSample SAMN36987742; PRJNA1005434; SRP455374, submitted
by the Third Institute of Oceanography, MNR). 

The predominance of milk and udder associated libraries supports an association 
with dairy-related environments, consistent with sequence matches to bovine-associated
papillomaviruses (such as BPV43, BPV8, and BPV25) rather than a known
sediment-adapted papillomavirus clade. 

The lone sediment contig (`SRR25655902_8446909`, 225 nt BLAST query vs.
239 nt FASTA; `SRX21381931`, 151.8M spots / 45.5G bases) originates from
a deep-sea seamount sediment virome (`SAMN36987742`, `MP4_S05_V`,
`18.9745 N 162.2912 E`, collected 2017-08-07, `host: missing`) in
`PRJNA1005434`, yet `blastn` matched only bovine papillomaviruses (top
hit: BPV25 `MG252779.1`, 92.89% identity, 100% cover; plus BPV43 and
BPV5/Epsilonpapillomavirus). 

Given the open-ocean deep-sea provenance, direct manure or farm-runoff input 
appears unlikely, and while an uncharacterized oceanic presence or transport 
route cannot be strictly excluded from a single contig, this detection could 
also potentially reflect trace carryover or index hopping (read-level *Bos taurus*
screening of the raw library was not performed, taxonomy not recorded).

![Distribution of g02_sf4 contigs across sample types](img/Taurus_lacteus/ecology_distribution.png)

**Figure 1A. Distribution of the 18 g02_sf4 contigs across annotated sample types.** 
Milk-associated samples accounted for 13 contigs, followed
by skin (three), bovine-associated samples (one), and sediment (one).
Counts represent contigs rather than independent biological samples.

![Contig length versus k-mer coverage](img/Taurus_lacteus/contig_length_coverage.png)

**Figure 1B. Relationship between contig length and k-mer coverage across the g02_sf4 cluster.** 
Each point represents one contig and is
coloured by annotated sample type. Contig length showed a strong
positive Spearman correlation with k-mer coverage (ρ = 0.903, p = 2.898*
10e-7; n = 18). This association describes the dataset and does not
independently establish assembly completeness or sequence validity.

![World Map and Timeline](img/Taurus_lacteus/worldmap_timeline.png)

**Figure 1C. Geographic provenance and SRA release timeline of g02_sf4 runs.**
(A) World map showing sequencing center locations for the 16 dairy- and bovine-associated 
runs (Teagasc, Ireland, n = 13; SVA, Sweden, n = 2; University of Minnesota, USA, n = 1) 
and the BioSample sampling coordinates for the single deep-sea sediment virome (SRR25655902; 
MNR, China/NW Pacific, n = 1), as BioSample country fields were blank for most runs. 
Point color denotes annotated sample source and point size scales with the number of SRA runs. 
(B) SRA release dates (2020-2023) ordered by BioProject and shaped by sequencing instrument. 
Slight vertical jitter is applied to separate runs released on the same date.

### Papillomavirus-like sequence annotation

The representative contig SRR23881956_63032 was 4,739 nucleotides (nt)
long. BLASTX searches against the Papillomaviridae-filtered ClusteredNR
database (taxid: 151340) identified regions similar to papillomavirus
E1, E2, L1, and L2 proteins. The strongest and most extensive BLASTX
match was to E1, with 82.10% amino-acid identity and 90.48% query
coverage. Other high-scoring matches were associated with bovine
papillomavirus types 8, 25, and 43, as well as Epsilonpapillomavirus 1.

Open reading frames were predicted on both strands using NCBI ORFfinder,
with a minimum ORF length of 75 nt and ATG as the start codon [Rombel et al. 2002].
Subsequent BLASTP searches against the non-redundant protein database
identified ORF6 (604 amino acids \[aa\]) as an E1-like protein, with
82.10% identity and 100% query coverage to BPV43 E1. ORF2 (115 aa)
showed 64.41% identity and 97% query coverage to BPV43 E7. Additional
matches included an E6-like protein (ORF9; 90.23% identity and 99%
coverage) and a partial L2-like protein (ORF14; 79.43% identity and 100%
coverage). Across the wider cluster, additional predicted ORFs were
annotated as E1, E2, E4, E5, E6, E7, L1, and L2, with many matches
associated with BPV8. Several bacterial protein matches were also
detected, but their E-values were greater than 0.01 and their alignments
were generally short, making these annotations less convincing.

![Predicted ORF organization of the representative contig](img/Taurus_lacteus/genome_map.png)

**Figure 2. Predicted ORF organization of representative contig SRR23881956_63032.** 
The 4,739-nt contig is shown as a linear nucleotide
coordinate axis, with predicted ORFs arranged by reading frame. Arrow
direction indicates coding strand, and arrow colour indicates the BLASTP
annotation category. Labels identify predicted ORFs and protein lengths
in amino acids; an asterisk indicates an ORF flagged as partial or
incomplete. The annotations are similarity-based predictions and do not
establish that the contig represents a complete papillomavirus genome.

### Evolutionary relationship of the candidate E1/L2 protein

Candidate E1 and L2 amino-acid sequences from contig SRR23881956_63032 were
aligned separately with reference bovine papillomavirus sequences (BPV1,
BPV2, BPV8, BPV25, and BPV43) using MAFFT via the DDBJ alignment server
[Katoh et al. 2013]. Maximum-likelihood consensus phylogenies were inferred
independently for each alignment in IQ-TREE v2.4.0 (Linux x86_64 build,
executed under Ubuntu-26.04 in WSL on Windows) using automatic model
selection -m MFP, 1,000 ultrafast bootstrap replicates -B 1000, and
1,000 SH-aLRT replicates --alrt 1000 [Minh et al. 2020; Hoang et al. 2018].
Trees were rendered in R using `treeio` (v1.32.0) and `ggtree` (v3.16.3)
[Wang et al. 2020; Xu et al. 2021], displaying ultrafast bootstrap support
values UFboot >= 95.

In both consensus trees, the strongest supported clade is the BPV1-BPV2
pair UFboot = 100. In the E1 phylogeny, a deeper node uniting
BPV8_E1, BPV25_E1 with BPV1_E1, BPV2_E1 received UFboot = 96,
while SRR23881956_63032_E1 and BPV43_E1 remain unresolved near the
base at the >= 95 threshold. In the L2 phylogeny, only the BPV1-BPV2
clade exceeds UFboot >= 95, leaving SRR23881956_63032_L2, BPV43_L2,
and the BPV8/BPV25 placements unresolved at this cutoff. Because of the
small reference panel and single-protein scope, these trees do not by
themselves establish the taxonomic placement of the full `g02_sf4` cluster.

![Phylogenetic tree of candidate and reference papillomavirus E1 proteins](img/Taurus_lacteus/E1_phylogeny.png)

**Figure 3A. Maximum-likelihood consensus phylogeny of papillomavirus E1 proteins.**
IQ-TREE v2.4.0 consensus tree (`-m MFP -B 1000 --alrt 1000`) for `SRR23881956_63032_E1`
and reference BPV1, BPV2, BPV8, BPV25, and BPV43 E1 sequences aligned with MAFFT.
Blue node labels show `UFboot >= 95` (`100` for BPV1-BPV2; `96` uniting the
BPV8/BPV25 and BPV1/BPV2 clades); branch lengths are in substitutions per site.

![Phylogenetic tree of candidate and reference papillomavirus L2 proteins](img/Taurus_lacteus/L2_phylogeny.png)

**Figure 3B. Maximum-likelihood consensus phylogeny of papillomavirus L2 proteins.**
IQ-TREE v2.4.0 consensus tree (`-m MFP -B 1000 --alrt 1000`) for `SRR23881956_63032_L2`
and reference BPV1, BPV2, BPV8, BPV25, and BPV43 L2 sequences aligned with MAFFT.
Blue node labels show `UFboot >= 95` (`100` for BPV1-BPV2); branch lengths are in
substitutions per site.

### Additional exploratory analyses

To explore compositional similarities among the 18 contigs, normalized
frequencies of all 64 possible trinucleotides (3-mers), GC content, and
log10-transformed k-mer coverage were standardized and combined for a
two-dimensional UMAP embedding [McInnes et al. 2018]. The analysis used a 
Euclidean distance metric, a minimum distance of 0.15, six nearest neighbours, 
and a random seed of 42. Points were coloured by annotated organism and scaled by
contig length. This visualization provides an exploratory view of
sequence composition and metadata; it is not, by itself, evidence of
shared biological function or evolutionary relatedness.

![UMAP of g02_sf4 contigs](img/Taurus_lacteus/contig_umap.png)

**Figure 4. UMAP visualization of g02_sf4 contigs.** The embedding was
calculated from standardized 3-mer frequencies, GC content, and
log10-transformed k-mer coverage. Points are coloured by annotated
organism and sized by log10 contig length. UMAP parameters were
Euclidean distance, *n* neighbours = 6, minimum distance = 0.15, and
random seed = 42. The plot is exploratory and should be interpreted as a
visualization of the selected input features rather than a phylogenetic
reconstruction.

AlphaFold3 was used to predict structures for the candidate E1 (ORF6)
and E7 (ORF2) proteins from SRR23881956_63032 and their corresponding
BPV43 reference proteins [Abramson et al. 2024]. Predicted aligned error (PAE) plots
were used to assess uncertainty in residue-pair positioning, while
predicted structures were coloured by per-residue pLDDT confidence. The
candidate and reference E1 proteins showed broadly similar predicted
structural organization, with extensive higher-confidence regions and
some lower-confidence loops. In contrast, both E7 predictions contained
substantial regions of lower pLDDT confidence, and their PAE plots
indicated uncertainty in the relative positioning of parts of the
structures. The E7 comparison was therefore inconclusive. These
computational predictions do not establish experimentally determined
structures or protein function.

![AlphaFold3 structural comparisons of candidate and BPV43 E1 and E7 proteins](img/Taurus_lacteus/alphafold_comparison.png)

**Figure 5. AlphaFold3 predictions of candidate E1 and E7 proteins compared with BPV43 reference proteins.** 
Predicted structures are coloured by per-residue pLDDT confidence, 
and accompanying PAE plots show predicted uncertainty in relative residue positioning. 
The E1 predictions showed broadly similar structural organization, whereas the
E7 predictions contained substantial low-confidence regions. Structural
predictions are computational models and do not demonstrate protein
activity or function.

Since the Orf6 (E1) looks like a "polyprotein-like" two-domain hit, wit 2 alpha helix accompanied 
with intrinsically disordered region, and 2 highly ordered region. 

Structural partitioning in PyMOL separated the protein into an N-terminal intrinsically disordered/helical 
region (residues 1-150), a central globular domain (domain 2, residues 151-290), a linker helix (residues 
291-310), and a C-terminal domain (domain 4, residues 311-604). Separate Foldseek [van Kempen et al. 2023] 
searches matched domain 2 to Bos taurus papillomavirus 8 replication protein E1 (UniProt: A6XA93; 65.1% identity), 
whereas domain 4 aligned with bovine papillomavirus E1 (UniProt: Q9JGA1). Literature confirms that E1 comprises a 
sequence-specific origin-binding domain [Enemark et al., 2000] and a C-terminal AAA+ ATP-dependent helicase 
domain (EC 3.6.4.12) that unwinds viral DNA during replication [Enemark & Joshua-Tor, 2006].

## Discussion

Characterization of g02_sf4 revealed a recurring papillomavirus-like
sequence cluster across metagenomic datasets, with most detections
originating from milk-associated samples. The strong similarity of its
predicted E1 protein to BPV43 (82.10% amino-acid identity), together
with additional ORFs resembling E2, E6, E7, L1, and L2, suggests that
the cluster shares several genomic features with known papillomaviruses.
However, the representative contig is incomplete relative to typical
papillomavirus genomes, and neither the metagenomic distribution nor the
sequence similarities establish active bovine infection. Furthermore, the 
identity of E7 from contig SRR23881956_63032 needs to be further examined 
since alphafold and blastp predictions were not definitive; based on previous
studies on human papillomaviruses, the ORF2 E7 like sequence here could be a 
potential candidate for novel oncogene or having novel E7 function which 
requires further investigation [McLaughlin-Drubin et al. 2009]. Read-level 
validation and improved genome reconstruction will be needed to clarify its 
biological identity and potential host association.


## References

1.  Doorbar J, Egawa N, Griffin H, Kranjec C, Murakami I. Human
    papillomavirus molecular biology and disease association. *Reviews in Medical Virology*. 2015;25(Suppl 1):2-23.
    https://doi.org/10.1002/rmv.1822

2.  Shen JYQ, Korobeynikov A, Chikhi R, Babaian A. Petabase-scale
    Papillomavirus Discovery. *eLife*. Reviewed Preprint. 2026.
    https://doi.org/10.7554/eLife.111778.1

3.  Yap M, O'Sullivan O, O'Toole PW, Sheehan JJ, Fenelon MA, Cotter PD.
    Seasonal and geographical impact on the Irish raw milk microbiota
    correlates with chemical composition and climatic variables.
    *mSystems*. 2024;9(4):e01290-23.
    https://doi.org/10.1128/msystems.01290-23

4.  Patangia DV, Grimaud G, Linehan K, Ross RP, Stanton C. Microbiota
    and Resistome Analysis of Colostrum and Milk from Dairy Cows Treated
    with and without Dry Cow Therapies. *Antibiotics*. 2023;12(8):1315.
    https://doi.org/10.3390/antibiotics12081315

5.  Dean CJ, Peña-Mosca F, Ray T, Wehri TJ, Sharpe K, Antunes AM, et
    al. Exploring associations between the teat apex metagenome and
    *Staphylococcus aureus* intramammary infections in primiparous cows
    under organic directives. *Applied and Environmental Microbiology*.
    2024;90(4):e02234-23. https://doi.org/10.1128/aem.02234-23

6.  Rombel IT, Sykes KF, Rayner S, Johnston SA. ORF-FINDER: a vector for
    high-throughput gene identification. *Gene*. 2002;282(1-2):33-41.
    https://doi.org/10.1016/S0378-1119(01)00819-8

7.  Katoh K, Standley DM. MAFFT multiple sequence alignment software
    version 7: improvements in performance and usability. *Molecular Biology and Evolution*. 2013;30(4):772-780.
    https://doi.org/10.1093/molbev/mst010

8.  Minh BQ, Schmidt HA, Chernomor O, Schrempf D, Woodhams MD, von Haeseler A, Lanfear R. 
    IQ-TREE 2: New Models and Efficient Methods for Phylogenetic Inference in the Genomic Era.
    *Molecular Biology and Evolution*. 2020;37(5):1530-1534. https://doi.org/10.1093/molbev/msaa015

9.  Hoang DT, Chernomor O, von Haeseler A, Minh BQ, Vinh LS. UFBoot2: Improving the Ultrafast 
    Bootstrap Approximation. *Molecular Biology and Evolution*. 2018;35(2):518-522. 
    https://doi.org/10.1093/molbev/msx281
    
10. Wang LG, Lam TTY, Xu S, Dai Z, et al. treeio: an R package for phylogenetic tree input 
    and output with richly annotated and associated data. *Molecular Biology and Evolution*. 
    2020;37(2):599-603. https://doi.org/10.1093/molbev/msz240

11. Xu S, Dai Z, Guo P, Fu X, Liu S, Zhou L, et al. ggtreeExtra: Compact visualization of
    richly annotated phylogenetic data. *Molecular Biology and Evolution*. 2021;38(9):4039-4042. 
    https://doi.org/10.1093/molbev/msab166

12. Altschul SF, Gish W, Miller W, Myers EW, Lipman DJ. Basic local
    alignment search tool. *Journal of Molecular Biology*.
    1990;215(3):403-410. https://doi.org/10.1016/S0022-2836(05)80360-2

13. Abramson J, Adler J, Dunger J, et al. Accurate structure prediction
    of biomolecular interactions with AlphaFold 3. *Nature*.
    2024;630:493-500. https://doi.org/10.1038/s41586-024-07487-w

14. McInnes L, Healy J, Melville J. UMAP: Uniform Manifold Approximation
    and Projection for Dimension Reduction. 2018. arXiv:1802.03426.
    https://arxiv.org/abs/1802.03426
    
15. van Kempen M, Kim S, Tumescheit C, Mirdita M, Lee J, Gilchrist CLM, Söding J, 
    and Steinegger M. Fast and accurate protein structure search with Foldseek. 
    *Nature Biotechnology*, 2023.   

16. Enemark, E. J., Chen, G., Vaughn, D. E., Stenlund, A., & Joshua-Tor, L. (2000).
    Crystal structure of the DNA binding domain of the replication initiation protein E1
    from papillomavirus. *Molecular Cell*, 6(1), 149-158.

17. Enemark, E. J., & Joshua-Tor, L. (2006). Mechanism of DNA translocation in a
    replicative hexameric helicase. *Nature*, 442(7100), 270-275.
    
18. McLaughlin-Drubin ME, Münger K. The human papillomavirus E7 oncoprotein. *Virology*.
    2009 Feb;384(2):335-44. doi:10.1016/j.virol.2008.10.006

## Viral Short Story

``` text
The Milk Run

Somewhere in a sequencing library, among millions of fragments from milk,
skin, and other bovine-associated samples, a small sequence kept appearing.

It had no complete genome to introduce itself with, and no confirmed host
to call home. Instead, it left behind clues: fragments resembling the
replication protein E1, regulatory proteins, and pieces of the viral
capsid. One clue pointed especially strongly toward BPV43.

We called this elusive collection Taurus lacteus — the milky bull.

Its trail led mostly through milk-associated datasets, but one fragment
came from sediment, reminding us that a sequence's discovery site is not
necessarily its biological home.

For now, Taurus lacteus remains a question rather than a confirmed virus.
The next step is to follow the reads, rebuild the genome, and find out
whether these scattered clues belong to one bovine papillomavirus-like
lineage, or whether the milk run has more surprises in store.
```
