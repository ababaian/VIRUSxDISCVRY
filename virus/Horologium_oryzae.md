# Zetas Go Full Circle: Mining Public Sequencing Archives for Zetavirus-like RNAs

Written by [Angela Qin](https://github.com/angelaqqin) · [Watch the video](https://youtu.be/0rstJP6e8bM?si=YbxxLmGhiip8sCoy)  
I used ChatGPT and Codex to help with analysis scripts, troubleshooting, figures, writing, the video script and submission formatting.

### *Horologium oryzae*

The constellation Horologium, the clock, evokes the repeated circuits of a circular reading frame. The species epithet *oryzae* refers to the rice paddy where the sequence was found.

## Abstract

Viroid-like elements (VLEs) challenge conventional minimum genomic requirements for biological replication. Among these elements, zeta viruses are VLEs with particularly unusual circular RNAs, with rod-like secondary structure, self-cleaving ribozymes on both polarity strands, genome lengths divisible by three, and open reading frames with the potential for indefinite translation [Edgar et al. 2022] [Serale et al. 2026]. The diversity and characteristics of zeta viruses remain poorly understood. Here, I identify a putative zetavirus, provisionally named *Horologium oryzae*, from Malaysian rice-paddy metatranscriptomes and use its genomic architecture to guide a large-scale search for related elements. To improve computational detection of these elements, I developed a paired-strand ribozyme screening approach combining DVR5 and Rfam `Infernal` covariance models. Application of this approach to 21,795 candidate contigs from the Assiniboine ROD catalogue identified 555 putative zetavirus-like contigs, representing 550 distinct sequences. Although environmental metatranscriptome samples dominated this collection, two candidates were unexpectedly identified in human-derived transcriptomes originating from a melanoma biopsy and a nasopharyngeal swab. These findings suggest that zetavirus-like RNAs may occupy a broader range of biological environments than previously appreciated and highlight human disease-associated datasets as an intriguing direction for investigating these enigmatic RNA elements.

## Results

### One type II hammerhead match in a million contigs

I searched for zetaviruses among the circular RNA candidates in the Assiniboine ROD catalogue [Babaian 2026]. Published zetaviruses can carry self-cleaving ribozymes on both strands and a predicted stop-free open reading frame (ORF) in each polarity. When the genome length is divisible by three, the reading frame is preserved, allowing a stop-free frame to continue across successive laps [Edgar et al. 2022] [Serale et al. 2026]. Of 1,000,000 ROD contigs, 601,408 (60.1408%) had lengths divisible by three, 515,580 also had predicted circular assemblies, and 63,408 also originated from RNA-seq libraries. Using `Biostrings` [Pagès et al. n.d.], 54,638 of these contigs also had at least one stop-free frame. A discontiguous megablast search with `ElasticBLAST` [Camacho et al. 2023] returned no reported alignment to NCBI `core_nt` for 37,359 contigs. Of these, 21,795 had at least one stop-free ORF in each polarity. Screening the 37,359 contigs from `ElasticBLAST` against 37 Rfam models with `Infernal` [Nawrocki and Eddy 2013] identified 49 loci across 33 contigs using each model’s gathering threshold (GA). The sole type II hammerhead ribozyme match was found on the plus strand of the 567-nt contig `SRR18804340_61017` at nucleotides 317-376 (38.3 bits, E = 2.9 × 10⁻⁵), making it, literally, one in a million.

```text
>SRR18804340_61017_circle_61017
CATCAGCCCCGGAGTGCTCACCTCCGGGATACTCCGGTGGTGGGGTGGAAGATCGAGACCCTCTACCGCC
CATCATCCTTCGAATTCGTTCAAAGTGGTCCATCTCCTTCAAGAAGGGGCCATCGGGTTCTCCGGGACGC
GTGCGCAGATCGCCCGCGCCGGTGGTTACAGAGATCTCTCTCTGAGGTTTCTTAAACCCTACCGTCGATC
GAGCATCTTGCCGGCGCTCCTCGGGGTTATCCCTGACAGCCACCACCTGGTTGGTATGGACCACTTGACC
GAATTCGAGTGGATGATGGACAGAGAGGATCTCGTCCTCCACCCTCACCGTCGGGTCTTCCGGGGGTGGC
TCCCCGGGACTGACGAGCAGCCAGGCTGCGAAACCCGACTCCGGCCGGACCCCACAGAGGCCCTGAACCG
CCCCTGCCACTTCGCCCAACCTCCGATTCATTTTCCTCCTCAGGAGAATGATCTGGATGGTTTGGTGCGT
AAGCTGGACAGAGAGCGATTCAGAGATCTCTTGTGGGATCAGGACCAGGAGACGGAGTTTCGGCTGCCGA
GCTGCCT
```

The index contig originated from run `SRR18804340` (BioSample `SAMN27625446`). Searching the Logan contig index with `MetaGraph` [Karasikov et al. 2025] recovered the original run and nine additional BioSamples from the same Malaysian rice-paddy BioProject (`PRJNA770166`, Figure 1). Four runs, including the original, contained all 537 query k-mers. Matches spanned three growing seasons in Perak, Malaysia, where researchers studied the rice-paddy soil microbiome in relation to crop productivity [Sivaprakasam et al. 2025].

![Matches across Malaysian rice-paddy samples](img/Horologium_oryzae/Metagraph.png)

**Figure 1. Matches across Malaysian rice-paddy samples.** I searched the Logan contig index with the 567-nt sequence using `MetaGraph` [Karasikov et al. 2025]. Four of the ten runs contained all 537 query k-mers.

### Two stop-free reading frames span the circular junction

`PebbleScout` returned no whole-genome shotgun matches. The only short match in a high-similarity `BLASTn` search of the nucleotide database overlapped the predicted plus-strand type II hammerhead ribozyme at positions 317–376 (Figure 2).

![A short nucleotide match overlaps the ribozyme](img/Horologium_oryzae/ricepaddy_BLASTn.png)

**Figure 2. A short nucleotide match overlaps the ribozyme.** The `BLASTn` alignment shows the local match to the rice-paddy contig. It covers only part of the query.

The contig is 567 nt long and has a GC content of 60.32%. `RNAfold` predicted a minimum-free-energy secondary structure of −304.40 kcal/mol for the 567-nt contig `SRR18804340_61017_circle_61017`. The predicted structure contained 217 base pairs, with 434 of 567 nucleotides (76.5%) participating in base pairing (Figure 3).

![Predicted secondary structure of the rice-paddy RNA](img/Horologium_oryzae/rice_paddy_rnafold.png)

**Figure 3. Predicted secondary structure of the rice-paddy RNA.** `RNAfold` in circular mode predicted a minimum free energy of −304.40 kcal/mol [Lorenz et al. 2011].

`SRR18804340_61017_circle_61017` contains three predicted open reading frames. ORF1 (forward frame +2) and ORF2 (reverse frame −3) lack in-frame stop codons, yielding a potential "infinite" ORF of 189 amino acids per lap. ORF3 (forward frame +3) terminates at an in-frame TGA stop codon, spans 285 nt and encodes a predicted 94-amino-acid product. I rotated the circular sequence for NCBI `ORFfinder` to display all three ORFs [NCBI n.d.]. The predicted minus-strand hammerhead spans the circular junction (Figure 4).

![Predicted ORFs and ribozymes on the circular RNA](img/Horologium_oryzae/genome-map-1.png)

**Figure 4. Predicted ORFs and ribozymes on the circular RNA.** Arrows show the positions and orientations of three ORFs and two candidate hammerhead ribozymes. Chords show base pairs predicted by `mfold`. Chord colour represents the mean p-num of each pair, a measure of alternative pairing partners within the folding energy window [Zuker 2003].

### Paired ribozyme matches recovered 911 of 991 benchmark records

After identifying a type II hammerhead ribozyme on the plus strand of the rice-paddy contig, I wanted to see how well different `Infernal` covariance models could recognize ribozymes in published zeta viruses and other viroid-like elements (VLEs). I used DVR5 and Rfam model libraries to search both strands of bioRxiv-published zeta virus references, VLE sequences from Forgia et al., and Serratus Ribozyviria records, then evaluated recovery under a paired-strand ribozyme rule (see Methods) [Nawrocki and Eddy 2013] [Forgia et al. 2023] [Ontiveros-Palacios et al. 2025] [Serale et al. 2026] [Edgar et al. 2022]. The rule recovered a qualifying hit on each strand in 15 of 17 (88.24%) bioRxiv-published zeta virus references and 330 of 358 (92.18%) Serratus Ribozyviria sequences. In sequences from Forgia et al., reported ribozyme class and loci were annotated, so hits were required to agree with the published computational predictions for ribozyme class, strand, and location. The combined rule recovered 20 of 45 (44.44%) hammerhead-hammerhead pairs and 546 of 571 (95.62%) hairpin-hammerhead pairs, for a total of 566 of 616 (91.88%) contigs. Across all three panels, DVR5 alone recovered 887 of 991 records. Rfam recovered 22 additional pairs from Forgia et al. and two additional Zeta pairs, bringing combined recovery to 911 of 991 records (91.9%), with no paired calls in either library’s separate shuffled controls. Adding Rfam increased recovery across the three benchmark panels from 89.51% to 91.93% (2.42 percentage points). Additionally, in sequences from Forgia et al., hammerhead-hammerhead pairs represented only 7.3% of contigs but accounted for 25 of the 50 missed pairs (50%).

### The expanded search identified 555 candidate records

I applied this tuned paired-strand `Infernal` rule-set to 21,795 ROD contigs with length divisible by three, no megablast hits against NCBI `core_nt`, and at least one infinite ORF in each polarity. The screen flagged 555 hits (2.55%), representing 550 distinct sequences and an increase of 11 records over the previous rule. DVR5 alone flagged 265 records, Rfam alone flagged three, and both libraries flagged 287. My rice-paddy contig (`SRR18804340_61017_circle_61017`) passed independently in both libraries.

The 550 distinct ROD sequences and 106 Serratus records with stop-free frames on both strands formed the 656-record panel in Figure 5. Across 656 putative zeta contigs, the median length was 450 nt and the median GC content was 54.7%. Hammerhead-hammerhead pairs dominated (650/656, 99.1%), though three contigs had delta ribozyme-like pairs, and three had no qualifying pair (from the Serratus Ribozyviria collection) [Edgar et al. 2022]. 631 came from libraries labeled metatranscriptomic. Counting contig records, the largest groups were soil and related samples (277), wastewater, sludge, or bioreactors (77), wetlands or peat (69), sediment of unspecified water type (62), coastal or marine samples (53), and freshwater or groundwater (21). The USA and China together accounted for 315 BioSamples (66.6%). Another 21 came from transcriptomic libraries. Notably, these included two human-labelled BioSamples, a pretreatment human melanoma biopsy (`SRR12964732`) [Markovits et al. 2023] and a human nasopharyngeal swab from a COVID-19 study (`SRR21973864`) [Devi et al. 2023]. The remaining four records had a library source of metagenomic but had sequencing strategy of RNA-Seq, and were thus retained for downstream analysis.

![Sequence characteristics and sample origins](img/Horologium_oryzae/zeta-final-panel-1.png)

**Figure 5. Sequence characteristics and sample origins.** I plotted length (A), GC content (B) and paired ribozyme calls (C) for 656 candidate records. Dashed lines indicate the medians. Habitat (D) and collection location (E) each count the 473 distinct BioSamples once.

### Predicted protein structures remain uncertain

The AlphaFold 3 models for the three predicted ORFs include low-confidence bundles of alpha helices (Figure 6A–E). These predictions do not establish that the RNA is translated [Abramson et al. 2024].

![ORF1 monomer](img/Horologium_oryzae/SRR18804340_61017_infORF1_monomer.png)

**Figure 6A. ORF1 monomer.** AlphaFold 3 prediction for the forward stop-free frame [Abramson et al. 2024].

![ORF1 tetramer](img/Horologium_oryzae/SRR18804340_61017_infORF1_tetramer.png)

**Figure 6B. ORF1 tetramer.** AlphaFold 3 prediction for the forward stop-free frame [Abramson et al. 2024].

![ORF2 monomer](img/Horologium_oryzae/SRR18804340_61017_infORF2_monomer.png)

**Figure 6C. ORF2 monomer.** AlphaFold 3 prediction for the reverse stop-free frame [Abramson et al. 2024].

![ORF2 tetramer](img/Horologium_oryzae/SRR18804340_61017_infORF2_tetramer.png)

**Figure 6D. ORF2 tetramer.** AlphaFold 3 prediction for the reverse stop-free frame [Abramson et al. 2024].

![ORF3 monomer](img/Horologium_oryzae/SRR18804340_61017_ORF3.png)

**Figure 6E. ORF3 monomer.** AlphaFold 3 prediction for the 94-amino-acid product [Abramson et al. 2024].

### Methods

**Rationale for the paired screen.** I initially analyzed 1,000 contigs from the approximately 11-million-contig ROD catalogue generated by the Assiniboine pipeline [Babaian 2026]. Of these, 636 (63.6%) had nucleotide lengths divisible by three. Repetitive regions in protein-coding mRNAs offer one explanation for this pattern because tandem repeats can introduce assembly errors [Tørresen et al. 2019]. If an assembler collapses an in-frame coding repeat into an apparent circle, each predicted circuit reads the same codons. A repeat lacking a stop codon can therefore also produce an apparent infinite ORF. This possibility motivated the search for an additional zetavirus feature, self-cleaving ribozymes on both polarities [Edgar et al. 2022] [Serale et al. 2026].

**megaBLAST.** I used `ElasticBLAST` 1.5.0 [Camacho et al. 2023] to search the 54,638 retained contigs against the 22 October 2026 snapshot of NCBI `core_nt`. I used discontiguous megablast with an E-value threshold of 10⁻⁵, a maximum of 25 reference sequences per query, and one alignment per query–reference pair (`-task dc-megablast -evalue 1e-5 -max_target_seqs 25 -max_hsps 1`). Of the 54,638 queries, 17,279 had at least one reported alignment. I carried the remaining 37,359 into the ribozyme screen.

**Initial `Infernal` ribozyme screening.** I initially searched both strands of all 37,359 contigs with `Infernal` 1.1.5 `cmsearch` [Nawrocki and Eddy 2013] against 37 ribozyme and catalytic-intron covariance models from Rfam 15.1. These models score both nucleotide sequence and conserved RNA secondary structure. I extended each contig across its predicted circular junction so that the search could detect motifs spanning the ends of the linear FASTA. I applied each family’s curated gathering threshold (`--cut_ga`), required covariance-model scoring (`--nohmmonly`), and search space 47.416758 Mb. The single 1-in-a-million type II hammerhead match in the rice-paddy contig refers to this initial screen.

**Ecological metadata.** I queried `MetaGraph` with the full 567-nt index contig and compared the matching runs by BioSample, BioProject, growing season, plot, and sample description [Karasikov et al. 2025]. The associated publication describes how the researchers compared RNA-extraction methods for soil from a drained paddy field in Kampung Gajah, Perak, and used an optimized method to sequence 32 bulk-soil samples collected across three growing seasons [Sivaprakasam et al. 2025].

**Combined DVR5 and Rfam `Infernal` ribozyme screen.** I searched both strands of each contig with `Infernal` 1.1.5 `cmsearch` using two libraries of covariance models, DVR5 and Rfam [Nawrocki and Eddy 2013]. DVR5 contains six models (DVR4, hairpin-meta, hhrbz_dv4, twister-P1, VS, and S299), covering deltavirus, hairpin, hammerhead, twister, and Varkud satellite motifs [Forgia et al. 2023]. For Rfam, I used 22 self-cleaving ribozyme models from Rfam 15.1 [Ontiveros-Palacios et al. 2025]. I decided to use both libraries to account for sequence and structural variation in putative zeta virus ribozymes [Serale et al. 2026].

For the paired screen, I used `--max --cpu 0 --noali -E 10000 -Z 47.416758` for both searches. I extended each sequence across its predicted circular junction, and mapped hits back to the original 1-based coordinates. I then rescored the saved hits. A sequence passed if either library independently found a qualifying hit on each strand. For DVR5, I required E \< 0.25 for the better-scoring hit and E \< 0.48 for the hit on the opposite strand. For Rfam, I required E \< 0.01 for the better-scoring hit and E \< 0.22 for the hit on the opposite strand. Either strand could supply the better-scoring hit, and two different models within the same library could supply the pair. With the better-hit cutoffs fixed, allowing the opposite-strand hit to have E \< 0.5 recovered the same 911 records. I evaluated the rule on 616 records from Forgia et al. with published computational predictions (45 hammerhead-hammerhead and 571 hairpin-hammerhead pairs), 17 known bioRxiv-published zeta references, and 358 Serratus Ribozyviria records [Forgia et al. 2023] [Serale et al. 2026] [Edgar et al. 2022]. For the records from Forgia et al., each hit had to match the published ribozyme class and strand, with overlap covering at least half of both the predicted hit and the published interval. The other two panels lacked ribozyme class and locus records, so I simply required a qualifying hit on each strand at any position.

I used 1,091 DVR5 shuffles (one per benchmark record and 100 of the rice-paddy contig, seed 351210) and 638 separate Rfam shuffles (616 archive sequences, seed 351209, and 22 additional sequences, seed 441). The libraries were tested on different control sets, so the combined false-positive rate on a shared panel is unknown.

## Discussion

The identification of 555 putative zetavirus-like contigs following the characterization of a single rice-paddy RNA supports the potential of exploiting conserved genome architecture, alongside conventional sequence homology, to uncover divergent RNA elements. Particularly intriguing was the identification of candidates in a human melanoma biopsy (`SRR12964732`) and a nasopharyngeal swab (`SRR21973864`), raising the question of whether zetavirus-like elements inhabit human disease-associated microbial communities or human cells themselves. Detection in these samples does not establish a human host or a link to disease. Future investigations should prioritize these two candidates through searches across additional human-associated transcriptomes and more rigorous analysis of ribozyme activity and circularity, in the hopes of better understanding zeta viruses and their functional significance.

## References

[Abramson et al. 2024] Abramson J et al. 2024. Accurate structure
prediction of biomolecular interactions with AlphaFold 3. *Nature* 630,
493–500.
[doi:10.1038/s41586-024-07487-w](https://doi.org/10.1038/s41586-024-07487-w)

[Babaian 2026] Babaian A. 2026. Assiniboine pipeline and ROD catalogue,
version 1.1. [GitHub
repository](https://github.com/ababaian/assiniboine)

[Camacho et al. 2023] Camacho C et al. 2023. `ElasticBLAST`: accelerating
sequence search via cloud computing. *BMC Bioinformatics* 24, 117.
[doi:10.1186/s12859-023-05245-9](https://doi.org/10.1186/s12859-023-05245-9)

[Devi et al. 2023] Devi P et al. 2023. Transcriptionally active
nasopharyngeal commensals and opportunistic microbial dynamics define
mild symptoms in the COVID 19 vaccination breakthroughs. *PLOS
Pathogens* 19(2), e1011160.
[doi:10.1371/journal.ppat.1011160](https://doi.org/10.1371/journal.ppat.1011160)

[Edgar et al. 2022] Edgar RC et al. 2022. Petabase-scale sequence
alignment catalyses viral discovery. *Nature* 602, 142–147.
[doi:10.1038/s41586-021-04332-2](https://doi.org/10.1038/s41586-021-04332-2)

[Forgia et al. 2023] Forgia M et al. 2023. Hybrids of RNA viruses and
viroid-like elements replicate in fungi. *Nature Communications* 14,
2591.
[doi:10.1038/s41467-023-38301-2](https://doi.org/10.1038/s41467-023-38301-2)

[Karasikov et al. 2025] Karasikov M et al. 2025. Efficient and accurate
search in petabase-scale sequence repositories. *Nature* 647, 1036–1044.
[doi:10.1038/s41586-025-09603-w](https://doi.org/10.1038/s41586-025-09603-w)

[Lorenz et al. 2011] Lorenz R et al. 2011. ViennaRNA Package 2.0.
*Algorithms for Molecular Biology* 6, 26.
[doi:10.1186/1748-7188-6-26](https://doi.org/10.1186/1748-7188-6-26)

[Markovits et al. 2023] Markovits E et al. 2023. MYC induces
immunotherapy and IFNγ resistance through downregulation of JAK2.
*Cancer Immunology Research* 11(7), 909–924.
[doi:10.1158/2326-6066.CIR-22-0184](https://doi.org/10.1158/2326-6066.CIR-22-0184)

[Nawrocki and Eddy 2013] Nawrocki EP, Eddy SR. 2013. `Infernal` 1.1:
100-fold faster RNA homology searches. *Bioinformatics* 29(22),
2933–2935.
[doi:10.1093/bioinformatics/btt509](https://doi.org/10.1093/bioinformatics/btt509)

[NCBI n.d.] National Center for Biotechnology Information (NCBI). n.d.
`ORFfinder` (Open Reading Frame Finder). [NCBI
ORFfinder](https://www.ncbi.nlm.nih.gov/orffinder/)

[Ontiveros-Palacios et al. 2025] Ontiveros-Palacios N et al. 2025. Rfam
15: RNA families database in 2025. *Nucleic Acids Research* 53(D1),
D258–D267.
[doi:10.1093/nar/gkae1023](https://doi.org/10.1093/nar/gkae1023)

[Pagès et al. n.d.] Pagès H et al. n.d. `Biostrings`: efficient
manipulation of biological strings. Bioconductor R package.
[doi:10.18129/B9.bioc.Biostrings](https://doi.org/10.18129/B9.bioc.Biostrings)

[Serale et al. 2026] Serale N et al. 2026. Experimental characterization
of zeta viruses and discovery of betaviroid-like RNAs expand the
diversity of coding circular RNA replicons. *bioRxiv* preprint,
version 1.
[doi:10.64898/2026.09.16.752053](https://doi.org/10.64898/2026.09.16.752053)

[Sivaprakasam et al. 2025] Sivaprakasam S et al. 2025. Optimising RNA
extraction for paddy bulk soil samples for metatranscriptome sequencing.
*BMC Research Notes* 18, 274.
[doi:10.1186/s13104-025-07342-9](https://doi.org/10.1186/s13104-025-07342-9)

[Tørresen et al. 2019] Tørresen OK et al. 2019. Tandem repeats lead to
sequence assembly errors and impose multi-level challenges for genome
and protein databases. *Nucleic Acids Research* 47(21), 10994–11006.
[doi:10.1093/nar/gkz841](https://doi.org/10.1093/nar/gkz841)

[Zuker 2003] Zuker M. 2003. Mfold web server for nucleic acid folding
and hybridization prediction. *Nucleic Acids Research* 31(13),
3406–3415. [doi:10.1093/nar/gkg595](https://doi.org/10.1093/nar/gkg595)

## Viral Short Story

```text
One in a million, literally. Screening 1 million RNA contigs led me
to a tiny, 567-nt putative zetavirus from Malaysian rice paddies, with
ribozymes on both strands and ORFs with the potential for infinite
translation. But can I find more? Stay tuned...

Using genome architecture and RNA covariance models, I recovered
91.9% of benchmark ribozyme pairs and identified 555 putative
zetavirus-like contigs. From soil to wastewater, these enigmatic RNAs
appear across remarkably diverse environments. But wait till you hear
what ELSE I found...

The biggest surprise? Two candidates came from human-derived
samples: a melanoma biopsy and a nasopharyngeal swab. Their hosts remain
unknown. Could human disease-associated microbiomes be home to novel
zeta virus-like RNAs? And the mystery continues. Dun dun dun...
```
