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

### Potential Reason For Circularity

A potential reason for the circular RNA is a lariat. I opened the sheep chromosome 12 BLAT hit in the UCSC Genome Browser (assembly GCF_016772045.2) and zoomed in until I could read the individual bases at both ends of the RERE intron. Using the NCBI RefSeq track, I identified the first intronic base where the upstream exon box ended (44,395,967) and the last intronic base before the next exon box began (44,396,208). Comparing these coordinates with my BLAT hit showed that the contig covered the first 216 nt of the 242-nt intron in the direction of RERE transcription, leaving 26 nt beyond the aligned region. The exact match to the intron start is consistent with a lariat, a loop formed during splicing. However, the reference base at the other end of the proposed loop (44,396,182) was C, whereas the usual branch point is A.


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
