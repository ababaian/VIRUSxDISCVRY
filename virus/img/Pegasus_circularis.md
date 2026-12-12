# Pegasus circularis: a Drosophila-associated Obelisk

**Malak Elsayed — MGY441, University of Toronto**

## Discovery and identity

*Pegasus circularis* is a proposed project name for an 874-nt putative circular RNA element (index contig `SRR1197412_13515`, cluster 19430). BLASTn against Obelisk reference sequences returned an exact match to `Obelisk_Ob001926_S000001_N000041` (100% identity and coverage, bit score 1577, reported E-value 0.0). This is a characterization of a previously identified sequence family, not a claim of a formally named new species.

## Digital ecology

The index sample [SRR1197412](https://www.ncbi.nlm.nih.gov/sra/SRR1197412) is a third-instar *Drosophila melanogaster* larval gut RNA-seq sample from [PRJNA75285](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA75285). The cluster comprises 77 runs, 45 BioSamples and 14 BioProjects. Of these runs, 71 are fly-associated (68 *D. melanogaster* and one each of *D. simulans*, *D. sechellia* and *D. pseudoobscura*); six are environmental. After excluding the dominant project, 16 of 22 runs remain fly-associated. These are sampling associations, not evidence of the actual cellular host or prevalence.

## Genome and coding potential

The reference has 48.40% GC content; 71 of 77 contigs are exactly 874 nt long. NCBI ORFfinder (standard genetic code, ATG starts, minimum 75 nt, nested ORFs retained) identified six conventional ORFs. The longest, ORF6, spans positions 617–150 on the reverse strand and encodes 155 amino acids excluding the stop codon.

![Circular genome organization](img/Pegasus_circularis/genome.png)

**Figure 1.** Predicted genome organization, including the junction-spanning translated region.

### Reference nucleotide sequence (DNA alphabet)

```fasta
>SRR1197412_13515
CCCTCCTGAGATGTCCAGCCCAAAGGGTTGGTGATTCAAGAGGTGACTAGTCGAATAGAGAATTATTTCGACAAAGGCCAAGGGGCTCAGGGATTCCAAACAATGTTGTGGTCAACAACATTGTCGCAATCCTTGAGCACCCTCAGCACCTATCGATTTATTCTCATTCCGTCAAGTCTCTCTTCGGTCACTCCCCACGGAGAGTGCATCGAAAGTAGAGGTGGTTTAAGAATGAGTCTCGAGGGATTGTCAACGACCTTCCCTGCGACGTCTCTCCAGTCAGGCGATCCGTCTCGAGCTTTGTCACGATAGGTTCCTTGGTCCCGGTAGCCTACGCCTACAAACCTTTTGGGTGGTAGACGTTGTTGCTTCCGGGTGGGTGTTCTCCAACCCACCAGCTTGATCCATTCTTTGGACTTAAGCCAACCATAGATCCTTCTAGAATGAGTAGGAAGAGAATAACCGTTTTTCCTCTGTAGCTCAACTGTTGAGTTAAACCACACTGGCGGACATTCACTGCCGGTCTTTAAGAAACCTTGTACGATTGACCAACGTACTCGGCGATCTAAAGTCCAGAAGGTTGGATCTTTCAGTGTGCCTACCTTATCAGCAAGCATCACGAAAAGACAGTGTTCCCTCTGATCCCATTTCCGGAAAGTTCTAAGGACAGTTAAGTTCCAAAGGAAGTTCTCGCAAGTGGACGGTGAAATCCACTTCGGTAGTTCCAATGTCTTCGACCTCCATAAGGGTTGTAGGTTGGAAGCTTCCGGGCCATTGAACTTTGTCTGACAAAAGCTCGGGCTACGGATTCTGTCCAGCGAGTTTCGTCGATAGGATAAGGAGTTTTGATGTTCCAACGGAACTCTCCTTTCCA
```

### Predicted ORF6 protein

```fasta
>Pegasus_circularis_ORF6
MLADKVGTLKDPTFWTLDRRVRWSIVQGFLKTGSECPPVWFNSTVELQRKNGYSLPTHSRRIYGWLKSKEWIKLVGWRTP
TRKQQRLPPKRFVGVGYRDQGTYRDKARDGSPDWRDVAGKVVDNPSRLILKPPLLSMHSPWGVTEERLDGMRINR
```

## RNA structure and protein annotation

Circular RNAfold prediction yielded an elongated rod-like structure with 299 base pairs and a minimum free energy of −326.70 kcal/mol. The G749U mutant retained a predominantly rod-like structure with a predicted energy of −330.70 kcal/mol. These are computational predictions, not experimental stability measurements.

![Predicted RNA structure](img/Pegasus_circularis/rnafold.png)

**Figure 2.** Minimum free energy RNA secondary structure.

Initial BLASTp and Foldseek searches did not provide convincing functional annotations. AlphaFold3 predicted ORF6 with low global confidence (pTM 0.21). Three Oblin-1 HMM profiles yielded significant matches to ORF6 (E-values 7e-12, 1.2e-17 and 9e-18). The strongest match covers residues 48–120. These partial matches support an Oblin-1-like annotation but do not establish protein function or expression.

## Comparative genomics

Accounting for circularity revealed a 256-aa stop-to-stop translated region containing the conventional 155-aa ORF. Exact translated matches occurred in 49/77 contigs for the extended region and 50/77 for ORF6. The upstream region has no demonstrated initiation mechanism. Among the analyzed codon differences, 93 were synonymous and 36 nonsynonymous (72.1% synonymous); this is not a dN/dS estimate.

![Conservation of alternative translated regions](img/Pegasus_circularis/conservation.png)

**Figure 3.** Exact translated-sequence matches across the cluster.

![ORF6 nucleotide tree](img/Pegasus_circularis/tree.png)

**Figure 4.** Exploratory neighbour-joining tree of ORF6 nucleotide alignments; no bootstrap support was estimated.

## Reproducing the analysis

Extract cluster 19430 from the supplied MGY441 cluster table and join its SRA run accessions to the supplied metadata in R:

```r
clusters <- read.csv("data/26seq_clusters.csv")
sra <- read.csv("data/26seq_sraRunInfo.csv")
my_cluster <- subset(clusters, Protein_Cluster30_id == 19430)
my_metadata <- subset(sra, acc %in% my_cluster$SRA.Run)
sort(table(my_cluster$Organism), decreasing = TRUE)
```

Save the reference FASTA above as `sequence1.fa` and fold using ViennaRNA:

```bash
RNAfold -p -d2 --noLP --circ < sequence1.fa > sequence1.out
```

Search the reference against Obelisk nucleotide sequences using BLASTn and the predicted protein against Oblin-1 reference HMM profiles using HMMER with `--max`. The original course dataset and reference profile files are not redistributed in this summary.

## Open questions

The combination of an exact Obelisk nucleotide match, rod-like RNA folding and Oblin-1 profile homology supports classification within the Ob001926 family. Physical circularity, replication, protein expression and the true host remain experimentally unresolved.

## References

- Brown et al. (2014). Diversity and dynamics of the Drosophila transcriptome. https://doi.org/10.1038/nature12962
- Zheludev et al. (2024). Viroid-like colonists of human microbiomes. https://doi.org/10.1016/j.cell.2024.09.033
- Altschul et al. (1997). Gapped BLAST and PSI-BLAST. https://doi.org/10.1093/nar/25.17.3389
- Lorenz et al. (2011). ViennaRNA Package 2.0. https://doi.org/10.1186/1748-7188-6-26
- Abramson et al. (2024). AlphaFold 3. https://doi.org/10.1038/s41586-024-07487-w
- van Kempen et al. (2024). Foldseek. https://doi.org/10.1038/s41587-023-01773-0
- NCBI ORFfinder: https://www.ncbi.nlm.nih.gov/orffinder/

## Acknowledgements

MGY441 course resources and public sequence databases supported this project. ChatGPT assisted with drafting and formatting this Markdown summary from the original project report.
