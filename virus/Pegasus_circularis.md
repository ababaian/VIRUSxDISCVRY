# Pegasus circularis: a Drosophila-associated Obelisk

**Malak Elsayed — MGY441, University of Toronto**


[Watch the presentation: The Hunt for Omega — Pegasus circularis](https://drive.google.com/file/d/1vbvTWbRjwZoG8Q5T9VEFMf9pVEznw7YB/view?usp=sharing)


## Abstract

Obelisks are recently described viroid-like RNA elements whose biological functions, replication mechanisms and host associations remain poorly understood [Zheludev et al. 2024]. In this study, I characterized an 874-nucleotide putative circular RNA element, named *Pegasus circularis* for this project, initially identified in a Drosophila melanogaster larval gut RNA-sequencing sample. Digital ecology analysis identified 77 associated sequencing runs across 14 BioProjects, with a strong association with Drosophila samples. Nucleotide similarity searches revealed an exact match to the previously identified Ob001926 Obelisk family. RNA secondary structure prediction produced an elongated rod-like structure with a minimum free energy of −326.70 kcal/mol. Open reading frame prediction and protein profile searches identified a putative Oblin-1-like protein. Comparative sequence analysis further revealed conservation of both conventional and extended translated regions. Together, these findings support the classification of Pegasus circularis as a Drosophila-associated Obelisk, although its cellular host, replication mechanism and protein expression remain unresolved.

## Results

### Discovery and identity

*Pegasus circularis* is a proposed project name for an 874-nt putative circular RNA element (index contig `SRR1197412_13515`, cluster 19430). Obelisks represent a recently described group of viroid-like RNA elements with distinct structural and coding characteristics [Zheludev et al. 2024]. BLASTn [Altschul et al. 1997] against Obelisk reference sequences returned an exact match to `Obelisk_Ob001926_S000001_N000041` (100% identity and coverage, bit score 1577, reported E-value 0.0). This is a characterization of a previously identified sequence family, not a claim of a formally named new species.

### Digital ecology

The index sample [SRR1197412](https://www.ncbi.nlm.nih.gov/sra/SRR1197412) is a third-instar *Drosophila melanogaster* larval gut RNA-seq sample from the BDGP modENCODE transcriptome sequencing project [PRJNA75285](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA75285) [NCBI 2011].
The cluster comprises 77 runs, 45 BioSamples and 14 BioProjects. Of these runs, 71 are fly-associated (68 *D. melanogaster* and one each of *D. simulans*, *D. sechellia* and *D. pseudoobscura*); six are environmental. After excluding the dominant project, 16 of 22 runs remain fly-associated. These are sampling associations, not evidence of the actual cellular host or prevalence.

### Genome and coding potential

The reference has 48.40% GC content; 71 of 77 contigs are exactly 874 nt long. NCBI ORFfinder [NCBI n.d.] was used with the standard genetic code, ATG start codons, a minimum ORF length of 75 nt and nested ORFs retained. Six conventional ORFs were identified. The longest, ORF6, spans positions 617–150 on the reverse strand and encodes 155 amino acids excluding the stop codon.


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

### RNA structure and protein annotation

Circular RNA secondary structure prediction was performed using RNAfold from the ViennaRNA package [Lorenz et al. 2011]. The predicted structure was elongated and rod-like, with 299 base pairs and a minimum free energy of −326.70 kcal/mol. The G749U mutant retained a predominantly rod-like structure with a predicted energy of −330.70 kcal/mol. These are computational predictions, not experimental stability measurements.

![Predicted RNA secondary structure](img/Pegasus_circularis/rnafold.png)

**Figure 2.** Minimum free energy RNA secondary structure.

Initial BLASTp [Altschul et al. 1997] and Foldseek [van Kempen et al. 2024] searches did not provide convincing functional annotations. AlphaFold3 [Abramson et al. 2024] predicted ORF6 with low global confidence (pTM 0.21). Given the previously described Oblin proteins associated with Obelisks [Zheludev et al. 2024], additional protein profile searches were performed using HMMER [Eddy 2011]. Three Oblin-1 HMM profiles yielded significant matches to ORF6 (E-values 7e-12, 1.2e-17 and 9e-18). The strongest match covers residues 48–120. These partial matches support an Oblin-1-like annotation but do not establish protein function or expression.


### Comparative genomics

Accounting for circularity revealed a 256-aa stop-to-stop translated region containing the conventional 155-aa ORF. Exact translated matches occurred in 49/77 contigs for the extended region and 50/77 for ORF6. The upstream region has no demonstrated initiation mechanism. Among the analyzed codon differences, 93 were synonymous and 36 nonsynonymous (72.1% synonymous); this is not a dN/dS estimate.

![Conservation of alternative translated regions](img/Pegasus_circularis/conservation.png)

**Figure 3.** Exact translated-sequence matches across the cluster.

![ORF6 nucleotide tree](img/Pegasus_circularis/tree.png)

**Figure 4.** Exploratory phylogenetic tree constructed from ORF6 nucleotide alignments using the neighbour-joining method [Saitou and Nei 1987]. No bootstrap support was estimated.


### Reproducing the analysis

Extract cluster 19430 from the supplied MGY441 cluster table and join its SRA run accessions to the supplied metadata in R:

```r
clusters <- read.csv("data/26seq_clusters.csv")
sra <- read.csv("data/26seq_sraRunInfo.csv")

my_cluster <- subset(
  clusters,
  Protein_Cluster30_id == 19430
)

my_metadata <- subset(
  sra,
  acc %in% my_cluster$SRA.Run
)

sort(table(my_cluster$Organism), decreasing = TRUE)
```


Save the reference FASTA above as `sequence1.fa` and fold using ViennaRNA:

```bash
RNAfold -p -d2 --noLP --circ < sequence1.fa > sequence1.out
```


Search the reference against Obelisk nucleotide sequences using BLASTn and the predicted protein against Oblin-1 reference HMM profiles using HMMER with `--max`. The original course dataset and reference profile files are not redistributed in this summary.

## Discussion

The results of this investigation support the identification of *Pegasus circularis* as a member of the previously described Ob001926 Obelisk family. Although the sequence was initially investigated as an unknown RNA element, the exact nucleotide match to an existing Obelisk reference provided strong evidence for its identity. The predicted rod-like RNA secondary structure and significant Oblin-1 profile matches are consistent with characteristics previously described for Obelisks [Zheludev et al. 2024].


One of the most interesting findings was the association between Pegasus circularis and Drosophila samples. This association remained apparent even after excluding the largest BioProject, suggesting that the observed distribution was not entirely driven by a single sequencing study. However, the presence of the sequence in environmental samples and the possibility of microbial associations within the fly gut make it difficult to determine its true cellular host. Detection in a Drosophila sample does not necessarily mean that the element replicates within Drosophila cells.

The conservation of ORF6 and the extended translated region raises questions about the coding potential of this RNA element. The greater proportion of synonymous substitutions is consistent with possible selective constraints on the encoded protein, although additional evolutionary analyses would be required to establish this. Similarly, the significant Oblin-1 profile matches support a putative protein annotation but do not establish its biological function.

Several limitations remain. RNA folding and protein structure predictions are computational, physical circularity has not been experimentally confirmed, and the exploratory phylogenetic tree lacks bootstrap support. Future investigations could focus on experimentally confirming circularity, identifying the cellular host, determining whether Oblin-1 is expressed and investigating how the RNA element replicates.

Overall, this project demonstrates how digital ecology, sequence similarity searches, structural predictions and comparative genomics can be combined to characterize an initially unknown RNA element. Rather than establishing a new species, Pegasus circularis provides an opportunity to investigate the ecology and coding potential of an existing Obelisk family.


## References

- Abramson et al. (2024). Accurate structure prediction of biomolecular interactions with AlphaFold 3. Nature, 630, 493–500. https://doi.org/10.1038/s41586-024-07487-w

- Altschul et al. (1997). Gapped BLAST and PSI-BLAST: a new generation of protein database search programs. Nucleic Acids Research, 25(17), 3389–3402. https://doi.org/10.1093/nar/25.17.3389

- Eddy, S. R. (2011). Accelerated profile HMM searches. PLOS Computational Biology, 7(10), e1002195. https://doi.org/10.1371/journal.pcbi.1002195

- Lorenz et al. (2011). ViennaRNA Package 2.0. Algorithms for Molecular Biology, 6, 26. https://doi.org/10.1186/1748-7188-6-26

- NCBI (2011). BDGP modENCODE D. melanogaster Transcriptome Sequencing. BioProject PRJNA75285. https://www.ncbi.nlm.nih.gov/bioproject/PRJNA75285

- NCBI (n.d.). Open Reading Frame Finder (ORFfinder). National Center for Biotechnology Information. https://www.ncbi.nlm.nih.gov/orffinder/

- Saitou, N., and Nei, M. (1987). The neighbor-joining method: a new method for reconstructing phylogenetic trees. Molecular Biology and Evolution, 4(4), 406–425. https://doi.org/10.1093/oxfordjournals.molbev.a040454

- van Kempen et al. (2024). Fast and accurate protein structure search with Foldseek. Nature Biotechnology, 42, 243–246. https://doi.org/10.1038/s41587-023-01773-0

- Zheludev et al. (2024). Viroid-like colonists of human microbiomes. Cell, 187, 6521–6536.e18. https://doi.org/10.1016/j.cell.2024.09.033


## Acknowledgements

MGY441 course resources and public sequence databases supported this project. ChatGPT assisted with drafting and formatting this Markdown summary from the original project report.
# Viral Short Story

```plaintext
The Hunt for Omega

Hidden among thousands of RNA sequences from a tiny fruit fly
was a mysterious sequence only 874 nucleotides long.

At first, Pegasus circularis had no identity. Its unusual
structure and hidden coding regions offered clues, but each
new discovery seemed to raise another question.

The first clue came from its surroundings: fruit flies,
larval guts and distant environmental samples. The second
came from its RNA, which folded into an elongated rod.

After searching through sequence databases and protein
profiles, the mystery finally began to unfold. Pegasus
belonged to a family of unusual RNA elements known as Obelisks.

But the treasure hunt was not over. Who was its true host?
What did its protein do? How did it replicate?

Finding its identity was only the beginning.
```
