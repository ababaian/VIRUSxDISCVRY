# Mussel Memory: A Novel Kolmiovirus *Hydra profunda* Flexes Its Viral Mussels in Deep-sea Bivalves
written by: [nseneklova](https://github.com/nseneklova)

[YouTube/Video Link to the presentation video](https://videolink.goes.here)

### Hydra profunda
*The genus name, Hydra, derives from the Greek hýdra (ὕδρα), meaning “water serpent,” and alludes to the aquatic hosts and the multi-headed serpent of Greek mythology, whose breath, blood and scent were deadly. This references the killing potential of delta viruses. The species epithet, profunda, is the feminine form of the Latin profundus, meaning “deep,” in reference to the deep-sea mussels in which the element occurs. Together, the name means “deep water serpent,” reflecting the element’s habitat and potentially harmful association with its hosts.*

![Generative AI Cover-art](img/Hydra_profunda/cover_art.jpg)

## Abstract

Members of the family Kolmioviridae (realm Ribozyviria) are covalently closed 
circular RNA agents characterized by rod-like secondary structures, self-cleaving 
ribozymes, and a single encoded protein, the delta antigen ($\delta$Ag) 
[Kuhn et al., 2024; Netter et al., 2021]. Although recent metatranscriptomic surveys
have expanded the known host range of kolmioviruses beyond human hepatitis D virus (HDV)
to diverse vertebrates and a handful of terrestrial and coastal invertebrates, whether
these viroid-like agents persist in extreme deep-sea ecosystems or marine mussels has
remained unknown [De La Peña et al., 2021; Miyata et al., 2026]. Here, we report the
discovery and complete circular genome characterization of *Hydra profunda*, a novel
kolmiovirus identified in gill metatranscriptomes of two sympatric deep-sea bathymodioline
mussels, *Gigantidas platifrons* and *Bathymodiolus japonicus*, from hydrothermal vent
and cold seep habitats [Sun et al., 2022; Tame et al., 2023].
Both 1,555(6)-nucleotide circular genomes fold into unbranched rod-like structures 
(>70% base pairing), harbor opposite-facing genomic and antigenomic type III hammerhead
ribozymes, and encode a 194-amino-acid $\delta$Ag. Structural modeling using AlphaFold3
and comparative domain mapping reveal that *H. profunda* $\delta$Ag preserves the 
canonical N-terminal coiled-coil assembly domain—forming ring-like octamers and a 
central short linear motif (SLiM)-like domain, yet exhibits a striking divergence 
in its RNA-binding helix-loop-helix region by lacking the classic arginine-rich 
motifs (ARMs) typical of mammalian HDV [Zuccola et al., 1998; Itskanov et al., 2026]. 
Bayesian phylogenetic inference places *H. profunda* within a well-supported 
"water-associated clade" alongside amphibian, fish, and waterfowl kolmioviruses, 
supporting an ancient aquatic evolutionary radiation. These findings establish 
deep-sea chemosynthetic holobionts as previously overlooked reservoirs of Ribozyviria
and demonstrate how core $\delta$Ag tertiary architecture is maintained despite 
substantial primary sequence plasticity.

## Results

### Detailed information about the datasets

The two assigned contigs (SRR15274834_2691, DRR468857_802) are associated with the 
BioProject PRJNA750127, submitted by the Institute of Oceanology, Chinese Academy of 
Sciences and BioProject PRJDB15847, submitted by the Institute for Extra-cutting-edge Science 
and Technology Avant-garde Research (X-star), Japan Agency for Marine-Earth Science 
and Technology, respectively. 

BioProject PRJNA750127 is associated with two studies perfomed by the same research team:
Sun et al. (2022), which in directly linked on the BioProject's page and Sun et al. (2023), which
which was identified during subsequent literature review [Sun et al., 2022; Sun et al., 2023].
Although BioProject PRJDB15847 does not directly list any associated publication 
its NCBI summary page, cross-referencing its accession range (DRR468852 to DRR468866) 
in the Data and Materials Availability section confirmed that it originates from 
Tame et al. (2023) [Tame et al., 2023].

```
Whole citations of the studies with links:

Sun, Y., Wang, M., Zhong, Z., Chen, H., Wang, H., Zhou, L., Cao, L., Fu, L., Zhang, 
H., Lian, C., Sun, S., & Li, C. (2022). Adaption to hydrogen sulfide-rich environments: 
Strategies for active detoxification in deep-sea symbiotic mussels, Gigantidas 
platifrons. Science of The Total Environment, 804, 150054. 
https://doi.org/10.1016/j.scitotenv.2021.150054

Sun, Y., Wang, M., Chen, H., Wang, H., Zhong, Z., Zhou, L., Fu, L., Li, C., & 
Sun, S. (2023). Insights into symbiotic interactions from metatranscriptome 
analysis of deep-sea mussel Gigantidas platifrons under long-term laboratory 
maintenance. Molecular Ecology, 32(2), 444–459. https://doi.org/10.1111/mec.16765

Tame, A., Maruyama, T., Ikuta, T., Chikaraishi, Y., Ogawa, N. O., Tsuchiya, M., 
Takishita, K., Tsuda, M., Hirai, M., Takaki, Y., Ohkouchi, N., Fujikura, K., & 
Yoshida, T. (2023). mTORC1 regulates phagosome digestion of symbiotic bacteria 
for intracellular nutritional symbiosis in a deep-sea mussel. Science Advances, 
9(34), eadg8364. https://doi.org/10.1126/sciadv.adg8364
```
The original studies investigate the molecular mechanisms enabling deep-sea 
bathymodioline mussels (*Gigantidas platifrons* and *Bathymodiolus japonicus*) to 
survive in extreme chemosynthetic environments and maintain intracellular bacterial 
symbioses. All three papers share a focus on deep-sea mussel physiology and rely 
heavily on high-throughput transcriptomic or metatranscriptomic sequencing of gill 
tissues to uncover host–microbe homeostasis [Sun et al., 2022; Sun et al., 2023; Tame et al., 2023].

During further inspection of these datasets, a novel, previously undescribed
viral sequence has been identified, which I named *Hydra profunda*. The viral element
was identified in two distinct bivalve species of the same family Modiolidae: *Gigantidas platifrons*
and *Bathymodiolus japonicus*. Within the primary BioProjects, full-length circular
genomes were detected in one run each: SRR15274834 (PRJNA750127) and DRR468857 
(PRJDB15847). Both datasets originate from Illumina paired-end RNA-seq libraries:
Illumina HiSeq 2500 in PRJNA750127 (SRR15274834: 36.3M spots, 10.9G bases, 4.1 Gb)
and Illumina HiSeq X Ten in PRJDB15847 (DRR468857: 39.3M spots, 11.9G bases, 5.6 Gb).

To verify whether this viral sequence occurs in additional datasets or host species,
I queried the Logan Search algorithm, MetaGraph, and PebbleScout across all available
SRA databases. Initial searches using a sequence similarity threshold of 0.5 yielded
no significant hits outside the two index datasets. Lowering the Logan search threshold
to 0.25 against the translated delta antigen ($\delta$Ag) sequence recovered partial
viral contigs in SRR15292459 (contig SRR15292459_275753, length: 259 nt) under BioProject
PRJNA750573—which belongs to the same G. platifrons study series [Sun et al., 2022; Sun
et al., 2023]—and in DRR468855 (contigs DRR468855_26665, length: 757 nt; DRR468855_119618,
length: 638 nt) from the B. japonicus study [Tame et al., 2023]. No additional full-length
circular contigs were recovered in other taxa, indicating with moderate confidence that 
*H. profunda* is specifically associated with deep-sea bathymodioline mussels.

### Ecology of the hosts

Because gill metatranscriptomes sequence both host epithelial cells and their 
dense intracellular methanotrophic endosymbionts simultaneously [Sun et al., 2023;
Tame et al., 2023], I initially considered whether *H. profunda* infects the mussel
host or its gill-associated bacteria (especially given that bacteriophages actively
interact with methanotrophic symbionts in *G. platifrons* gills [Zhang et al., 2024]).
However, all known members of the realm Ribozyviria infect eukaryotic animals—relying
on host DNA-dependent RNA polymerase II for rolling-circle replication—and novel 
mollusk-associated kolmioviruses were recently discovered in the gastropod *Babylonia areolata* 
and the pearl oyster *Pinctada imbricata* [Kuhn et al., 2024; Miyata et al., 2026].
I therefore conclude with moderate-to-high confidence that the true hosts of *H. profunda*
are the bivalve mollusks rather than their bacterial symbionts.

*Bathymodiolus japonicus* is endemic to chemosynthetic ecosystems around Japan, including
cold seeps in Sagami Bay and hydrothermal vents in the Okinawa Trough at depths of ~705–1,170 m,
where it relies on intracellular methane-oxidizing bacteria for nutrition [Tame et al., 2023].
*Gigantidas platifrons* (formerly classified within *Bathymodiolus*) co-occurs sympatrically
with *B. japonicus* across cold seeps (such as Formosa Ridge in the South China Sea) and
hydrothermal vents (such as Iheya North Knoll in the Mid-Okinawa Trough) [Sun et al., 2022].
While viral-like inclusions and double-stranded DNA viruses have previously been observed
in deep-sea *Bathymodiolus* and *Gigantidas* tissues [Ward et al., 2004; Zhang et al., 2024],
no circular RNA agents of Ribozyviria have previously been described in deep-sea mussels.

### Characterization of the viral sequences and their genome

To determine whether the two assigned contigs (SRR15274834_2691 and DRR468857_802)
matched any known sequences, both were queried against the NCBI Nucleotide collection (nr/nt)
using BLASTn with default Megablast parameters [Camacho et al., 2009; Zhang et al., 2000],
yielding no significant nucleotide similarity. Open reading frames (ORFs > 60 amino acids)
were then predicted using NCBI ORFfinder.

For contig SRR15274834_2691 (*Gigantidas platifrons*), three ORFs longer than 60 aa were detected:

```
- ORF 2: start position = 1208, end position = >1555, length: 348 nt, 115 aa, positive strand
- ORF 4: start position = 747, end position = 956, length: 210 nt, 69 aa, positive strand
- ORF 10: start position = 1122, end position = 922, length: 201 nt, 66 aa, negative strand
```
Querying these translated ORFs against the NCBI non-redundant protein database (nr) 
via BLASTp [Camacho et al., 2009] revealed that all top 100 hits for ORF 2 belonged
to *Hepatitis delta virus* (HDV) delta antigen, with the highest-identity match to a 
large delta antigen from HDV (search date: 27 November 2026; accession: SCC98311.1;
percent identity: 33.33%; query coverage: 93%; e-value: $7 \times 10^{-5}$). No significant
similarity was found for the two shorter ORFs.

The same workflow was applied to contig DRR468857_802 (*Bathymodiolus japonicus*), identifying three ORFs > 60 aa:

```
- ORF 1: start position = 143, end position = 532, length: 390 nt, 129 aa, positive strand, frame 2
- ORF 6: start position = 402, end position = 64, length: 339 nt, 112 aa, negative strand, frame 2
- ORF 4: start position = 1435, end position = 1238, length: 198 nt, 65 aa, negative strand, frame 1
```
BLASTp searches [Camacho et al., 2009] of these linear ORFs yielded only spurious, 
non-significant hits: ORF 1 matched a hypothetical protein from the fungus *Rhizoctonia solani* 
(search date: 27 November 2026, accession: KAJ1303995.1; 21.88% identity; 70% coverage; e-value: 4.0),
ORF 6 matched PRR14L isoform X1 from *Nannospalax galili* (search date: 27 November 2026,
accession: XP_008839224.1; 38.33% identity; 54% coverage; e-value: 0.99), and ORF 4
matched a hypothetical protein from *Reevesia pubescens* (search date: 27 November
2026, accession: XVF19144.1; 40.91% identity; 66% coverage; e-value: 5.0).

Because ORF 2 in SRR15274834_2691 lacked an in-frame stop codon at the 3′ contig 
boundary and kolmioviruses possess circular RNA genomes [Magnius et al., 2018; Kuhn et al., 2024],
I hypothesized that the $\delta$Ag coding sequence spanned the arbitrary linearization break point
of both contigs. To test this, I concatenated each contig end-to-end (doubled FASTA sequences)
and repeated ORF prediction (code documented in Final_project_Seneklova.Rmd). This recovered
the complete, uninterrupted 194-aa $\delta$Ag coding sequence in both contigs, confirming
with high confidence that both assemblies represent complete circular genomes.

```
>SRR15274834_2691 deltaAg Hydra profunda: Gigantidas platifrons 194aa
MAEPARRPAKRELGKNKDGNLEDALRHWLGFRSEREELIQKLKRVNQKIGKLEENFPYIGTIKGRMRRDENEGVSPEKKE
KKSTPSMPSLKYSGKQLEHHRKLKQLENFIRQKLNGGKVIPREKLAEYYELSKEFSGTVPNDIMKKLVEAGKTEELFNLG
ISMEIGDNSLDLVEANEGDGAKSSLKWTDDGSTV

>DRR468857_802 deltaAg Hydra profunda: Bathymodiolus japonicus 194 aa
MAEPAKRPAKRVLAKNKDGNLEDALRHWLGFRYEREELIQKLKRINQKLGKLEESFPYIGTIKGRMRRDENDGSSPEKKE
KRAATSMPSLKYSGKQLEDHRKLKQLENFIRQKLNGNKVVPKEKLAEFFGLSKKFSGTVSNDIMKKLVEAGMSESLFDMG
VSMEVEPPLKSQIDPLGLMEDSNSLKWTDNDSTA

```
To identify self-cleaving ribozymes required for rolling-circle replication [Netter et al., 2021],
I initially screened both contigs with Rfam, hmmsearch, and Ribocentre web tools, 
which returned no hits due to primary sequence divergence. Because kolmioviruses 
encode paired genomic and antigenomic ribozymes [De La Peña et al., 2021; Kuhn et al., 2024],
I performed a covariance-model search using Infernal (cmscan) against a curated ribozyme
covariance model database (MdP_261106_small.cm) developed by Marcos de la Peña [De La Peña et al., 2021].
This successfully detected opposite-facing type III hammerhead ribozymes (HHR type III)
in both contigs (high confidence), completing the canonical kolmiovirus genomic architecture.

### Virus Genome 

![Genome organization of Hydra profunda, associated with Gigantidas platifrons](img/Hydra_profunda/GigantidasKoV_genome_organization.png)
**Figure 1**: Genome organization of the delta-like virus (Kolmioviridae, KoV) 
*Hydra profunda* associated with *Gigantidas platifrons* (contig SRR15274834_2691, 1,556 nt).
The illustration was created using Inkscape. Section A presents a circular representation 
of the genome depicting complete intramolecular base pairing predicted using mFold,
colored according to P-num values (red indicates high pairing certainty; green/blue
indicate lower pairing certainty). Colored arrows indicate key genomic features: 
red indicates the negative-sense delta antigen ($\delta$Ag) open reading frame (ORF, 194 aa),
grey represents additional ORFs > 60 aa with no significant sequence similarity 
to known proteins, and blue arrows indicate hammerhead type III ribozymes (dark blue for
antigenomic/negative-sense, light blue for genomic/positive-sense). Section B illustrates
the unbranched, rod-like secondary structure generated via the RNAfold web server, 
colored by positional entropy (MFE = $-524.40\text{ kcal/mol}$). Section C displays 
the linearized genome map, illustrating how the $\delta$Ag ORF is split across the 5′
and 3′ ends of the raw assembled contig. Above the linear map, a magnified domain 
architecture of the 194-aa $\delta$Ag highlights four evolutionarily conserved regions:
the N-terminal assembly domain (light purple) [Zuccola et al., 1998], SLiM-like domain
(orange), helix-loop-helix domain (light blue), and conserved C-terminal domain (red),
along with conserved sequence motifs A–H identified across Kolmioviridae.

![Genome organization of Hydra profunda, associated with Bathymodiolus japonicus](img/Hydra_profunda/BathymodiolusKoV_genome_organization.png)
**Figure 2**: Genome organization of the delta-like virus (Kolmioviridae, KoV) 
*Hydra profunda* associated with *Bathymodiolus japonicus* (contig DRR468857_802, 1,555 nt).
The illustration was created using Inkscape. Section A presents the circular 
genome base-pairing structure predicted using mFold ($\Delta G = -489.10\text{ kcal/mol}$),
colored by P-num values. Colored arrows denote the negative-sense $\delta$Ag ORF 
(red; 194 aa, 585 nt spanning positions 1,503–1,555 and 1–532), uncharacterized 
positive-sense ORFs (grey; ORF 2, 112 aa; ORF 3, 65 aa), and opposite-facing 
type III hammerhead ribozymes (dark blue: antigenomic HHR III, 74 nt at positions
600–674; light blue: genomic HHR III, 77 nt at positions 743–820). Section B shows
the unbranched rod-like secondary structure predicted by RNAfold colored by positional
entropy (MFE = $-498.30\text{ kcal/mol}$). Section C depicts the linearized contig 
organization alongside the magnified 194-aa $\delta$Ag domain map showing the 
assembly domain (light purple; motifs A–B), SLiM-like domain (orange; motif C), 
helix-loop-helix domain (light blue; motifs D–H), and conserved C-terminal domain (red).

### AlphaFold3 structures of the delta antigen

![Delta antigen (monomer) 3D structure of the novel Kolmiovirus element *Hydra profunda* associated with *Gigantidas platifrons*](img/Hydra_profunda/dAg_Gigantidas_final_AlphaFold_MSA_monomer.png)
**Figure 3**: Monomeric 3D structure of the delta antigen ($\delta$Ag, 194 aa)
from *Hydra profunda* associated with *Gigantidas platifrons*. The structure was 
predicted in AlphaFold3 using the full translated $\delta$Ag sequence supplemented 
with a custom multiple sequence alignment (MSA) of known Kolmioviridae homologs to
enhance co-evolutionary contact confidence ($\text{pTM} = 0.32$), colored by 
per-residue confidence (pLDDT).

![Delta antigen (octamer) 3D structure of the novel Kolmiovirus element *Hydra profunda* associated with *Gigantidas platifrons*](img/Hydra_profunda/dAg_Gigantidas_final_AlphaFold_MSA_octamer.png)
**Figure 4**: Homooctameric 3D assembly of the *Hydra profunda* $\delta$Ag 
associated with *Gigantidas platifron*, predicted in AlphaFold3 with a custom 
Kolmioviridae MSA. Four antiparallel dimers assemble via their N-terminal coiled-coil
domains into a ring-like discoidal octamer ($\sim 50\text{ \AA}$ central channel) 
analogous to human HDAg [Zuccola et al., 1998; Itskanov et al., 2026].

![Delta antigen (octamer) 3D structure of the novel Kolmiovirus element *Hydra profunda* associated with *Gigantidas platifrons*](img/Hydra_profunda/dAg_Gigantidas_octamer2.png)
**Figure 5**: Chain-differentiated 3D model of the Hydra profunda $\delta$Ag homooctamer
from *Gigantidas platifrons*. The AlphaFold3-predicted octamer was rendered in PyMOL
to distinguish the eight individual polypeptide subunits and annotated in GIMP.

![Delta antigen (16mer) 3D structure of the novel Kolmiovirus element *Hydra profunda* associated with *Gigantidas platifrons*](img/Hydra_profunda/dAg_Gigantidas_final_AlphaFold_MSA_16mer.png)
**Figure 6**: Hexadecameric (16-mer) 3D ribonucleoprotein core model of *Hydra profunda*
$\delta$Ag from *Gigantidas platifrons*, predicted in AlphaFold3 ($\text{ipTM} = 0.26$,
$\text{pTM} = 0.28$), illustrating higher-order stacking of octameric rings around a central
nucleic acid-binding pore [Itskanov et al., 2026].

![Delta antigen (monomer) 3D structure of the novel Kolmiovirus element *Hydra profunda* associated with *Bathymodiolus japonicus*](img/Hydra_profunda/dAg_Bathymodiolus_final_AlphaFold_MSA_monomer.png)
**Figure 7**: Monomeric 3D structure of the delta antigen ($\delta$Ag, 194 aa)
from *Hydra profunda* associated with *Bathymodiolus japonicus*, predicted in AlphaFold3
using a custom Kolmioviridae MSA ($\text{pTM} = 0.33$), showing high-confidence
$\alpha$-helical regions (dark blue, $\text{pLDDT} > 90$) linked by flexible loops.

![Delta antigen (octamer) 3D structure of the novel Kolmiovirus element *Hydra profunda* associated with *Bathymodiolus japonicus*](img/Hydra_profunda/dAg_Bathymodiolus_final_AlphaFold_MSA_octamer.png)
**Figure 8**: Homooctameric 3D assembly of the *Hydra profunda* $\delta$Ag 
associated with *Bathymodiolus japonicus*, predicted in AlphaFold3 
($\text{ipTM} = 0.47$, $\text{pTM} = 0.48$), demonstrating confident interfacial
contacts (green blocks in the PAE matrix) across the coiled-coil dimerization core [Zuccola et al., 1998].

![Delta antigen (16mer) 3D structure of the novel Kolmiovirus element *Hydra profunda* associated with *Bathymodiolus japonicus*](img/Hydra_profunda/dAg_Bathymodiolus_final_AlphaFold_MSA_16mer.png)
**Figure 9**: Hexadecameric (16-mer) 3D assembly of the *Hydra profunda* $\delta$Ag 
associated with *Bathymodiolus japonicus*, predicted in AlphaFold3 
($\text{ipTM} = 0.26$, $\text{pTM} = 0.28$), showing the conserved central pore architecture.

### HHR type III ribozymes in *Hydra profunda* (associated with *Gigantidas platifrons*)

![Hammerhead type III ribozymes of the novel Kolmiovirus element *Hydra profunda* associated with *Gigantidas platifrons*](img/Hydra_profunda/ribozymes_Gigantidas.png)
**Figure 10**: Structure of hammerhead type III ribozymes of the delta-like virus 
(Kolmioviridae, KoV) *Hydra profunda* associated with *Bathymodiolus japonicus*.
The position of the depicted ribozymes in the genome in shown in Figure 1. The 
position in the genome and the initial structure in the dot-bracket format was 
predicted by the INFERNAL Ribozyme search, using the pre-build calibrated covariance
model (MdP_261106_small.cm) database provided by Marcos De La Peña. The predicted
ribozymes were then folded again using RNAfold (into the dot-bracket structure), which
was then uploaded to the web application RNAcanvas https://rna2drawer.app/ for the
initial visual manipulation with the structure. The structure was then downloaded into
.svg format and manually folded in InkScape, using Mikayka et al. (preprint, 2026) and
De La Peña et al. (2021) as reference for the conserved motifs that are present in all
HHR type III ribozymes in delta-like viruses in metazoans. It took me half a day just
to learn how to fold these and another half a day making this figure. I would do the
same for the other contig, but I simply did not have enough time, but I learned a
new valuable skill of folding ribozyme structures.

### Multiple sequence alignments of *Hydra profunda* and other known delta-like viruses

![Multiple sequence alignment of the delta antigen of the novel Kolmiovirus element *Hydra profunda* and all human-associated known Deltaviruses](img/Hydra_profunda/dAg_human_mussels-domains.png)
**Figure 11**: Multiple sequence alignment of the delta antigens of the novel delta-like virus 
(Kolmioviridae, KoV) *Hydra profunda* and all human-associated known Deltaviruses (reference
sequences). Different domains of the delta antigen are coloured the same as in Figures 1 and 2.
The assembly (= polymerization, oligomerization, dimerization) domain is shown in light
purple colour [Zuccola et al. (1998)]. This domain plays a irreplaceable role in the oligomerization
of the protein, because it forms the core of the octamer, creating a characteristic hole in
the middle, which was hypothesised to serve a purpose for RNA-binding [Zuccola et al. (1998)]. Four
dimers of the dAg assemble in the crystallographic asymmetric unit to form a discoidal octameric
structure [Yang et al. (2025)]. The other two domains (SLiM-like domain (orange) and Helix-loop-helix
domain (light blue)) are named based on paper by Yang et al. (2025), who focus only on deltaviruses in humans. SLiM-like domain stands for "short linear motif"-like domain, which describes the 3D shape, which this domain
folds into, connecting the two alpha-helix domains in the middle. The authors [Yang et al. (2025)]
state that this motif is similar to that found in histone H3, which is recognised by bromodomain of the 
histone-binding protein BAZ2B. This mimicry might suggest the recruitment of the cellular
DNA-dependent RNA Polymerase II to the deltaviruse's ribonucleoprotein to sustain replication. 
The Helix-loop-helix domain is named also after its 3D structure, which it folds into. In human-associated
Deltavirus, this domain contains two arginine-rich domains (ARM1 and ARM2, according to Yang et al. (2025)),
but this pattern is not consistent in every single delta-like virus. For example, in my contigs
from *Hydra profunda*, there are no arginines in these domains. However, these domains are still well-conserved
among all delta-like viruses, which is why I show them here as Motif D and Motif H. In their study
[Yand et al. (2025)], they showed that the Helix-loop-helix domain serves as the principal RNA-binding
region within the delta antigen. In conclusion, all three domains, which represent the majority of the
sequence of the protein participate in the formation of the deltaviruse's ribonucleoprotein, which is
why there are so many conserved regions within the genome. Conserved motifs in the sequence are 
annotated as Motif A to Motif H and highlighted with darker colours corresponding to the domain 
they belong to. Postranslational modifications are indicated by circled letters (P = phosphorylation,
M = methylation, A = acetylation). The figure was generated using InkScape.

![Multiple sequence alignment of the delta antigen of the novel Kolmiovirus element *Hydra profunda* and all other known delta-like viruses](img/Hydra_profunda/dAg_all-domains.png)
**Figure 12**: Multiple sequence alignment of the delta antigens of the novel delta-like virus 
(Kolmioviridae, KoV) *Hydra profunda* and all other known delta-like viruses (reference
sequences). Different domains of the delta antigen are coloured the same as in Figures 1 and 2.
Conserved motifs in the sequence are annotated as Motif A to Motif H and highlighted with 
darker colours corresponding to the domain they belong to. Postranslational modifications are 
indicated by circled letters (P = phosphorylation, M = methylation, A = acetylation). For further
information of the domains, see caption of Figure 11. The figure was generated using InkScape.

### Phylogeny of *Hydra profunda* and other known delta-like viruses and structure comparison to the closest relative

![Phylogenetic tree of the delta antigen of representatives of Kolmioviridae](img/Hydra_profunda/Kolmioviridae_dAg_Bayesian_Inference_Final_tree.png)
**Figure 13**: Phylogenetic tree of the delta antigens of representatives of family Kolmioviridae 
(reference sequences) [Kuhn et al., 2024] and novel delta-like viruses: *Hydra profunda* and sequences 
annotated as "fish Kov", which belong to the cluster with ID 1554100. The sequence alignment was
calculated using MUSCLE [Edgar, 2004] and the tree was inference using Bayesian Inference optimality
criterion conducted in MrBayes ver. 3.2.9. [Ronquist et al., 2012]. The model of evolution was specified
as determined by ModelFinder in IQ-TREE ver. 3.1.4. [Nguyen et al., 2015], using the RTREV+F+G4 model.
The MCMC simulation was run for 2,500,000 generations with two simultaneous runs, each with 
four chains. Results were printed every 1,000 generations, and the sample frequency was also 
set to 1,000. The initial burn-in phase was set to 25 %. The analysis was terminated 
once the average standard deviation of split frequencies fell below 0.01. Tracer ver. 1.7.2. [Rambaut et al., 2018] software was used to ensure that the MCMC simulation had reached stationarity and that both 
of the runs have converged (checking is the ESS values were over 200 and if the trace plots show that the
run reached stationarity). FigTree ver. 1.4.5_pre [Rambaut et al., 2018] was used to examine the resulting trees.
Final figure was generated using InkScape. The posterior support values are overally high, with
majority of them reaching over 0,8. Good sign is that all genera were recovered as monophyletic
by the analysis, suggesting that the alignment of the sequences was high-quality. However, because
MrBayes allows for polytomies in the resulting tree, where it is not completely sure of the relationships
among the taxa, we can see most of the relationships between the taxa on the top of the tree are not
resolved. However, it is visible, that my element *Hydra profunda* is most closely related to either
the Chinese fire belly newt virus 1 or ray-finned fish virus 1, which makes sense, because together
with the other novel fish viruses, the Chusan Island toad virus 1 and the Dabbling duck virus 1,
they form a clade, which I am calling the "water-associated clade". The other two fish sequences, that
do not map into this clade are most likely not complete or they contain many gaps.

![3D structure match of the delta antigen of Hydra profunda to Chinese fire belly newt virus 1](img/Hydra_profunda/hydra_profunda_vs_newt_virus.png)
**Figure 14**: 3D structural alignment of the delta antigens ($\delta$Ag) from 
*Hydra profunda* (associated with *Gigantidas platifrons*) and its putative closest 
phylogenetic relative, Chinese fire-belly newt virus 1 (*Daazvirus cynopis*). 
Protein models were predicted using AlphaFold3 and superimposed in UCSF ChimeraX (v. 1.12).
Panels A and B show the alignment restricted to the assembly domain, demonstrating
a near-identical structural fit. Panels C–E depict the alignment of the helix-loop-helix
domain, which likewise exhibits high three-dimensional conservation between the two
viral proteins. Because fish-associated kolmioviruses display greater structural divergence
in these regions, this close 3D congruence further supports *Daazvirus cynopis* as
the closest known relative to *Hydra profunda*.

## Discussion

Discovering Hydra profunda pushes Kolmioviridae from terrestrial vertebrates into the crushing depths of hydrothermal vents and cold seeps, proving these minimalist
RNA agents thrive in deep-sea chemosynthetic mussels. While its rod-like RNA fold, twin hammerhead ribozymes, and ring-forming $\delta$Ag octamers echo textbook deltaviruses, *H. profunda* rewrites 
the rules by ditching the classic arginine-rich RNA-binding motifs and encoding only a single 194-aa protein isoform. Ultimately, this abyssal hitchhiker reveals that Ribozyviria preserve their ancient structural architecture across extreme 
marine ecosystems while flexibly reinventing their primary sequences—and leaves 
open the intriguing question of which mysterious helper virus shuttles it between hosts.

![Annotated domains of the delta antigen of Hydra profunda](img/Hydra_profunda/dAg_Gigantidas_all.png)
**Figure 15**: Annotated 3D structural representation of the *Hydra profunda* 
delta antigen ($\delta$Ag, 194 aa) from *Gigantidas platifrons* (SRA: SRR15274834),
predicted using AlphaFold3 and rendered in PyMOL across four visualization modes 
(Cartoon, Ribbon, Stick, and Surface). Conserved structural domains and sequence 
motifs are color-coded: the N-terminal antiparallel coiled-coil assembly domain 
(purple; Motif A: Glu22–Arg32, Motif B: Gly50–Gly64), the central SLiM-like linker
domain (orange/tan; Motif C: Gly73–Lys79), the RNA-binding helix-loop-helix domain
(blue/cyan; Motif D: Tyr92–Leu97, Motif E: His100–Asn108, Motif F: Gln112–Lys118,
Motif G: Glu123–Tyr128, Motif H: Asp142–Val148), and the conserved C-terminal domain (red).

## References

Bonino, F., Heermann, K. H., Rizzetto, M., & Gerlich, W. H. (1986). Hepatitis delta virus: protein composition of delta antigen and its hepatitis B virus-derived envelope. Journal of Virology, 58(3), 945–950. https://doi.org/10.1128/jvi.58.3.945-950.1986

Camacho, C., Coulouris, G., Avagyan, V., Ma, N., Papadopoulos, J., Bealer, K., & Madden, T. L. (2009). BLAST+: architecture and applications. BMC Bioinformatics, 10, 421. https://doi.org/10.1186/1471-2105-10-421

De La Peña, M., Ceprián, R., Casey, J. L., & Cervera, A. (2021). Hepatitis delta virus-like circular RNAs from diverse metazoans encode conserved hammerhead ribozymes. Virus Evolution, 7(1), veab016. https://doi.org/10.1093/ve/veab016

Divilov, K. (2024). Whole-genome assembly of a novel invertebrate herpesvirus from the gastropod Babylonia areolata. Microbial Genomics, 10(4), 001237. https://doi.org/10.1099/mgen.0.001237

Edgar, R. C. (2004). MUSCLE: a multiple sequence alignment method with reduced time and space complexity. BMC Bioinformatics, 5(1), 113. https://doi.org/10.1186/1471-2105-5-113

Griffin, B. L., Chasovskikh, S., Dritschilo, A., & Casey, J. L. (2014). Hepatitis delta antigen requires a flexible quasi-double-stranded RNA structure to bind and condense hepatitis delta virus RNA in a ribonucleoprotein complex. Journal of Virology, 88(13), 7402–7411. https://doi.org/10.1128/JVI.00443-14

Harvey, E., Mifsud, J. C. O., Holmes, E. C., & Mahar, J. E. (2023). Divergent hepaciviruses, delta-like viruses, and a chu-like virus in Australian marsupial carnivores (dasyurids). Virus Evolution, 9(2), vead061. https://doi.org/10.1093/ve/vead061

Itskanov, S., Ary, B., Mehra, U., Lew, I., Novikov, N., Schmitz, U., Holdorf, M. M., Beran, R. K., & Lansdon, E. B. (2026). Structural characterization of the HDV virion and its ribonucleoprotein. Proceedings of the National Academy of Sciences, 123(4), e2519809123. https://doi.org/10.1073/pnas.2519809123

Kuhn, J. H., Babaian, A., Bergner, L. M., Dény, P., Glebe, D., Horie, M., Koonin, E. V., Krupovic, M., Paraskevopoulou, S., de la Peña, M., Smura, T., & Hepojoki, J. (2024). ICTV Virus Taxonomy Profile: Kolmioviridae 2024. Journal of General Virology, 105(2), 001963. https://doi.org/10.1099/jgv.0.001963

Magnius, L., Taylor, J., Mason, W. S., Sureau, C., Dény, P., & Norder, H. (2018). ICTV Virus Taxonomy Profile: Deltavirus. Journal of General Virology, 99(12), 1565–1566. https://doi.org/10.1099/jgv.0.001150

Miyata, K., Kishimoto, M., Sasaki, H., & Horie, M. (2026). Identification of novel kolmioviruses in diverse invertebrates. bioRxiv, 2026.09.02.748743. https://doi.org/10.64898/2026.09.02.748743

Netter, H. J., Barrios, M. H., Littlejohn, M., & Yuen, L. K. W. (2021). Hepatitis Delta Virus (HDV) and Delta-Like Agents: Insights Into Their Origin. Frontiers in Microbiology, 12, 652962. https://doi.org/10.3389/fmicb.2021.652962

Nguyen, L.-T., Schmidt, H. A., von Haeseler, A., & Minh, B. Q. (2015). IQ-TREE: A Fast and Effective 
Stochastic Algorithm for Estimating Maximum-Likelihood Phylogenies. Molecular Biology 
and Evolution, 32(1), 268–274. https://doi.org/10.1093/molbev/msu300 

Rambaut, A., Drummond, A. J., Xie, D., Baele, G., & Suchard, M. A. (2018). Posterior Summarization in Bayesian Phylogenetics Using Tracer 1.7. Systematic Biology, 67(5), 901–904. https://doi.org/10.1093/sysbio/syy032

Ronquist, F., Teslenko, M., van der Mark, P., Ayres, D. L., Darling, A., Höhna, S., Larget, B., Liu, L., Suchard, M. A., & Huelsenbeck, J. P. (2012). MrBayes 3.2: Efficient Bayesian phylogenetic 
inference and model choice across a large model space. Systematic Biology, 61(3), 539
542. https://doi.org/10.1093/sysbio/sys029 

Sun, Y., Wang, M., Zhong, Z., Chen, H., Wang, H., Zhou, L., Cao, L., Fu, L., Zhang, H., Lian, C., Sun, S., & Li, C. (2022). Adaption to hydrogen sulfide-rich environments: Strategies for active detoxification in deep-sea symbiotic mussels, Gigantidas platifrons. Science of The Total Environment, 804, 150054. https://doi.org/10.1016/j.scitotenv.2021.150054

Sun, Y., Wang, M., Chen, H., Wang, H., Zhong, Z., Zhou, L., Fu, L., Li, C., & Sun, S. (2023). Insights into symbiotic interactions from metatranscriptome analysis of deep-sea mussel Gigantidas platifrons under long-term laboratory maintenance. Molecular Ecology, 32(2), 444–459. https://doi.org/10.1111/mec.16765

Szirovicza, L., Hetzel, U., Strandin, T., Kipar, A., & Hepojoki, J. (2026). Snake kolmiovirus encodes a single form of delta antigen and shows no evidence of translation from ORF2. Journal of General Virology, 107(10), 002327. https://doi.org/10.1099/jgv.0.002327

Tame, A., Maruyama, T., Ikuta, T., Chikaraishi, Y., Ogawa, N. O., Tsuchiya, M., Takishita, K., Tsuda, M., Hirai, M., Takaki, Y., Ohkouchi, N., Fujikura, K., & Yoshida, T. (2023). mTORC1 regulates phagosome digestion of symbiotic bacteria for intracellular nutritional symbiosis in a deep-sea mussel. Science Advances, 9(34), eadg8364. https://doi.org/10.1126/sciadv.adg8364

Ward, M. E., Shields, J. D., & Van Dover, C. L. (2004). Parasitism in species of Bathymodiolus (Bivalvia: Mytilidae) mussels from deep-sea seep and hydrothermal vents. Diseases of Aquatic Organisms, 62(1–2), 1–16. https://doi.org/10.3354/dao062001

Yao, L., Jia, Y., Xia, J., Xu, R., Bai, C., Xu, T., & Zhang, Q. (2026). Covert mortality nodavirus identified as a new causative agent in bivalves. Aquaculture, 613, 743405. https://doi.org/10.1016/j.aquaculture.2025.743405

Zhang, Y., Chen, H., Lian, C., Cao, L., Guo, Y., Wang, M., Zhong, Z., Li, M., Zhang, H., & Li, C. (2024). Insights into phage-bacteria interaction in cold seep Gigantidas platifrons through metagenomics and transcriptome analyses. Scientific Reports, 14(1), 10540. https://doi.org/10.1038/s41598-024-61272-3

Zhang, Z., Schwartz, S., Wagner, L., & Miller, W. (2000). A greedy algorithm for aligning DNA sequences. Journal of Computational Biology, 7(1–2), 203–214. https://doi.org/10.1089/10665270050081478

Zuccola, H. J., Rozzelle, J. E., Lemon, S. M., Erickson, B. W., & Hogle, J. M. (1998). Structural basis of the oligomerization of hepatitis delta antigen. Structure, 6(7), 821–830. https://doi.org/10.1016/S0969-2126(98)00084-7

# Viral Short Story

```
Cursed be the calm of these endless wastes! For three score days we drift upon the uncharted waters that the Spanish dogs and heathen natives call the Great South Sea, the **Pacific Ocean**. Not a speck of green land greets the glass, nor a solitary barque upon the brine to plunder of salt beef and biscuit. Belly-pinched and hollow-eyed, my scurvy-ridden lads and I starved till our very vision blackened into shadow.

Madness took the watch. Desperate for meat, I sent the stoutest hands over the rail to dive deep into the black abyss for **deep-sea mussels**. They fetched up a meagre sack, though half my divers perished, drowned and choked in an ink-black deep that **smelled foully of rotten eggs**—the choking brimstone stench of the Devil's own breath.

Aboard the deck, we noted these black-shelled mollusks **differed strangely from one another**, their pale flesh glistening unnaturally. Yet famished wolves heed no omen, we devoured the raw pulp in haste.

The reckoning was swift and bloody. Many of my rogue company already carried the accursed yellow scourge of **hepatitis B**, contracted through wanton sport with foreign strumpets in distant ports. Within days of the feast, their bellies swelled like casks, their skin turned saffron yellow, and black bile foamed upon their lips. Four fine buccaneers died screaming before sunset, their livers rotted to ash.

It was no common flux, but an unseen plague bred within that deep-sea shell: an **invisible ribozyvirus**, a tiny **circular** demon that steals the coat of the old liver-pox to slaughter a man from within. I threw the rest of the cursed shells into the foam and weighed what little anchor remained. Only three of us now crawl the decks, steering blindly toward the sunset, waiting for the abyss to claim the rest of our bones.

```
