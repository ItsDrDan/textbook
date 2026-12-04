# Batch BF review sheet (2026-12-04): DRAFT, not published

Second readability round after batch BD. It covers the next-hardest paragraphs from a fresh scan of the live book (`audit/reading_level_2026-12-04/`).

- **What changed:** 81 paragraphs on 56 pages were rewritten with the same method as BD. Every fact, term, number and source link is kept. Long sentences are split, and asides in brackets become their own sentences. No new content.
- **Result:** average grade 17.0 → 9.5; longest sentence 44 → 26 words. Word count is about the same.
- **Checked automatically:** no number was dropped from any paragraph, every source link is still there, and the bold, italic, subscript and superscript tags still match.
- **Left out on purpose:** the "Adapted from …" source notes, short definitions that already read well, and lists of prefixes.

**Build:** `tools/batchBF_build.py` with `tools/batchBF_rewrites.py` → `tools/batchBF_2026-12-04.json` and `tools/batchBF_sha_2026-12-04.json`.

**Apply order:**

1. Merge.
2. Dry-run against live (the before-hashes must match).
3. Publish the 56 pages and read them back.
4. Sync `pages/live`.
5. On the next PDF, run `tools/check_pdf_bd_be.py` with the BF edit file.

## Rewrites, by section (grade before → after)

### 1.1 (page 597054): grade 16.7 → 12.7, longest sentence 33 → 35 words

**Before:** The bond in a hydrogen molecule, measured as the distance between the two nuclei, is about 7.4 × 10−11 m, or 74 picometers (pm; 1 pm = 1 × 10−12 m). This particular bond length represents a balance between several forces: the attractions between oppositely charged electrons and nuclei, the repulsion between two negatively charged electrons, and the repulsion between two positively charged nuclei. If the nuclei were closer together, they would repel each other more strongly; if the nuclei were farther apart, there would be less attraction between the positive and negative particles.

**After:** The bond length in a hydrogen molecule is the distance between the two nuclei: about 7.4 × 10−11 m, or 74 picometers (pm; 1 pm = 1 × 10−12 m). This bond length is a balance between three forces: the attraction between the oppositely charged electrons and nuclei, the repulsion between the two negatively charged electrons, and the repulsion between the two positively charged nuclei. If the nuclei were closer together, they would repel each other more strongly. If they were farther apart, there would be less attraction between the positive and negative particles.

### 1.4 (page 597057): grade 16.6 → 15.3, longest sentence 35 → 32 words

**Before:** When placed between oppositely charged plates, polar molecules orient themselves so that their positive ends are closer to the negative plate and their negative ends are closer to the positive plate (see Figure \(\PageIndex{6}\) below).

**After:** Placed between two oppositely charged plates, polar molecules turn so that their positive ends point toward the negative plate and their negative ends point toward the positive plate (see Figure \(\PageIndex{6}\) below).

### 1.6 (page 597059): grade 15.7 → 13.0, longest sentence 46 → 46 words

**Before:** Since the early 1900s, the US Department of Agriculture has been providing science-based dietary guidelines for the public. The MyPlate illustration, introduced in 2011, gives a simple, visual picture of how much of what kind of foods make up a good, balanced diet; the 2025–2030 Dietary Guidelines for Americans, released in January 2026, present their advice with a new food pyramid graphic instead (realfood.gov). The new guidelines still say saturated fat should not exceed 10% of daily calories, advise against added sugars, set sodium below 2,300 mg a day for people 14 and older, and favor oils with essential fatty acids, such as olive oil (Source: USDA and HHS, Dietary Guidelines for Americans, 2025–2030). A difference as simple as a single versus a double carbon–carbon bond, the difference between “good” and “bad” fats, can have a significant impact on health.

**After:** Since the early 1900s, the US Department of Agriculture has been providing science-based dietary guidelines for the public. The MyPlate illustration, introduced in 2011, gives a simple, visual picture of how much of what kind of foods make up a good, balanced diet. The 2025–2030 Dietary Guidelines for Americans, released in January 2026, present their advice with a new food pyramid graphic instead (realfood.gov). The new guidelines still say saturated fat should not exceed 10% of daily calories, advise against added sugars, set sodium below 2,300 mg a day for people 14 and older, and favor oils with essential fatty acids, such as olive oil (Source: USDA and HHS, Dietary Guidelines for Americans, 2025–2030). A difference as simple as a single versus a double carbon–carbon bond, the difference between “good” and “bad” fats, can have a significant impact on health.

### 1.7 (page 597060): grade 17.7 → 6.7, longest sentence 44 → 18 words

**Before:** Since the two \(\ce{C's}\) at the double bond have trigonal planar geometry with bond angles 120o, the double bond between them fits in the zigzag skeletal structure, like alkanes, except that two lines are drawn where there is a double bond in the chain.

**After:** The two carbons of a double bond are trigonal planar, with bond angles of 120o. So a double bond fits into the zigzag skeletal structure just like the bonds of an alkane. The only difference is that two lines are drawn where there is a double bond in the chain.

### 1.7 (page 597060): grade 16.7 → 7.9, longest sentence 48 → 29 words

**Before:** Skeletal formulas or line-angle formulas overcome these drawbacks by simplifying the representation of organic compounds by omitting \(\ce{C's}\) and \(\ce{H's}\) in the formula and showing only the skeleton of the compound by \(\ce{C}\)-to-\(\ce{C}\) bonds as lines in a geometry that is closer to the actual geometry. Any heteroatom and \(\ce{H's}\) attached to the heteroatom are shown in the skeletal formula.

**After:** Skeletal formulas, or line-angle formulas, fix these problems. They leave out the C and H symbols and show only the skeleton: each C–C bond is a line, drawn at an angle closer to the real geometry. Any heteroatom, and any H attached to a heteroatom, is still shown.

### 1.8 (page 597061): grade 17.6 → 9.1, longest sentence 43 → 23 words

**Before:** Deoxyribonucleic acid (DNA) is found in every living organism and contains the genetic information that determines the organism’s characteristics, provides the blueprint for making the proteins necessary for life, and serves as a template to pass this information on to the organism’s offspring. A DNA molecule consists of two (anti-)parallel chains of repeating nucleotides, which form its well-known double helical structure, as shown in Figure \(\PageIndex{10}\).

**After:** Deoxyribonucleic acid (DNA) is found in every living organism. It holds the genetic information that determines the organism’s characteristics. It is the blueprint for making the proteins needed for life, and the template that passes this information on to the organism’s offspring. A DNA molecule has two antiparallel chains of repeating nucleotides, which form its well-known double helix (Figure \(\PageIndex{10}\)).

### 1.8 (page 597061): grade 15.6 → 11.7, longest sentence 31 → 25 words

**Before:** If you can draw a Lewis structure and decide where the polar bonds are, you can predict almost every physical property we discuss this semester. Lecture ranks the forces dispersion < dipole–dipole < hydrogen bonding and insists on keeping two different comparisons apart: boiling point compares a compound with itself, solubility compares a solute with its solvent.

**After:** If you can draw a Lewis structure and decide where the polar bonds are, you can predict almost every physical property we discuss this semester. Lecture ranks the forces dispersion < dipole–dipole < hydrogen bonding. It also keeps two different comparisons apart: boiling point compares a compound with itself, and solubility compares a solute with its solvent.

### 2.1 (page 597065): grade 17.4 → 11.4, longest sentence 31 → 23 words

**Before:** The section above contrasts hexane with sodium chloride as "organic versus inorganic." In lecture the same comparison is read as molecular versus ionic, which is the comparison that actually predicts properties.

**After:** The section above contrasts hexane with sodium chloride as "organic versus inorganic." In lecture, the same comparison is read as molecular versus ionic. That is the comparison that actually predicts properties.

### 2.1 (page 597065): grade 17.1 → 8.0, longest sentence 36 → 15 words

**Before:** Two reminders from Chapter 1 that this chapter leans on: hexane is nonpolar, so dispersion forces are the only attraction between its molecules (Section 1.8), and "flammable" is the one property that makes a hydrocarbon dangerous to handle.

**After:** Two reminders from Chapter 1 that this chapter leans on. First, hexane is nonpolar, so dispersion forces are the only attraction between its molecules (Section 1.8). Second, "flammable" is the one property that makes a hydrocarbon dangerous to handle.

### 2.2 (page 597066): grade 15.9 → 5.4, longest sentence 41 → 21 words

**Before:** The parent names for one to ten carbons (meth-, eth-, prop-, but-, then the Greek numbers pent- through dec-) are the vocabulary for every name in the rest of the course; the table of parents and alkyl groups is in Section 2.5.

**After:** The parent names for one to ten carbons are meth-, eth-, prop-, but-, and then the Greek numbers pent- through dec-. They are the vocabulary for every name in the rest of the course. The table of parents and alkyl groups is in Section 2.5.

### 2.3 (page 597067): grade 19.0 → 7.3, longest sentence 44 → 18 words

**Before:** The structure of isobutane shows a continuous chain of three carbon atoms only, with the fourth attached as a branch off the middle carbon atom of the continuous chain, which is different from the structures of butane (compare the two structures in Figure \(\PageIndex{1}\)).

**After:** In isobutane, the longest continuous chain has only three carbon atoms. The fourth carbon is a branch off the middle carbon of that chain. Butane is different: all four carbons are in one continuous chain (compare the two structures in Figure \(\PageIndex{1}\)).

### 2.3 (page 597067): grade 17.1 → 8.2, longest sentence 41 → 22 words

**Before:** Unlike C4H10, the compounds methane (CH4), ethane (C2H6), and propane (C3H8) do not exist in isomeric forms because there is only one way to arrange the atoms in each formula so that each carbon atom has four bonds.

**After:** Unlike C4H10, methane (CH4), ethane (C2H6), and propane (C3H8) have no isomers. For each of these formulas there is only one way to arrange the atoms so that every carbon atom has four bonds.

### 2.3 (page 597067): grade 16.7 → 7.4, longest sentence 37 → 14 words

**Before:** Lecture makes two distinctions here that students mix up on exams: a conformation (the same molecule twisted a different way) is not an isomer, and constitutional isomers come in two kinds you must name, skeletal and positional.

**After:** Lecture makes two distinctions here that students mix up on exams. First, a conformation (the same molecule twisted a different way) is not an isomer. Second, constitutional isomers come in two kinds you must name: skeletal and positional.

### 2.7 (page 597071): grade 16.3 → 9.0, longest sentence 47 → 20 words

**Before:** Combustion is balanced the way you learned in CHEM 3A: carbon first, then hydrogen, then oxygen last (and if the oxygen count comes out odd, double every coefficient). Halogenation is written with "light or heat" over the arrow and gives a mixture whenever the alkane has more than one kind of hydrogen, as Example 2 shows; the methane example earlier in this section gives CH3Cl, then CH2Cl2, CHCl3, and CCl4 as chlorine keeps substituting.

**After:** Combustion is balanced the way you learned in CHEM 3A: carbon first, then hydrogen, then oxygen last. (If the oxygen count comes out odd, double every coefficient.) Halogenation is written with "light or heat" over the arrow. It gives a mixture whenever the alkane has more than one kind of hydrogen, as Example 2 shows. The methane example earlier in this section gives CH3Cl, then CH2Cl2, CHCl3, and CCl4, as chlorine keeps substituting.

### 3.2 (page 597079): grade 16.5 → 7.5, longest sentence 47 → 27 words

**Before:** Alkenes of the type R–CH=CH–R can exist as cis and trans isomers; cis if the two R groups are on the same side of the carbon-to-carbon double bond, and trans if the two R groups are on opposite sides of the carbon-to-carbon double bond.

**After:** Alkenes of the type R–CH=CH–R can exist as cis and trans isomers. In the cis isomer the two R groups are on the same side of the carbon-to-carbon double bond; in the trans isomer they are on opposite sides.

### 3.5 (page 597082): grade 18.1 → 11.5, longest sentence 39 → 24 words

**Before:** In this chapter every polymer is an addition polymer, and its repeating unit has exactly the atoms of the monomer: copy the monomer, turn its C=C into C–C, and add a bond sticking out of each end.

**After:** In this chapter every polymer is an addition polymer, and its repeating unit has exactly the atoms of the monomer. To draw the repeating unit, copy the monomer, turn its C=C into C–C, and add a bond sticking out of each end.

### 3.8 (page 597085): grade 19.6 → 6.2, longest sentence 43 → 13 words

**Before:** Lecture's version of this section is a short checklist: benzene is the parent, ortho/meta/para are for exactly two groups, four special parents (toluene, phenol, aniline, benzoic acid) own carbon 1, and when the ring hangs off a longer chain it becomes phenyl.

**After:** Lecture's version of this section is a short checklist. Benzene is the parent. Ortho, meta and para are used only for exactly two groups. Four special parents (toluene, phenol, aniline, benzoic acid) own carbon 1. When the ring hangs off a longer chain, it becomes a phenyl group.

### 3.8 (page 597085): grade 16.5 → 11.1, longest sentence 60 → 45 words

**Before:** Three aromatic stories play out in the operatory. First, benzocaine, the active ingredient in topical anesthetic gel applied before scaling or injections, is a para-disubstituted benzene: an amino group (–NH2) on carbon 1 and an ester group straight across on carbon 4. Spotting that 1,4 pattern is exactly the naming skill in this section. Second, tobacco smoke carries polynuclear aromatic hydrocarbons such as benzo[a]pyrene directly onto oral tissue, which is why smokers have a much higher rate of oral squamous cell carcinoma (Source: National Cancer Institute, Oral Cavity Cancer Prevention) and of periodontitis (infection and bone loss around the teeth that follows untreated gingivitis) (Source: CDC, Smoking, Gum Disease, and Tooth Loss). Smoking also narrows gingival blood vessels, so the bleeding that normally signals gum disease may be masked. Third, the resins you work with every day are alkene chemistry: pit-and-fissure sealants and composite restorations are methacrylate monomers (Bis-GMA and its thinner partners) whose C=C bonds open under the curing light and link into a hard addition polymer, and denture bases and orthodontic retainers are poly(methyl methacrylate), the acrylic in the polymer table.

**After:** Three aromatic stories play out in the operatory. First, benzocaine, the active ingredient in topical anesthetic gel applied before scaling or injections, is a para-disubstituted benzene. It has an amino group (–NH2) on carbon 1 and an ester group straight across on carbon 4. Spotting that 1,4 pattern is exactly the naming skill in this section. Second, tobacco smoke carries polynuclear aromatic hydrocarbons, such as benzo[a]pyrene, directly onto oral tissue. That is why smokers have a much higher rate of oral squamous cell carcinoma (Source: National Cancer Institute, Oral Cavity Cancer Prevention) and of periodontitis, the infection and bone loss around the teeth that follows untreated gingivitis (Source: CDC, Smoking, Gum Disease, and Tooth Loss). Smoking also narrows gingival blood vessels, so the bleeding that normally signals gum disease may be hidden. Third, the resins you work with every day are alkene chemistry. Pit-and-fissure sealants and composite restorations are methacrylate monomers (Bis-GMA and its thinner partners). Their C=C bonds open under the curing light and link into a hard addition polymer. Denture bases and orthodontic retainers are poly(methyl methacrylate), the acrylic in the polymer table.

### 4.3 (page 597092): grade 16.0 → 10.2, longest sentence 30 → 25 words

**Before:** Alcohols have higher boiling points than do ethers and alkanes of similar molar masses because the OH group allows alcohol molecules to engage in hydrogen bonding. Alcohols of four or fewer carbon atoms are soluble in water because the alcohol molecules engage in hydrogen bonding with water molecules; comparable alkane molecules cannot engage in hydrogen bonding.

**After:** Alcohols have higher boiling points than ethers and alkanes of similar molar mass, because the OH group lets alcohol molecules hydrogen bond with each other. Alcohols with four or fewer carbon atoms dissolve in water, because their molecules hydrogen bond with water molecules. Alkane molecules of similar size cannot hydrogen bond.

### 4.3 (page 597092): grade 16.7 → 11.6, longest sentence 42 → 44 words

**Before:** Ethers and thiols are polar, so they have dipole–dipole forces, but they cannot hydrogen bond with each other: an ether has no H on its O, and the S–H of a thiol is not polar enough. (S–H is barely polar, so thiols are weak even at dipole–dipole; they are known for strong odors, not strong attractions.) Ethers can hydrogen bond to an R–OH or to water, because the ether oxygen's lone pairs accept the H.

**After:** Ethers and thiols are polar, so they have dipole–dipole forces. But they cannot hydrogen bond with each other: an ether has no H on its O, and the S–H of a thiol is not polar enough. (S–H is barely polar, so thiols are weak even at dipole–dipole; they are known for strong odors, not strong attractions.) Ethers can hydrogen bond to an R–OH or to water, because the lone pairs on the ether oxygen accept the H.

### 4.6 (page 597095): grade 16.5 → 12.2, longest sentence 34 → 34 words

**Before:** Glycerin (glycerol) is the water-holding base of suppositories and lubricating gels for the same reason it works in toothpaste: three O–H groups hold water by hydrogen bonding and keep the product soft. Propylene glycol is a common solvent for drugs that do not dissolve well in water alone, including some injectable and oral liquid medications; its low toxicity, explained above, is what makes that use acceptable.

**After:** Glycerin (glycerol) is the water-holding base of suppositories and lubricating gels, for the same reason it works in toothpaste: its three O–H groups hold water by hydrogen bonding and keep the product soft. Propylene glycol is a common solvent for drugs that do not dissolve well in water alone, including some injectable and oral liquid medications. Its low toxicity, explained above, is what makes that use acceptable.

### 4.9 (page 597098): grade 15.8 → 9.6, longest sentence 53 → 35 words

**Before:** Thiols are named like alcohols: name the parent carbon chain, keep the full alkane name (do not drop the -e), add the suffix -thiol, and number the chain to give the SH the lowest number: CH3CH2SH is ethanethiol, CH3CH(SH)CH2CH3 is 2-butanethiol, (CH3)2CHCH2SH is 2-methyl-1-propanethiol. Common names use "mercaptan" (ethyl mercaptan), the word the section text uses and the one you will still see on gas-odorant and safety labels. Thiols and related sulfur compounds are responsible for the smells of onions, garlic and skunk spray (the rotten-egg smell is hydrogen sulfide, H2S, which is not a thiol), and methanethiol or ethanethiol is added to natural gas and LP gas so leaks can be smelled.

**After:** Thiols are named like alcohols: name the parent carbon chain, keep the full alkane name (do not drop the -e), add the suffix -thiol, and number the chain to give the SH the lowest number. Examples: CH3CH2SH is ethanethiol, CH3CH(SH)CH2CH3 is 2-butanethiol, (CH3)2CHCH2SH is 2-methyl-1-propanethiol. Common names use "mercaptan" (ethyl mercaptan), the word the section text uses and the one you will still see on gas-odorant and safety labels. Thiols and related sulfur compounds are responsible for the smells of onions, garlic and skunk spray. (The rotten-egg smell is hydrogen sulfide, H2S, which is not a thiol.) Methanethiol or ethanethiol is added to natural gas and LP gas so leaks can be smelled.

### 5.4 (page 597105): grade 21.4 → 11.4, longest sentence 36 → 27 words

**Before:** Accumulation of lactate after strenuous exercise accompanies muscle fatigue, but lactate itself is no longer thought to be the main cause of that fatigue (Source: Allen, Lamb and Westerblad, Skeletal muscle fatigue: cellular mechanisms, Physiological Reviews, 2008).

**After:** Lactate builds up during hard exercise, at the same time as muscle fatigue. But lactate itself is no longer thought to be the main cause of that fatigue (Source: Allen, Lamb and Westerblad, Skeletal muscle fatigue: cellular mechanisms, Physiological Reviews, 2008).

### 5.4 (page 597105): grade 16.4 → 9.8, longest sentence 34 → 23 words

**Before:** You can never get a 3° alcohol by reducing a carbonyl, and the reverse is also true: a 3° alcohol has no H on the carbinol carbon, so it cannot be oxidized to a carbonyl (Chapter 4).

**After:** You can never get a 3° alcohol by reducing a carbonyl. The reverse is also true: a 3° alcohol has no H on the carbinol carbon, so it cannot be oxidized to a carbonyl (Chapter 4).

### 6.1 (page 597109): grade 16.4 → 6.1, longest sentence 56 → 29 words

**Before:** Examples: CH3CH(OCH3)COOH is 2-methoxypropanoic acid; CH3CHBrCH2CH2COOH is 4-bromopentanoic acid; CH3COCH(CH3)COOH is 2-methyl-3-oxobutanoic acid. Ring acids are named as derivatives of benzoic acid, with the ring carbon carrying the COOH as C1 and the lowest possible numbers for the other groups; ortho/meta/para are still used in common names. 2-Hydroxybenzoic acid is salicylic acid (the parent of aspirin), and 4-aminobenzoic acid is PABA (released when benzocaine is hydrolyzed, Section 6.8).

**After:** Examples: CH3CH(OCH3)COOH is 2-methoxypropanoic acid. CH3CHBrCH2CH2COOH is 4-bromopentanoic acid. CH3COCH(CH3)COOH is 2-methyl-3-oxobutanoic acid. Ring acids are named as derivatives of benzoic acid. The ring carbon carrying the COOH is C1, and the other groups get the lowest possible numbers. Ortho/meta/para are still used in common names. 2-Hydroxybenzoic acid is salicylic acid (the parent of aspirin), and 4-aminobenzoic acid is PABA (released when benzocaine is hydrolyzed, Section 6.8).

### 6.6 (page 597114): grade 16.9 → 13.2, longest sentence 41 → 32 words

**Before:** In Experiment 6 – Carboxylic Acids and Esters you make five esters and identify them by smell: propyl acetate and pentyl acetate (both pear; the banana ester is isopentyl acetate, its branched isomer), octyl acetate (orange), benzyl acetate (jasmine), and methyl salicylate (wintergreen). Each one is a Fischer esterification (Section 6.7), and the smell that reaches you is the ester, not the acid or the alcohol you started with.

**After:** In Experiment 6 – Carboxylic Acids and Esters you make five esters and identify them by smell: propyl acetate and pentyl acetate (both pear), octyl acetate (orange), benzyl acetate (jasmine), and methyl salicylate (wintergreen). (The banana ester is isopentyl acetate, the branched isomer of pentyl acetate.) Each one is made by a Fischer esterification (Section 6.7). The smell that reaches you is the ester, not the acid or the alcohol you started with.

### 6.6 (page 597114): grade 15.6 → 9.0, longest sentence 49 → 39 words

**Before:** Many small esters have pleasant fruity smells, and the section's table is worth reading as a list of molecules you will make and identify by nose in lab: ethyl butanoate (pineapple), methyl butanoate (apple), pentyl acetate (pear), isopentyl acetate (banana), pentyl butanoate (apricot), octyl acetate (orange), benzyl acetate (jasmine). Their volatility follows from their weak intermolecular forces; a carboxylic acid of the same size would hydrogen bond to itself and stay in the liquid. Esters are also good solvents (the ethyl acetate in nail-polish remover) for the same reason: polar enough to dissolve polar residues, no O–H to get in the way.

**After:** Many small esters have pleasant fruity smells. Read the section's table as a list of molecules you will make and identify by nose in lab: ethyl butanoate (pineapple), methyl butanoate (apple), pentyl acetate (pear), isopentyl acetate (banana), pentyl butanoate (apricot), octyl acetate (orange), benzyl acetate (jasmine). They evaporate easily because their intermolecular forces are weak. A carboxylic acid of the same size would hydrogen bond to itself and stay in the liquid. Esters are also good solvents, like the ethyl acetate in nail-polish remover, for the same reason. They are polar enough to dissolve polar residues, and they have no O–H to get in the way.

### 6.7 (page 597115): grade 15.6 → 13.3, longest sentence 33 → 27 words

**Before:** Experiment 10 – Aspirin and Analgesics: you make aspirin by esterifying the phenol –OH of salicylic acid with acetic anhydride (a more reactive relative of acetic acid; the by-product is acetic acid instead of water). Unreacted salicylic acid still has a phenol, so a purple color with FeCl3 (Chapter 4) means the product is impure. You will also use thin-layer chromatography (TLC) to identify the analgesics in an over-the-counter pain reliever by comparing its spots with aspirin, acetaminophen, ibuprofen, naproxen, and caffeine.

**After:** Experiment 10 – Aspirin and Analgesics: you make aspirin by esterifying the phenol –OH of salicylic acid with acetic anhydride. Acetic anhydride is a more reactive relative of acetic acid, and the by-product is acetic acid instead of water. Unreacted salicylic acid still has a phenol, so a purple color with FeCl3 (Chapter 4) means the product is impure. You will also use thin-layer chromatography (TLC) to identify the analgesics in an over-the-counter pain reliever by comparing its spots with aspirin, acetaminophen, ibuprofen, naproxen, and caffeine.

### 7.1 (page 597121): grade 16.9 → 6.2, longest sentence 39 → 20 words

**Before:** IUPAC, 1° amines: find the longest carbon chain that contains the carbon holding the NH2, change the -e of the alkane to -amine, number so that N gets the lowest locant, then apply all the other nomenclature rules: 1-propanamine, 2-butanamine.

**After:** IUPAC, 1° amines: find the longest carbon chain that contains the carbon holding the NH2. Change the -e of the alkane name to -amine, and number the chain so that N gets the lowest locant. Then apply all the other naming rules: 1-propanamine, 2-butanamine.

### 7.1 (page 597121): grade 18.0 → 9.1, longest sentence 46 → 33 words

**Before:** IUPAC, 2° and 3° amines: the longest alkyl chain bonded to N is the parent amine; every other group on the nitrogen is named as N-alkyl (the locant N says "this is on the nitrogen"), listed alphabetically if there is more than one: N-methylethanamine, N,N-dimethyl-1-propanamine, N-ethyl-N-methylcyclohexanamine.

**After:** IUPAC, 2° and 3° amines: the longest alkyl chain bonded to N is the parent amine. Every other group on the nitrogen is named as N-alkyl; the locant N says "this is on the nitrogen." If there is more than one, list them alphabetically: N-methylethanamine, N,N-dimethyl-1-propanamine, N-ethyl-N-methylcyclohexanamine.

### 7.2 (page 597122): grade 16.4 → 10.5, longest sentence 51 → 29 words

**Before:** Ranking boiling and melting points. 1° and 2° amines boil lower than alcohols of similar size (weaker hydrogen bonds), higher than ethers of similar size (ethers cannot hydrogen bond with themselves), and higher than 3° amines (no N–H, so no hydrogen bonding between 3° amine molecules; they rely on dipole–dipole and dispersion forces). Methylamine, dimethylamine, trimethylamine, and ethylamine are gases at room temperature; most other amines are liquids.

**After:** Ranking boiling and melting points. 1° and 2° amines boil lower than alcohols of similar size, because their hydrogen bonds are weaker. They boil higher than ethers of similar size, because ethers cannot hydrogen bond with themselves. They also boil higher than 3° amines: a 3° amine has no N–H, so its molecules cannot hydrogen bond with each other and rely on dipole–dipole and dispersion forces. Methylamine, dimethylamine, trimethylamine, and ethylamine are gases at room temperature; most other amines are liquids.

### 7.5 (page 597125): grade 18.6 → 9.7, longest sentence 47 → 41 words

**Before:** In lecture we rank amides with the same IMF questions we used for amines, and the answer is always "amides win": a polar C=O plus N–H bonds gives the strongest hydrogen bonding of any family in this book, which is why most amides are solids.

**After:** In lecture we rank amides with the same IMF questions we used for amines, and the answer is always "amides win." A polar C=O plus N–H bonds gives amides the strongest hydrogen bonding of any family in this book. That is why most amides are solids.

### 7.7 (page 597127): grade 19.1 → 10.0, longest sentence 48 → 37 words

**Before:** In lecture, amide hydrolysis is "cut the C(=O)–N bond, then ask what each piece does under the conditions." The carbonyl side always becomes the acid part and the nitrogen side always becomes the amine part; acid or base decides which one ends up as a salt.

**After:** In lecture, amide hydrolysis is "cut the C(=O)–N bond, then ask what each piece does under the conditions." The carbonyl side always becomes the acid part, and the nitrogen side always becomes the amine part. Acid or base decides which of the two ends up as a salt.

### 7.7 (page 597127): grade 17.1 → 7.5, longest sentence 53 → 23 words

**Before:** Local anesthetics come in two chemical families, and the name tells you which: amide-type drugs have an "i" before the "-caine" (lidocaine, articaine, mepivacaine, prilocaine, bupivacaine); ester-type drugs do not (benzocaine, procaine). Most of them contain a 3° amine (prilocaine and articaine have a 2° amine; benzocaine has only an aromatic 1° amine) joined through a short chain to an aromatic ring by either an amide or an ester link. The link decides the metabolism: esters are hydrolyzed quickly by esterases in plasma and release p-aminobenzoic acid (PABA), a known allergen, which is why ester anesthetics are now mostly limited to topical use; amides are broken down more slowly, mainly by enzymes in the liver, so liver disease matters in the health history.

**After:** Local anesthetics come in two chemical families, and the name tells you which. Amide-type drugs have an "i" before the "-caine" (lidocaine, articaine, mepivacaine, prilocaine, bupivacaine). Ester-type drugs do not (benzocaine, procaine). Most of them contain a 3° amine joined through a short chain to an aromatic ring, by either an amide or an ester link. (Prilocaine and articaine have a 2° amine; benzocaine has only an aromatic 1° amine.) The link decides how the drug is broken down. Esters are hydrolyzed quickly by esterases in plasma and release p-aminobenzoic acid (PABA), a known allergen. That is why ester anesthetics are now mostly limited to topical use. Amides are broken down more slowly, mainly by enzymes in the liver, so liver disease matters in the health history.

### 7.11 (page 597131): grade 19.8 → 6.3, longest sentence 47 → 18 words

**Before:** Run the same scan on every new neurotransmitter: (1) find each nitrogen and count its carbons (1°, 2°, 3°, or quaternary); (2) find each OH and decide whether it is on an aromatic ring (phenol) or a chain (alcohol); (3) find any C=O and ask what is attached (acid, ester, or amide).

**After:** Run the same three-step scan on every new neurotransmitter. (1) Find each nitrogen and count the carbons on it (1°, 2°, 3°, or quaternary). (2) Find each OH and decide whether it is on an aromatic ring (phenol) or on a chain (alcohol). (3) Find any C=O and ask what is attached to it (acid, ester, or amide).

### 8.1 (page 597134): grade 16.0 → 10.1, longest sentence 43 → 29 words

**Before:** Animals, including humans, cannot synthesize carbohydrates from carbon dioxide and water and are therefore dependent on the plant kingdom to provide these vital compounds. We use carbohydrates not only for food (about half of the calories in the average U.S. diet; Source: USDA Agricultural Research Service, What We Eat in America, NHANES 2017–2018) but also for clothing (cotton, linen, rayon), shelter (wood), fuel (wood), and paper (wood).

**After:** Animals, including humans, cannot make carbohydrates from carbon dioxide and water, so we depend on plants to provide them. We use carbohydrates for food: they supply about half of the calories in the average U.S. diet (Source: USDA Agricultural Research Service, What We Eat in America, NHANES 2017–2018). We also use them for clothing (cotton, linen, rayon), shelter (wood), fuel (wood), and paper (wood).

### 8.2 (page 597135): grade 18.8 → 7.9, longest sentence 42 → 19 words

**Before:** On exams you do not need optical rotation values: read D/L straight from the bottom-most chiral carbon of the Fischer projection, and count chiral carbons as "carbons with four different groups" (an open-chain aldose with n carbons has n − 2 of them).

**After:** On exams you do not need optical rotation values. Read D or L straight from the bottom-most chiral carbon of the Fischer projection. Count chiral carbons as "carbons with four different groups": an open-chain aldose with n carbons has n − 2 of them.

### 8.3 (page 597136): grade 17.9 → 13.5, longest sentence 51 → 33 words

**Before:** In 2023 the World Health Organization’s cancer agency (IARC) listed aspartame as “possibly carcinogenic to humans” on limited evidence, but the WHO–FAO expert committee on food additives (JECFA) kept its acceptable daily intake of 40 mg per kg of body weight (Source: World Health Organization, Aspartame Hazard and Risk Assessment Results Released, 2023). The sweeteners approved in the United States are considered safe for healthy people in moderate amounts.

**After:** In 2023 the World Health Organization’s cancer agency (IARC) listed aspartame as “possibly carcinogenic to humans” on limited evidence. But the WHO–FAO expert committee on food additives (JECFA) kept its acceptable daily intake of 40 mg per kg of body weight (Source: World Health Organization, Aspartame Hazard and Risk Assessment Results Released, 2023). The sweeteners approved in the United States are considered safe for healthy people in moderate amounts.

### 8.4 (page 597137): grade 17.8 → 9.5, longest sentence 47 → 25 words

**Before:** HbA1c (glycated hemoglobin) is open-chain chemistry inside a red blood cell: the small open-chain fraction of glucose has a free aldehyde, which reacts with an amine group of hemoglobin (the N-terminal valine of the β chain) and stays attached for the life of the cell, about 120 days. Higher average glucose means a larger glycated fraction, so HbA1c (normal below 5.7%; 5.7–6.4% is prediabetes; 6.5% or higher supports a diagnosis of diabetes; source: American Diabetes Association, Standards of Care in Diabetes—2026, Section 2) reports the average over two to three months, not today's value. Mutarotation keeps feeding that trace of aldehyde, which is why even a sugar that is 99.9% ring can still do aldehyde chemistry.

**After:** HbA1c (glycated hemoglobin) is open-chain chemistry inside a red blood cell. The small open-chain fraction of glucose has a free aldehyde. It reacts with an amine group of hemoglobin (the N-terminal valine of the β chain) and stays attached for the life of the cell, about 120 days. Higher average glucose means a larger glycated fraction, so HbA1c reports the average over two to three months, not today's value. Normal is below 5.7%, 5.7–6.4% is prediabetes, and 6.5% or higher supports a diagnosis of diabetes (source: American Diabetes Association, Standards of Care in Diabetes—2026, Section 2). Mutarotation keeps feeding that trace of aldehyde. That is why even a sugar that is 99.9% ring can still do aldehyde chemistry.

### 8.5 (page 597138): grade 16.8 → 8.5, longest sentence 41 → 22 words

**Before:** In lecture the chemistry of a monosaccharide is just the chemistry of its functional groups: hydroxyl groups explain every physical property, and the aldehyde and the terminal alcohol explain every reaction. Oxidation at C1, at C6, or at both gives three different sugar acids; reduction at C1 gives a sugar alcohol; and "reducing sugar" is a lab result you should be able to predict from one question: is there a free hemiacetal?

**After:** In lecture, the chemistry of a monosaccharide is just the chemistry of its functional groups. The hydroxyl groups explain every physical property, and the aldehyde and the terminal alcohol explain every reaction. Oxidation at C1, at C6, or at both gives three different sugar acids. Reduction at C1 gives a sugar alcohol. And "reducing sugar" is a lab result you should be able to predict by asking one question: is there a free hemiacetal?

### 8.5 (page 597138): grade 17.0 → 10.6, longest sentence 59 → 45 words

**Before:** Above the kidney's threshold (about 180 mg/dL) glucose spills into the urine (glucosuria). Dipsticks use glucose oxidase and detect only glucose; the older copper-reduction tablet test (Clinitest) reacts with any reducing sugar, which is why it was used to screen infants' urine for galactose (galactosemia). The liver attaches glucuronic acid (the alduronic acid of glucose) to bilirubin and to drugs such as acetaminophen to make them water soluble (glucuronidation); newborns do this slowly, one cause of neonatal jaundice. On a lab report, bilirubin that already carries glucuronic acid is called conjugated or direct bilirubin; almost all jaundice in a baby’s first days is unconjugated (indirect) bilirubin, because the newborn liver is short of the enzyme that attaches glucuronic acid (a glucuronosyltransferase) and the newborn’s red blood cells have a shorter life span, so more bilirubin is made.1 Two sugar alcohols are drugs: IV mannitol pulls water from tissue by osmosis (an osmotic diuretic); oral sorbitol holds water in the gut (an osmotic laxative).

**After:** Above the kidney's threshold (about 180 mg/dL), glucose spills into the urine (glucosuria). Dipsticks use glucose oxidase and detect only glucose. The older copper-reduction tablet test (Clinitest) reacts with any reducing sugar, which is why it was used to screen infants' urine for galactose (galactosemia). The liver attaches glucuronic acid (the alduronic acid of glucose) to bilirubin and to drugs such as acetaminophen to make them water soluble (glucuronidation). Newborns do this slowly, which is one cause of neonatal jaundice. On a lab report, bilirubin that already carries glucuronic acid is called conjugated or direct bilirubin. Almost all jaundice in a baby’s first days is unconjugated (indirect) bilirubin, for two reasons: the newborn liver is short of the enzyme that attaches glucuronic acid (a glucuronosyltransferase), and the newborn’s red blood cells have a shorter life span, so more bilirubin is made.1 Two sugar alcohols are drugs. IV mannitol pulls water from tissue by osmosis (an osmotic diuretic). Oral sorbitol holds water in the gut (an osmotic laxative).

### 8.7 (page 597140): grade 15.6 → 8.8, longest sentence 36 → 25 words

**Before:** Heparin, the IV anticoagulant, is a sulfated polysaccharide of uronic acids and amino sugars, too large and charged to be absorbed from the gut, which is why it is given by injection and never by mouth. Glycogen is the reason a fasting patient keeps a normal blood glucose for most of a day: the liver breaks glucose units off the many branch ends of its glycogen (Chapter 13 covers the enzymes).

**After:** Heparin, the IV anticoagulant, is a sulfated polysaccharide of uronic acids and amino sugars. It is too large and too charged to be absorbed from the gut, which is why it is given by injection and never by mouth. Glycogen is the reason a fasting patient keeps a normal blood glucose for most of a day. The liver breaks glucose units off the many branch ends of its glycogen (Chapter 13 covers the enzymes).

### 9.1 (page 597144): grade 16.3 → 9.4, longest sentence 45 → 25 words

**Before:** In lecture, lipids are the one family defined by a physical property, not a functional group: they dissolve in nonpolar solvents and not in water. The first sort is hydrolyzable (contains an ester or amide you can split with water) versus non-hydrolyzable; every hydrolyzable lipid is built from the fatty acids of this section, so the skills here (saturation, cis/trans, omega numbering, melting-point ranking) carry through the whole chapter.

**After:** In lecture, lipids are the one family defined by a physical property, not a functional group: they dissolve in nonpolar solvents and not in water. The first sort is hydrolyzable (contains an ester or amide you can split with water) versus non-hydrolyzable. Every hydrolyzable lipid is built from the fatty acids of this section. So the skills here (saturation, cis/trans, omega numbering, melting-point ranking) carry through the whole chapter.

### 9.1 (page 597144): grade 16.6 → 11.4, longest sentence 32 → 17 words

**Before:** The prostaglandins are among the most potent biological substances known. Slight structural differences give them highly distinct biological effects; however, all prostaglandins exhibit some ability to induce smooth muscle contraction, lower blood pressure, and contribute to the inflammatory response. Aspirin and other nonsteroidal anti-inflammatory agents, such as ibuprofen, obstruct the synthesis of prostaglandins by inhibiting cyclooxygenase, the enzyme needed for the initial step in the conversion of arachidonic acid to prostaglandins.

**After:** The prostaglandins are among the most potent biological substances known. Small differences in structure give them very different effects. Still, all prostaglandins can make smooth muscle contract, lower blood pressure, and add to the inflammatory response. Aspirin and other nonsteroidal anti-inflammatory drugs, such as ibuprofen, block prostaglandin synthesis. They inhibit cyclooxygenase, the enzyme for the first step in turning arachidonic acid into prostaglandins.

### 9.1 (page 597144): grade 17.5 → 9.0, longest sentence 32 → 19 words

**Before:** Waxes are tools of the trade: baseplate, bite-registration, and orthodontic relief waxes (paraffin hydrocarbons blended with beeswax esters) soften near mouth temperature, and lanolin lip balm protects patients' lips during long appointments.

**After:** Waxes are tools of the trade. Baseplate, bite-registration, and orthodontic relief waxes are paraffin hydrocarbons blended with beeswax esters, and they soften near mouth temperature. Lanolin lip balm protects patients' lips during long appointments.

### 9.3 (page 597146): grade 17.0 → 13.0, longest sentence 31 → 31 words

**Before:** One older test of fetal lung maturity measures the lecithin-to-sphingomyelin (L/S) ratio in the amniotic fluid; an L/S ratio of about 2 or more suggests the lungs are mature. Prevention and treatment include corticosteroids given to the mother before an expected preterm birth (to speed lung development), surfactant given into the baby's lungs, and breathing support such as a ventilator.

**After:** One older test of fetal lung maturity measures the lecithin-to-sphingomyelin (L/S) ratio in the amniotic fluid. An L/S ratio of about 2 or more suggests the lungs are mature. Prevention and treatment include corticosteroids given to the mother before an expected preterm birth (to speed lung development), surfactant given into the baby's lungs, and breathing support such as a ventilator.

### 9.6 (page 597149): grade 17.7 → 11.4, longest sentence 63 → 26 words

**Before:** The sex hormones are a class of steroid hormones secreted by the gonads (ovaries or testes), the placenta, and the adrenal glands. Testosterone and androstenedione are the primary male sex hormones, or androgens, controlling the primary sexual characteristics of males, or the development of the male genital organs and the continuous production of sperm. Androgens are also responsible for the development of secondary male characteristics, such as facial hair, deep voice, and muscle strength. Two kinds of sex hormones are of particular importance in females: progesterone, which prepares the uterus for pregnancy and prevents the further release of eggs from the ovaries during pregnancy, and the estrogens, which are mainly responsible for the development of female secondary sexual characteristics, such as breast development and increased deposition of fat tissue in the breasts, the buttocks, and the thighs. Both males and females produce androgens and estrogens, differing in the amounts of secreted hormones rather than in the presence or absence of one or the other.

**After:** The sex hormones are steroid hormones made by the gonads (ovaries or testes), the placenta, and the adrenal glands. Testosterone and androstenedione are the main male sex hormones, or androgens. They control the primary sexual characteristics of males: the development of the male genital organs and the continuous production of sperm. Androgens are also responsible for secondary male characteristics, such as facial hair, a deep voice, and muscle strength. Two kinds of sex hormones are especially important in females. Progesterone prepares the uterus for pregnancy and stops the ovaries from releasing more eggs during pregnancy. The estrogens are mainly responsible for female secondary sexual characteristics, such as breast development and more fat tissue in the breasts, the buttocks, and the thighs. Both males and females make androgens and estrogens; they differ in the amounts, not in having one kind and not the other.

### 10.1 (page 597154): grade 17.8 → 4.1, longest sentence 47 → 14 words

**Before:** (a) The carboxyl group is the C(=O)O− on the right; the amine group is the –NH3+ above the central carbon; the α-carbon is that central carbon, the one bonded to both; the R group is everything hanging off it to the left, –CH(OH)CH3.

**After:** (a) The carboxyl group is the C(=O)O− on the right. The amine group is the –NH3+ above the central carbon. The α-carbon is that central carbon, the one bonded to both. The R group is everything hanging off it to the left: –CH(OH)CH3.

### 10.2 (page 597155): grade 16.4 → 10.0, longest sentence 49 → 27 words

**Before:** Because charge depends on pH, a mixture of amino acids (or proteins) can be separated by placing it in a buffer of known pH on a gel between two electrodes. Anything with a net negative charge migrates toward the positive electrode, anything positive toward the negative electrode, and a molecule sitting at its pI does not move. At pH 6.0, for example, glutamate (net −) moves toward the positive electrode, lysine (net +) toward the negative electrode, and alanine (at its pI) stays put. Clinical labs use the same principle to separate hemoglobin variants such as sickle hemoglobin (HbS), which has lost two negative charges (one Glu → Val in each β chain) and therefore migrates more slowly toward the positive electrode than normal HbA, and to separate serum proteins into albumin and globulin fractions. A protein is also least soluble at its pI, because with no net charge the molecules no longer repel one another and clump; that is how casein is precipitated from milk in the lab by adding acid to pH 4.6 (see Section 10.3).

**After:** Because charge depends on pH, a mixture of amino acids (or proteins) can be separated on a gel in a buffer of known pH, between two electrodes. Anything with a net negative charge moves toward the positive electrode, and anything positive moves toward the negative electrode. A molecule sitting at its pI does not move. At pH 6.0, for example, glutamate (net −) moves toward the positive electrode, lysine (net +) moves toward the negative electrode, and alanine (at its pI) stays put. Clinical labs use the same idea to separate hemoglobin variants. Sickle hemoglobin (HbS) has lost two negative charges (one Glu → Val in each β chain), so it moves more slowly toward the positive electrode than normal HbA. Labs also separate serum proteins into albumin and globulin fractions this way. A protein is also least soluble at its pI: with no net charge, the molecules no longer repel one another, so they clump. That is how casein is precipitated from milk in the lab, by adding acid to pH 4.6 (see Section 10.3).

### 10.5 (page 597158): grade 16.6 → 9.3, longest sentence 56 → 31 words

**Before:** Most of what a hygienist touches is protein. Type I collagen is the main protein of gingival connective tissue, the periodontal ligament (the fibers anchoring the tooth to bone) and the organic matrix of dentin and cementum. Enamel is about 96% hydroxyapatite mineral with almost no protein left after it matures, which is why it cannot repair itself; dentin is about 70% mineral and 20% collagen by weight, so it is tougher but softer, and in periodontitis (inflammatory loss of the tooth's supporting tissues) bacterial and host enzymes hydrolyze the collagen of the ligament and gum. Saliva is a protein solution: mucins (glycoproteins) lubricate and coat the mucosa; salivary amylase starts starch digestion; lysozyme, an enzyme, hydrolyzes the polysaccharide of bacterial cell walls; lactoferrin binds iron that bacteria need; and statherin keeps saliva's calcium and phosphate from precipitating, so the fluid stays supersaturated and ready to remineralize enamel. Within minutes of a prophylaxis, these proteins adsorb to the enamel as the acquired pellicle, the film that plaque biofilm attaches to; it protects against acid, but tea and coffee stains bind to it, and whitening pastes are rated by how well they remove it. Chlorhexidine, a positively charged antiseptic, binds to the negatively charged proteins of the pellicle and mucosa and is released over hours, a property called substantivity. Finally, hair and nails get their toughness from keratin's many disulfide bonds; enamel has none, because its strength is mineral, not protein.

**After:** Most of what a hygienist touches is protein. Type I collagen is the main protein of gingival connective tissue, of the periodontal ligament (the fibers anchoring the tooth to bone), and of the organic matrix of dentin and cementum. Enamel is about 96% hydroxyapatite mineral, with almost no protein left after it matures, which is why it cannot repair itself. Dentin is about 70% mineral and 20% collagen by weight, so it is tougher but softer. In periodontitis (inflammatory loss of the tooth's supporting tissues), bacterial and host enzymes hydrolyze the collagen of the ligament and gum. Saliva is a protein solution. Mucins (glycoproteins) lubricate and coat the mucosa. Salivary amylase starts starch digestion. Lysozyme, an enzyme, hydrolyzes the polysaccharide of bacterial cell walls. Lactoferrin binds iron that bacteria need. Statherin keeps saliva's calcium and phosphate from precipitating, so the fluid stays supersaturated and ready to remineralize enamel. Within minutes of a prophylaxis, these proteins adsorb to the enamel as the acquired pellicle, the film that plaque biofilm attaches to. The pellicle protects against acid, but tea and coffee stains bind to it, and whitening pastes are rated by how well they remove it. Chlorhexidine, a positively charged antiseptic, binds to the negatively charged proteins of the pellicle and mucosa and is released over hours; this property is called substantivity. Finally, hair and nails get their toughness from the many disulfide bonds in keratin. Enamel has none, because its strength comes from mineral, not protein.

### 10.6 (page 597159): grade 15.8 → 9.4, longest sentence 41 → 20 words

**Before:** The peptide bond's rigidity limits the peptide backbone's possible orientations, affecting its secondary and tertiary structure. The \(\ce{N-H}\) groups can establish hydrogen bonds with the \(\ce{C=O}\) groups within the same chain or between the neighboring chains that play an essential role in determining the secondary and tertiary structures of proteins that are described in a later section.

**After:** The peptide bond is rigid, which limits the shapes the backbone can take and so affects secondary and tertiary structure. The \(\ce{N-H}\) groups can hydrogen bond with \(\ce{C=O}\) groups in the same chain or in a neighboring chain. These hydrogen bonds play a key role in the secondary and tertiary structures of proteins, described in later sections.

### 10.7 (page 597160): grade 17.7 → 9.5, longest sentence 40 → 26 words

**Before:** The triple helix is made of three collagen peptides which are left-handed helices that are placed together on a common axis and displaced (translated) along the axis, forming a right-handed triple helix, as shown in Figure \(\PageIndex{1}\) and Figure \(\PageIndex{5}\).

**After:** The triple helix is made of three collagen chains, and each chain is a left-handed helix. The three are wound together around a common axis, each shifted a little along it, to form a right-handed triple helix (Figure \(\PageIndex{1}\) and Figure \(\PageIndex{5}\)).

### 10.8 (page 597161): grade 16.1 → 8.2, longest sentence 35 → 24 words

**Before:** The secondary structure of proteins represents the folding of portions of the polypeptide held primarily by hydrogen bonding between \(\ce{C=O}\) and \(\ce{N-H}\) groups of the polymer backbone. The overall protein chain also folds in a configuration that causes more stabilizing interaction primarily between the groups on the side chains (\(\ce{-R}\)) and between side chain groups and the groups on the polymer backbone.

**After:** Secondary structure is the folding of parts of the polypeptide, held mainly by hydrogen bonds between the \(\ce{C=O}\) and \(\ce{N-H}\) groups of the backbone. The whole chain also folds further, in a way that adds more stabilizing interactions. These are mainly between side-chain groups (\(\ce{-R}\)), and between side-chain groups and backbone groups.

### 10.8 (page 597161): grade 16.1 → 9.1, longest sentence 34 → 17 words

**Before:** The three-dimensional arrangement of all the atoms of a single polypeptide chain in space, held together by stabilizing interactions between the side chain and the backbone groups, is called the tertiary structure of proteins.

**After:** The tertiary structure of proteins is the three-dimensional arrangement of all the atoms of one polypeptide chain. It is held together by stabilizing interactions between the side chains and the backbone groups.

### 10.9 (page 597162): grade 18.1 → 6.9, longest sentence 58 → 26 words

**Before:** Hemoglobin is the classic case: two α subunits (141 residues each) and two β subunits (146 residues each), each cradling a heme group whose Fe2+ binds one O2 and carries it through the blood. Carbon monoxide is poisonous because it binds that same Fe2+ more than 200 times more tightly than O2 does (Source: ATSDR, Toxicological Profile for Carbon Monoxide, ch. 2), so a small amount of CO takes a large share of the oxygen-carrying sites out of service; the patient looks pink and the pulse oximeter can read normal while the tissues starve.

**After:** Hemoglobin is the classic case. It has two α subunits (141 residues each) and two β subunits (146 residues each). Each subunit cradles a heme group whose Fe2+ binds one O2 and carries it through the blood. Carbon monoxide is poisonous because it binds that same Fe2+ more than 200 times more tightly than O2 does (Source: ATSDR, Toxicological Profile for Carbon Monoxide, ch. 2). So a small amount of CO takes a large share of the oxygen-carrying sites out of service. The patient looks pink, and the pulse oximeter can read normal, while the tissues starve.

### 10.10 (page 597163): grade 18.1 → 10.8, longest sentence 30 → 23 words

**Before:** Loss of the secondary, tertiary, and quaternary structures of proteins by a physical process or a chemical agent while maintaining the primary structure almost intact is called denaturation of proteins.

**After:** Denaturation of proteins is the loss of a protein’s secondary, tertiary, and quaternary structure, caused by a physical process or a chemical agent. The primary structure stays almost intact.

### 11.3 (page 597168): grade 15.7 → 11.3, longest sentence 48 → 32 words

**Before:** When the concentration of the enzyme is significantly lower than the concentration of the substrate (as when the number of taxis is far lower than the number of waiting passengers), the rate of an enzyme-catalyzed reaction is directly dependent on the enzyme concentration (part (b) of Figure \(\PageIndex{1}\)). This is true for any catalyst; the reaction rate increases as the concentration of the catalyst is increased.

**After:** When there is much less enzyme than substrate (like far fewer taxis than waiting passengers), the rate of an enzyme-catalyzed reaction depends directly on the enzyme concentration (part (b) of Figure \(\PageIndex{1}\)). This is true for any catalyst: the reaction rate increases as the concentration of the catalyst increases.

### 12.3 (page 597177): grade 17.0 → 5.8, longest sentence 68 → 20 words

**Before:** Four things must be remembered in answering this question: (1) the DNA strand and the RNA strand being synthesized are antiparallel; (2) RNA is synthesized in a 5′ to 3′ direction, so transcription begins at the 3′ end of the template strand; (3) ribonucleotides are used in place of deoxyribonucleotides; and (4) thymine (T) base pairs with adenine (A), A base pairs with uracil (U; in RNA), and cytosine (C) base pairs with guanine (G). The sequence is determined to be 3′‑AGGUACUCAACU‑5′ (can also be written as 5′‑UCAACUCAUGGA‑3′).

**After:** Remember four things when you answer this question. (1) The DNA strand and the RNA strand being made are antiparallel. (2) RNA is made in the 5′ to 3′ direction, so transcription begins at the 3′ end of the template strand. (3) Ribonucleotides are used instead of deoxyribonucleotides. (4) Thymine (T) pairs with adenine (A), A pairs with uracil (U; in RNA), and cytosine (C) pairs with guanine (G). The sequence is 3′‑AGGUACUCAACU‑5′ (it can also be written as 5′‑UCAACUCAUGGA‑3′).

### 12.5 (page 597183): grade 17.5 → 9.9, longest sentence 39 → 24 words

**Before:** Transcription itself is regulated: a cell makes a given mRNA only when it needs the protein, slowing it by repression when the end product is plentiful and switching it on by enzyme induction when a reactant is abundant (Section 11.7).

**After:** Transcription itself is regulated: a cell makes a given mRNA only when it needs the protein. It slows transcription by repression when the end product is plentiful, and switches it on by enzyme induction when a reactant is abundant (Section 11.7).

### 12.5 (page 597183): grade 17.4 → 8.2, longest sentence 51 → 23 words

**Before:** Two RNA viruses matter in the operatory: influenza and SARS-CoV-2 spread in the aerosols that ultrasonic scalers produce, which is the reason for high-volume evacuation, pre-procedural rinses, and the annual flu vaccine for clinicians. A saliva sample can be tested for these viruses because it carries their RNA; the laboratory first copies that RNA into DNA with reverse transcriptase and then amplifies the DNA by the polymerase chain reaction (PCR; see Section 12.9). Saliva also contains nucleases, hydrolases that break down the RNA of viruses and of shed cells, which is part of the mouth's defense and part of why a saliva sample must be stabilized quickly. Finally, some antibiotics used in periodontal care work by binding bacterial ribosomes, which differ enough from human ribosomes in their rRNA that bacterial protein synthesis stops while the patient's own continues; the selectivity comes from a difference in the machine, not in the genetic code, which is the same in both.

**After:** Two RNA viruses matter in the operatory: influenza and SARS-CoV-2. Both spread in the aerosols that ultrasonic scalers produce. That is the reason for high-volume evacuation, pre-procedural rinses, and the annual flu vaccine for clinicians. A saliva sample can be tested for these viruses because it carries their RNA. The laboratory first copies that RNA into DNA with reverse transcriptase, then amplifies the DNA by the polymerase chain reaction (PCR; see Section 12.9). Saliva also contains nucleases, hydrolases that break down the RNA of viruses and of shed cells. They are part of the mouth's defense, and part of why a saliva sample must be stabilized quickly. Finally, some antibiotics used in periodontal care work by binding bacterial ribosomes. Bacterial ribosomes differ enough from human ribosomes in their rRNA that bacterial protein synthesis stops while the patient's own continues. The selectivity comes from a difference in the machine, not in the genetic code, which is the same in both.

### 12.5 (page 597183): grade 15.7 → 10.3, longest sentence 73 → 42 words

**Before:** An mRNA vaccine is this section in a vial. The active ingredient is a synthetic mRNA with a reading frame for one viral protein (the SARS-CoV-2 spike), packaged in lipid nanoparticles, tiny spheres of phospholipid and cholesterol (Chapter 9) that fuse with a cell membrane and deliver the message to the cytoplasm. Ribosomes translate it for a few days, the immune system learns the protein, and the mRNA is hydrolyzed within days. It stays in the cytoplasm and never enters the nucleus, where our DNA is kept; it is not converted into DNA or added to our genes. mRNA vaccines are shipped and stored cold, some frozen, because of the chemistry of the 2′-OH: RNA slowly breaks itself apart in water, and nucleases, the hydrolases that digest RNA, are on every surface, so the storage temperatures and use-by times on the label must be followed. Influenza and SARS-CoV-2 are RNA viruses that mutate quickly, which is why the flu vaccine is updated every year; HIV is a retrovirus whose reverse transcriptase, also without proofreading, generates drug-resistant variants unless several drugs are given together.

**After:** An mRNA vaccine is this section in a vial. The active ingredient is a synthetic mRNA with a reading frame for one viral protein (the SARS-CoV-2 spike), packaged in lipid nanoparticles, tiny spheres of phospholipid and cholesterol (Chapter 9) that fuse with a cell membrane and deliver the message to the cytoplasm. Ribosomes translate it for a few days, the immune system learns the protein, and the mRNA is hydrolyzed within days. It stays in the cytoplasm and never enters the nucleus, where our DNA is kept; it is not converted into DNA or added to our genes. mRNA vaccines are shipped and stored cold, some frozen, for two reasons. Because of its 2′-OH, RNA slowly breaks itself apart in water. And nucleases, the hydrolases that digest RNA, are on every surface. So the storage temperatures and use-by times on the label must be followed. Influenza and SARS-CoV-2 are RNA viruses that mutate quickly, which is why the flu vaccine is updated every year; HIV is a retrovirus whose reverse transcriptase, also without proofreading, generates drug-resistant variants unless several drugs are given together.

### 12.7 (page 597180): grade 16.6 → 8.4, longest sentence 36 → 19 words

**Before:** Two inherited conditions you will see on radiographs are mutations in the genes for tooth matrix proteins: amelogenesis imperfecta (defective enamel proteins; thin, pitted, discolored enamel) and dentinogenesis imperfecta (defective dentin protein; opalescent teeth). Both are examples of a change in primary structure (Chapter 10) that traces back to a change in a gene, and both are diagnosed from the family history and the radiograph rather than from a blood test.

**After:** Two inherited conditions you will see on radiographs come from mutations in the genes for tooth matrix proteins. In amelogenesis imperfecta, the enamel proteins are defective, and the enamel is thin, pitted, and discolored. In dentinogenesis imperfecta, a dentin protein is defective, and the teeth look opalescent. Both are examples of a change in primary structure (Chapter 10) that traces back to a change in a gene. Both are diagnosed from the family history and the radiograph rather than from a blood test.

### 12.7 (page 597180): grade 16.1 → 12.8, longest sentence 30 → 25 words

**Before:** Ionizing radiation (X-rays, gamma rays, radioactive particles) breaks the backbone directly or makes reactive radicals from water that attack the bases. Dental radiographs use ionizing radiation, which is why you follow ALARA (as low as reasonably achievable): digital sensors, collimation, thyroid collars, and radiographs only when they change the treatment plan.

**After:** Ionizing radiation (X-rays, gamma rays, radioactive particles) breaks the backbone directly or makes reactive radicals from water that attack the bases. Dental radiographs use ionizing radiation. That is why you follow ALARA (as low as reasonably achievable): digital sensors, collimation, thyroid collars, and radiographs only when they change the treatment plan.

### 12.7 (page 597180): grade 15.7 → 12.8, longest sentence 47 → 32 words

**Before:** Common types of mutations include substitution (a different nucleotide is substituted), insertion (the addition of a new nucleotide), and deletion (the loss of a nucleotide). Some books call all three “point mutations” because only one nucleotide changes. In this course the terms are narrower: a point mutation means one base replaced by another (a substitution), an insertion mutation adds a base, and a deletion mutation removes one (Figure \(\PageIndex{1}\)). Because an insertion or deletion results in a frame-shift that changes the reading of subsequent codons and, therefore, alters the entire amino acid sequence that follows the mutation, insertions and deletions are usually more harmful than a substitution in which only a single amino acid is altered.

**After:** Common types of mutations include substitution (a different nucleotide is substituted), insertion (the addition of a new nucleotide), and deletion (the loss of a nucleotide). Some books call all three “point mutations” because only one nucleotide changes. In this course the terms are narrower: a point mutation means one base replaced by another (a substitution), an insertion mutation adds a base, and a deletion mutation removes one (Figure \(\PageIndex{1}\)). An insertion or a deletion causes a frame-shift: it changes how every later codon is read, so the whole amino acid sequence after the mutation changes. That is why insertions and deletions are usually more harmful than a substitution, which changes only a single amino acid.

### 12.8 (page 597181): grade 18.2 → 11.1, longest sentence 41 → 29 words

**Before:** Be able to name the three groups of viruses with one example each (DNA virus: herpes or HPV; RNA virus: influenza or SARS-CoV-2; retrovirus: HIV) and to explain why a retrovirus needs reverse transcriptase and an ordinary RNA virus does not.

**After:** Be able to name the three groups of viruses, with one example each: a DNA virus (herpes or HPV), an RNA virus (influenza or SARS-CoV-2), and a retrovirus (HIV). Also be able to explain why a retrovirus needs reverse transcriptase and an ordinary RNA virus does not.

### 12.8 (page 597181): grade 18.1 → 9.1, longest sentence 58 → 23 words

**Before:** Viruses are part of every day in the operatory. Human papillomavirus type 16 is a DNA virus whose proteins disable two of the cell's growth-control proteins, and HPV is now linked to about 60% to 70% of oropharyngeal cancers (base of tongue, tonsils) (Source: CDC, Basic Information about HPV and Cancer); oral cancer screening at each recall visit and the HPV vaccine, a recombinant viral coat protein, are the defenses. Hepatitis B is a bloodborne DNA virus that stays infectious on surfaces for at least 7 days (Source: CDC, Clinical Overview of Hepatitis B), so clinicians are vaccinated (again a recombinant protein made in yeast) and follow standard precautions. Herpes simplex virus 1 hides in the trigeminal nerve and reactivates as herpes labialis (cold sores); during an active lesion elective treatment is deferred because the virus spreads by contact and aerosol, and antiviral nucleoside look-alikes, which the viral DNA polymerase builds into DNA and which then stop chain growth, shorten outbreaks. Saliva carries DNA from shed epithelial cells and microbes, and viral genetic material, so a saliva sample serves PCR tests for oral HPV (a DNA virus) or SARS-CoV-2 (an RNA virus, detected after reverse transcriptase copies its RNA into DNA: RT-PCR) (Section 12.9).

**After:** Viruses are part of every day in the operatory. Human papillomavirus type 16 is a DNA virus whose proteins disable two of the cell's growth-control proteins. HPV is now linked to about 60% to 70% of oropharyngeal cancers (base of tongue, tonsils) (Source: CDC, Basic Information about HPV and Cancer). The defenses are oral cancer screening at each recall visit and the HPV vaccine, which is a recombinant viral coat protein. Hepatitis B is a bloodborne DNA virus that stays infectious on surfaces for at least 7 days (Source: CDC, Clinical Overview of Hepatitis B). So clinicians are vaccinated (again with a recombinant protein made in yeast) and follow standard precautions. Herpes simplex virus 1 hides in the trigeminal nerve and reactivates as herpes labialis (cold sores). During an active lesion, elective treatment is put off, because the virus spreads by contact and aerosol. Antiviral nucleoside look-alikes shorten outbreaks: the viral DNA polymerase builds them into DNA, and then chain growth stops. Saliva carries DNA from shed epithelial cells and microbes, and also viral genetic material. So a saliva sample can be used for PCR tests for oral HPV (a DNA virus) or SARS-CoV-2 (an RNA virus). For the RNA virus, reverse transcriptase first copies its RNA into DNA: RT-PCR (Section 12.9).

### 12.8 (page 597181): grade 16.3 → 11.0, longest sentence 43 → 22 words

**Before:** HIV can become resistant to any single drug, so people with HIV take a combination of drugs that block different viral enzymes, today usually an integrase inhibitor plus reverse transcriptase inhibitors, often combined in one pill a day. With steady treatment the amount of virus in the blood can fall so low that standard tests cannot detect it, and a person whose virus stays undetectable cannot pass HIV to sexual partners (U=U, “undetectable = untransmittable”) (Source: CDC, HIV Treatment as Prevention). People without HIV who are at risk can take some of the same drugs as PrEP (pre-exposure prophylaxis) to prevent infection.

**After:** HIV can become resistant to any single drug, so people with HIV take a combination of drugs that block different viral enzymes. Today that is usually an integrase inhibitor plus reverse transcriptase inhibitors, often combined in one pill a day. With steady treatment the amount of virus in the blood can fall so low that standard tests cannot detect it. A person whose virus stays undetectable cannot pass HIV to sexual partners (U=U, “undetectable = untransmittable”) (Source: CDC, HIV Treatment as Prevention). People without HIV who are at risk can take some of the same drugs as PrEP (pre-exposure prophylaxis) to prevent infection.

### 12.9 (page 597182): grade 17.2 → 8.5, longest sentence 57 → 25 words

**Before:** Genetic testing. PCR and DNA sequencing of a blood or saliva sample can identify carriers of sickle cell trait, cystic fibrosis, and many other conditions (Section 12.7), screen for the BRCA1 and BRCA2 variants linked to breast cancer, and show which patients will metabolize a drug slowly or quickly (pharmacogenomics), so a dose can be adjusted before the first tablet. A PCR test for a viral gene is also how a swab is read for SARS-CoV-2 or influenza: these viruses have RNA genomes, so the viral RNA is first copied into DNA by reverse transcriptase (RT-PCR); if the virus's sequence is present, the primers find it and the DNA doubles every cycle until the signal is detectable.

**After:** Genetic testing. PCR and DNA sequencing of a blood or saliva sample can identify carriers of sickle cell trait, cystic fibrosis, and many other conditions (Section 12.7). They can screen for the BRCA1 and BRCA2 variants linked to breast cancer. They can also show which patients will break down a drug slowly or quickly (pharmacogenomics), so a dose can be adjusted before the first tablet. A PCR test for a viral gene is also how a swab is read for SARS-CoV-2 or influenza. These viruses have RNA genomes, so reverse transcriptase first copies the viral RNA into DNA (RT-PCR). If the virus's sequence is present, the primers find it, and the DNA doubles every cycle until the signal can be detected.

### 12.9 (page 597182): grade 16.2 → 9.4, longest sentence 55 → 27 words

**Before:** The polymerase chain reaction (PCR) uses a heat-stable DNA polymerase to copy a chosen stretch of DNA over and over: heat separates the strands (breaking the hydrogen bonds, Section 12.2), cooling lets short primers pair with them, and the polymerase extends the primers 5′→3′; each cycle doubles the DNA, so thirty cycles give about a billion copies. PCR is behind forensic DNA profiling, many genetic tests, and the laboratory tests that detect viral genes.

**After:** The polymerase chain reaction (PCR) uses a heat-stable DNA polymerase to copy a chosen stretch of DNA over and over. Each cycle has three steps: heat separates the strands (breaking the hydrogen bonds, Section 12.2), cooling lets short primers pair with them, and the polymerase extends the primers 5′→3′. Each cycle doubles the DNA, so thirty cycles give about a billion copies. PCR is behind forensic DNA profiling, many genetic tests, and the laboratory tests that detect viral genes.

### 13.1 (page 597188): grade 18.0 → 5.3, longest sentence 40 → 20 words

**Before:** Stage 3ii: It is electron transport where coenzymes \(\ce{NADH}\) and \(\ce{FADH2}\) are oxidized back to their oxidized forms \(\ce{NAD^+}\) and \(\ce{FAD}\) at the expense of reduction of oxygen (\(\ce{O2}\)) into water (\(\ce{H2O}\)) via electron transport process with release of energy.

**After:** Stage 3ii: electron transport. The coenzymes \(\ce{NADH}\) and \(\ce{FADH2}\) are oxidized back to \(\ce{NAD^+}\) and \(\ce{FAD}\), and oxygen (\(\ce{O2}\)) is reduced to water (\(\ce{H2O}\)). This process releases energy.

### 13.6 (page 597194): grade 17.6 → 6.9, longest sentence 42 → 19 words

**Before:** In muscle and adipose tissue, which lack fructokinase, hexokinase can phosphorylate fructose to fructose-6-phosphate directly, entering at step 3 under normal control; but hexokinase much prefers glucose, so this route carries little traffic. In hereditary fructose intolerance, aldolase B is missing, fructose-1-phosphate accumulates after any fructose or sucrose intake and ties up the liver’s phosphate and ATP, causing hypoglycemia, vomiting, and liver damage; management is dietary, keeping fructose and sucrose out of the diet.

**After:** Muscle and adipose tissue lack fructokinase. There, hexokinase can phosphorylate fructose directly to fructose-6-phosphate, which enters glycolysis at step 3 under normal control. But hexokinase much prefers glucose, so this route carries little traffic. In hereditary fructose intolerance, aldolase B is missing. After any fructose or sucrose is eaten, fructose-1-phosphate builds up and ties up the liver’s phosphate and ATP. The result is hypoglycemia, vomiting, and liver damage. Management is dietary: keeping fructose and sucrose out of the diet.

### 13.7 (page 597196): grade 16.3 → 9.1, longest sentence 49 → 31 words

**Before:** A patient who has been NPO (nothing by mouth) since midnight, a marathon runner at mile 20, and a child with a glycogen storage disease are all living on the same chemistry: how fast the body can tuck glucose away as glycogen and how fast it can get it back. This section follows one glucose unit into the glycogen granule and out again, and shows you which enzymes, nucleotides, and hormones decide the direction of traffic.

**After:** A patient who has been NPO (nothing by mouth) since midnight, a marathon runner at mile 20, and a child with a glycogen storage disease are all living on the same chemistry. It comes down to how fast the body can tuck glucose away as glycogen and how fast it can get it back. This section follows one glucose unit into the glycogen granule and out again. It shows you which enzymes, nucleotides, and hormones decide the direction of traffic.

### 13.8 (page 597197): grade 17.7 → 10.8, longest sentence 37 → 22 words

**Before:** The Cori cycle (muscle lactate → liver glucose → muscle) costs the body 4 ATP per turn and shifts the energy burden to the liver; the glucose–alanine cycle does the same with alanine and carries nitrogen to the liver.

**After:** The Cori cycle (muscle lactate → liver glucose → muscle) costs the body 4 ATP per turn and shifts the energy burden to the liver. The glucose–alanine cycle does the same with alanine, and it also carries nitrogen to the liver.

### 13.8 (page 597197): grade 16.2 → 6.9, longest sentence 30 → 15 words

**Before:** Reciprocal regulation: AMP and fructose 2,6-bisphosphate favor glycolysis (activate PFK-1, inhibit F1,6BPase); citrate and ATP favor gluconeogenesis; acetyl-CoA activates pyruvate carboxylase; insulin favors glycolysis and glucagon/cortisol favor gluconeogenesis.

**After:** Reciprocal regulation: AMP and fructose 2,6-bisphosphate favor glycolysis (they activate PFK-1 and inhibit F1,6BPase). Citrate and ATP favor gluconeogenesis. Acetyl-CoA activates pyruvate carboxylase. Insulin favors glycolysis, and glucagon and cortisol favor gluconeogenesis.

### 13.8 (page 597197): grade 15.9 → 11.8, longest sentence 43 → 34 words

**Before:** Alcohol-related hypoglycemia (Example 2) is why an intoxicated, unresponsive patient gets a fingerstick glucose at once. Metformin, a common oral drug for type 2 diabetes, lowers blood glucose mainly by reducing hepatic gluconeogenesis; because the liver then clears less lactate, a rare but serious adverse effect is lactic acidosis. Stress hormones push the pathway the other way: cortisol and glucagon raise gluconeogenesis during trauma, surgery, or infection, producing stress hyperglycemia even in patients without diabetes, and corticosteroid drugs (cortisol look-alikes) do the same, which is why glucose is monitored during steroid therapy. Cortisol also breaks down muscle protein to supply alanine and glutamine, so a patient in prolonged critical illness loses muscle and is in negative nitrogen balance (excreting more nitrogen than is taken in; Chapter 15). In sepsis, poorly perfused tissues make lactate faster than the liver can run the Cori cycle; a rising serum lactate signals that mismatch, and falling lactate ("lactate clearance") is a sign that treatment is working. Finally, neonatal hypoglycemia is common in the first hours of life because a newborn's glycogen store is small and the gluconeogenic enzymes, especially PEP carboxykinase, are still being switched on.

**After:** Alcohol-related hypoglycemia (Example 2) is why an intoxicated, unresponsive patient gets a fingerstick glucose at once. Metformin, a common oral drug for type 2 diabetes, lowers blood glucose mainly by reducing hepatic gluconeogenesis. Because the liver then clears less lactate, a rare but serious adverse effect is lactic acidosis. Stress hormones push the pathway the other way: cortisol and glucagon raise gluconeogenesis during trauma, surgery, or infection, producing stress hyperglycemia even in patients without diabetes. Corticosteroid drugs (cortisol look-alikes) do the same, which is why glucose is monitored during steroid therapy. Cortisol also breaks down muscle protein to supply alanine and glutamine, so a patient in prolonged critical illness loses muscle and is in negative nitrogen balance (excreting more nitrogen than is taken in; Chapter 15). In sepsis, poorly perfused tissues make lactate faster than the liver can run the Cori cycle. A rising serum lactate signals that mismatch, and falling lactate ("lactate clearance") is a sign that treatment is working. Finally, neonatal hypoglycemia is common in the first hours of life, for two reasons: a newborn's glycogen store is small, and the gluconeogenic enzymes, especially PEP carboxykinase, are still being switched on.

### 13.9 (page 597195): grade 16.1 → 7.8, longest sentence 32 → 18 words

**Before:** Hormones act through regulatory enzymes: PFK-1 and pyruvate kinase (allosteric; ATP, citrate, AMP, fructose-1,6-bisphosphate), and phosphorylation that turns glycogen phosphorylase on and glycogen synthase off (glucagon, epinephrine) or the reverse (insulin).

**After:** Hormones act through regulatory enzymes. PFK-1 and pyruvate kinase are controlled allosterically (ATP, citrate, AMP, fructose-1,6-bisphosphate). Glucagon and epinephrine trigger phosphorylation, which turns glycogen phosphorylase on and glycogen synthase off; insulin does the reverse.

### 14.4 (page 597203): grade 18.2 → 7.6, longest sentence 43 → 28 words

**Before:** The section above adds oligomycin (which blocks the H+ channel of ATP synthase) and very high doses of aspirin (salicylate, which acts as an uncoupler); you need only the pattern: blocker → oxygen use falls, uncoupler → oxygen use rises, and ATP falls either way.

**After:** The section above adds two more examples: oligomycin, which blocks the H+ channel of ATP synthase, and very high doses of aspirin (salicylate), which acts as an uncoupler. You need only the pattern. With a blocker, oxygen use falls; with an uncoupler, oxygen use rises; ATP falls either way.

### 14.5 (page 597204): grade 18.3 → 9.7, longest sentence 47 → 30 words

**Before:** When a patient in shock has a lactate of 6 mmol/L, or when a tooth's pulp dies after its blood supply is cut, what has really gone wrong is arithmetic: the cell needs more ATP than it can make without oxygen. This section does the accounting for one glucose molecule, from the first phosphorylation in the cytosol to the last water molecule formed at Complex IV, so that you can see exactly how big the difference between aerobic and anaerobic metabolism is and where every ATP comes from.

**After:** When a patient in shock has a lactate of 6 mmol/L, or when a tooth's pulp dies after its blood supply is cut, what has really gone wrong is arithmetic. The cell needs more ATP than it can make without oxygen. This section does the accounting for one glucose molecule, from the first phosphorylation in the cytosol to the last water molecule formed at Complex IV. You will see exactly how big the difference between aerobic and anaerobic metabolism is, and where every ATP comes from.

### 15.2 (page 597212): grade 16.3 → 11.4, longest sentence 31 → 17 words

**Before:** After a meal, lipoprotein lipase (a hydrolase, increased by insulin) releases fatty acids from chylomicrons and VLDL; adipocytes re-esterify them with glycerol 3-phosphate made from glucose, because they lack glycerol kinase.

**After:** After a meal, lipoprotein lipase (a hydrolase, increased by insulin) releases fatty acids from chylomicrons and VLDL. Adipocytes re-esterify them with glycerol 3-phosphate made from glucose, because adipocytes lack glycerol kinase.

### 15.2 (page 597212): grade 16.7 → 7.7, longest sentence 66 → 28 words

**Before:** The epinephrine in a local anesthetic cartridge is there to constrict blood vessels, but it is the same hormone that raises cAMP in fat cells, so a nervous patient's own adrenaline, plus the cartridge, produces a small, brief burst of lipolysis and a rise in blood glucose; this is negligible for most patients but one more reason to minimize epinephrine in a poorly controlled diabetic patient. Chronic stress raises cortisol, which keeps lipolysis and protein breakdown running and, over time, impairs healing of periodontal tissues. And a patient who reports losing weight without trying, especially with a fruity breath odor or dry mouth (xerostomia), may be showing the unopposed lipolysis of undiagnosed diabetes; a referral for a blood glucose test is appropriate.

**After:** The epinephrine in a local anesthetic cartridge is there to constrict blood vessels. But it is the same hormone that raises cAMP in fat cells. So a nervous patient's own adrenaline, plus the cartridge, causes a small, brief burst of lipolysis and a rise in blood glucose. This is negligible for most patients, but it is one more reason to keep epinephrine to a minimum in a patient whose diabetes is poorly controlled. Chronic stress raises cortisol, which keeps lipolysis and protein breakdown running and, over time, slows healing of periodontal tissues. Finally, a patient who reports losing weight without trying, especially with a fruity breath odor or dry mouth (xerostomia), may be showing the unopposed lipolysis of undiagnosed diabetes. A referral for a blood glucose test is appropriate.

### 15.10 (page 597210): grade 16.3 → 12.4, longest sentence 35 → 27 words

**Before:** Degradation of amino acids has two sets of catabolic pathways: one that deals with the processing of \(\ce{N}\) and the other that deals with the processing of the remaining \(\ce{C}\) skeleton of the amino acids.

**After:** Amino acids are broken down by two sets of pathways: one handles the \(\ce{N}\), and the other handles the rest of the amino acid, its \(\ce{C}\) skeleton.
