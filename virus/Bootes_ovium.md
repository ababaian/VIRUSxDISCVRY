# A sheep in wolf's clothing: a virus-like 216-nucleotide contig from ram sperm maps to an intron of the sheep *RERE* gene
written by: Jihyuk Yoon

[Video presentation: Dr. *Bootes ovium* at the Ruminant Hospital](https://youtu.be/tEB941aXaG4)

### *Bootes ovium*
*Bootes is the constellation of the Herdsman, and ovium means "of sheep," linking the constellation to the animal whose genome contains the sequence. I use this binomial only as a provisional course name for element `SRR14689553_1879`, because my results point to a sheep sequence and not to a virus.*

## Abstract

RNA sequencing can uncover unfamiliar genetic elements, but it also captures sequences produced by the organism being studied. Some virus-like RNAs, including obelisks, have predicted rod-like folds and contain open reading frames. A 216-nucleotide circular contig assembled from ram sperm RNA had both features. Its cluster contained 92 contigs (the index and 91 relatives) from 44 BioProjects, predominantly from sheep, goat and cattle samples. I asked whether these observations supported a virus-like element or whether the sheep genome could account for the sequence. Here I show that all 216 nucleotides of `SRR14689553_1879` mapped to two adjacent regions within an intron of the sheep *RERE* gene on chromosome 12, with 100% identity across 124 nucleotides and 99% across the remaining 92. Of the 91 other contigs, 65 preserved the exact predicted 25-amino-acid peptide and another 15 differed by one amino acid. However, median nucleotide identity was 100% inside the open reading frame and 99.28% outside it, so conservation alone offers little evidence that the peptide is functional. The host-genome origin is a high-confidence conclusion; circularity of the RNA is low-confidence, and peptide function is inconclusive. For this cluster, a search of the host genome settled a question that the fold and the open reading frame could not.

## Results

### Index sample: purified ram sperm

The index contig came from purified sperm of a domestic Manchega ram in a study of seasonal differences in the sheep sperm transcriptome. The sample belonged to the October 2016 group. The course metadata link run `SRR14689553` to BioSample `SAMN19365619` and BioProject `PRJNA733107`. The study generated stranded RNA-seq data on an Illumina HiSeq 2000 [1]. The assigned contig came from a Logan assembly of reads deposited in the Sequence Read Archive [2, 3].

### Distribution across ruminant samples

I selected protein cluster 16203 and counted distinct runs and BioProjects. Its 92 contigs came from 92 runs across 44 BioProjects. Sheep accounted for 65 runs from 24 projects. Related sequences also appeared in goat (15 runs), cattle (10), yak (1), and one mixed sample. Sheep lung run `SRR9695020` (`PRJNA554909`) placed a relative in a second tissue and study. Obelisks were first described from human gut and oral microbiome data [10], so a cluster from ruminant samples is outside that expected niche.

![Figure 1. Number of SRA runs by sample organism in cluster 16203](img/Bootes_ovium/fig1_organisms.png)

**Figure 1.** Number of SRA runs by sample organism in cluster 16203. Each of the 92 runs is counted once.

### Sequencing context

I matched run accessions to the course SRA table. 89 runs used RNA-seq, one miRNA-seq, one ncRNA-seq, and one whole-genome sequencing, so the cluster is not limited to RNA libraries. The runs share a ruminant host, not a tissue or study. My hypothesis was that the contig is a host sequence, which predicts a match in the sheep genome. Confidence is moderate, because the counts depend on which samples are in the SRA.

### The element: sequence, ORF and conservation

The 216 nt contig, in the order stored in the course cluster table:

```
>SRR14689553_1879 Bootes ovium, 216 nt, Logan assembly of SRR14689553
TGGCATATTGTGGAAACAGAAGTAAGGCAGGTGGGTGCTGAGAGACAGCGAGGGGTGGCCCACTCAAGGC
GGGCACGGGGACCAGCCCTCGACGCCTGCGGAGCAGGCTGCCCTCCCGACTCACGCAGACGCCTGGCCCC
TGGCCTAACCGACTGGGTCCCCCACCCTACCCCTGGTCCAGACCTGCCGTGACGGGGGACCGGGACCCAG
ACGGGT
```

The one candidate open reading frame (ORF) lies on the minus strand. It runs from nt 6 to 1, then from nt 216 to 145:

```
>SRR14689553_1879_ORF minus strand, nt 6-1 then 216-145, 78 nt including the TAG stop
ATGCCAACCCGTCTGGGTCCCGGTCCCCCGTCACGGCAGGTCTGGACCAGGGGTAGGGTGGGGGACCCAG
TCGGTTAG

>SRR14689553_1879_peptide 25 aa
MPTRLGPGPPSRQVWTRGRVGDPVG
```

![Figure 2A. The candidate ORF on the 216 nt contig](img/Bootes_ovium/fig2a_orf.png)

**Figure 2A.** The candidate open reading frame (ORF) on the 216 nt contig `SRR14689553_1879`. The blue arrows show the one candidate ORF on the minus strand. Read from nt 6 to 1, then from nt 216 to 145. The ORF is complete: it runs from an ATG start (nt 6-4) to an in-frame TAG stop (nt 147-145) and encodes 25 amino acids (aa). The bottom axis gives nucleotide positions and the ticks under the arrows give amino-acid positions. The dashed lines mark the ends of the displayed sequence.

![Figure 2B. Conservation of the predicted 25-aa peptide](img/Bootes_ovium/fig2b_peptide_conservation.png)

**Figure 2B.** Conservation of the predicted 25-aa peptide in the 91 other contigs of cluster 16203. Bars show the number of contigs with identical ORF DNA (47), changed ORF DNA but the identical peptide (18), one amino-acid change with the start and stop codons kept (15), or none of these (11).

### Features and observations

Unless stated otherwise, coordinates refer to the original 216 nt sequence in the order shown above.

| Feature investigated | How I checked it | Observation for `SRR14689553_1879` |
|---|---|---|
| Sequence length | In R, I counted the bases with `length(dna)` and compared the result with the `Length` column in the course table. | Both gave 216 nt. |
| Base composition and GC content | In R, I split the sequence into individual bases with `strsplit()` and counted them with `table()`. I divided the number of G and C bases by 216. For the regional check, I counted G and C in positions 1-72, 73-144, and 145-216. | A = 41, C = 73, G = 75, T = 27, with no ambiguous bases. Overall GC content was 148/216 (68.5%). The three windows had 42, 55, and 51 G/C bases, respectively. |
| Assembly k-mer coverage | I read `Kmer_Coverage` from the assigned contig's row in the course table. | The reported k-mer coverage was 526.317. |
| Predicted RNA fold and energy | I replaced T with U in one copy of the 216 nt sequence, pasted it into the RNA folding form, and selected circular. [UNAFold mfold RNA folding form](https://www.unafold.org/mfold/applications/rna-folding-form.php) [4] | The displayed fold was mostly rod-like, with one short side branch and a predicted ΔG of -98.23 kcal/mol under the circular model. |
| Candidate open reading frame (ORF) | I submitted two consecutive copies of the DNA sequence (432 nt) so the search could read across the boundary between positions 216 and 1. I used a minimum ORF length of 30 nt, genetic code 1 (Standard), and ATG only. I left From/To blank and Ignore nested ORFs unchecked. I then extracted and translated the corresponding region in R. [NCBI ORFfinder](https://www.ncbi.nlm.nih.gov/orffinder/) [5] | One candidate was recorded. On the minus strand it runs from nt 6 to 1, then from 216 to 145. It spans 78 nt from ATG through the in-frame TAG stop and predicts a 25-aa peptide, `MPTRLGPGPPSRQVWTRGRVGDPVG`. The ORF is complete, with a start and a stop codon. Bases 216 and 1 are adjacent in the sheep genome (see the sheep alignment row), so the ORF is uninterrupted in the linear genome and does not need a circular molecule. |
| Nucleotide database similarity | I searched the 216 nt contig with NCBI BLASTn against `core_nt` (request `GM180H0G016`). [6] | One hit matched 25/25 bases at 100% identity, covering approximately 12% of the query, with an E-value of 2.14. `core_nt` leaves out most eukaryotic chromosome sequences [12], so this weak hit does not show that the sequence is missing from the sheep genome. |
| Protein database similarity | I searched the contig with NCBI BLASTx against ClusteredNR and recorded the alignment from request `GT2GBN57014`. [NCBI BLASTx](https://blast.ncbi.nlm.nih.gov/Blast.cgi?PAGE=Translations&PROGRAM=blastx) [6] | Query nt 215 to 126, in frame -2, aligned to residues 1145-1174 of a hypothetical wild yak protein (`MXQ81841.1`). The hit had 24/30 identical residues (80%), 0 gaps, and an E-value of 3e-5. It covered 90/216 nt (about 42%) and fell in a different reading frame from the candidate ORF. |
| RNA-family similarity | I submitted one copy of the original 216 nt sequence with T retained and checked the family and secondary-structure results. [Rfam search record](https://rfam.org/search?jobid=6024b3c3-0178-4bf0-903c-212006858755) [7] | Rfam reported no family assignment and no secondary-structure template match. |
| Exact nucleotide conservation of the ORF | In R, I doubled each of the 91 related contigs and searched both orientations for the exact 78 nt ORF, including its stop codon. Doubling let the search span the end-to-start boundary. | 47/91 relatives contained the identical 78 nt ORF sequence. |
| Exact predicted peptide despite nucleotide differences | For relatives without an exact nucleotide match, I translated the doubled sequences in all three reading frames on both strands and searched for the same 25-aa peptide followed by a stop codon. | Another 18/91 had an exact predicted peptide match, bringing the total to 65/91. |
| Single amino-acid substitutions | I checked the same translations for matches with exactly one amino-acid difference that retained the initial methionine and the stop immediately after residue 25. | Another 15/91 matched 24/25 amino acids and retained the initial methionine and terminal stop. |
| Overall conservation of the predicted peptide | I combined the exact peptide matches and the matches with one amino-acid substitution. | 80/91 relatives (87.9%) met one of these criteria. |
| Nucleotide identity inside and outside the ORF | In R, I tried every circular starting position on both strands of each relative and kept the highest-scoring gapped alignment to the index contig. I calculated nucleotide identity separately for the 78 nt ORF and the other 138 nt. | Median nucleotide identity was 100% inside the ORF and 99.28% outside it. |
| Within-relative difference in nucleotide identity | For each relative, I subtracted the identity outside the ORF from the identity inside it. I calculated the median of those differences and counted how often each region had higher identity. | ORF identity was higher in 55/91 relatives, equal in 18/91, and lower in 18/91. The median paired difference was +0.17 percentage points. |
| Sheep genome alignment and candidate junction | I aligned the original 216 nt contig to the sheep reference genome (ARS-UI_Ramb_v3.0) using UCSC BLAT and compared the coordinates and strand of the two hits. [8] | Two adjacent minus-strand hits on chromosome 12 covered all 216 nt. Query bases 1-124 aligned at 100% identity and bases 125-216 at 99.0% reported identity. Read 5' to 3' along the minus strand, the blocks run in the order 125-216 followed by 1-124. This places query bases 124 and 125 at opposite ends of the genomic interval and bases 216 and 1 next to each other, making 124/125 the candidate circular junction. The alignment alone does not show that the RNA is circular. |
| Gene context of the sheep hit | I opened the BLAT interval in the UCSC Genome Browser and examined the exon boxes in the NCBI RefSeq track. [Sheep genomic interval](https://genome.ucsc.edu/cgi-bin/hgTracks?db=GCF_016772045.2&position=chr12%3A44395967-44396182) [9] | The interval chr12:44,395,967-44,396,182 lies between exon boxes in the displayed sheep *RERE* transcripts, supporting an intronic origin. |
| Repeat context of the sheep hit | I inspected the UCSC RepeatMasker track across chr12:44,390,562-44,401,721 (11,160 bp), compared the repeat positions with the 216 nt BLAT interval, and opened both L2a annotations to check their family and orientation. [Sheep genomic window](https://genome.ucsc.edu/cgi-bin/hgTracks?db=GCF_016772045.2&position=chr12%3A44390562-44401721) | No annotated repeat overlapped the contig. The closest annotation was a `(CGAGAG)n` simple repeat immediately to its left. The window also contained `(CCAG)n`, `(ACAC)n`, and `(CCAGCA)n` simple repeats and a G-rich region. Two L2a fragments (`LINE/L2`) lay about 5.3 kb to the left (+ strand) and 1.5 kb to the right (- strand). No endogenous retrovirus or long terminal repeat (LTR) was annotated in the displayed window. |
| Goat genome alignment | I aligned the selected goat contig to the goat reference genome (ARS1.2, `GCF_001704415.2`) using UCSC BLAT and checked the NCBI RefSeq track at the hit. | Two alignment blocks together covered 216/216 nt at chr16:43,580,918-43,581,133. The interval lies within an annotated *RERE* intron. |
| Cattle genome alignment | I aligned the selected cattle contig to the cattle reference genome (ARS-UCD1.2, `bosTau9`) using UCSC BLAT and checked the cattle NCBI RefSeq track at the hit. | The hit covered 207/227 nt at 100% identity across the aligned portion, at chr16:45,024,764-45,024,970. The interval lies within an intron of the predicted cattle *RERE* transcript `XM_005217008.4`. |
| Yak genome alignment | I aligned the selected yak contig to the yak reference genome (Bosgru_T2T1.0, `GCF_055505025.1`) using UCSC BLAT and checked the NCBI RefSeq track at the hit. | One hit covered 245/245 nt at 100% identity, at chr16:36,030,958-36,031,202. The interval lies within an annotated *RERE* intron. |
| Raw-read support for the candidate circular junction | I searched the original run (`SRR14689553`) with SRA BLASTn using contig positions 110-139 as the query. This placed 15 bases on each side of the proposed 124/125 junction (request `HK6KZR4V016`). | All 100 reported reads matched the full 30 nt query with no mismatches or gaps. The hits came from 98 SRA spots. These reads show that the 124 to 125 junction is present in the sequencing library. |

### Ruled out, comparison with obelisks, and confidence

- [X] The contig is a new virus-like element with no match in its host. All 216 nt map to sheep chromosome 12.
- [X] The weak BLASTn result shows that the sequence is new. `core_nt` leaves out most eukaryotic chromosome sequences [12], so a sheep intron would not be found there.
- [X] The contig belongs to a known RNA family. Rfam gave no family assignment.
- [X] The BLASTx hit identifies the candidate peptide. The hit is in frame -2, a different frame from the ORF.
- [X] The ORF exists only if the molecule is circular. Bases 216 and 1 are adjacent in the sheep genome, so the ORF is intact in the linear genomic sequence.
- [X] Conservation of the peptide shows that it is functional. The 138 nt outside the ORF are almost as conserved (median 99.28% against 100%).
- Obelisk genome assemblies are about 1,000 nt [10]. This contig is 216 nt.
- Obelisks encode Oblin proteins, and Oblin-1 is about 200 aa [10]. The only candidate ORF here encodes 25 aa.
- Obelisks were first described from human gut and oral microbiome data, and one has a bacterial host, *Streptococcus sanguinis* [10]. This cluster comes from sheep, goat, cattle and yak samples.
- Shared with obelisks: a circular assembly and a predicted rod-like fold [10]. Not shared: length, protein size and sample type.
- High confidence: the sequence comes from the sheep genome, inside an intron of *RERE*.
- Moderate confidence: goat, cattle and yak carry the same sequence in the same gene.
- Low confidence: the RNA is circular in the sample.
- Low confidence: the rod-like fold (one mfold prediction, not tested).
- Inconclusive: the 25 aa peptide has a function.


## Discussion

My 216 nt contig had a predicted rod-like fold resembling those reported for viroid-like RNA elements such as obelisks [10] and an open reading frame that could encode a 25-amino-acid peptide, but all 216 nucleotides mapped to an intron of the sheep *RERE* gene in two adjacent blocks at 100% and 99% identity, so I conclude with high confidence that it is a host sequence. BLASTx gave an earlier clue to a mammalian origin when 24 of 30 amino acids matched part of a hypothetical wild yak protein, although that match was in a different reading frame from the candidate peptide. Across 91 relatives, 65 preserved the exact predicted peptide and 15 differed by one amino acid, but the surrounding sequence was nearly as conserved, so peptide function is inconclusive, and I have only low confidence that the RNA was circular in the sample [11].

## References

1. Ureña, I., et al. (2022). Exploring the ovine sperm transcriptome by RNAseq techniques. I Effect of seasonal conditions on transcripts abundance. *PLOS ONE*. https://doi.org/10.1371/journal.pone.0264978

2. Chikhi, R., et al. (2025). Logan: Planetary-scale genome assembly surveys life's diversity. *bioRxiv* (preprint). https://doi.org/10.1101/2024.07.30.605881

3. Kodama, Y., Shumway, M., & Leinonen, R. (2012). The Sequence Read Archive: Explosive growth of sequencing data. *Nucleic Acids Research*. https://doi.org/10.1093/nar/gkr854

4. Zuker, M. (2003). Mfold web server for nucleic acid folding and hybridization prediction. *Nucleic Acids Research*. https://doi.org/10.1093/nar/gkg595

5. National Center for Biotechnology Information. Open Reading Frame Finder (ORFfinder). https://www.ncbi.nlm.nih.gov/orffinder/

6. Camacho, C., et al. (2009). BLAST+: Architecture and applications. *BMC Bioinformatics*. https://doi.org/10.1186/1471-2105-10-421

7. Ontiveros-Palacios, N., et al. (2025). Rfam 15: RNA families database in 2025. *Nucleic Acids Research*. https://doi.org/10.1093/nar/gkae1023

8. Kent, W. J. (2002). BLAT—the BLAST-like alignment tool. *Genome Research*. https://doi.org/10.1101/gr.229202

9. O'Leary, N. A., et al. (2016). Reference sequence (RefSeq) database at NCBI: Current status, taxonomic expansion, and functional annotation. *Nucleic Acids Research*. https://doi.org/10.1093/nar/gkv1189

10. Zheludev, I. N., et al. (2024). Viroid-like colonists of human microbiomes. *Cell*. https://doi.org/10.1016/j.cell.2024.09.033

11. Nielsen, A. F., et al. (2022). Best practice standards for circular RNA research. *Nature Methods*. https://doi.org/10.1038/s41592-022-01487-2

12. National Center for Biotechnology Information. BLAST Help: Nucleotide Databases (Core_nt Database). https://blast.ncbi.nlm.nih.gov/doc/blast-help/blastdatabases.html

# Viral Short Story

```
By midnight, Francis had scrubbed his sneakers twice. The stain was gone. He
still couldn't remember where he'd put the pipette after the drop fell.

His badge stopped working on the ninth floor, so he took the service elevator
to the basement. The old terminal still recognized him. He typed in the sample
number.

The assembled sequence was 216 nucleotides long. He clicked through to the
archive. The RNA-seq sample came from the sperm of an adult ram. It had been
collected in October 2016. Francis checked the year twice. The freezer upstairs
hadn't even been installed then.

He ran BLAST. A line on the screen said 100 percent identity. For a second he
thought he had it. Then he opened the alignment. The perfect match covered only
25 of the contig's 216 bases. He closed the tab and tried the cluster records.
Related contigs had turned up in sheep skeletal muscle, liver, and lung samples.

Someone upstairs had told him Sample 31337 was a one-off. He pulled up the
freezer inventory to see who'd signed it in. The username was his. The
timestamp was six minutes from now.

Francis took off one sneaker, put it in a specimen bag, and waited to see who
would come down looking for it.
```
