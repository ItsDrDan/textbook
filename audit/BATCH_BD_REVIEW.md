# Batch BD review sheet (2026-12-03): DRAFT, not published

Two parts. Nothing is live: the pages change only after you say "publish batch BD".

- **Part A:** plain-language rewrites of the 31 hardest paragraphs found by the reading-level scan (`audit/reading_level_2026-12-03/SUMMARY.md`). Every fact, term and source link is kept. Long sentences are split, and asides in brackets become their own sentences. No new content.
- **Part B:** three new Hands-on Lab boxes for game modes built after batch AV. Each has the same format as earlier boxes: a frame on screen, a QR code and short link in print.

Build: `tools/batchBD_build.py` → `tools/batchBD_2026-12-03.json` (edits), `tools/batchBD_sha_2026-12-03.json` (before/after hashes), `audit/preview/<page>.html`, `t/597060lab.html`, `t/597155zw.html`, `t/597176lab.html`, and matching `qr/*.svg`.

Apply order: merge (so the short links and QR images are live) → dry-run against live (the before-hash must match) → publish 29 pages → read back → sync `pages/live` → next PDF: 3 new QR blocks print and no "Not loading?" lines.

## Part B: new lab boxes

| Section | Box | Opens | Frame |
|---|---|---|---|
| 1.7 Representing organic compounds (597060) | Condensed and skeletal formulas, before the Lecture Connection summary | Lewis Structure Studio `?course=3B&mode=condensed`, with a link to `&mode=skeletal` | 900 px |
| 10.2 Acid-base properties of amino acids (597155) | Build the zwitterion, right after the pH Dial box | Peptide Party `?mode=zw&view=lab` (glycine zwitterion first, then acid and base forms of other amino acids) | 640 px |
| 12.2 Nucleic acid structure (597176) | Base pairs and antiparallel strands, before Try It: DNA structure | Peptide Party `?mode=na&view=lab` (Nucleic Acid Bench) | 900 px |

All three links were opened in the browser on 2026-12-03 and go to the right mode. Pages 597060 and 597176 also get the batch AL print rule that hides the "Not loading?" line; 10.2 already had it.

Left out on purpose: the CHEM 3B Virtual Lab Hub builds (e15 DNA strand and others). The Study Hub hides the Virtual Lab Hub links "for now" (games f8ae16b), and the book already has the 28 virtual-lab lines from batch BA.

## Part A: rewrites (grade = Flesch-Kincaid with course terms counted as one syllable)

### 14.2 Stage III of Catabolism (page 597201): grade 28.5 → 6.9, longest sentence 67 → 26 words

**Before:** Two mobile electron carriers move electrons between the complexes: coenzyme Q (CoQ, a fat-soluble quinone that moves laterally within the membrane; the Q is for quinone) carries electrons from I and II to III, and cytochrome c (a heme-containing protein whose iron atom is reversibly oxidized and reduced, bound so that the heme cannot pick up O2 the way hemoglobin does) carries them from III to IV.

**After:** Two mobile electron carriers move electrons between the complexes. Coenzyme Q (CoQ; the Q is for quinone) is fat-soluble and moves sideways within the membrane. It carries electrons from complexes I and II to complex III. Cytochrome c is a protein with a heme. Its iron atom is oxidized and reduced over and over, and the heme is held so that it cannot pick up O2 the way hemoglobin does. It carries electrons from complex III to complex IV.

### 14.2 Stage III of Catabolism (page 597201): grade 20.5 → 3.3, longest sentence 51 → 13 words

**Before:** Know what the acronyms stand for and what the pieces are: ATP, adenosine triphosphate (adenine + ribose + three phosphates); NAD+, nicotinamide adenine dinucleotide (niacin); FAD, flavin adenine dinucleotide (riboflavin); CoA, coenzyme A (pantothenic acid, with a reactive –SH); CoQ, coenzyme Q (a quinone); GTP, guanosine triphosphate, which the cell uses like ATP.

**After:** Know what the acronyms stand for and what the pieces are. ATP is adenosine triphosphate (adenine + ribose + three phosphates). NAD+ is nicotinamide adenine dinucleotide (made from niacin). FAD is flavin adenine dinucleotide (made from riboflavin). CoA is coenzyme A (made from pantothenic acid; it has a reactive –SH). CoQ is coenzyme Q (a quinone). GTP is guanosine triphosphate, which the cell uses like ATP.

### 9.1 Fatty Acids (page 597144): grade 20.3 → 8.9, longest sentence 55 → 27 words

**Before:** The section's prostaglandins are one of three families of eicosanoids ("eicosa" = twenty), all derived from 20-carbon unsaturated fatty acids, chiefly arachidonic acid (20:4, omega-6), which is first cut out of a membrane phospholipid by the enzyme phospholipase. They are not stored in cells but synthesized in response to a stimulus, and unlike hormones they act within seconds on the cells right around them and are destroyed almost immediately, so they are short-lived "local hormones." Two enzyme routes give three families, and each family has a shape you can recognize in a drawing:

**After:** The section's prostaglandins are one of three families of eicosanoids ("eicosa" = twenty). All of them are made from 20-carbon unsaturated fatty acids, mainly arachidonic acid (20:4, omega-6). The enzyme phospholipase first cuts arachidonic acid out of a membrane phospholipid. Eicosanoids are not stored in cells. They are made when a stimulus arrives, act within seconds on the cells right around them, and are destroyed almost at once. That is why they are called short-lived "local hormones." Two enzyme routes give three families, and each family has a shape you can recognize in a drawing:

### 9.1 Fatty Acids (page 597144): grade 25.7 → 8.8, longest sentence 58 → 23 words

**Before:** Prostaglandins (made by the COX, or cyclooxygenase, enzymes, COX-1 and COX-2; the chain is folded into a five-membered carbon ring, and the members differ in the groups on that ring): responsible for inflammation, pain, and fever; also protect the stomach lining by stimulating mucus and bicarbonate, help the kidney keep blood flowing, and trigger uterine contractions in labor.

**After:** Prostaglandins are made by the COX (cyclooxygenase) enzymes, COX-1 and COX-2. The chain is folded into a five-membered carbon ring, and the members differ in the groups on that ring. Prostaglandins cause inflammation, pain, and fever. They also protect the stomach lining by stimulating mucus and bicarbonate, help the kidney keep blood flowing, and trigger uterine contractions in labor.

### 9.1 Fatty Acids (page 597144): grade 25.8 → 7.0, longest sentence 61 → 24 words

**Before:** Leukotrienes (made by lipoxygenase in leukocytes, white blood cells; no ring, but three conjugated C=C bonds, alternating double and single, hence "triene"): responsible for the inflammatory response, and in asthma they constrict the smooth muscle of the airways and cause mucus secretion and swelling; newer asthma drugs block leukotriene synthesis or receptors, treating the cause rather than only the symptoms.

**After:** Leukotrienes are made by lipoxygenase in leukocytes (white blood cells). They have no ring, but they have three conjugated C=C bonds (double and single bonds alternate), hence "triene." Leukotrienes drive the inflammatory response. In asthma they tighten the smooth muscle of the airways and cause mucus and swelling. Newer asthma drugs block leukotriene synthesis or its receptors, so they treat the cause rather than only the symptoms.

### 11.5 Enzyme Cofactors and Vitamins (page 597170): grade 25.4 → 9.4, longest sentence 55 → 27 words

**Before:** Experiment 14 – Vitamins: classify vitamins as water- or fat-soluble, standardize an iodine solution with a vitamin C tablet, then measure the vitamin C in a fruit juice and a powdered drink by titration with iodine (vitamin C reduces I2; the first lasting blue-black color with starch marks the endpoint), and show that boiling destroys vitamin C.

**After:** Experiment 14 – Vitamins: classify vitamins as water- or fat-soluble. Then standardize an iodine solution with a vitamin C tablet, and measure the vitamin C in a fruit juice and a powdered drink by titration with iodine. Vitamin C reduces I2; the first blue-black color with starch that lasts marks the endpoint. Finally, show that boiling destroys vitamin C.

### 12.4 Ribonucleic acid (RNA) and transcription (page 597178): grade 23.5 → 6.1, longest sentence 56 → 23 words

**Before:** Codon AUG has two roles: i) in the middle of a series of codons, it specifies methionine, and ii) at the beginning of an mRNA, it signals the start of protein synthesis by bringing in methionine as the first amino acid, but the first methionine is usually removed later from the beginning (N-terminus) of the protein.

**After:** Codon AUG has two roles. In the middle of a series of codons, it codes for methionine. At the beginning of an mRNA, it is the start signal: it brings in methionine as the first amino acid of the protein. This first methionine is usually removed later from the beginning (N-terminus) of the protein.

### 2.9 Cycloalkanes (page 597073): grade 22.7 → 3.5, longest sentence 61 → 22 words

**Before:** Four more ideas complete the picture of rings: the ring formula CnH2n, the numbering rules for rings with two or more substituents, the fact that rings of four or more carbons are not flat, and the fact that a ring cannot rotate about its C–C bonds, which is why two groups on a ring can be cis or trans.

**After:** Four more ideas complete the picture of rings. (1) The ring formula is CnH2n. (2) Rings with two or more substituents have their own numbering rules. (3) Rings of four or more carbons are not flat. (4) A ring cannot rotate about its C–C bonds, which is why two groups on a ring can be cis or trans.

### 8.5 Properties of Monosaccharides (page 597138): grade 22.7 → 8.7, longest sentence 54 → 24 words

**Before:** When an exam asks "would you expect monosaccharides to have a high melting point / be water soluble, and why?", the answer is the IMF answer: they are polar (dipole–dipole forces) and have many hydroxyl groups that both donate and accept hydrogen bonds, with each other in the solid and with water in solution.

**After:** When an exam asks "would you expect monosaccharides to have a high melting point / be water soluble, and why?", give the IMF answer. Monosaccharides are polar (dipole–dipole forces). They also have many hydroxyl groups that both donate and accept hydrogen bonds: with each other in the solid, and with water in solution.

### 8.5 Properties of Monosaccharides (page 597138): grade 19.6 → 10.1, longest sentence 57 → 22 words

**Before:** Xylitol and sorbitol, the sugar alcohols in sugar-free gum and mints, taste sweet but have no carbonyl, so cariogenic bacteria ferment them to acid poorly (sorbitol slowly, xylitol essentially not at all) (the caries chemistry itself is in Section 8.6); xylitol also enters Streptococcus mutans and inhibits its growth, and chewing raises salivary flow, which buffers plaque acid. Reduction of one carbon is the whole difference between a sugar that feeds plaque and one that does not.

**After:** Xylitol and sorbitol are the sugar alcohols in sugar-free gum and mints. They taste sweet but have no carbonyl, so cariogenic bacteria ferment them to acid poorly: sorbitol slowly, xylitol almost not at all. (The chemistry of caries is in Section 8.6.) Xylitol also enters Streptococcus mutans and slows its growth. Chewing raises the flow of saliva, which buffers plaque acid. Reduction of one carbon is the whole difference between a sugar that feeds plaque and one that does not.

### 12.3 DNA Replication (page 597177): grade 22.7 → 7.6, longest sentence 54 → 19 words

**Before:** Because the two template strands are antiparallel, one new strand (the leading strand) grows continuously toward the fork while the other (the lagging strand) is made in short pieces called Okazaki fragments, each growing away from the fork; the primers are replaced by DNA and DNA ligase joins the fragments into one continuous strand.

**After:** Because the two template strands are antiparallel, the two new strands are made differently. One (the leading strand) grows continuously toward the fork. The other (the lagging strand) is made in short pieces called Okazaki fragments, each growing away from the fork. Later the primers are replaced by DNA, and DNA ligase joins the fragments into one continuous strand.

### 2.8 Halogenated Hydrocarbons (page 597072): grade 22.6 → 6.4, longest sentence 50 → 14 words

**Before:** Haloalkanes are the first heteroatom-containing family this course studies in detail, and lecture treats them as a dress rehearsal for everything that follows: the halogen is named as a prefix exactly like an alkyl branch, it makes the molecule polar, and moving it along the chain makes a positional isomer.

**After:** Haloalkanes are the first family with a heteroatom that this course studies in detail. Lecture treats them as a practice run for everything that follows. The halogen is named as a prefix, exactly like an alkyl branch. It makes the molecule polar. Moving it along the chain makes a positional isomer.

### 12.8 Viruses (page 597181): grade 22.6 → 8.0, longest sentence 84 → 35 words

**Before:** The virus attaches to the host cell and its DNA or RNA enters; the host's enzymes, nucleotides, ribosomes and amino acids then copy the viral nucleic acid and translate the viral proteins; new virus particles assemble and leave to infect other cells. For a retrovirus the extra first step is reverse transcription: reverse transcriptase makes a viral DNA strand from the viral RNA, that strand forms its complement, and the double-stranded viral DNA is then handled by the host like one of its own genes. Antiviral drugs work by blocking the steps that only the virus performs (for example, reverse transcriptase: the AZT in the section text is a thymidine look-alike with no 3′-OH, so the chain cannot grow once it is added), and vaccines show the immune system a harmless piece of the virus ahead of time: a killed or weakened virus, a recombinant viral protein (hepatitis B, HPV), or, in mRNA vaccines, an mRNA that your own ribosomes translate into one viral protein for a few days.

**After:** The virus attaches to the host cell, and its DNA or RNA enters. The host's enzymes, nucleotides, ribosomes and amino acids then copy the viral nucleic acid and translate the viral proteins. New virus particles assemble and leave to infect other cells. A retrovirus has one extra first step, reverse transcription: reverse transcriptase makes a viral DNA strand from the viral RNA, and that strand forms its complement. The host then handles the double-stranded viral DNA like one of its own genes. Antiviral drugs block steps that only the virus performs. For example, the AZT in the section text blocks reverse transcriptase: it is a thymidine look-alike with no 3′-OH, so the chain cannot grow once AZT is added. Vaccines show the immune system a harmless piece of the virus ahead of time. That piece can be a killed or weakened virus, a recombinant viral protein (hepatitis B, HPV), or, in mRNA vaccines, an mRNA that your own ribosomes translate into one viral protein for a few days.

### 11.4 Enzyme Inhibition (page 597169): grade 21.1 → 10.6, longest sentence 39 → 19 words

**Before:** Many enzymes are made as inactive zymogens (pepsinogen, trypsinogen, chymotrypsinogen) and activated only where they are needed (some hormones, such as insulin from proinsulin, are activated the same way); that is regulation rather than inhibition, and Section 11.7 covers it.

**After:** Many enzymes are made as inactive zymogens (pepsinogen, trypsinogen, chymotrypsinogen) and are switched on only where they are needed. Some hormones are switched on the same way, such as insulin from proinsulin. That is regulation, not inhibition; Section 11.7 covers it.

### 1.1 Covalent Bonds (page 597054): grade 20.9 → 4.8, longest sentence 55 → 19 words

**Before:** You will use this rule constantly: an amine nitrogen that accepts H+ becomes N+ with four bonds (Chapter 7), a carboxylic acid that loses H+ leaves an O− with one bond and three lone pairs (Chapter 6), and the lidocaine in a dental cartridge is sold as its N+ form because the charged ion dissolves in water.

**After:** You will use this rule constantly. An amine nitrogen that accepts H+ becomes N+ with four bonds (Chapter 7). A carboxylic acid that loses H+ leaves an O− with one bond and three lone pairs (Chapter 6). The lidocaine in a dental cartridge is sold in its N+ form, because the charged ion dissolves in water.

### 5.5 Introduction to Stereochemistry (page 597106): grade 20.1 → 11.4, longest sentence 37 → 30 words

**Before:** Constitutional isomers have a different sequence of bonds that may result in another skeleton, i.e., skeletal isomers, different reactive features, i.e., functional group isomers, or the same reactive features but placed at different locations, i.e., positional isomers.

**After:** Constitutional isomers have their atoms bonded in a different order. That can give three kinds of isomer: a different carbon skeleton (skeletal isomers), different functional groups (functional group isomers), or the same functional group in a different place (positional isomers).

### 13.1 Basics of metabolism (page 597188): grade 20.0 → 5.3, longest sentence 50 → 18 words

**Before:** Where it happens is the only cell biology you need: the cytosol (the fluid inside the cell) is the site of glycolysis, glycogen metabolism, and the pentose phosphate pathway; the mitochondrion is where pyruvate becomes acetyl CoA and where all of Stage 3 runs; ribosomes are where proteins are made (Chapter 12).

**After:** Where it happens is the only cell biology you need. The cytosol (the fluid inside the cell) is where glycolysis, glycogen metabolism, and the pentose phosphate pathway run. The mitochondrion is where pyruvate becomes acetyl CoA and where all of Stage 3 runs. Ribosomes are where proteins are made (Chapter 12).

### 13.1 Basics of metabolism (page 597188): grade 19.3 → 7.0, longest sentence 42 → 23 words

**Before:** Other reactions break down the complex molecules to release the energy needed as heat, to do work, to provide energy for synthetic reactions, to dispose of waste byproducts, etc. For example, the reverse of photosynthesis happens in the oxidation (catabolism) of glucose.

**After:** Other reactions break complex molecules down to release energy. The cell uses that energy as heat, to do work, and to build new molecules; these reactions also get rid of waste products. For example, the oxidation (catabolism) of glucose is the reverse of photosynthesis.

### 10.3 Reactions of Amino Acids (page 597156): grade 19.8 → 9.5, longest sentence 68 → 24 words

**Before:** Experiment 11 – Amino Acids: build amino acid models and classify each one by its R group, then separate six amino acids by thin-layer chromatography on cellulose plates, make the spots visible with ninhydrin (it reacts with the free α-amino group to give a purple product, the reaction the section text describes), and identify an unknown from its Rf value (distance moved by the spot ÷ distance moved by the solvent). Polar, charged side chains stick to the polar cellulose and travel less; nonpolar side chains travel farther with the solvent.

**After:** Experiment 11 – Amino Acids: build amino acid models and classify each one by its R group. Then separate six amino acids by thin-layer chromatography on cellulose plates. Make the spots visible with ninhydrin, which reacts with the free α-amino group to give a purple product (the reaction the section text describes). Identify an unknown from its Rf value: distance moved by the spot ÷ distance moved by the solvent. Polar, charged side chains stick to the polar cellulose and travel less; nonpolar side chains travel farther with the solvent.

### 12.7 Mutations and Genetic Diseases (page 597180): grade 19.8 → 8.6, longest sentence 69 → 25 words

**Before:** Chemicals: nitrous acid (HNO2) deaminates the heterocyclic bases, converting an NH2 to C=O, so cytosine becomes uracil and pairs with A instead of G; polycyclic aromatic hydrocarbons in tobacco smoke (Chapter 3) and aflatoxin (made by molds on poorly stored grain and nuts, which is why crops such as Valley almonds and pistachios are screened for it) become reactive after the liver oxidizes them and then bond to guanine. A chemical that causes mutations is a mutagen; one that causes cancer is a carcinogen, and most carcinogens are mutagens.

**After:** Chemicals: nitrous acid (HNO2) deaminates the heterocyclic bases, turning an NH2 into C=O. Cytosine becomes uracil, which pairs with A instead of G. Two other kinds of chemical bond to guanine after the liver oxidizes them into reactive forms: polycyclic aromatic hydrocarbons in tobacco smoke (Chapter 3), and aflatoxin. Aflatoxin is made by molds on poorly stored grain and nuts, which is why crops such as Valley almonds and pistachios are screened for it. A chemical that causes mutations is a mutagen; one that causes cancer is a carcinogen. Most carcinogens are mutagens.

### 7.2 Physical Properties of Amines (page 597122): grade 19.5 → 10.2, longest sentence 40 → 23 words

**Before:** The boiling points of tertiary amines, which cannot engage in hydrogen bonding because they have no hydrogen atom on the nitrogen atom, are comparable to those of ethers of similar molar mass and a little higher than those of alkanes.

**After:** Tertiary amines have no hydrogen atom on the nitrogen, so they cannot form hydrogen bonds with each other. Their boiling points are about the same as those of ethers of similar molar mass, and a little higher than those of alkanes.

### 15.10 Fates of the Amino Acid Carbon Skeletons (page 597210): grade 19.5 → 8.3, longest sentence 66 → 18 words

**Before:** The lecture splits amino acid breakdown across three pages: transamination and oxidative deamination are classified in Section 15.8, the urea cycle gets its own table in Section 15.9, and this page is for what the lecture emphasizes here: the body cannot oxidize nitrogen-containing compounds for energy, so the N comes off first, and 20 amino acids give only 7 degradation products, every one of them a molecule you already know. That is also the best place to step back and see how carbohydrate, fat, and protein metabolism overlap.

**After:** The lecture splits amino acid breakdown across three pages. Transamination and oxidative deamination are classified in Section 15.8, and the urea cycle gets its own table in Section 15.9. This page covers what the lecture stresses here. The body cannot oxidize nitrogen-containing compounds for energy, so the N comes off first. Then 20 amino acids give only 7 degradation products, and every one of them is a molecule you already know. That makes this the best place to step back and see how carbohydrate, fat, and protein metabolism overlap.

### 1.4 Characteristics of Covalent Bonds (page 597057): grade 19.4 → 9.2, longest sentence 46 → 38 words

**Before:** By 1935, Pauling’s interest turned to biological molecules, and he was awarded the 1954 Nobel Prize in Chemistry for his research on the chemical bond and its use in working out the structures of complex substances such as proteins (Source: Royal Swedish Academy of Sciences, Linus Carl Pauling). (He was very close to discovering the double helix structure of DNA when James Watson and Francis Crick announced their own discovery of its structure in 1953.) He was later awarded the 1962 Nobel Peace Prize for his efforts to ban the testing of nuclear weapons.

**After:** By 1935, Pauling’s interest had turned to biological molecules. He won the 1954 Nobel Prize in Chemistry for his research on the chemical bond and for using it to work out the structures of complex substances such as proteins (Source: Royal Swedish Academy of Sciences, Linus Carl Pauling). He came very close to finding the double helix structure of DNA, but James Watson and Francis Crick announced it first, in 1953. He later won the 1962 Nobel Peace Prize for his work to ban the testing of nuclear weapons.

### 13.7 Glycogen Metabolism- Glycogenesis and Glycogenolysis (page 597196): grade 19.4 → 6.1, longest sentence 49 → 16 words

**Before:** Glycogenolysis: glycogen phosphorylase (transferase, PLP) uses Pi to release G1P (phosphorolysis); debranching enzyme transfers three units and hydrolyzes the α-1,6 bond to free glucose (about 10%); G1P → G6P; in liver, glucose-6-phosphatase (hydrolase) releases free glucose to the blood; muscle lacks it and sends G6P into glycolysis.

**After:** Glycogenolysis: glycogen phosphorylase (a transferase; coenzyme PLP) uses Pi to release G1P (phosphorolysis). Debranching enzyme moves three glucose units and hydrolyzes the α-1,6 bond, freeing glucose (about 10% of the units). G1P → G6P. In the liver, glucose-6-phosphatase (a hydrolase) releases free glucose to the blood. Muscle lacks this enzyme, so it sends G6P into glycolysis.

### 14.5 Energy Output in Complete Glucose Catabolism (page 597204): grade 19.2 → 11.2, longest sentence 46 → 27 words

**Before:** A deep periodontal pocket is an oxygen-poor environment, and the bacteria that thrive there (Porphyromonas gingivalis and other obligate anaerobes) make their ATP without using oxygen, mostly by fermentation. That is why the biofilm shifts from the streptococci of supragingival plaque to anaerobic species as a pocket deepens and oxygen falls, and why disrupting the biofilm and reducing pocket depth, which lets oxygen back in, shifts the community toward less harmful organisms. Healing itself is oxygen-hungry: fibroblasts laying down new collagen and the cells rebuilding bone need the full 32-ATP yield, which is why tissues with poor blood supply (a smoker's gingiva, an irradiated jaw) heal slowly and why clinicians watch surgical sites in patients with compromised circulation.

**After:** A deep periodontal pocket is low in oxygen. The bacteria that thrive there (Porphyromonas gingivalis and other obligate anaerobes) make their ATP without oxygen, mostly by fermentation. So as a pocket deepens and oxygen falls, the biofilm shifts from the streptococci of supragingival plaque to anaerobic species. Breaking up the biofilm and reducing pocket depth lets oxygen back in, which shifts the community toward less harmful organisms. Healing itself needs a lot of oxygen: fibroblasts laying down new collagen and the cells rebuilding bone need the full 32-ATP yield. That is why tissues with poor blood supply (a smoker's gingiva, an irradiated jaw) heal slowly, and why clinicians watch surgical sites in patients with poor circulation.

### 1.8 Intermolecular Interactions (page 597061): grade 18.9 → 6.5, longest sentence 61 → 22 words

**Before:** Molecules with hydrogen atoms bonded to electronegative atoms such as O, N, and F tend to exhibit unusually strong intermolecular interactions due to a particularly strong type of dipole-dipole attraction called hydrogen bonding. The very large difference in electronegativity between the H atom (2.1) and the atom to which it is bonded (4.0 for an F atom, 3.5 for an O atom, or 3.0 for a N atom), combined with the very small size of a H atom and the relatively small sizes of F, O, or N atoms, leads to highly concentrated partial charges with these atoms. Because the hydrogen atom does not have any electrons other than the ones in the covalent bond, its positively charged nucleus is almost completely exposed, allowing strong attractions to other nearby lone pairs of electrons.

**After:** Molecules with hydrogen atoms bonded to O, N, or F attract each other unusually strongly. This strong type of dipole-dipole attraction is called hydrogen bonding. Two things cause it. First, the electronegativity difference between H (2.1) and the atom it is bonded to (4.0 for F, 3.5 for O, 3.0 for N) is very large. Second, the H atom is very small, and F, O, and N are fairly small too. Together these give highly concentrated partial charges on these atoms. The hydrogen atom has no electrons except the ones in its covalent bond, so its positive nucleus is almost completely exposed. It is strongly attracted to lone pairs of electrons on nearby molecules.

### 9.3 Glycerophospholipids (page 597146): grade 18.8 → 9.6, longest sentence 47 → 31 words

**Before:** In lecture a glycerophospholipid is "a triacylglycerol with the third fatty acid swapped for a phosphodiester bonded to an amino alcohol." Learn the four membrane and signaling families by their backbone, and learn why a polar head on two nonpolar tails is exactly what a membrane needs.

**After:** In lecture, a glycerophospholipid is "a triacylglycerol with the third fatty acid swapped for a phosphodiester bonded to an amino alcohol." Learn the four membrane and signaling families by their backbone. Then learn why a polar head on two nonpolar tails is exactly what a membrane needs.

### 10.7 Secondary structure of proteins (page 597160): grade 18.5 → 7.9, longest sentence 44 → 23 words

**Before:** In the \(\alpha\)-helix portion, the polypeptide chain acquires a coil shape spiraling clockwise from N-terminus to C-terminus, held by hydrogen bonds between the carbonyl groups and amine groups in the backbone and side chains protruding outwards, as illustrated in the model shown here.

**After:** In an \(\alpha\)-helix, the polypeptide chain coils clockwise from the N-terminus to the C-terminus, as the model here shows. Hydrogen bonds between C=O and N–H groups of the backbone hold the coil in place, and the side chains point outward.

### 8.3 Important Hexoses (page 597136): grade 18.4 → 6.4, longest sentence 59 → 22 words

**Before:** D-Glucose, generally referred to as simply glucose, is the most abundant sugar found in nature; most of the carbohydrates we eat are eventually converted to it in a series of biochemical reactions that produce energy for our cells. It is also known by three other names: dextrose, from the fact that it rotates plane-polarized light in a clockwise (dextrorotatory) direction; corn sugar because in the United States cornstarch is used in the commercial process that produces glucose from the hydrolysis of starch; and blood sugar because it is the carbohydrate found in the circulatory system of animals. A normal fasting blood glucose is about 70–99 mg/dL of plasma (older sources give upper limits of 105 or 110 mg/dL), and normal urine contains little or no glucose, 0–15 mg/dL (Source: MedlinePlus, Glucose Urine Test).

**After:** D-Glucose, usually just called glucose, is the most common sugar in nature. Most of the carbohydrates we eat are eventually turned into it, through a series of reactions that produce energy for our cells. Glucose has three other names. Dextrose comes from the fact that it rotates plane-polarized light clockwise (dextrorotatory). Corn sugar comes from the fact that, in the United States, glucose is made commercially by hydrolysis of cornstarch. Blood sugar comes from the fact that it is the carbohydrate in the blood of animals. A normal fasting blood glucose is about 70–99 mg/dL of plasma (older sources give upper limits of 105 or 110 mg/dL). Normal urine contains little or no glucose, 0–15 mg/dL (Source: MedlinePlus, Glucose Urine Test).

### 13.6 Other Sugars and the Pentose Phosphate Pathway (page 597194): grade 18.4 → 9.2, longest sentence 66 → 29 words

**Before:** A patient on a galactose-free or lactose-free diet is no safer from dental caries: plaque bacteria ferment glucose, fructose, and sucrose just as readily, and the soy formulas and lactose-free products that replace milk often use sucrose or corn-syrup solids as the carbohydrate. The same is true for fructose itself. Agave nectar and “natural” fruit-juice sweeteners are marketed as gentler than sucrose, but fructose is a six-carbon sugar that oral bacteria feed into glycolysis and convert to lactic acid; a soda sweetened with high-fructose corn syrup holds plaque below the critical pH of 5.5 just as long as one sweetened with sucrose. Sucrose does carry one extra penalty, the sticky glucans bacteria build from it, so when a patient asks which sweetener is “safe,” the honest answer is that only the non-sugar sweeteners and the sugar alcohols (xylitol, which plaque bacteria cannot ferment; sorbitol and erythritol, which they ferment slowly if at all) are low-acid choices, and that frequency of exposure matters more than the brand of sugar.

**After:** A patient on a galactose-free or lactose-free diet is no safer from dental caries. Plaque bacteria ferment glucose, fructose, and sucrose just as readily, and the soy formulas and lactose-free products that replace milk often use sucrose or corn-syrup solids as the carbohydrate. Fructose is no safer either. Agave nectar and “natural” fruit-juice sweeteners are sold as gentler than sucrose, but fructose is a six-carbon sugar that oral bacteria feed into glycolysis and turn into lactic acid. A soda sweetened with high-fructose corn syrup keeps plaque below the critical pH of 5.5 just as long as one sweetened with sucrose. Sucrose does carry one extra penalty: bacteria build sticky glucans from it. So when a patient asks which sweetener is “safe,” the honest answer has two parts. Only the non-sugar sweeteners and the sugar alcohols are low-acid choices (plaque bacteria cannot ferment xylitol, and they ferment sorbitol and erythritol slowly if at all). And how often a patient has sugar matters more than which sugar it is.

### 15.2 Storage and Mobilization of Triacylglycerols (page 597212): grade 18.4 → 10.2, longest sentence 44 → 31 words

**Before:** A nurse weighing a patient in diabetic ketoacidosis, a dietitian planning calories for a burn patient, and a dental hygienist who notices a patient's weight loss and acetone breath are all looking at the same tissue at work: adipose tissue, the body's fat store. This section follows triacylglycerol into the fat cell after a meal and back out again during fasting or stress, and shows how two hormones you already know, insulin and glucagon, decide which direction the traffic runs.

**After:** Think of a nurse weighing a patient in diabetic ketoacidosis, a dietitian planning calories for a burn patient, and a dental hygienist who notices a patient's weight loss and acetone breath. All three are looking at the same tissue at work: adipose tissue, the body's fat store. This section follows triacylglycerol into the fat cell after a meal and back out during fasting or stress. It shows how two hormones you already know, insulin and glucagon, decide which way the traffic runs.
