# Udderly intronic: a 984-base RNA from cow mammary tissue maps to a NISCH intron

Zihe Li

*Caelum intronicum* is the class name I registered for cluster 3478. Caelum is the constellation of the engraving tool. I chose it because a cell cuts an intron out of an RNA transcript, and *intronicum* describes the part of the gene that my sequence matches. [Constellation names](https://www.iau.org/IAU/Astronomy-FAQs/Constellations.aspx) · [About the five-minute talk, *A cattle intron in a circular RNA screen*](vid/Caelum_intronicum_desc.md)

## Abstract

My assigned RNA sequence came from a study of circular RNAs in the mammary glands of dairy cows. At 984 nucleotides it was close to the median length of obelisks in our course dataset. I wondered whether the cow's own genome could explain it. I found that 983 of its 984 bases match one intron of the cattle gene *NISCH*. The match reaches both annotated exon boundaries. Across the cluster, 241 contigs from 35 projects matched that same intron with at most one difference. The cluster also appeared in all seven libraries in the original heat-stress study, including four controls. I have high confidence that the sequence comes from a host intron. Its physical form in the cow is still an open question.

## Where the sequence turned up

The representative, `SRR13434008_26369`, came from a non-heat-stressed Chinese Holstein cow. Qi and colleagues studied how heat stress affects circular RNAs in mammary tissue [1]. The sequencing record describes RNase R enrichment and paired 150-base Illumina reads. I linked the course contig table to the public records using the run accessions, keeping runs, BioSamples and BioProjects separate [2, 3]. [Original experiment](https://www.ebi.ac.uk/ena/browser/view/SRX9847560) · [Control BioSample](https://www.ebi.ac.uk/ena/browser/view/SAMN17311425) · [All libraries in the study](https://www.ebi.ac.uk/ena/browser/view/PRJNA691980)

I first checked the four control libraries. All four contained a member of cluster 3478, as did the three heat-stressed libraries. So heat stress was not required for detection in this study. To ask whether it changed how much RNA was present, I would need abundance measurements from both groups. In the course table, I counted 345 positive runs from 331 BioSamples in 48 projects using R [4]. Thirteen runs in one project shared a single BioSample. Three large projects accounted for 190 of the 345 positive runs. The course table lists positive runs. I would also need the number of runs screened to estimate how often this sequence turned up. [Seven-library table](img/Caelum_intronicum/data/ecology_index_detections.csv) · [Counts by project](img/Caelum_intronicum/data/ecology_projects.csv)

![Panel A shows a detection in each of four control and three heat-stressed libraries. Panel B ranks projects by the number of runs in which the cluster was detected.](img/Caelum_intronicum/ecology_detections.png)

**Figure 1.** On the left, each dot is one library in the original experiment. Finding the cluster in both groups establishes that it was detectable under both conditions. On the right, each bar counts positive runs in a project. A single study can contribute many detections.

## The match ends at both exon boundaries

The class obelisk table had a median length of 992 bases, so my 984-base sequence seemed worth comparing with those small RNAs [9]. I then checked a more specific prediction. If the sequence came from an excised cattle intron, its ends should coincide with the boundaries of the same intron. On the ARS-UCD1.2 assembly, two annotated exons of *NISCH* are separated by exactly 984 bases on chromosome 22, from 48420140 to 48421123 inclusive [6–8]. [Reference interval](https://genome.ucsc.edu/cgi-bin/hgTracks?db=bosTau9&position=chr22%3A48420140-48421123) · [Predicted RefSeq transcript](https://www.ncbi.nlm.nih.gov/nuccore/XM_024983241.1)

I checked both strands and every possible starting offset without gaps. For the representative, the best match was its reverse complement with the first 72 bases moved to the end. One block matched 911 of 912 bases and the other matched all 72. In the orientation of the reference genome, position 48420722 was T in the reference and C in the assembly. Calling that difference a biological variant would require evidence from the underlying reads.

Across the 316 equally long cluster members, 38 matched every reference base, 203 differed by one base and 75 differed at two or more positions. The 241 close matches came from 35 BioProjects. I excluded the 29 contigs of other lengths from this ungapped comparison. [Per-contig matches](img/Caelum_intronicum/data/host_intron_matches.csv)

![Panel A maps the representative to the interval between two cattle NISCH exons. Panel B maps its candidate open reading frames in both orientations.](img/Caelum_intronicum/nisch_element_map.png)

**Figure 2.** The two coloured alignment blocks fill the reference intron, and the diamond marks the single mismatch. The arrows below show all 16 open reading frames that started with ATG and reached an in-frame stop in the supplied linear contig, including nested starts. The nucleotide axis and 30-amino-acid bar give the scales. The longest candidate was 63 amino acids. I could place these candidates on the map without assigning any of them a protein function. [ORF coordinates and annotations](img/Caelum_intronicum/data/orf_calls.csv)

### Does the 63-amino-acid candidate have a recognizable fold?

The longest candidate, ORF13, is just 63 amino acids long. Could it still contain a folded domain? For the Q3 bonus, AlphaFold Server returned five single-chain models [13]. Their overall confidence scores (pTM) ranged from 0.12 to 0.14 on a scale from 0 to 1. In the first model, only positions 1 and 3 reached a local confidence score of 70 out of 100.

![Predicted ORF13 backbone and local confidence at each of its 63 amino acids.](img/Caelum_intronicum/ORF13_structure.png)

**Figure 3.** The mean Cα pLDDT was 60.49. The His42 label marks the codon affected by the T-to-C difference described below. CAT and CAC both encode histidine, so all 241 near-reference bovine assemblies gave the same candidate peptide. The same predicted peptide turns up across those assemblies, but the model gives me too little evidence to mark a folded domain. I also have no direct evidence that the cow makes this peptide.

Figure 3 uses the same idea as our Lab 6 scatterplot: colour each point according to a cutoff. Here the points are Cα atoms and the cutoff is a confidence score of 70. The left panel connects their x and y coordinates in sequence order, and the right panel shows the score at each position. Both panels were drawn in R with ggplot2 [14]. The model and this figure are subject to the [AlphaFold Server Output Terms of Use](https://alphafoldserver.com/output-terms). [Original notice](img/Caelum_intronicum/alphafold_terms_of_use.md)

### Checking the representative match in R

I wanted to check whether moving the first 72 bases actually gave the best match. The code tries every starting position on each strand. Joining two copies in R lets a window run past the last base and continue at the first. This only changes where the comparison starts. It cannot tell me whether the RNA was circular in the sample. Run this from `virus/img/Caelum_intronicum/` with the two FASTA files [4, 5]. [Representative FASTA](img/Caelum_intronicum/data/sequence_representative.fa) · [Cattle reference FASTA](img/Caelum_intronicum/data/host_NISCH_intron.fa)

```r
library(Biostrings)
contig <- readDNAStringSet("data/sequence_representative.fa")[[1]]
intron <- readDNAStringSet("data/host_NISCH_intron.fa")[[1]]
stopifnot(length(contig) == length(intron))
reference <- strsplit(as.character(intron), "")[[1]]

scores_by_start <- function(strand) {
  sequence <- as.character(strand)
  two_copies <- paste0(sequence, sequence)
  n <- length(reference)
  scores <- integer(n)
  for (start in seq_len(n)) {
    window <- substr(two_copies, start, start + n - 1)
    scores[start] <- sum(strsplit(window, "")[[1]] == reference)
  }
  scores
}

forward <- scores_by_start(contig)
reverse <- scores_by_start(reverseComplement(contig))
c(forward_matches = max(forward), reverse_matches = max(reverse))
c(reverse_shift = which.max(reverse) - 1, positions = length(reference))
```

The best forward-strand match was 313 bases. The reverse complement matched 983 of 984. Its best window started at base 73, so 72 bases had moved to the end.

## Could the base counts alone explain the match?

In A1 we used short exact matches as seeds. In A2 we shuffled bases to make a control. I combined those ideas here: I shuffled the 984 bases 1000 times without replacement, which kept the numbers of A, C, G and T the same. For the original and each shuffle, I counted starting positions whose complete window occurred anywhere in the cattle intron on either strand. I counted windows along the supplied linear sequences, stopping at each end. From the same asset directory, run `Rscript --vanilla order_control.R` to repeat the shuffles with seed 3478. [R script](img/Caelum_intronicum/order_control.R) · [Results](img/Caelum_intronicum/data/order_control_summary.csv)

| Window length | Original matching starts | Median per shuffle | Largest count in 1000 shuffles |
|---:|---:|---:|---:|
| 8 bases | 962 of 977 | 34 | 67 |
| 12 bases | 950 of 973 | 0 | 5 |
| 21 bases | 923 of 964 | 0 | 0 |

A short word could still match by chance after shuffling. At 21 bases the original retained 923 matching positions and no shuffle had even one. That makes the order of bases important to the match with this particular intron. A genome-wide search would be a different test.

## Does the one-base difference turn up in other studies?

I wondered whether the single T-to-C difference in my assembled sequence was peculiar to the first cow study. I looked at the 241 contigs that matched the reference intron at all 984 bases or differed at exactly one base. All 203 of the one-difference contigs had a C at the same site, intron base 583 (chr22:48420722 on the genomic plus strand). The other 38 matched the reference T.

| Near-reference contigs | Reference T, exact match | C at base 583, one difference | Total |
|---|---:|---:|---:|
| Original study (PRJNA691980) | 2 | 5 | 7 |
| All other projects | 36 | 198 | 234 |

After leaving the original study out, 198 of 234 near-reference contigs (84.6%) carried C. Those 198 came from 189 BioSamples across 30 BioProjects. That makes an error confined to the original assembly a less convincing explanation. This percentage describes selected assemblies. The data do not identify independent animals, measure a population allele frequency or establish whether the C originated in genomic DNA. [Summary by study group](img/Caelum_intronicum/data/intron_site_summary.csv) · [Near-reference sequences and accession IDs](img/Caelum_intronicum/data/near_reference_contigs.csv.gz)

<details>
<summary>Repeat the site count in R</summary>

Run in the same asset directory used for the FASTA comparison above. Each row retains the supplied contig sequence and the matching orientation and start shift used for Figure 2.

```r
library(Biostrings)
near <- read.csv("data/near_reference_contigs.csv.gz")
ref <- as.character(readDNAStringSet("data/host_NISCH_intron.fa")[[1]])
strand_seq <- near$sequence
reverse <- near$strand == "-"
strand_seq[reverse] <- as.character(reverseComplement(DNAStringSet(strand_seq[reverse])))
aligned <- substring(paste0(strand_seq, strand_seq), near$shift_nt + 1L,
                     near$shift_nt + nchar(ref))
ref_bases <- strsplit(ref, "", fixed = TRUE)[[1]]
differences <- lapply(strsplit(aligned, "", fixed = TRUE), function(x) which(x != ref_bases))
stopifnot(all(lengths(differences) <= 1L), all(unlist(differences) == 583L))
site <- substr(aligned, 583L, 583L)
group <- ifelse(near$bioproject == "PRJNA691980", "Original", "Other")
table(group, site)
```

</details>

## What shape did the RNA take?

The host origin is the part I find most convincing. The sequence reaches both boundaries of one cattle intron, and closely matching sequences occur in many projects. The same data permit several physical forms. Spliced introns can persist as lariats, including in vertebrate cells [10, 11], and some linear RNAs survive RNase R treatment [12]. For a simple end-to-end circle, I would look for independent reads that cross the annotated end of the intron back to its beginning. On this contig those two ends meet between bases 912 and 913. The assembly alone leaves that junction unverified.

## Acknowledgments

An OpenAI assistant helped draft and revise the text, prepare R code and produce figures. The sequence and sample records came from the course and the public archives cited below.

## References

1. Qi Y, Zhang L, Guo Y, et al. (2022). Genome-wide identification and functional prediction of circular RNAs in response to heat stress in Chinese Holstein cows. *Animal Biotechnology*. [Article](https://doi.org/10.1080/10495398.2021.1879825)
2. Leinonen R, Sugawara H, Shumway M (2011). The Sequence Read Archive. *Nucleic Acids Research*. [Article](https://doi.org/10.1093/nar/gkq1019)
3. Barrett T, Clark K, Gevorgyan R, et al. (2012). BioProject and BioSample databases at NCBI. *Nucleic Acids Research*. [Article](https://doi.org/10.1093/nar/gkr1163)
4. R Core Team (2024). *R: A Language and Environment for Statistical Computing*. R Foundation for Statistical Computing. Version 4.4.1. [Software](https://www.r-project.org/)
5. Pagès H, Aboyoun P, Gentleman R, DebRoy S (2024). *Biostrings: Efficient manipulation of biological strings*. Version 2.74.1. [Package](https://doi.org/10.18129/B9.bioc.Biostrings)
6. Rosen BD, Bickhart DM, Schnabel RD, et al. (2020). De novo assembly of the cattle reference genome with single-molecule sequencing. *GigaScience*. [Article](https://doi.org/10.1093/gigascience/giaa021)
7. Kent WJ, Sugnet CW, Furey TS, et al. (2002). The human genome browser at UCSC. *Genome Research*. [Article](https://doi.org/10.1101/gr.229102)
8. O'Leary NA, Wright MW, Brister JR, et al. (2016). Reference sequence (RefSeq) database at NCBI. *Nucleic Acids Research*. [Article](https://doi.org/10.1093/nar/gkv1189)
9. Zheludev IN, Edgar RC, Lopez-Galiano MJ, et al. (2024). Viroid-like colonists of human microbiomes. *Cell*. [Article](https://doi.org/10.1016/j.cell.2024.09.033)
10. Zhang Y, Zhang XO, Chen T, et al. (2013). Circular intronic long noncoding RNAs. *Molecular Cell*. [Article](https://doi.org/10.1016/j.molcel.2013.08.017)
11. Talhouarne GJS, Gall JG (2018). Lariat intronic RNAs in the cytoplasm of vertebrate cells. *PNAS*. [Article](https://doi.org/10.1073/pnas.1808816115)
12. Xiao MS, Wilusz JE (2019). An improved method for circular RNA purification using RNase R that efficiently removes linear RNAs containing G-quadruplexes or structured 3′ ends. *Nucleic Acids Research*. [Article](https://doi.org/10.1093/nar/gkz576)
13. Abramson J, Adler J, Dunger J, et al. (2024). Accurate structure prediction of biomolecular interactions with AlphaFold 3. *Nature* **630**, 493–500. [Article](https://doi.org/10.1038/s41586-024-07487-w)
14. Wickham H (2016). *ggplot2: Elegant Graphics for Data Analysis*. Springer-Verlag New York.

## The Duplicate Desk

This story appeared in my Lab 9 submission. It continues the course’s opening scene with Francis and Sample 31337. The thirteen receipts come from one BioSample that appeared in thirteen runs.

[Lab 9 story cover](img/Caelum_intronicum/The_Duplicate_Desk.png) · The cover was generated with ImageGen from a prompt about a 1930s two-colour linocut.

Three months after the drop of Sample 31337 landed on his Converse, Francis got a bill for wearing the same shoe to work thirteen times on a single Tuesday. He went downstairs to Records. If the city could charge him thirteen fares, it could at least explain how he'd managed thirteen breakfasts.

The clerk scanned his sole. A green slip curled out. **The representative sequence was 984 bases long.** On the back, in the box where his address should have been, **the sample name was “mammary gland A.”**

“Buddy,” said Francis, “do I look like a dairy cow?”

The clerk turned the monitor around. **Cluster 3478 appeared in 345 sequencing runs.** Somebody had drawn a little cow beside every line. Francis peeled the drawings off the glass. Underneath, **the runs mapped to 331 distinct BioSample IDs.** Then he found his Tuesday. **One BioSample had thirteen runs.** Same record, thirteen receipts. The stain on his shoe had opened the archive, and the city's accounting software had done the rest.

The clerk cancelled twelve fares. Francis kept the last slip. On the ride home he drew one little cow on it. It had his shoes on.
