# Sculptor occultus: Novel VLE species or Something More Complex?
written by: [Andrés López Avelar]

[YouTube/Video Link to your presentation video](https://youtu.be/ozaoI0sBm6Y)

### Sculptor occultus
*Hidden sculptor´s tools*


## Abstract

Oats have enormous economic importance and are one of the most consumed cereals in the world (Krattinger et al., 2024), which is why it is important to understand which viruses can affect them. Here, we analyzed a cluster of sequences with rod-like structure that could potentially belong to a new viroid-like element (VLE) species. We analyzed these sequences' metadata, genetic hits, potential Open reading frames (ORFs), potnetial protein sequences, predicted RNA secondary structure, and alignment with other SRA contigs. The analyzed cluster contains sequences that map to both RNA and DNA data, do not seem to code for any known protein or proteins with conserved domains and they seem to have substructure that assimilate to described microRNAs. There is no evidence to suggest they are part of VLEs families, and seem to be non-coding elements in oats. Their concrete role or function remains unclear, but this project highlights the need to improve our tools to identify novel VLE, and to further conduct genomic experiments in oats.

## Results

### Sculptor Occultus Ecology Confirms These are Not Viral Elements

We analyzed a cluster (cluster 240223) of RNA sequences that could potentially belong to a new species of viroid-like elements (VLEs). This cluster contained 7 contigs, belonging to RNA sequencing studies about the gene expression in oats at different stages and in different tissues, specifically for Avena sativa (5 contigs) and Avena nuda (2 contigs). Using multiple sequence alignment (MAFFT version 7; Katoh & Standley, 2013), we first aligned the contigs and found they had similar sequences.

Using Logan (Chikhi et al. 2025) and a representative contig (contig_1), we searched for similar sequences across the SRA and identified matches all across the world, mainly in Avena sativa and in other oat species. Most of the contigs that associated to our cluster were from transcriptomic libraries (484), followed by genomic (112), metatranscriptomic (28) and viral RNA (6). Importantly, we used PebbleScout (WGS2 dataset; Shiryev & Agarwal 2024) and found that our contigs mapped to the genomes of different oat species, and with BLASTn (Altschul et al 1990; Lorenz et al. 2011) we found these contigs aligned to different parts in the Avena sativa and Avena nuda genomes. We also searched for ORF across all 7 contigs and found potential proteins. We aligned them and found 4 clusters of potential protein sequences, two of them being identical across all 7 contigs. BLASTp, Alphafold (Jumper et al., 2021) and Foldseek (Van Kempen et al 2024), however, revealed no significant matches or protein domains associated with these sequences.

Since Logan Search revealed our contigs matched 6 viral RNA libraries, we used open virome to analyze which viral families were found in these experiments and tried to align our contigs to all the respective viromes using BLAST but found no hits. 

We then created 250 negative controls and overlapping subcontigs in sliding windows for both the cluster contigs and their controls. Using RNAfold, we calculated the Minimum Free Energy (MFE) per nucleotide (nt) and found specific regions where MFE was significantly lower, compared to the controls. Using Infernal (version 1.1 Nawrocki et al, 2009) RNA structural analyses, we found that these regions were predicted to be associated to known RNA structures, particularly microRNAs.

Altogether, these analyses suggested that the cluster sequences are
A) Particular to oats
B) Found in both DNA and RNA
C) Do not code for characterized proteins
D) Cannot be classified as VLEs
E) Contain sub-regions predicted to be closely related to microRNAs

![Figure 1: Logan Map](img/Sculptor_occultus/logan_map.jpg)
Figure 1: Results from Logan Search yielded similar contigs all around the world.

### Sequence and Structural Features of Sculptor occultus

![Figure 2: Structure](img/Sculptor_occultus/FIGURE1_GENOME.jpg)
Figure 2: Structural features of Sculptor occultus. A) Whole contigs are predicted to have a long, rod-like folding structure. B) MFE values were calculated and given a z-score by comparing to negative controls. Specific areas across contigs show a significantly lower MFE, revealing regions with higher stability. The structures at these stable regions were predicted in windows of 300 nt, at positions 400-700 (C) and 1050-1350 (D). Infernal (version 1.1 Nawrocki et al, 2009) shows that these regions match multiple microRNAs (E)


![Figure 3: Sequence](img/Sculptor_occultus/FIGURE2_GENOME.jpg)
Figure 3: Sequence of Sculptor occultus predicted seemingly insignifcant proteins. A) Representative shematic of predicted structure and open reading frames in one of the sequences that compose Sculptor occultus. Image adapted from Assinibone.io. Doing protein sequence alignment across contigs, we identified 4 clusters of potential proteins, including two completely conserved (B, C). Alphafold predicted low-confidence structures (D and E) that did not align to any exisiting proteins or domains in either sequence (BLASTp) nor structure (FoldSeek).


## Discussion

1.- These analyses disproof the initial hypothesis that these sequences belong to a new species of VLE in oats, since they are found in genomic databases and do not code for proteins required for viral replication (e.g. RdRp)
2.- Interestingly, there seem to be microRNAs structures in these sequences. The cluster could be composed on non-coding DNA that results in microRNA structures. If confirmed, their importance and concrete role should be explored.
3.- These sequences were found to map to more than one chromosome of the Avena sativa and the Avena nuda genomes. Given that oats have complex genomes that underwent more than one whole genome duplication (Kamal et al., 2022), these sequences could be uncharacterized non-coding genomic regions, but this idea requires further evidence.

## References

1. E. P. Nawrocki and S. R. Eddy, Infernal 1.1: 100-fold faster RNA homology searches, Bioinformatics 29:2933-2935 (2013).

2. Camacho, C., Coulouris, G., Avagyan, V., Ma, N., Papadopoulos, J., Bealer, K., & Madden, T. L. (2009). BLAST+: architecture and applications. BMC Bioinformatics, 10, 421.

3. Altschul, S. F., Gish, W., Miller, W., Myers, E. W., & Lipman, D. J. (1990). Basic local alignment search tool. Journal of Molecular Biology, 215(3), 403–410. 

4. Ronny Lorenz, Stephan H. Bernhart, Christian Höner zu Siederdissen, Hakim Tafer, Christoph Flamm, Peter F. Stadler, and Ivo L. Hofacker. ViennaRNA package 2.0. Algorithms for Molecular Biology, 6(1):26, 2011. https://doi.org/10.1186/1748-7188-6-26.

5. Chikhi, R., Lemane, T., Loll-Krippleber, R., Montoliu-Nerin, M., Raffestin, B., Camargo, A. P., Miller, C. J., Fiamenghi, M. B., Agustinho, D. P., Majidian, S., Autric, G., Hugues, M., Lee, J., Faure, R., Curry, K. D., Moura de Sousa, J. A., Rocha, E. P. C., Koslicki, D., Medvedev, P., Gupta, P., … Babaian, A. (2025). Logan: Planetary-Scale Genome Assembly Surveys Life's Diversity. bioRxiv : the preprint server for biology, 2024.07.30.605881. https://doi.org/10.1101/2024.07.30.605881.

6. Shiryev, S. A., & Agarwala, R. (2024). Indexing and searching petabase-scale nucleotide resources. Nature methods, 21(6), 994–1002. https://doi.org/10.1038/s41592-024-02280-z.

7. Katoh, K. & Standley, D. M. (2013). MAFFT multiple sequence alignment software version 7: improvements in performance and usability. Molecular Biology and Evolution, 30(4), 772–780. https://doi.org/10.1093/molbev/mst010.

8.Kamal, N., Tsardakas Renhuldt, N., Bentzer, J. et al. The mosaic oat genome gives insights into a uniquely healthy cereal crop. Nature 606, 113–119 (2022). https://doi.org/10.1038/s41586-022-04732-y.

9. Jumper, J., Evans, R., Pritzel, A. et al. Highly accurate protein structure prediction with AlphaFold. Nature 596, 583–589 (2021). https://doi.org/10.1038/s41586-021-03819-2.

10. van Kempen, M., Kim, S.S., Tumescheit, C. et al. Fast and accurate protein structure search with Foldseek. Nat Biotechnol 42, 243–246 (2024). https://doi.org/10.1038/s41587-023-01773-0.

11. Krattinger, S.G., Keller, B. Oat genome — sequence of a superfood. Nat. Plants 8, 602–603 (2022). https://doi.org/10.1038/s41477-022-01169-z.

# Viral Short Story

```
Genre: 1950s retrofuturism infomercial

Meet Francis. As you know, he was working in the lab 5 months ago and did not notice that he lost a drop of sample. You, watching at home, should know that this was a horrendous mistake. That drop contained the most important element of his project: RNA from a potential new virus. It took him months before he could get that same information. Poor Francis. Luckily, you are not Francis, and you can get this sequence sent to your home for just 1.99! Now, you might be asking what is interesting about this sequence. Well, it was recently predicted to have multiple *potential ORF*, and, inside those, it may contain something significant! If it was not interesting enough, its sequence is also predicted to have a *rod-like structure*. Although there is *no signficant CG content signature*, this sequence can be yours to characterize! Would you like to know if it really is a new species of viroid-like element? Well, ladies and gentlemen listening from home, wait no more and order your sequence today!

```
