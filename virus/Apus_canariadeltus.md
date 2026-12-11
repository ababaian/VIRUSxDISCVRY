---
title: "Apus_canariadeltus"
output: html_document
---

# A Canary in the (Coal) Transcripto-Mine: Characterizing a Potential  Serinus canaria-Associated Deltavirus-Like Element in a Human Skin-Lesion Sample

written by: [Ana Ciur](https://github.com/yourname *optional link*)

Pun reference: canary in the coalmine = "something that gives an early warning of danger or failure, in the way that, in the past, a canary taken into a mine (= an underground place for digging coal or minerals) would die if the air was not safe to breathe, warning the people working there" - Cambridge Dictionary

[YouTube/Video Link to presentation video](https://youtu.be/AvqyRRmUCzo)




![Tutorial 2 - AI Image](img/Apus_canariadeltus/AI_generated_Thumbnail.png)





### Apus Canariadeltus
*Apus canariadeltus*: *Apus* is derived from the Latin name of the swift bird genus, while *canariadeltus* was a combination I created between the words *canaria*, referring to *Serinus canaria* (the common canary), and *deltus*, referring to its deltavirus-like molecular features I found within my element.

The name reflects the sequence's similarity to a *Serinus canaria*-associated deltavirus, particularly its nucleotide and predicted protein-level similarities to delta antigen sequences. Its mysterious, almost mystical sounding name is meant to reflect the raising questions about its biological origin and its potential host association.

I chose this name to emphasize the candidate's molecular resemblance to several known deltaviruses and its unusual detection context, without attempting to claim with high confidence(yet) that it necessarily originated in canaries.


## Abstract

RNA sequencing represents a powerful tool for identifying both known and previously uncharacterized RNA elements, such as RNA viruses and virus-like elements[5]. Despite advances in sequencing technology, revealing and confirming the existence of such viral elemnts remains a great challenge, due to their extremely high levels of genetic diversity. This research project was dedicated towards analyzing a 1669 nt long element obtained from a human-skin lesion sample, present in a RNA sequencing dataset, and aiming to asses its potential relationship to any known deltaviruses.  Initial BLASTn searches indicated nucleotide similarity to a Serinus canaria-associated deltavirus delta antigen (DAg) sequence.Overlaps of the resulted alignments with ORF5 and ORF14 of the given sequence, together with subsequent BLASTp searches of these ORFs further suggested protein-level similarites to the same deltavirus proteins. The hepatits delta virus delta antigen(HDV_ag) domain was also predicted by the conserved-domain analysis of BLAST. Addionally, a Logan search identified a 30-nt-longer variant of the same contig, sharing a 30-nt overlap with the beginning of the assigned sequence. AlphaFold3 predictions further provided structural evidence of alpha-helical features in both ORF5 and ORF14, including an overlap between the predicted helical region of ORF14 and its HDV_ag domain. Collectively, the sequence and structural similarities to previously characterized deltaviruses provide compelling evidence that this element is a strong candidate for a deltavirus-related identity, particularly one associated with Serinus canaria.

## Results

### **Identification of a potential delta antigen (DAg) viral sequence**

1. Sample Origin and Ecological Context

My assingned sequence was Contig:SRR18573502_9271 (Cluster30:4748919), originated from a human skin-lesion RNA-seq sample from SRA Study SRP367030, BioProject PRJNA821903.The associated publication, by Saeidian et al., in affiliation with the Thomas Jefferson University, was named "Whole transcriptome sequencing based concomitant detection of viral and human genetic determinants of cutaneous lesions"[3], and included nine human skin samples(BioSamples: SAMN27155763–SAMN27155771), both lesion and normal skin, collected from a pool of participants, ages 8–34. These corresponded  to 9 SRA experiments(SRX14702476–SRX14702484), with corresponding SRA runs(SRR18573502–SRR18573510). The assigned contig was associated with run SRR18573502, experiment SRX14702484, and BioSample SAMN27155771, named AI_JA_Lesion6, a lesion-positive sample. All samples were sequenced using the paired-end Illumina HiSeq 1000 technology, with transcriptomic libraries.
(see: https://www.ncbi.nlm.nih.gov/Traces/study?acc=SRP367030&o=acc_s%3Aa&s=SRR18573502,SRR18573503,SRR18573504,SRR18573505,SRR18573506,SRR18573507,SRR18573508,SRR18573509,SRR18573510).


2. Investigation Across Associated SRA Experiments

To investigate whether the candidate occurred in other samples, I used NCBI SRA BLAST to search the other eight associated experiments. Only one additional partial match was identified, in SRR18573506 (SRX14702480), another lesion-positive sample. This alignment showed 79% identity and 3% query coverage (nucleotides 430–487), insufficient to establish the presence of the complete candidate sequence. Although the search across related SRA experiments provided little evidence that the candidate sequence was independently present in other samples, I next investigated its sequence similarity to known records of nucleotide sequences, in order to explore its origin and potentially its classification as a virus.

3. Sequence Alignment and ORF Investigation

I subsequently performed BLASTn against the NCBI nucleotide database (nt). The two highest-scoring matches, PZ133664.1 and BR001664.1, corresponded to Serinus canaria-associated deltavirus delta antigen (DAg) gene records, showing 76.84% identity (65% coverage) and 76.88% identity (45% coverage), respectively(see BLAST results folder).

The similarity to known deltavirus records motivated a further examination of the candidate's open reading frames.Using NCBI ORF Finder, I identified predicted coding regions and compared their positions with the BLASTn alignments of deltavirus gene records.


4. Evaluation of Deltavirus-Associated Genomic Features

Finally, I performed BLASTp analyses on ORF14 and ORF5, which were selected based on their sufficient lengths and overlap with the previously identified nucleotide alignments.

>lcl|ORF14
MRAYSGLYFQLLDLLLQLSDYLLHVSTPFGRSFQSREVSPVCSSEFPTGF
GPLERRPSYSLSLFSERKIRREEMAAAPEKVPKPKKAPASIPRGDTLEKW
TETRKEIRETEEKLQKLRRRKRKLEAENPWLGNILGIIK

>lcl|ORF5
MDTAVPPKKRKRREKDNYSEEERERYKKYKSLLNKANQLSKKGKRLTPED
QGTLMALAAILGGQLPEGVVGPEAPGGVNPLLVLGHPPAGENPFGLDLTG
VPYSLVPQGTIDVRGDHQF

A blastp search on the translated ORF14 revealed a putative delta antigen (DAg) homolog; the highest identity match was a Serinus canaria-associated delta antigen, consistent with the match identified in the initial BLASTn search. 
(search date: December 6, 2026, accession: FAA01386.1, percent-identity: 75.76%, coverage: 47%, e-value: 4e-21). Second best match was another antigen,Hepatis delta antigen(search date: December 6, 2026, accession: XIT98883.1, percent-identity: 63.83%, coverage: 34%, e-value: 2e-08).


A BLASTp search of the translated ORF14 revealed a putative Delta antigen (DAg) homolog. The highest-scoring match corresponded to the Serinus canaria-associated deltavirus delta antigen, consistent with the match identified in the initial BLASTn search (search date: December 6, 2026; accession: FAA01386.1; percent identity: 75.76%; query coverage: 47%; E-value: 4 × 10^(-21)). The second highest-scoring match was another hepatitis delta antigen (accession: XIT98883.1; percent identity: 63.83%; query coverage: 34%; E-value: 2 × 10^(-8)).

>FAA01386.1 TPA: delta antigen [Serinus canaria-associated deltavirus]
MAATPEKSSGGKKETGAGSRGAILEKWAETRKEIRDLEEKLQKLRRRKRKLEAENPWLGNILGIIKEKPS
PDAGRSPRKVKEVEMPMETAAPPKKRRRKEKNNYSEEERERYKKYKSLLNKANQLSKRGKKLSPEEQGTL
MALTAILGERIPEGIVGPEAPGGVNPLLVSGSRPLGENPFGLNLTGVPYTIGPPGTLDIRGDQQI


>XIT98883.1 large delta antigen [Hepatitis delta virus]
MSQSEQRKSRRGGREDVLEKWVQARKDAEELEKKLRKTRRTIKKLEEENPWLGNILGIIRKGKDGEGAPP
AKRPRTDQMEIDSGPRKKTHAGVFTEKERRDHRRRKALENKKKQLSSGGKSLSKEEEEELRKLTXEDEER
KRRVAGPRVGDVNPPEGPPRGAPGGGFVPQMLSVPESPFSRTGGGLDIRGNQQFPXVSPGSPPPRLPLLE
CTPQ

Additionally, conserved-domain analysis identified a putative HDV delta antigen domain (HDV_ag; Pfam accession: pfam01517), spanning amino acid positions aa 93–138, with an E-value of 3.16 × 10^(-9). This domain is associated with the hepatitis delta antigen, whose central region is involved in RNA binding, while its N-terminal coiled-coil region mediates several protein interactions. Together, the protein-level similarities and domain-level conservation further suggest that ORF14 may encode a delta antigen-related protein(see BLASTp_ORF_Results folder)


As for the BLASTp search against ORF5, the result included two members(accession numbers FAA01386.1 and YFL073776.1) of the same organism,also Serinus canaria-associated deltavirus.

>FAA01386.1 TPA: delta antigen [Serinus canaria-associated deltavirus]
MAATPEKSSGGKKETGAGSRGAILEKWAETRKEIRDLEEKLQKLRRRKRKLEAENPWLGNILGIIKEKPS
PDAGRSPRKVKEVEMPMETAAPPKKRRRKEKNNYSEEERERYKKYKSLLNKANQLSKRGKKLSPEEQGTL
MALTAILGERIPEGIVGPEAPGGVNPLLVSGSRPLGENPFGLNLTGVPYTIGPPGTLDIRGDQQI

>YFL07376.1 delta antigen [Serinus canaria-associated deltavirus]
MAAVPEKSSGGKKATGSDSRGTTLEKWAETRREIRELEEKLQKLRRRKRKLEAENPWLGNILGIIKEKPS
PDAGRSPRKVKEVEVPMEASAPPKKRRRKEKNNYSEEERERYKKYKSLLNKANQLSKRGKRLPPEEQGTL
MALTAILGERIPEGLVGPEAPGGVNPLLVSGSRPLGENPFGLNLTGVPYTIGPPGVLDIRGDQQI

Moreover, there was another putative conserved domain identified, namely PRTRC_E domain(Pfam accession: pfam195556, aa position 14-44 in the ORF, E-value 7.71 × 10^(⁻3)). This was a more ambiguous result, as the PRTRC system protein E is part of a novel genetic system characterized by several proteins and is often found in plasmids.}


### Virus Genome {Q3}

![Predicted ORFs](img/Apus_canariadeltus/data/Q3-figures/ORFs-prediction.png)

![BLASTn top results](img/Apus_canariadeltus/data/Q3-figures/Blastn-top-results.png)

![BLASTn and ORF intersections](img/Apus_canariadeltus/data/Q3-figures/Blastn-ORF-prediction-intersection.png)


![ORF14](img/Apus_canariadeltus/data/AlphaFold3/ORF14.png)



![ORF14-HDV-ag-domain-highlighted](img/Apus_canariadeltus/data/AlphaFold3/ORF14_HDV_ag_like_pos93-138.png)



![ORF5](img/Apus_canariadeltus/data/AlphaFold3/ORF5.png)



![ORF5-PRTCE-E-domain-highlighted-in-magenta](img/Apus_canariadeltus/data/AlphaFold3/ORF5_PRTRC_E_pos14-44(magenta).png)



## Discussion

In conclusion, these several independent findings represent compelling evidence that the assigned element shares molecular and structural characteristics with previously characterized deltaviruses. Particularly interesting was that the top two BLASTn alignments overlapped with ORF5 and ORF14, both in terms of their genomic positions and their similarity to Serinus canaria-associated deltavirus sequences. Additionally, the identification of a second, 30-nt longer variant, with the additional nucleotides matching the beginning of my assigned sequence, were potentially reflective of a circular genome junction, consistent with deltavirus genome architecture. 

Finally, AlphaFold3 predictions revealed alpha-helical features in both ORF5 and ORF14, consistent with structural characteristics associated with delta antigens. Particularly interestingly, ORF14's predicted helical region overlapped with the HDV_ag conserved domain identified by BLASTp. Although the overlap was less pronounced in ORF5, its predicted structure also showed alpha-helical features. Together, these independent findings support a potentially deltavirus-related identity.

Altogether, the findings of this research project suggest my assigned element has a strong chance of coinciding with previously characterized deltaviruses, with a high empahsis on the Serinus canaria-assocaited deltavirus.


## References


1. National Center for Biotechnology Information. (n.d.). BLAST databases. U.S. National Library of Medicine. https://blast.ncbi.nlm.nih.gov/doc/blast-help/blastdatabases.html

2. National Center for Biotechnology Information (NCBI). ORFfinder: Open Reading Frame Finder. https://www.ncbi.nlm.nih.gov/orffinder/

3. Saeidian, A. H., Youssefian, L., Huang, C. Y., Palizban, F., Naji, M., Saffarian, Z., Mahmoudi, H., Goodarzi, A., Sotoudeh, S., Vahidnezhad, F., Amani, M., Tavakoli, N., Ajami, A., Mozafarpoor, S., Teimoorian, M., Dorgaleleh, S., Shokri, S., Shenagari, M., Abedi, N., Zeinali, S., … Vahidnezhad, H. (2022). Whole-transcriptome sequencing-based concomitant detection of viral and human genetic determinants of cutaneous lesions. JCI insight, 7(8), e156021. https://doi.org/10.1172/jci.insight.156021

4. Barreat J, Harding E, Kamada A .Endogenous viral elements in termite genomes reveal extensive diversity of deltaviruses and provide insights into their origins
Cell Reports, 2025; 44

5. Nakagawa, S., Sakaguchi, S., Ogura, A., Mineta, K., Endo, T., Suzuki, Y., & Gojobori, T. (2023). Current trends in RNA virus detection through metatranscriptome sequencing data. FEBS open bio, 13(6), 992–1000. https://doi.org/10.1002/2211-5463.13626

6. Abramson, J., Adler, J., Dunger, J. et al. Accurate structure prediction of biomolecular interactions with AlphaFold 3. Nature 630, 493–500 (2024). https://doi.org/10.1038/s41586-024-07487-w


7. Gruber AR, Lorenz R, Bernhart SH, Neuböck R, Hofacker IL.
The Vienna RNA Websuite. Nucleic Acids Research, Volume 36, Issue suppl_2, 1 July 2008, Pages W70-W74, DOI: 10.1093/nar/gkn188

Lorenz, R. and Bernhart, S.H. and Höner zu Siederdissen, C. and Tafer, H. and Flamm, C. and Stadler, P.F. and Hofacker, I.L. "ViennaRNA Package 2.0", Algorithms for Molecular Biology, 6:1 page(s): 26, 2011

8. If you use this service, please cite: Chikhi R, Lemane T, Loll-Krippleber R, Montoliu-Nerin M, Raffestin B, Camargo AP, Miller CJ, Fiamenghi MB, Agustinho DP, Majidian S, Autric G, Hugues M, Lee J, Faure R, Curry KD, Moura de Sousa JA, Rocha EPC, Koslicki D, Medvedev P, Gupta P, Shen J, Morales-Tapia A, Sihuta K, Roy PJ, Brown GW, Edgar RC, Korobeynikov A, Steinegger M, Lareau CA, Peterlongo P, Babaian A. Logan: Planetary-Scale Genome Assembly Surveys Life’s Diversity. bioRxiv. 2025. doi:10.1101/2024.07.30.605881.


9. Zuccola HJ, Rozzelle JE, Lemon SM, Erickson BW, Hogle JM. Structural basis of the oligomerization of hepatitis delta antigen. Structure. 1998 Jul 15;6(7):821-30. doi: 10.1016/s0969-2126(98)00084-7. PMID: 9687364.


10. Iwamoto M, Shibata Y, Kawasaki J, Kojima S, Li YT, Iwami S, Muramatsu M, Wu HL, Wada K, Tomonaga K, Watashi K, Horie M. Identification of novel avian and mammalian deltaviruses provides new insights into deltavirus evolution. Virus Evol. 2021 Feb 12;7(1):veab003. doi: 10.1093/ve/veab003. PMID: 33614159; PMCID: PMC7882216.


# Viral Short Story

```
## Story preamble:
Francis was used to working late, but this was rough. As he was pipetting 
Sample 31337, the glare of the rising sun blinded him, and instinctivly his grip
tightened. A single drop of the sample fell past his bench unnoticed, the goo
soaking into his converse.

This was the beginning, but the significance of this day would not be felt
until months later, and by then it was too late. Everything changed...

Months have passed, and Francies had completely forgotten about that day...But he was going to remember...
At first, he blamed the rashes on the chemicals he had been using lately, but when the **lesions ** started getting worse, he began to wonder: had he eaten something bad? Truth was, he has been eating chips and crackers since the beginning of the term. That is how late those late nights were getting...
The one day, a peculiar sequence caught his eye. **1669 nucleotides in length**, **extracted from a human skin lession sample**, its **resemblance to a viral delta antigen gene** was undeniable. For the first time since it happened, Francis' mistake came to mind.
He had worked with delta antigens before. He knew the patterns at this point. He also ran this particular sequences through BLASTn, and his fearfull intuition turned out to be true(or at least very likely..):**contig-similarity to DAg gene of Serinus canaria-associated delta virus**,**65% coverage and 76.84%(!!) identity to the delta antigen (DAg) gene of Serinus canaria-associated deltavirus**. That is what the results said.
Could it be that the rashes that were depriving him of the so little sleep he was already getting, were..from..that..so small..spill??
What made this discovery even stranger was where it came from.A large, green parrot,**Amazona ochrocephala**, native to tropical South America, is what the GeneBank indicated  as **reference organism**, with the **isolation_source chategorized as feces**. So it had to be true.. Could it be though?
It remained to be determined.

```
