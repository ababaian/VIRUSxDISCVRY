# Reading between the vines: a vineyard-associated RNA

Written by [Demeng Chen](https://github.com/demengc). I used generative AI to clarify statistical concepts and check my interpretation of reading frames, RNA structure predictions, sequence alignments, and the phylogenetic tree. I also used it to proofread the report and suggest revisions for clarity.

### *Crater vitis*

I am proposing *Crater vitis* because Crater is the constellation of the cup, and *vitis* means "of the grapevine." The fungal isolate that I am working with came from a Champagne vineyard, and I wanted to reference a cup of wine from the grapes of this vineyard.

## Abstract

A single fungal isolate from grapevine wood may contain several RNA viruses [Comont et al. 2024]. A 791-nucleotide RNA candidate, which I have dubbed *Crater vitis*, was found in a sequencing library from *Neofusicoccum parvum* isolated from a grapevine in Champagne, France. I searched public sequencing data to see where else this RNA occurred and compared its predicted structure with those of published Obelisks. The four strongest additional matches came from a single Italian vineyard. Three pools of fungal isolates and one pooled sample of wood from asymptomatic vines each matched 78% to 86% of the candidate's overlapping 31-nucleotide segments [Nerva et al. 2019, p. 2899 and 2022, pp. 2683, 2692]. Five libraries from a turkey study matched 52% to 64%. The predicted minimum-energy fold of *Crater vitis* paired 79% of its bases along one unbranched path. Five of ten distinct Obelisk sequences of the same length had unbranched folds. None of 199 shuffles preserving dinucleotide counts did, and all had higher predicted folding energies. The French and Italian samples give me moderate confidence in a vineyard association. A wood-associated fungus could carry this RNA, but I could not identify a host or determine whether *Crater vitis* is related to Obelisks.

## Results

### Strongest Matches from One Italian Vineyard

*Neofusicoccum parvum* PER20 came from a grapevine in Champagne, France (2008). [BioSample `SAMN27532807`](https://www.ncbi.nlm.nih.gov/biosample/SAMN27532807) names Trousseau [Barrett et al. 2012], whereas Comont et al. [2024, Table 1] list Chardonnay. They sequenced double-stranded RNA from PER20, but two libraries share this BioSample, [LIB5](https://www.ncbi.nlm.nih.gov/sra/SRX14829060) and [LIB6](https://www.ncbi.nlm.nih.gov/sra/SRX14829061). SRA lists a stranded mRNA kit for `SRR18728787` (LIB5) and leaves selection unspecified, so I could not confirm dsRNA input.

On November 25, 2026, I searched the full contig across all 109 `Logan Search` groups [Chikhi et al. 2025], with k = 31, minimum coverage 50%, and a 20,000-hit limit. Here, coverage is the fraction of the query's overlapping 31-nucleotide segments found in an assembly. It does not measure nucleotide identity or RNA abundance. Keeping the highest-coverage hit per run yielded 10 runs across 4 BioProjects, including the index run.

| BioProject | Library material | SRA run | Query 31-mers found |
|---|---|---|---:|
| [`PRJNA825664`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA825664) | PER20 (index) | `SRR18728787` | 100.00% |
| [`PRJNA509609`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA509609) | Grapevine fungal pool F2 | `SRR8303986` | 86.33% |
| `PRJNA509609` | Grapevine fungal pool F1 | `SRR8303987` | 84.63% |
| [`PRJNA703377`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA703377) | Asymptomatic grapevine wood (pooled) | `SRR13754976` | 82.79% |
| `PRJNA509609` | Grapevine fungal pool F3 | `SRR8303985` | 77.79% |
| [`PRJNA597008`](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA597008) | Turkey testis `12_Jd` | `SRR10746611` | 63.86% |
| `PRJNA597008` | Turkey epididymis `14_Nj` | `SRR10746612` | 63.86% |
| `PRJNA597008` | Turkey ductus deferens `16_Ns` | `SRR10746619` | 63.73% |
| `PRJNA597008` | Turkey testis `16_Jd` | `SRR10746620` | 58.61% |
| `PRJNA597008` | Turkey ductus deferens `14_Ns` | `SRR10746613` | 51.64% |

The Italian matches came from three fungal pools (77.79% to 86.33%) and pooled wood from asymptomatic vines (82.79%). Both studies sampled the same vines in Spresiano and depleted rRNA [Nerva et al. 2019, 2022].

I sampled 25 SRA spots per fungal pool, five each at the start and at 25%, 50%, 75% and 99% of each run. All sampled spots from the matching pools (F1 to F3) had the same `SPOT_GROUP` label (`GAATTCGT`). Those from F4 to F7 had a different label (`TCCGCGAA`). I cannot separate possible technical effects from differences in pool composition.

Five poly(A)-selected turkey libraries (51.64% to 63.86%) shared three sample prefixes (12, 14, 16). Six prefixes recur across tissues from six birds in [GEO `GSE142428`](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE142428) [Słowińska et al. 2020], suggesting three birds contributed matches. This does not establish infection.

I have moderate confidence in a vineyard association. I would test for enrichment by comparing hit rates in vineyard and other fungal libraries matched for preparation and sequencing depth.

### UGA and Open Reading Frame Length

The sequence is `SRR18728787_89`, the representative contig from fungal isolate PER20. The sequence contains 791 unambiguous bases. A and U make up 66.9% of the sequence. The sequence ends in 2 adenines. The assembly does not have a long terminal poly(A) tail. This cluster contained only one contig, so I could not assess within-cluster conservation. I did not check whether the sequencing reads spanned the proposed end-to-start junction. Circularity is unconfirmed.

I assessed coding potential by scanning all six reading frames for AUG starts, including nested starts, with no minimum ORF length. From each start, I counted codons to the first in-frame stop (NCBI code 1) or the last whole codon before the contig ended. I considered candidates with both a start and a stop to be "complete."

All 12 forward candidates reach an in-frame stop. On the reverse strand, 4 candidates reach a stop and 3 reach the contig boundary without one (Figure 1A). The longest complete candidate, F11, spans nt 536 to 646, with a predicted peptide length of 36 aa. The coordinates include the stop codon (peptide length excludes it). Allowing translation across the assumed end-to-start junction extends R05, R06, R07 to in-frame stops after 35, 29, 27 aa, respectively. I limited the search to one circuit. Allowing the junction does not change the longest complete code-1 candidate, which remains 36 aa.

Because the index library came from a fungus, I also assessed ORFs under code 4, in which UGA encodes tryptophan. I retained the AUG-only start rule to isolate the effect of changing the stop rule. Under code 4, the forward start at nt 113 reaches nt 646 (177 aa) rather than nt 157 (14 aa). There is no evidence here for a mitochondrial location or for translation of that ORF.

I used `BLASTP` [Camacho et al. 2009] to compare the longest complete linear ORF translations under the standard code (36 aa) and code 4 (177 aa) with reviewed fungal proteins in Swiss-Prot [UniProt Consortium 2025]. Neither had a significant match (best E-values of 4.4 and 6.9, respectively), so the search did not support a functional assignment for either candidate.

![Reading frames and predicted RNA pairing](img/Crater_vitis/genome_map.png)

Figure 1. Candidate reading frames in *Crater vitis* and predicted base pairs before and after shuffling. A. The upper 19 rows show the AUG-started candidates under the standard code. Forward candidates (F, teal) should be read from left to right, and reverse candidates (R, brown) should be read from right to left. Filled dots mark starts, ticks mark stops, and open circles mark the last base of the final whole codon in partial candidates. Labels give predicted peptide lengths, excluding the stop. The 10-aa scale bar spans 30 nt. The dashed row shows what happens if UGA encodes tryptophan (the candidate starting at nt 113 continues to the same stop as F11). None of these candidates is a confirmed CDS. B. Each dot marks a predicted base pair. Above the diagonal, the two teal bands each lead to a hairpin in *Crater vitis*. The earlier base is on the horizontal axis. I swapped the axes for the first dinucleotide shuffle (brown) so its 12 hairpins appear below the diagonal.

I scanned the contig and the same 9,999 whole-contig shuffles under the standard code and then with each stop codon treated as coding in turn. I generated the shuffles using a last-exit tree method [Jiang et al. 2008] that preserved dinucleotide counts and the first and last bases. For each sequence, I scanned both strands for the longest complete linear ORF, from AUG to the first in-frame stop. I tested this maximum, not the 163-aa increase in length of the ORF starting at nt 113. To calculate each one-sided *p*-value, I added one to the number of shuffles that matched or exceeded the observed maximum and divided by 10,000.

| Stop treated as coding | Observed maximum (aa) | Median of shuffled maxima (aa) | Shuffled maxima ≥ observed maximum | *p* |
|---|---:|---:|---:|---:|
| None (code 1) | 36 | 49 | 8,007 | 0.8008 |
| UGA (code 4) | 177 | 77 | 92 | 0.0093 |
| UAA | 73 | 74 | 5,144 | 0.5145 |
| UAG | 36 | 57 | 8,977 | 0.8978 |

All three changes raised the median in the shuffles. The increase was nearly as large for UAA as for UGA. Only the 177-aa ORF under code 4 was unusually long compared with shuffles scanned under the same rule.

For code 4, the *p*-values remained low when I shuffled within consecutive 100-nt or 50-nt blocks (*p* = 0.0146 and 0.0210, respectively). Each of the 4,999 shuffles per block size preserved dinucleotide counts and the first and last bases of each block. I chose to investigate this ORF after noticing its length, so I consider these comparisons exploratory. They do not establish that code 4 applies or that the RNA produces a protein.

### An Unbranched Fold in *Crater vitis*

To test whether base order affected folding energy, I compared the reported sequence with 39 random shuffles that preserved its base counts (but not dinucleotide frequencies). I generated the shuffles and folded all sequences as linear RNAs at 37 °C with `ViennaRNA` 2.8.0 [Lorenz et al. 2011].

The predicted minimum free energy (MFE) is -326.7 kcal/mol for the 791-nt sequence. The model pairs 624 bases (78.9%) and leaves 167 unpaired. In 133 pairs, the partners are separated by more than half the contig length. The shuffled MFEs ranged from -173.8 to -148.8 kcal/mol.

I noticed two descending bands above the diagonal in Figure 1B. The short one accounts for 21 nested pairs and the long one for 291. I can trace all 312 pairs from one hairpin to the other without taking a side branch. Bulges and internal loops interrupt the stems, so this is not one continuous helix.

To check for branches, I ignored unpaired bases in the dot-bracket structure. Nested pairs give one run of opening brackets followed by one run of closing brackets. Two such groups also form an unbranched path through the exterior region if the first closes completely before the second opens.

Since the contig ends may be arbitrary, I repeated the prediction assuming a circular RNA [Hofacker and Stadler 2006]. The circular fold was also unbranched and shared 308 of its 312 pairs with the linear fold. This agreement cannot establish circularity.

I folded the first 199 whole-contig shuffles from the ORF analysis as linear RNAs at 37 °C. These shuffles preserved dinucleotide counts. Their MFEs ranged from -207.2 to -163.1 kcal/mol (median -179.5 kcal/mol). The original MFE (-326.7 kcal/mol) was lower than all 199 shuffled MFEs (one-sided *p* = 0.005, adding one to the numerator and denominator).

To see how typical the shuffle in Figure 1B was, I counted hairpins in all the shuffled folds. They had 9 to 20 hairpins each (median 14), compared with 2 in *Crater vitis*. All 199 shuffled folds had branches. I chose to compare branching after seeing the two bands, so I consider this result exploratory.

Across the model's equilibrium ensemble for the original sequence, the expected fraction of paired bases was 77.4%. Of the 312 pairs in the MFE structure, 224 had pairing probabilities of at least 0.90. This included 99 of the 133 pairs separated by more than half the contig length. The pairing probabilities describe alternative folds in the model, not how often these pairs form in cells.

### Low Confidence in the Three-Dimensional Structure

I submitted the full 791-nt *Crater vitis* contig to `AlphaFold 3` (AF3) [Abramson et al. 2024] through AlphaFold Server, using the reported orientation and a single linear RNA chain (Figure 2). I did not model a circular RNA or an ORF product, and could not assign a conserved RNA structural domain.

All 5 AF3 diffusion samples had low confidence scores. No nucleotide reached a mean pLDDT of 70, and pTM ranged from 0.13 to 0.14. In the rank-0 model, 776 of 791 nucleotides fell below a mean pLDDT of 50. The model was more confident about the relative positions of nearby nucleotides than distant ones. Median PAE rose from 6.7 Å for pairs 1 to 5 nt apart to 31.6 Å for pairs at least 50 nt apart. Although AF3 flagged no significant clashes, I would still treat the apparent helical stretches as tentative.

![Confidence in the rank-0 RNA model](img/Crater_vitis/af3_confidence.png)

Figure 2. Confidence of the server rank 0 `AlphaFold 3` RNA model. A. The trace joins consecutive C4′ atoms, projected onto the first two principal components of their coordinates. Each segment's color shows the average pLDDT of its two nucleotides. Each nucleotide's score is the mean of its heavy-atom scores. Lighter colors indicate higher local confidence. The color key spans 15 to 65 on the full pLDDT scale of 0 to 100. B. Predicted aligned error (PAE) for the column nucleotide after alignment on the row nucleotide. Dark blue indicates lower predicted error, and pale blue indicates higher predicted error.

### Unresolved Lineage

For the Obelisk comparison, I used the January 2024 stringent sequence table in `Clustered_Obelisks.tar.gz` [Zheludev et al. 2025]. I counted each row separately for the sequence comparisons and checked every reference for exact 31-mer matches to *C. vitis* in either orientation, including matches that crossed the presumed end-to-start junction of either sequence. 0 of the 7,202 entries shared an exact 31-mer with the contig. An exact 31-mer search can miss distant relatives, and I did not test for an Oblin domain.

Obelisk-α has a predicted rod-like secondary structure [Zheludev et al. 2024]. To compare branching at the same length, I folded all 10 distinct 791-nt reference sequences as linear RNAs at 37 °C, keeping their published orientations and start positions. Five of these 10 folds were unbranched. The sequences came from just 6 clusters at 80% identity, so some are closely related. I do not know how common this shape is in other RNAs.

Among the 1,744 rows marked `cen_cen`, annotated `largest_cen_ORF` lengths range from 43 to 408 aa (median 220 aa), excluding terminal stops. The longest complete standard-code ORF in *C. vitis* (36 aa) is shorter than every annotated ORF in this subset. Reading UGA as tryptophan gives a 177-aa candidate within the reference range. It is difficult to directly compare ORF lengths because they are being called with different rules. Similar lengths would not directly show that the sequences are homologous or that the candidate ORF is translated.

I aligned one representative per Logan Circle cluster, for a total of 50 sequences.

I aligned nucleotides because *C. vitis* has no confirmed CDS. I ran `MAFFT` 7.526 [Katoh and Standley 2013] using FFT-NS-2 with orientation checking. I did not rotate contigs to a common circular origin. I then used the full, untrimmed alignment for a fast maximum-likelihood search in `IQ-TREE` 3.1.4 [Wong et al. 2026] with GTR+G4, seed 441, without estimating branch support. I used the R package `ape` [Paradis and Schliep 2019] to read and plot the tree and check its tips against the alignment.

`MAFFT` reverse-complemented 19 sequences, including *Crater vitis*, during its orientation check. The tree places *Crater vitis* next to `SRR16685778_17226` (Figure 3). The two contigs match at 427 of the 774 columns where both have bases (55%).

However, gaps account for 86.3% of the alignment. Only 500/13,756 columns contain bases from at least half the representatives. 0 contain bases from all 50. Only 274 of the 791 *Crater vitis* bases fall in those 500 better-occupied columns. With so little overlap, I cannot tell whether the aligned positions are homologous, so I would not use this tree to identify the closest relative of *Crater vitis*.

![Cluster tree and alignment occupancy](img/Crater_vitis/cluster_tree.png)

Figure 3. Placement of *Crater vitis* among Logan Circle cluster representatives. The mahogany dot marks `SRR18728787_89`, and each tip represents one cluster. This unrooted tree shows branching relationships without displaying branch lengths. Beside each tip, a strip records the fraction of positions containing bases in successive 100-column windows of the alignment. An all-gap window is white, a window with no gaps is black, and intermediate fractions are gray. For the shorter final window, I calculated the fraction using its actual width. The shading measures alignment occupancy, not sequence identity or read depth.

## Discussion

I would start looking for a host among wood-associated fungi because of the matches in the French isolate and Italian fungal pools, although pooling prevents me from assigning the Italian matches to a species [Nerva et al. 2019]. What surprised me was that all 312 predicted pairs fell along one unbranched path, a pattern I saw in 5 of 10 length-matched Obelisk sequences but in none of 199 dinucleotide shuffles. Reading UGA as tryptophan brings the longest complete ORF into the Obelisk centroid range (177 instead of 36 amino acids), but neither resemblance establishes translation or common ancestry.

## References

1. Barrett T et al. (2012). [BioProject and BioSample databases at NCBI: facilitating capture and organization of metadata](https://doi.org/10.1093/nar/gkr1163). Nucleic Acids Research 40: D57–D63.
2. Chikhi R et al. (2025). [Logan: Planetary-Scale Genome Assembly Surveys Life’s Diversity](https://www.biorxiv.org/content/10.1101/2024.07.30.605881v2). bioRxiv preprint, version 2.
3. Comont G et al. (2024). [Characterization of the RNA Mycovirome Associated with Grapevine Fungal Pathogens: Analysis of Mycovirus Distribution and Their Genetic Variability within a Collection of Botryosphaeriaceae Isolates](https://doi.org/10.3390/v16030392). Viruses 16: 392.
4. Abramson J et al. (2024). [Accurate structure prediction of biomolecular interactions with AlphaFold 3](https://doi.org/10.1038/s41586-024-07487-w). Nature 630: 493–500.
5. Katoh K, Standley DM (2013). [MAFFT multiple sequence alignment software version 7: improvements in performance and usability](https://doi.org/10.1093/molbev/mst010). Molecular Biology and Evolution 30: 772–780.
6. Lorenz R et al. (2011). [ViennaRNA Package 2.0](https://doi.org/10.1186/1748-7188-6-26). Algorithms for Molecular Biology 6: 26.
7. Nerva L et al. (2019). [Isolation, molecular characterization and virome analysis of culturable wood fungal endophytes in esca symptomatic and asymptomatic grapevine plants](https://doi.org/10.1111/1462-2920.14651). Environmental Microbiology 21: 2886–2904.
8. Nerva L et al. (2022). [The hidden world within plants: metatranscriptomics unveils the complexity of wood microbiomes](https://doi.org/10.1093/jxb/erac032). Journal of Experimental Botany 73: 2682–2697.
9. Słowińska M et al. (2020). [Transcriptome analysis of turkey (Meleagris gallopavo) reproductive tract revealed key pathways regulating spermatogenesis and post-testicular sperm maturation](https://doi.org/10.1016/j.psj.2020.07.031). Poultry Science 99: 6094–6118.
10. Wong TKF et al. (2026). [IQ-TREE 3: phylogenomic inference software using complex evolutionary models](https://doi.org/10.1093/molbev/msag117). Molecular Biology and Evolution 43: msag117.
11. Zheludev IN et al. (2024). [Viroid-like colonists of human microbiomes](https://doi.org/10.1016/j.cell.2024.09.033). Cell 187: 6521–6536.e18.
12. Zheludev I et al. (2025). [Files and analysis for: Viroid-like colonists of human microbiomes](https://purl.stanford.edu/wb363nt3637/version/4). Stanford Digital Repository, version 4.
13. Paradis E, Schliep K (2019). [ape 5.0: an environment for modern phylogenetics and evolutionary analyses in R](https://doi.org/10.1093/bioinformatics/bty633). Bioinformatics 35: 526–528.
14. Camacho C et al. (2009). [BLAST+: architecture and applications](https://doi.org/10.1186/1471-2105-10-421). BMC Bioinformatics 10: 421.
15. The UniProt Consortium (2025). [UniProt: the Universal Protein Knowledgebase in 2025](https://doi.org/10.1093/nar/gkae1010). Nucleic Acids Research 53.
16. Jiang M et al. (2008). [uShuffle: a useful tool for shuffling biological sequences while preserving the k-let counts](https://doi.org/10.1186/1471-2105-9-192). BMC Bioinformatics 9: 192.
17. Hofacker IL, Stadler PF (2006). [Memory efficient folding algorithms for circular RNA secondary structures](https://doi.org/10.1093/bioinformatics/btl023). Bioinformatics 22: 1172–1176.

## Viral Short Story

```
A few months later, Francis dropped his stained Converse on my desk.

"You launched an orbital strike on my mom's vineyard."

My AR glasses opened her claim. I'd approved it as routine contamination control.

He explained that he'd cleaned his shoes beside her vines after the spill. That row recovered, and his experiments suggested the RNA kept the fungus from damaging the plants. His lab file described 791 nucleotides, recovered from the fungus Neofusicoccum parvum, strain PER20, in Champagne, France.

"I told my supervisor. She sent UAVs to collect cultures. Then came the strike."

His lab belonged to our agriculture division, which now sold microbial protection by monthly subscription, with a minimum one-year commitment. The brochure showed his mom's vineyard. The sequencing run became public on 12 April 2022, and ten sequencing runs matched at the chosen Logan threshold, but we had destroyed her vines and kept the treatment behind a paywall. My signature was on the order.

Francis nudged the shoes towards me. "You gonna take these too?"

There was still soil in the treads. I changed the evidence entry to "clothing, returned to owner" and handed them back. My commission vanished as I printed his receipt.
```
