# An Exitialisly Exciting Find: Structural Characterization of *Serpens silva*, a Divergent *Amanita exitialis* Ambivirus

written by: [Emma Hong](https://github.com/emmah0ng)

[YouTube/Video Link to your presentation video](https://youtu.be/iTb_QYP0Q-I?si=qS2jljoZ50TXFpRo)

### *Serpens silva*

*From Latin* serpens *("serpent"), for a covalently closed circular genome that
resembles a serpent biting its own tail, and* silva *("forest"), for the forest
basidiomycetes and forest soils from which every member of its cluster was
recovered.*

![AI Cover-art](img/Serpens_silva/cover.jpeg)

## Abstract

Fungi host both conventional RNA viruses and viroid-like circular RNAs.
Ambiviruses sit between the two as they have circular genomes encoding an
RNA-dependent RNA polymerase while carrying self-cleaving ribozymes [Forgia et
al., 2023]. Each encodes only two proteins, ORF-A (RdRp) and ORF-B, both
indispensable for replication, yet ORF-B has no assigned function. Interest in
such viruses is sharpened by their hosts: lethal *Amanita* species produce
amatoxins for which there is no antidote. Herein, *Serpens silva*, a 4,940 nt
ambivirus recovered from a transcriptome of *Amanita exitialis*, is
characterized and shown that neither of its proteins is what it appears to be.
The genome is ambisense, with two hairpin-type ribozymes rather than the
hammerheads typical of the family. ORF-A retains all three catalytic palm
motifs, but structural alignment against poliovirus 3Dpol assigns only residues
111–531 to the polymerase core, leaving a ~170 aa acidic C-terminal domain
retained in all 26 ambivirus RdRps examined. Furthermore, ORF-B binds neither
its own viral hairpin nor a DNA control, as monomer or trimer. The virus carries
no toxin-pathway sequence and does not track cyclopeptide capacity across its
host's relatives, leaving two conserved, essential proteins whose molecular
function remain open.

## Results

### Discovery of *Serpens silva* in a lethal mushroom transcriptome

*Serpens silva* (BK065413.1) originates from *Amanita exitialis* RNA-seq run 
SRR9929233 (SAMN12530717, PRJNA559297), sequenced by Hunan Normal University 
to mine cyclopeptide toxin (MSDIN) and prolyl oligopeptidase (POP) genes across 
eight amanitin-producing fungi [He et al., 2020]. It was subsequently assembled as 
a Third Party Assembly (TPA) in a landmark study of fungal ambiviruses—hybrid infectious
agents combining RNA virus and viroid-like ribozyme features [Forgia et al., 2023].

### A divergent lineage circulating across forest basidiomycetes

A blastx query of the 4,940 nt contig matched an ambivirus RdRp (40.9% identity,
E = 8e-130) on one strand and a conserved ORF-B on the other, together covering
~80% of the genome, so *Serpens silva* was hypothesized to be a novel ambivirus.
A single contig can be chimeric, however, so the five other members of cluster
257343 were examined. All six share ≥80% nucleotide identity, span 4,640–4,802
nt, carry an ORF-A of 672–748 aa, and derive from unrelated runs across three
basidiomycete orders - *A. exitialis* and *Lentinula raphanica* (Agaricales),
*Suillus pseudogranulatus* (Boletales) and *Earliella scabrosa* (Polyporales) -
together with soil (SRR14851300) and rhizosphere (SRR7142026) metagenomes.
Detection across six independent studies and six BioProjects
excludes laboratory contamination or barcode bleed.

To place the cluster among described viruses, the six ORF-A proteins and all
named ambivirus RdRps retrieved from NCBI Protein were aligned with MAFFT,
trimmed with BMGE, and used to infer a FastTree phylogeny (NGPhylogeny.fr
One-Click workflow).

![](img/Serpens_silva/fig1.png)

**Figure 1.** Maximum-likelihood phylogeny of ORF-A (RdRp) proteins from the six
cluster 257343 contigs and all named ambivirus RdRps (MAFFT → BMGE → FastTree,
NGPhylogeny.fr One-Click), rooted on *Cryphonectria parasitica* mitovirus 1
(red). The index sequence SRR9929233 (yellow) and the five other cluster members
(blue) fall in a single clade together with five unclassified *Ambivirus* sp.
TPA sequences, separate from the *Heterobasidion*, *Pleurotus*, *Diaporthe* and
downy-mildew-associated ambiviruses.

The cluster resolves as one clade whose closest relatives are themselves
uncharacterised metagenomic assemblies, and which is distinct from every named
fungal ambivirus. *Serpens silva* is therefore a divergent lineage with a
forest-fungal host range rather than a single-host virus.

### Host specificity within the genus

He et al. [2020] observed that lethal *Amanita* species uniquely encode numerous
uncharacterized cyclopeptides beyond amanitin, so if the virus had co-diverged
with these lineages it should recur across PRJNA559297. The eight run accessions
reported in that study were queried against the `26seq_clusters` and
`26seq_sraRunInfo` catalogues of complete circular elements. Circular ambivirus
assemblies were recovered only from *A. exitialis*, and were absent from *A.
fuliginea*, *A. molliuscula*, *A. oberwinklerana*, *A. pallidorosea*, *A.
rimosa*, *A. subpallidorosea* and *Lepiota venenata*, despite equal or greater
sequencing depth in every negative library (6.25–10.24 Gb versus 6.67 Gb).
Co-divergence is therefore rejected. Because the catalogue contains only fully
circularised contigs, a virus present below the assembly threshold cannot be
excluded without read-level mapping.

### Virus genome

Six-frame open reading frame prediction returns two dominant, non-overlapping
ORFs on opposite strands- the classic ambisense architecture. ORF-B (410 aa,
uncharacterized) occupies nt 118–1,350 on the plus strand and ORF-A/ORF29 (701
aa, RdRp) occupies nt 2,066–4,171 on the minus strand, together 3,339 nt or
67.6% of the genome. Both are CDS-complete. The largest remaining ORF is 114 aa
and lies antisense to ORF-A, consistent with a reverse-frame artifact rather than
a third gene. Genome GC is 48.04% and 500-nt windows span 45.0–51.6%,
indistinguishable from the *A. exitialis* unigene set (49.75%), giving no
compositional evidence of a host-derived segment. No poly-A tract is present at
either end, consistent with the circularity established by 5′–3′ k-mer overlap
[Forgia et al., 2023].

![](img/Serpens_silva/fig3.png)

**Figure 3.** Circular genome map of *Serpens silva* (SRR9929233_3600, 4,940 bp).
ORF-B (yellow, plus strand, nt 118–1,350, 410 aa) and ORF29/RdRp (purple, minus
strand, nt 2,066–4,171, 701 aa) are arranged head-to-head in ambisense
orientation, separated by a 715 nt intergenic region containing both RF04190
ribozymes (cyan, plus strand; green, minus strand). Both ORFs are CDS-complete. Annotated with SnapGene. 

![](img/Serpens_silva/fig4.png)

**Figure 4.** Linear map of the same genome with GC content in 50-nt windows.
Mean GC is 48.04% with no region deviating from the host transcriptome (49.75%),
i.e. no compositional evidence of a host-derived segment. Flanking dots denote
genome circularity.Annotated with SnapGene.

Infernal `cmscan` against Rfam identified two self-cleaving ribozymes, one per
strand, both inside the 715 nt intergenic region: nt 1,427–1,536 (110 nt) on the
plus strand and nt 1,910–2,012 (103 nt) on the minus strand. Their placement
bracketing the intergenic spacer rather than either ORF is the architecture
expected for rolling-circle unit processing. Against expectations, paired
hammerhead ribozymes as found in ~60% of ambivirus sOTUs [Forgia et al., 2023],
were not found as both hits are hairpin-type (RF04190), departing from
the family norm.

![](img/Serpens_silva/fig1.5.png)

**Figure 1.5.** Predicted secondary structures of the two ribozymes (RNAfold,
coloured by base-pair probability). **(A)** plus-strand ribozyme, nt 1,427–1,536
(110 nt). **(B)** minus-strand ribozyme, nt 1,910–2,012 (103 nt). Both adopt the
rod-like stem-loop architecture typical of self-cleaving ribozymes and lie within
the intergenic region.

### ORF-A encodes a divergent but catalytically intact RdRp

ORF search identified ORF29 (701 aa), matching the ~700 aa expected for an
ambivirus RdRp. A blastp search against `nr` returned other *Ambivirus* sp. RdRps
from the Forgia TPA dataset (DBA52930.1, DBA52986.1, DBA53488.1) at only
37.7–41.0% amino acid identity (E ~ 4e-138).

NCBI CD-Search returned no domains at all, as expected for a protein this diverged, and InterProScan
recovered a single hit, PF22212 (CPV central polymerase domain), spanning aa
59–459. The catalytic motifs were located by alignment to reference ambivirus RdRps in AliView: Motif A (catalytic
and gating Asp) at aa 335–347, Motif B at aa 391–403 and Motif C (GDD) at aa
416–418, corresponding to alignment columns 497–500, 573–580 and 612–614. The GDD
triad is invariant across all 26 aligned ambivirus RdRps (4.32 bits), so the
polymerase is catalytically competent. Foldseek on the AlphaFold model returned ~20 ambivirus RdRps at probability 1.00 with a best hit
of only 28.8% sequence identity - the signature of a conserved fold in a fast-evolving sequence.

![](img/Serpens_silva/fig2.png)

**Figure 2.** Catalytic palm motifs of ORF-A. *Top*: AlphaFold model with motifs
A, B and C highlighted. *Middle*: per-column conservation (information content,
bits) across a 26-sequence MAFFT alignment of ambivirus RdRps, with motif
positions marked on the domain schematic (alignment columns 497–500, 573–580,
612–614; v1 and v2 are the intervening variable regions; plotted in R, code in
`data/`). *Bottom*: sequence logos for each motif generated with WebLogo; the GDD
triad of motif C is invariant across all 26 sequences.

PF22212 covers only aa 59–459 of a 701 aa protein, leaving ~240 residues
unannotated and motivating the structural work below.

### Most of the polymerase is not just a polymerase

If the unannotated flanks are divergent extensions of the polymerase itself, they
should superimpose on canonical RdRp structures; if they are something else, they
should not. ORF-A was pairwise-aligned in DALI against three deliberately
different references - poliovirus 3Dpol (the catalytic benchmark), *Armillaria
mellea* ambi-like virus 1 (the closest Foldseek neighbour) and BmCPV (the source
of the PF22212 call) - and the superpositions overlaid in ChimeraX.

| Reference | Z-score | RMSD (Å) | Aligned residues | Sequence identity |
| --- | --- | --- | --- | --- |
| *Armillaria mellea* ambi-like virus 1 | 40.0 | 2.7 | 609 | 32% |
| Poliovirus 3Dpol | 12.8 | 4.2 | 291 | 11% |
| BmCPV RdRp | 12.4 | 4.7 | 341 | 8% |

Table: Structural alignment of ORF-A against three polymerase references (DALI).

![](img/Serpens_silva/fig5.png)

**Figure 5.** DALI superpositions of *Serpens silva* ORF-A (grey) on three
references, rendered in ChimeraX: poliovirus 3Dpol (1RA6, cyan; Z = 12.8, 291
residues aligned), *Armillaria mellea* ambi-like virus 1 RdRp (A0A8D9UGM3, pink;
Z = 40.0, 609 aligned) and BmCPV RdRp (6TY8, PF22212, yellow; Z = 12.4, 341
aligned). Catalytic motifs A, B and C are coloured. Only the ambivirus reference
covers the C-terminal region; the poliovirus and BmCPV alignments leave residues
532–701 unmatched.

The poliovirus alignment partitions the protein cleanly: residues 111–531 map
onto the fingers–palm–thumb core, while 1–110 and 532–701 are unaligned, yet
532–701 aligns in the ambivirus reference. A region that classical polymerases
lack but ambiviruses retain must be doing something ambivirus-specific- an effort to name it was attempted and failed informatively three times.

First, the flanks are not a helicase or methyltransferase: Foldseek searches of
the isolated N- and C-terminal regions returned only low-confidence matches to
helix-rich transcriptional regulators, excluding the canonical viral accessory
domains. Second, the C-terminal domain is not a direct RNA-binding clamp.
Coulombic surface mapping in ChimeraX shows the catalytic channel is basic, as
expected for a surface gripping an RNA backbone, but 532–701 is strongly acidic,
and an acidic surface repels RNA.

![](img/Serpens_silva/fig6.png)

**Figure 6.** Coulombic electrostatic surface of ORF-A (red = acidic, blue =
basic, ±10 kcal·mol⁻¹·e⁻¹) with the superimposed poliovirus 3Dpol core (cyan
ribbon) for reference. The catalytic channel is basic, as expected for an
RNA-binding surface, whereas the C-terminal domain extending beyond the
poliovirus core is strongly acidic.

Third, the domain is not a binary ORF-A/ORF-B scaffold. If the acidic C-terminus
recruited ORF-B by electrostatic complementarity, AlphaFold3 multimer modelling
should resolve the interface; instead it returned ipTM = 0.15 with inter-chain
PAE above 25 Å.

![](img/Serpens_silva/fig7.png)

**Figure 7.** AlphaFold3 multimer prediction of the ORF-A/ORF-B heterodimer
(ipTM = 0.15, pTM = 0.57). The PAE matrix shows well-resolved intra-chain blocks
(ORF-B, residues 1–410; ORF-A, 411–1,110) but uniformly high inter-chain error
(> 25 Å), indicating no predicted binary interface.

Having excluded accessory enzymatic domains, direct RNA clamping and a binary
ORF-B complex, three testable possibilities remain: the acidic C-terminus funnels
RNA electrostatically toward the basic catalytic channel; it recruits an
unmodelled host fungal factor; or it contacts ORF-B only when bridged by the
circular genome, which a two-chain prediction cannot capture.

### ORF-B is a conserved nucleoprotein that does not bind a hairpin

AlphaFold3 modelling of the 410 aa ORF-B produced a well-folded, two-domain
protein (pTM = 0.62), with the PAE matrix resolving an N-terminal domain (~aa
1–154) and a C-terminal domain (~aa 155–410) separated by a flexible boundary.
Full-length structural homology searching against BFVD_V3 with Foldseek returned
22 ambivirus nucleoprotein/ORF-B hits at probability 1.00 (E-values to 5.44e-27),
led by *Armillaria ectypa* ambi-like virus 1 nucleocapsid protein at 21.8%
sequence identity. Querying aa 1–154 and aa 155–410 separately returned no
significant hits (probability 0.00), so recognition depends on the intact
two-domain unit. The fold is conserved clade-wide despite negligible sequence
identity, confirming a bona fide ambivirus ORF-B (high confidence).

A nucleocapsid-like fold predicts nucleic-acid binding, so it was tested directly. A native 29-nt viral stem-loop from the intergenic
region (nt 1,769–1,797) was co-folded with monomeric ORF-B in AlphaFold3,
alongside a sequence-matched DNA hairpin as a specificity control. Monomeric
binding to the viral stem-loop was not supported (ipTM = 0.09, pTM = 0.59–0.60,
featureless off-diagonal PAE), and the DNA control scored similarly (ipTM =
0.06), so the failure is not an RNA/DNA discrimination effect. Because
nucleoproteins usually act as oligomers, the homotrimer was modelled next: the
two-domain fold was preserved per subunit but the inter-chain interface was poor
(ipTM = 0.19, pTM = 0.32, off-diagonal PAE ~20–25 Å), and adding either hairpin
did not improve assembly (ipTM = 0.19–0.20).

![](img/Serpens_silva/fig8.png)

**Figure 8.** AlphaFold3 nucleic-acid co-folding of ORF-B. **(A)** monomer with
the native 29-nt viral stem-loop, nt 1,769–1,797 (ipTM = 0.09, pTM = 0.59).
**(B)** monomer with a sequence-matched DNA hairpin control (ipTM = 0.06, pTM =
0.60). **(C)** homotrimer with the RNA hairpin (ipTM = 0.20, pTM = 0.33).
**(D)** homotrimer with the DNA hairpin (ipTM = 0.19, pTM = 0.31). In every case
the nucleic acid sits apart from the protein with featureless off-diagonal PAE.

Guo et al. [2026] showed that *Fusarium graminearum* ambivirus 1 ORF-B is an
essential 643 aa protein comprising four subdomains, including an RRM-like fold
and a catalytically inactive RdRP palm, so comparable features were expected here.
However, *Serpens silva* ORF-B is a streamlined two-domain
homolog whose conserved global fold supports the same essential role, while its
failure to engage a short base-paired hairpin points toward unpaired ssRNA
recognition, higher-order RNA-templated oligomerisation, or assembly as a
replication cofactor with ORF-A. A hypothesis worth pursuing is
that ORF-B acts as an RNP/packaging or replication cofactor rather than a virion
shell, since the fold is nucleocapsid-like but the genome replicates as naked
circular RNA.

### The virus does not explain the toxicity of its host

This question was of particular interest because invasive death cap mushrooms
(*Amanita phalloides*) have spread across Vancouver over the past decade, killing
pets and occasionally people, and a mycovirus that weakened them would be of
practical value. Two hypotheses follow from the biology of the host.

**Hypothesis 1: the virus acts as a vector for horizontal transfer of
MSDIN/POPB toxin genes.** Six-frame translations of the genome were scanned for
the diagnostic motifs of both pathway components. The MSDIN precursor N-terminus
(`MSDIN`), the α-amanitin core octapeptide (`IWGIGC`), the phallotoxin core
(`AWL..CP`), the MSDIN recognition motif and the S9 prolyl oligopeptidase
nucleophile elbow (`G.S.GG`) are absent from every frame; for reference, the *A.
exitialis* α-amanitin precursor is `MSDINATRLP|IWGIGCNP|CVGDDVTSVLTRGEA` [He et
al., 2020]. Nor is there coding room: POPB is ~730 aa (~2.2 kb of CDS) and the
largest non-viral ORF in the genome is 114 aa. Combined with the absence of
reverse transcriptase or integrase in ambiviruses, this excludes the virus as a
vector and leaves retroelement- or transposon-mediated transfer as the
parsimonious explanation.

**Hypothesis 2: infection correlates with cyclopeptide capacity.** Per-species
MSDIN counts were taken from Table 2 of He et al. [2020] and cross-referenced
against the presence/absence screen described above. ORF-A was additionally used
as a tblastn query against the reads of the seven negative runs, to catch
anything below the circular-assembly threshold.

| Species | MSDIN genes | SRA run | Clean bases (Gb) | Ambivirus |
| --- | --- | --- | --- | --- |
| *A. pallidorosea* | 25 | SRR9937866 | 6.25 | – |
| *A. exitialis* | 19 | SRR9929233 | 6.67 | **+** (471.97×) |
| *A. subpallidorosea* | 19 | SRR9943549 | 10.24 | – |
| *A. fuliginea* | 18 | SRR9937194 | 6.55 | – |
| *A. rimosa* | 18 | SRR9943992 | 6.57 | – |
| *A. molliuscula* | 9 | SRR9937646 | 6.32 | – |
| *L. venenata* | 2 | SRR9943552 | 8.47 | – |
| *A. oberwinklerana* | 0 | SRR9937816 | 6.59 | – |

The virus-positive species is not the MSDIN-richest; it ranks second, behind
virus-free *A. pallidorosea* with 25 genes. The read-level search also added nothing
significant: only weak hits in *L. venenata* (25 reads, 40.8 bits, E =
0.015–0.029, 43–49% identity over ~40 aa), confined to the conserved palm region
and without nucleotide-level support, which are best read as cross-matches to the
universal RdRp core rather than a detection. Hypothesis 2 is
therefore rejected as stated: the richest cyclopeptide repertoire belongs to an
uninfected species, and the only hint of ambivirus-like sequence elsewhere falls
in the poorest. An effect on MSDIN expression rather than gene content remains
possible, and would require virus-cured isogenic lines to test.

## Discussion

*Serpens silva* has the expected ambivirus architecture with a 4,940 nt circular
ambisense genome, two essential ORFs, and ribozymes in the intergenic region,
although interestingly, its ribozymes are hairpin-type rather than the paired
hammerheads found in ~60% of ambivirus sOTUs [Forgia et al., 2023]. Both proteins
are only partly explained: structural alignment against poliovirus shows that
only residues 111–531 of ORF-A correspond to the polymerase core, leaving a ~170
aa acidic C-terminal domain retained in all 26 ambivirus RdRps examined, while
ORF-B is an unambiguous ambivirus nucleoprotein by fold (22 Foldseek hits,
probability = 1.00) that nonetheless failed to bind its own 29-nt viral hairpin
(ipTM = 0.09). Infection did not correlate with the host's cyclopeptide capacity,
but determining whether ambivirus infection modulates toxin output, analogous to
hypovirulence-inducing *Cryphonectria parasitica* ambivirus 1 (CpAV1), could
inform future biocontrol strategies against invasive *A. phalloides*.

## References

Abramson, J., et al. (2024). Accurate structure prediction of biomolecular interactions with AlphaFold 3. *Nature*, 630, 493–500.

Altschul, S. F., Gish, W., Miller, W., Myers, E. W., & Lipman, D. J. (1990). Basic local alignment search tool. *Journal of Molecular Biology*, 215(3), 403–410.

Babaian, A., & Edgar, R. (2022). Ribovirus classification by a polymerase barcode sequence. *PeerJ*, 10, e14055.

Camacho, C., et al. (2009). BLAST+: architecture and applications. *BMC Bioinformatics*, 10, 421.

Chikhi, R., et al. (2025). Logan: planetary-scale genome assembly surveys life's diversity.

Criscuolo, A., & Gribaldo, S. (2010). BMGE (Block Mapping and Gathering with Entropy): a new software for selection of phylogenetic informative regions from multiple sequence alignments. *BMC Evolutionary Biology*, 10, 210.

Forgia, M., et al. (2023). Hybrids of RNA viruses and viroid-like elements replicate in fungi. *Nature Communications*, 14, 2591.

Guo, Y., et al. (2026). A newly established reverse genetic system for a circular RNA virus reveals new requirements for infection and its biocontrol potential. *Science Advances*, 12(36), eaed1511.

He, Z., Long, P., Fang, F., Li, S., Zhang, P., & Chen, Z. (2020). Diversity of MSDIN family members in amanitin-producing mushrooms and the phylogeny of the MSDIN and prolyl oligopeptidase genes. *BMC Genomics*, 21, 440.

Holm, L. (2022). Dali server: structural unification of protein families. *Nucleic Acids Research*, 50(W1), W210–W215.

Jones, P., et al. (2014). InterProScan 5: genome-scale protein function classification. *Bioinformatics*, 30(9), 1236–1240.

Jumper, J., et al. (2021). Highly accurate protein structure prediction with AlphaFold. *Nature*, 596, 583–589.

Kalvari, I., et al. (2021). Rfam 14: expanded coverage of metagenomic, viral and microRNA families. *Nucleic Acids Research*, 49(D1), D192–D200.

Katoh, K., & Standley, D. M. (2013). MAFFT multiple sequence alignment software version 7: improvements in performance and usability. *Molecular Biology and Evolution*, 30(4), 772–780.

Kim, R. S., & Steinegger, M. (2025). BFVD: a repository of predicted viral protein structures. *Nucleic Acids Research*.

Larsson, A. (2014). AliView: a fast and lightweight alignment viewer and editor for large datasets. *Bioinformatics*, 30(22), 3276–3278.

Lemoine, F., et al. (2019). NGPhylogeny.fr: new generation phylogenetic services for non-specialists. *Nucleic Acids Research*, 47(W1), W260–W265.

Lorenz, R., et al. (2011). ViennaRNA Package 2.0. *Algorithms for Molecular Biology*, 6, 26.

Marchler-Bauer, A., & Bryant, S. H. (2004). CD-Search: protein domain annotations on the fly. *Nucleic Acids Research*, 32(W1), W327–W331.

Nawrocki, E. P., & Eddy, S. R. (2013). Infernal 1.1: 100-fold faster RNA homology searches. *Bioinformatics*, 29(22), 2933–2935.

Pettersen, E. F., et al. (2021). UCSF ChimeraX: structure visualization for researchers, educators, and developers. *Protein Science*, 30(1), 70–82.

Price, M. N., Dehal, P. S., & Arkin, A. P. (2010). FastTree 2 — approximately maximum-likelihood trees for large alignments. *PLoS ONE*, 5(3), e9490.

Sayers, E. W., et al. (2025). Database resources of the National Center for Biotechnology Information. *Nucleic Acids Research*, 53(D1).

van Kempen, M., et al. (2024). Fast and accurate protein structure search with Foldseek. *Nature Biotechnology*, 42, 243–246.

# Viral Short Story

```
Francis was used to working late, but this was rough. As he was pipetting 
Sample 31337, the glare of the rising sun blinded him, and instinctivly his grip
tightened. A single drop of the sample fell past his bench unnoticed, the goo
soaking into his converse.

This was the beginning, but the significance of this day would not be felt
until months later, and by then it was too late. Everything changed...

Alas, Francis did not know the fated drop held a long winding ribbon... 
Called the ambivirus, this ribbon **infects the lethal death cap mushroom Amanita exitialis** of the Great Forest of China. Different from the short sweet ribbons Francis knew so well, this **single strand spanned thousands of base pairs, circling in on iself** inconspicouously, by masters dedicated to the study of such beings, it is described as a **hybrid, bridging what is known as a viroid-like element with the well accustomed RNA virus**. The drop glistened under the rising sun, illuminating the curious ends of the ribbon; **a pair of one on each end** working in tandem to roll and unroll the ribbon, giving rise to new ribbons. And if one was to look closer into this circular circus, they would see this **ambisense strand nuturing a well-loved RdRp whilst the opposite strand gave birth to a strange creature that no master knows of.**

Francis rubbed his eyes and departed from his stone-walled apothecary, the tingling of the copper bells alerting him that his counsel was requested by the king. As his droplet carrying feet shuffles hurridly, whispers follow him about a mysterious death spreading across the country, ever since the merchants arrived from a certain forest in the East..
```