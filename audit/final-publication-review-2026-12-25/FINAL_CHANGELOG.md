# Final Change Log

*Audit date: December 25, 2026. Branch: `audit/2026-12-25-final-publication`. The correction batch (GU) was published to LibreTexts and GitHub on December 25, 2026, with the author's approval.*

Every line describes the problem that was corrected. The new wording is in the "Actual correction" column of `MASTER_AUDIT_LOG.csv` and in `corrections/`.

## Where the changes are

| Part | Files |
|---|---|
| Page text | 185 pages in `corrections/pages/`. Saved to LibreTexts on December 25, 2026. Fingerprints are in `tools/release_2026-12-25e.json` |
| Question bank | 16 files in `bank/`, 125 questions |
| Widget | `js/fbx.js` (spoken descriptions, cycle labels) and `js/engine.js` (combustion no longer offers "Oxidation" as a wrong choice) |
| Figure | `figures/batchFL/met-ser-asp.svg` (aspartate side chain) |
| Repository text | `LICENSE.md`, `README.md`, `figures/CREDITS.md`, `sections/reactions/roadmap_table.html` (7 missing reactions) |
| New check | `tools/check-fbx-a11y-stem.js` |
| Page summaries | 85 of 170 needed new text. Published in batch GV |

## Batch GV (published December 25, 2026, "Publish the batches")

The author reviewed three draft batches item by item and approved all of them (see `DECISIONS_MADE.md`). Old and new text side by side: `drafts/REVIEW-BATCH-1.html`, `-2.html` and `-3.html`. Fingerprints: `tools/release_2026-12-25f.json`.

| Part | What changed |
|---|---|
| Page text | 128 pages: wrong facts, health notes, sources, objectives in 103 sections, 8 practice boxes. Every page was read back. 126 match exactly; pages 597081 and 597119 differ only in how LibreTexts spells symbol codes in picture descriptions |
| Section 7.10 | Rewritten in new words. The page license is now CC BY 4.0 |
| Page summaries | 85 replaced, and seen on the chapter pages by a signed-out reader |
| Figures | 24 drawings in `figures/batchGV/` |
| Question bank | 20 questions in 9 files, and 3 print practice links |

`pages/live/` was first brought up to date with the public site (31 stale copies), in commit fece02b.

## Batch GW (published December 25, 2026, "Publish batch 4")

The author reviewed 311 changes and approved all of them. Old and new text side by side: `drafts/REVIEW-BATCH-4.html`. Fingerprints: `tools/release_2026-12-25g.json`.

| Part | What changed |
|---|---|
| Page text | 123 pages: 240 smaller findings, 17 new practice problems, the award sentence. Every page was read back. 116 match exactly. On 7 pages LibreTexts stored the same text with its own markup |
| Heading test | 12 Chapter 1 pages. LibreTexts keeps the heading code, and the look does not change. Pages 1, 1.3, 1.6 and 1.9 were saved last (`tools/release_2026-12-25h.json`) |
| Glossary | 12 new entries, section numbers and other names. 18 key term tags moved or added |
| Question bank | 88 questions in 11 files, all answered right on the live site, and 2 print practice links |
| Widget | `js/fbx.js` (lettered rings are described by ring order) and `anim.html` (main area and heading) |

## By chapter

### Front matter (5 fixes)

- Moderate, Front Matter: About This Book: "nothing is graded or tracked" contradicts How to Use This Book, which says Try It answers are counted anonymously for the author. (front-a-F008)
- Minor: editorial 4.

### Chapter 1 (102 fixes)

- Major, 1.8: About 30% of the adapted prose in this section is word-for-word OpenStax Chemistry 2e, Section 10.1, but the source note credits the text only to Ball, Hill and Scott. (back-b-F002)
- Major, 1.4: The caption credits this figure to Ball, Hill and Scott, CC BY-NC-SA 3.0. (ch01-a-F024)
- Major, 1.4: Same problem as Figure 1.4.3: credited to Ball, Hill and Scott, but it is OpenStax Chemistry 2e Figure 7.8. (ch01-a-F025)
- Major, 1.9: The alt text of the question picture gives away the answer. (ch01-d-F027)
- Moderate, 1.3: About a fifth of the adapted text is word-for-word OpenStax Chemistry 2e, Section 7.3, credited only to Ball, Hill and Scott. (back-b-F006)
- Moderate, 1.1: The solution to part (b) and its HBr figure sit outside the Solution button and outside the example box. (ch01-a-F003)
- Moderate, 1.1: The shortcut says more bonds or fewer lone pairs means positive, and fewer bonds or more lone pairs means negative. (ch01-a-F008)
- Moderate, 1.4: The photograph is credited only to the Ball, Hill and Scott textbook. (ch01-a-F027)
- Moderate, 1.4: The alt text describes the trend but gives none of the values. (ch01-a-F029)
- Moderate, 1.5: The text says small molecules with dipole-dipole forces are generally water soluble. (ch01-b-F001)
- Moderate, 1.5: The sentence gives the same four-carbon solubility limit for O–H and N–H. The book's convention and Section 7.2 say amines dissolve up to about five or six carbons, so this page contradicts Chapter 7. (ch01-b-F002)
- Moderate, 1.6: The letters OH are wrapped in an abbreviation tag whose expansion is 'Hydroxide'. (ch01-b-F021)
- Moderate, 1.6: In the condensed formula of methanoic acid, the letters HCO are wrapped in an abbreviation tag whose expansion is 'Bicarbonate'. (ch01-b-F022)
- Moderate, 1.6: 'Phenol on a ring' is wrong as written. An O–H on a ring that is not a benzene ring is still an alcohol: cholesterol (named as an alcohol on this same page), cyclohexanol and the ring forms of sugars. (ch01-b-F023)
- Moderate, 1.6: The definition of a functional group uses the word 'heteroatom', which has not been defined anywhere in Sections 1.1 to 1.6. (ch01-b-F024)
- Moderate, 1.7: The column-header row of Table 1.7.1 is not marked up as headers: "Name", "Molecular formula" and the last heading are plain <td> cells, and the first cell is <th scope="row">. A screen reader cannot … (ch01-c-F001)
- Moderate, 1.7: Same defect as Table 1.7.1: the header row of Table 1.7.2 uses <td> cells and a <th scope="row"> first cell, so no column headers are exposed to screen readers; the last heading says "Structural … (ch01-c-F002)
- Moderate, 1.7: Same defect as Table 1.7.1: the header row of Table 1.7.3 uses <td> cells and a <th scope="row"> first cell, so no column headers are exposed to screen readers; the last heading says "Structural … (ch01-c-F003)
- Moderate, 1.7: Same defect as Table 1.7.1: the header row of Table 1.7.4 uses <td> cells and a <th scope="row"> first cell, so no column headers are exposed to screen readers; the last heading says "Structural … (ch01-c-F004)
- Moderate, 1.7: The word "structural formula" is used on this page for two different things. (ch01-c-F005)
- Moderate, 1.8: The two-arrangements dipole-dipole figure is credited to Ball, Hill and Scott (CC BY-NC-SA 3.0), but it is an OpenStax figure. (ch01-d-F002)
- Moderate, 1.8: The water hydrogen-bond network figure is credited to Ball, Hill and Scott, but the picture and its caption are OpenStax Chemistry 2e Figure 10.10. (ch01-d-F003)
- Moderate, 1.8: The redrawn group 14 boiling-point graph is credited to Ball, Hill and Scott, but the example and its graph come from OpenStax Chemistry 2e Example 10.1. (ch01-d-F004)
- Moderate, 1.8: The bullet says hydrogen bonding happens when H is bonded to 'one of the three most electronegative elements: F, O, or N'. (ch01-d-F005)
- Moderate, 1.8: Same claim as the Key Takeaways bullet: 'N, O, and F are the three most electronegative elements'. (ch01-d-F006)
- Moderate, 1.8: The tip says one O-H or N-H can carry only about four carbons into water. (ch01-d-F007)
- Moderate, 1.10: The question names the branched isomer only as "2,2-dimethylpropane". (ch01-e-F001)
- Moderate, 1.10: The answer says "An antiseptic swab works partly because the liquid evaporates quickly." Evaporation is not part of how an alcohol antiseptic works (it kills microbes by damaging membranes and … (ch01-e-F002)
- Moderate, 1.4: The letters EN (electronegativity, as the exercise itself defines them) are wrapped in an abbreviation tag whose expansion is "Ethylenediamine". (lead-secondcheck-F002)
- Minor: editorial 27, accessibility 16, science 13, pedagogy 5, alt 5, technical 4, figure 1, source 1, assessment 1.

### Chapter 2 (68 fixes)

- Major, 2.7: For a combustion reaction the widget can ask 'Which general class of reaction is this?' with 'Combustion' keyed and 'Oxidation' offered as a wrong choice. (ch02-b-F001)
- Moderate, 2.1: The page says flammability "is the one property that makes a hydrocarbon dangerous to handle". (ch02-a-F003)
- Moderate, 2.4: The tip says a branch in parentheses goes "right after the carbon it hangs from: look to the left of the parentheses". (ch02-a-F020)
- Moderate, 2.8: The table lists uses that have been phased out as if they were current: CFC-11 'foaming plastics', CFC-12 'refrigerant', and 1,1,1-trichloroethane 'solvent for cleaning computer chips'. (ch02-b-F007)
- Moderate, 2.9: The core of the section (how cycloalkanes are named, the line-angle figure, Example 2.9.1, Exercise 2.9.1, properties and ring strain) sits under the heading 'To Your Health: Cyclopropane as an … (ch02-b-F026)
- Moderate, 2.11: The stem calls hexadecane, C16H34, 'a representative component of petroleum jelly'. (ch02-c-F001)
- Moderate, 2.11: The stem states that 'butane and propane themselves are not poisonous'. (ch02-c-F005)
- Minor: science 16, editorial 15, accessibility 11, alt 7, assessment 6, pedagogy 3, license 1, figure 1, technical 1.

### Chapter 3 (57 fixes)

- Critical, 3.10: The answer key says benzocaine would not decolorize Br2 without a catalyst and that bromination needs FeBr3. (ch03-d-F001)
- Critical, 3.10: Companion edit for the Problem 3.59 finding: the tap-to-open answer to (c) and (d) states a false observation and a false catalyst requirement for benzocaine. (ch03-d-F002)
- Critical, 3.10: Companion edit for the Problem 3.59 finding: the print answer key repeats the same wrong (c) and (d) answer. (ch03-d-F003)
- Major, 3.8: The alt text of a question picture gives away the answer. (ch03-b-F012)
- Major, 3.8: Same leak as picture 1: the alt text says 'A benzene ring with Cl atoms on opposite carbons' on a question that asks whether the compound is aromatic. (ch03-b-F013)
- Major, 3.10: The stem says cyclopentene and 1-pentene both have the formula C5H10. (ch03-d-F004)
- Major, 3.10: Part (c) has two correct answers, but the key gives only 2-methyl-2-propanol. 2-Methyl-1-propanol also dehydrates to 2-methylpropene and nothing else. (ch03-d-F005)
- Major, 3.10: Companion edit for the Problem 3.70(c) finding: the print answer key also gives only one of the two correct alcohols. (ch03-d-F006)
- Major, 3.10: The alt text of the question picture names the parent and the substituent ('a cyclopentene ring with an ethyl group'), which is most of the name the problem asks for. (ch03-d-F007)
- Major, 3.10: The alt text of the question picture calls the ring 'a benzene ring', which answers part (a) (aromatic or an ordinary cycloalkene, and how can you tell from the drawing). (ch03-d-F008)
- Moderate, 3.5: 'The product has no double bonds left' is not true for two polymers in the table right below it: polystyrene keeps its benzene rings and PMMA keeps its C=O. What is gone is the C=C of the chain. (ch03-a-F025)
- Moderate, 3.8: The alt text of a naming-question picture includes '(meta)', which is the prefix the student is asked to work out (the answer is m-dinitrobenzene). (ch03-b-F014)
- Moderate, 3.8: The sentence says 'in steroids the rings are saturated, not aromatic (Chapter 9)'. (ch03-b-F015)
- Moderate, 3.8: 'That is why smokers have a much higher rate of oral squamous cell carcinoma ... and of periodontitis' makes PAHs landing on oral tissue the cause of both. (ch03-b-F016)
- Moderate, 3.10: The answer says a trans chain packing like a saturated chain 'is also why' trans fats raise LDL cholesterol. (ch03-d-F010)
- Moderate, 3.10: Companion edit for the Cumulative Problem 3.6(c) finding: same unsupported 'that is also why' in the print answer key. (ch03-d-F011)
- Minor: accessibility 12, editorial 10, science 9, alt 6, pedagogy 2, assessment 1, source 1.

### Chapter 4 (58 fixes)

- Moderate, 4.4: Part (a) asks whether the sanitizer 'meets the CDC's advice', but the advice (at least 60% alcohol) is not given in the problem or anywhere earlier on the page. (ch04-a-F023)
- Moderate, 4.10: The opening says phenol is 'acidic enough to burn skin'. (ch04-c-F001)
- Moderate, 4.10: One sentence joins two unrelated points under 'the same chemistry': (1) phenols can irritate oral tissue, and (2) dry-mouth patients are advised to use an alcohol-free rinse because alcohol is drying. (ch04-c-F002)
- Moderate, 4.11: "The oxygen is bent, like the O in water (angle close to 109.5°)" reads as if water's angle is close to 109.5°. The book teaches about 105° for water (Section 1.5, and Section 4.3 itself). (ch04-d-F002)
- Moderate, 4.12: The question asks which of four pairs is attracted most strongly, but two of the pairs, (a) 1-propanol with 1-propanol and (c) diethyl ether with water, both hydrogen bond. (ch04-e-F001)
- Minor: editorial 19, science 10, accessibility 7, alt 7, license 3, assessment 3, technical 2, pedagogy 1, source 1.

### Chapter 5 (45 fixes)

- Major, 5.2: A third-party photo is credited without its license. (back-b-F005)
- Major, 5.2: A third-party photo is credited without its license, and the source is plain text, not a link. (ch05-a-F011)
- Major, 5.7: The alt text of the question picture calls C2 and C3 'a chiral carbon', which gives a screen-reader user the answer to part (a), 'How many chiral carbons does the molecule have?' (ch05-c-F019)
- Moderate, 5.4: The bottom row of this figure is a practice question ('decide which structures would give a mirror'), but the alt text names each compound and its functional group (butanone, ethanal, 3-pentanone, 'a … (ch05-b-F002)
- Minor: editorial 15, science 8, alt 7, accessibility 6, assessment 2, technical 1, figure 1, pedagogy 1.

### Chapter 6 (76 fixes)

- Major, 6.6: The tip says an ester is 'always compared with the acid it came from' and that 'the answer is always the same: the acid boils higher'. (ch06-b-F015)
- Major, 6.12: Pair (e), 2-methylbutanoic acid and 3-methylbutanoic acid, is keyed 'Skeletal' on the ground that 'the carbon skeletons are different'. (ch06-e-F001)
- Major, 6.12: Answer to (e) says 'Skeletal ... so the carbon skeletons are different'. (ch06-e-F002)
- Major, 6.12: Print-key copy of the same wrong (e) answer ('Skeletal ... the carbon skeletons are different'). (ch06-e-F003)
- Major, 6.12: The answer gives the ester's single-bonded oxygen to the acid ('The CH3CH2C(=O)O- part comes from the acid; the CH3 on the oxygen comes from methanol'). (ch06-e-F004)
- Major, 6.12: Print-key copy of the same wrong oxygen bookkeeping in (c). (ch06-e-F005)
- Moderate, 6.8: The note says "The text is reproduced unchanged", but the adapted text was edited. (back-b-F011)
- Moderate, 6: The question asks what 'complete oxidation of ethanol' gives. (ch06-a-F001)
- Moderate, 6.5: The box makes several clinical statements with no source (residual methyl methacrylate causes burning or contact sensitivity; a one-day water soak removes it; 37% phosphoric acid removes about 10 … (ch06-b-F014)
- Moderate, 6.6: 'A carboxylic acid of the same size would hydrogen bond to itself and stay in the liquid' teaches that small acids do not evaporate enough to be smelled. (ch06-b-F016)
- Moderate, 6.7: The page defines a dehydration as 'the subset of condensations in which the small molecule lost is water'. (ch06-b-F023)
- Moderate, 6.8: The credit line says 'The text is reproduced unchanged', but the adapted text has been edited. (ch06-c-F001)
- Moderate, 6.8: The page says enzyme hydrolysis of a fat gives glycerol and fatty acid anions and that students 'will see this ... for digestion in Section 15.1'. (ch06-c-F004)
- Moderate, 6.9: The alt text does not describe what the figure is there to teach. (ch06-c-F012)
- Moderate, 6.11: The sentence gives a false reason. It says esters boil a little lower than aldehydes and ketones because esters have no O–H. Aldehydes and ketones have no O–H either, so the missing O–H cannot … (ch06-d-F001)
- Moderate, 6.11: Same false reasoning as in Summary 2: "with no O–H the ester has nothing to donate, so its boiling point is a little lower than that of an aldehyde". (ch06-d-F002)
- Moderate, 6.11: The Check says "3 + 5 is the lowest set of locants" and that numbering from the other end "would make it a ketone with a COOH substituent". (ch06-d-F003)
- Moderate, 6.11: The alt text is 'Neutralization: propanoic acid gives propanoate ion'. (ch06-d-F006)
- Moderate, 6.11: Same weak alt text as the first panel of Figure 6.11.1: 'Neutralization: propanoic acid gives propanoate ion'. (ch06-d-F007)
- Minor: editorial 24, accessibility 18, science 5, license 3, pedagogy 3, alt 1, technical 1, figure 1, source 1.

### Chapter 7 (75 fixes)

- Major, 7.9: The adapted text and both figures of this section are from OpenStax Chemistry 2e, Section 20.4 (the "Addictive Alkaloids" feature box), but the page credits them to "Fundamentals of General, Organic, … (back-b-F003)
- Major, 7.12: The table is captioned 'All reactions in Chapters 2 to 7' and opened by a button 'Show every reaction in one table', but it leaves out 7 reactions that the Chapter 3, 4 and 5 guides list under 'Every … (ch07-d-F001)
- Moderate, 7.10: The note says "The text is reproduced unchanged", but the adapted text was edited. (back-b-F012)
- Moderate, 7.1: The naming paragraph says the NH2 group is named as a substituent (amino-) whenever 'the alkyl groups cannot be simply named'. (ch07-a-F005)
- Moderate, 7.8: The sentence says Section 7.9 explains why caffeine, nicotine and cocaine 'are sold as hydrochloride salts'. (ch07-b-F025)
- Moderate, 7.10: The credit says 'The text is reproduced unchanged', but the text has been changed from the source. (ch07-b-F032)
- Moderate, 7.11: The cited DPR PDF no longer exists at this address. (ch07-c-F003)
- Moderate, 7.12: Articaine is given as an example for 'the link decides how they are metabolized', but articaine is the standard exception: it is an amide-type anesthetic that also has an ester group, and it is … (ch07-d-F006)
- Moderate, 7.13: The explanation says choice C has a "four-carbon piece" on the nitrogen side. (ch07-e-F001)
- Moderate, 7.13: Same text as the web answer, repeated in the print answer key: The explanation says choice C has a "four-carbon piece" on the nitrogen side. (ch07-e-F002)
- Moderate, 7.13: The explanation says choice A, (CH3)3CCONH2, "has a tertiary carbon". (ch07-e-F003)
- Moderate, 7.13: Same text as the web answer, repeated in the print answer key: The explanation says choice A, (CH3)3CCONH2, "has a tertiary carbon". (ch07-e-F004)
- Minor: science 20, editorial 17, accessibility 8, pedagogy 7, assessment 6, source 3, alt 2.

### Chapter 8 (47 fixes)

- Major, 8.1: The question asks which compounds are carbohydrates, and the alt text of choice (a) starts 'A three-carbon sugar', which gives the answer to a screen-reader user. (ch08-a-F004)
- Major, 8.6: The alt text of the question picture gives away part (a). (ch08-b-F006)
- Major, 8.8: The alt text on the QUESTION picture names the two rings ('glucose ring', 'fructose ring'). (ch08-c-F001)
- Major, 8.9: The alt text opens 'Fischer projection of an aldohexose', which is the answer to part (a), 'classify it'. (ch08-c-F007)
- Major, 8.9: The alt text says the picture shows 'two six-membered glucose rings' and that the CH2 group 'is carbon 6 of the lower ring'. (ch08-c-F008)
- Moderate, 8.4: The note says "The text is reproduced unchanged", but the adapted text was edited. (back-b-F013)
- Moderate, 8.1: 'Every other carbon' is used to mean 'each of the remaining carbons', but in everyday English it means every second (alternate) carbon. (ch08-a-F005)
- Moderate, 8.1: Same ambiguous phrase: 'an OH on almost every other carbon' can be read as 'on alternate carbons'. (ch08-a-F006)
- Moderate, 8.1: The credit says 'The text is reproduced unchanged', but the text was changed. (ch08-a-F007)
- Moderate, 8.2: The alt text describes things that are not in the picture and gets the physics backwards. (ch08-a-F010)
- Moderate, 8.4: The mid-page credit says 'The text is reproduced unchanged', but the adapted text was edited, and the page-bottom credit says the page was 'Written by Daniel Kwasniewski ... with text adapted from' … (ch08-a-F026)
- Moderate, 8.5: The row says glucuronic acid is 'Made by liver enzymes with C1 protected in a ring.' A ring alone does not protect C1: this same page teaches that a ring hemiacetal opens to the aldehyde, which is … (ch08-b-F001)
- Moderate, 8.6: The alt text says the picture uses 'a wavy bond' for the unspecified anomeric OH. The picture has no wavy bond: in D-galactose and D-glucose the OH on C1 is drawn straight out to the side and marked … (ch08-b-F007)
- Moderate, 8.6: The text treats low lactase and lactose intolerance as the same thing: 'When lactase is low ... the person is said to be lactose intolerant.' Low lactase gives lactose malabsorption; lactose … (ch08-b-F008)
- Moderate, 8.6: 'The most common treatment for lactose intolerance, however, is the use of lactase preparations (e.g., Lactaid)' is an unsupported ranking and does not match current patient guidance, which puts … (ch08-b-F009)
- Moderate, 8.9: The stem states the answer to part (c). It says the test strip 'detects the oxidation of glucose's C1 aldehyde', and (c) then asks 'What reaction does the glucose test strip detect?' The word 'also' … (ch08-c-F009)
- Minor: editorial 13, science 9, accessibility 3, equity 2, license 1, alt 1, figure 1, assessment 1.

### Chapter 9 (67 fixes)

- Major, 9.2: The sentence 'replace saturated and trans fats with unsaturated oils' is cited to the 2025-2030 Dietary Guidelines for Americans, but that document does not say this. (ch09-a-F001)
- Major, 9.7: The stem says "Pancreatic lipase breaks every ester bond in the triacylglycerol drawn below." The book teaches the opposite on this same page (Example 5, Check), in 9.2 and in Chapter 15: pancreatic … (ch09-c-F001)
- Moderate, 9.2: The page says heart disease risk rises with 'the high consumption of cholesterol'. (ch09-a-F002)
- Moderate, 9.2: The alt text for the practice reaction names two of the three chains ('oleate, myristate'), which is part of the answer a sighted student must work out from the formulas, and gives no formula for the … (ch09-a-F005)
- Moderate, 9.2: Same problem as Figure 9.2.3: the alt names one chain ('an oleate chain'), gives no formula for the chain with two C=C, and says 'cis' although the condensed formula shows no geometry. (ch09-a-F006)
- Moderate, 9.1: 'Newer asthma drugs block leukotriene synthesis or its receptors, so they treat the cause rather than only the symptoms' overstates. (ch09-a-F022)
- Moderate, 9.1: The alt text is 'Stearic acid, 18:0, a straight zigzag chain'. (ch09-a-F026)
- Moderate, 9.4: The page says sphingomyelin 'is the main lipid of the myelin sheath'. (ch09-b-F011)
- Moderate, 9.4: The answer says sphingomyelin 'is the main lipid of the myelin sheath'. (ch09-b-F012)
- Moderate, 9.4: The print answer key repeats 'It is the main lipid of the myelin sheath'. (ch09-b-F013)
- Moderate, 9.4: 'In multiple sclerosis sphingomyelin is lost from the sheath, the sheath deteriorates, and scarring of the neurons impairs signal transmission' puts the events in the wrong order and makes loss of … (ch09-b-F014)
- Moderate, 9.5: The page says GLUT4 'only moves to the cell surface when insulin signals'. (ch09-b-F018)
- Moderate, 9.6: 'High levels of HDLs reduce a person's risk of developing heart disease' states cause and effect. (ch09-b-F027)
- Moderate, 9.6: The question 'How do HDLs reduce the risk of developing heart disease?' repeats the causal claim. (ch09-b-F028)
- Moderate, 9.6: 'HDL ... 60 or higher is protective' goes beyond the cited source and beyond current evidence (see the two findings above). (ch09-b-F029)
- Moderate, 9.6: 'Elevated blood cholesterol leads to coronary artery disease' is stated as a certainty. (ch09-b-F031)
- Moderate, 9.7: The reason given for writing free fatty acids, "lipase works at body pH, not in strong base, so no salts form", contradicts the book's own rule that at body pH a carboxylic acid is ionized (Section … (ch09-c-F002)
- Moderate, 9.7: "Saturated and trans fats raise LDL; omega-3 oils help" reads as if omega-3 oils lower LDL. They lower triglycerides; they do not lower LDL. Section 9.2, which this sentence cites, says only that … (ch09-c-F003)
- Moderate, 9.7: "HDL carries cholesterol back to the liver, so higher HDL is protective" states cause and effect. (ch09-c-F004)
- Moderate, 9.7: Same sentence as the inline answer to Case Question 9.3: "so higher HDL is protective" (print copy). (ch09-c-F005)
- Moderate, 9.8: The answer says trilaurin melts near 46 °C, then says trilaurin is 'the main fat of coconut oil' and that coconut oil melts near 24 °C 'because its chains are short'. (ch09-d-F002)
- Minor: editorial 14, science 13, alt 7, assessment 5, accessibility 2, equity 2, figure 1, pedagogy 1, technical 1.

### Chapter 10 (74 fixes)

- Moderate, 10.1: The stated test for a hydrophobic side chain ("only C and H, or C, H and a thioether S") does not fit tryptophan, which the page files as nonpolar but which has a ring N–H. A student who applies the … (ch10-a-F008)
- Moderate, 10.1: The alt text of the question picture names the alpha carbon and the side chain. (ch10-a-F013)
- Moderate, 10.2: The bullet says that below the pI "an extra H+ sits on the carboxyl group: –COOH and –NH3+". (ch10-a-F019)
- Moderate, 10.2: The bullet says that above the pI "H+ has been removed from the ammonium group: –COO− and –NH2". (ch10-a-F020)
- Moderate, 10.5: The text says insulin's yellow bars in Figure 10.5.1 are intrachain disulfide linkages. (ch10-b-F001)
- Moderate, 10.5: The box says enamel cannot repair itself because almost no protein is left after it matures. (ch10-b-F002)
- Moderate, 10.6: The paragraph says the Glu to Val change 'changes the structure of hemoglobin so much' that red cells sickle. (ch10-b-F012)
- Moderate, 10.6: 'Malfunctioning of insulin causes diabetes' is not accurate. (ch10-b-F015)
- Moderate, 10.7: The text says amino acids in β-pleated sheets 'usually have short side chains, such as glycine, valine, alanine, and serine'. (ch10-b-F025)
- Moderate, 10.9: 'The patient looks pink' is stated as a fact about carbon monoxide poisoning. (ch10-b-F038)
- Moderate, 10.10: The caption says the left picture shows beta-amyloid changing from alpha-helix to beta-pleated sheet. (ch10-c-F001)
- Moderate, 10.12: The alt text of this QUESTION figure names the alpha carbon and the side chain and labels the side chain "(an amide)". (ch10-d-F001)
- Moderate, 10.12: The alt text of this QUESTION figure already sorts the atoms into alpha carbons, side chains and 'a peptide bond ... a second peptide bond'. (ch10-d-F002)
- Minor: editorial 30, science 12, accessibility 5, assessment 4, license 3, alt 2, pedagogy 2, figure 1, technical 1, source 1.

### Chapter 11 (46 fixes)

- Major, 11.9: The alt text of this QUESTION figure gives away the answers to parts (a) and (b): it says curve B 'eventually reaches the same maximum rate as curve A' and curve C 'never catches up'. (ch11-c-F001)
- Moderate, 11.3: CK-MB is presented as a current test for heart attack beside troponin. (ch11-a-F015)
- Moderate, 11.5: Water-soluble vitamins are said to be 'rapidly eliminated in the urine, must be constantly replenished, and are unlikely to be toxic'. (ch11-b-F004)
- Moderate, 11.5: The box says pernicious anemia, gastric surgery, long-term metformin and a strict vegan diet 'all lead to deficiency'. (ch11-b-F005)
- Moderate, 11.8: The meaning says water-soluble vitamins are 'not stored'. (ch11-b-F025)
- Moderate, 11.9: Part (c) asks whether pepsin held at pH 7.5 regains activity at pH 2, and the key says 'Probably not' because pH 7.5 denatures pepsin permanently. (ch11-c-F002)
- Moderate, 11.9: Answer copy for the finding above (inline answer): says a change from pH 2 to 7.5 permanently denatures pepsin; evidence supports permanent loss at about pH 8 and above, not at 7.0 to 7.4. (ch11-c-F003)
- Moderate, 11.9: Answer copy for the finding above (print answer key): says a change from pH 2 to 7.5 permanently denatures pepsin; evidence supports permanent loss at about pH 8 and above, not at 7.0 to 7.4. (ch11-c-F004)
- Moderate, 11.9: The answer defines a noncompetitive inhibitor as one that 'binds somewhere else on the enzyme and changes the active site's shape' and then says cyanide 'acts this way'. (ch11-c-F005)
- Moderate, 11.9: The answer defines a noncompetitive inhibitor as one that 'binds somewhere else on the enzyme and changes the active site's shape' and then says cyanide 'acts this way'. (ch11-c-F006)
- Moderate, 11.9: The question says vitamins A, D, E and K 'can be stored in the body and taken in excess'. (ch11-c-F007)
- Moderate, 11.9: The answer calls the pyruvate carboxylase and pyruvate decarboxylase reactions 'almost mirror images'. (ch11-c-F008)
- Moderate, 11.9: The answer calls the pyruvate carboxylase and pyruvate decarboxylase reactions 'almost mirror images'. (ch11-c-F009)
- Minor: science 16, editorial 12, accessibility 3, equity 1, pedagogy 1.

### Chapter 12 (80 fixes)

- Major, 12.2: Figure 12.2.4 is a Ball, Hill and Scott figure, but its caption gives no source or license, and the line at the bottom of the page credits all captioned figures to Daniel Kwasniewski, CC BY 4.0, … (ch12-a-F006)
- Major, 12.11: The aspartate side chain is drawn as one straight vertical line from the alpha carbon to the carboxylate carbon. (ch12-d-F001)
- Moderate, 12.1: The alt text names the five bases and their ring type but never says which groups each base carries, so a screen-reader user cannot learn what tells adenine from guanine or cytosine from uracil. (ch12-a-F004)
- Moderate, 12.2: The two strands of the DNA segment are printed side by side on one line ('5' ATGCGACTA 3' 3' TACGCTGAT 5''), not one above the other, so the student does not see a double-stranded segment with paired … (ch12-a-F007)
- Moderate, 12.2: Same layout fault as question 5: the two strands are on one line ('5' CGATGAGCC 3' 3' GCTACTCGG 5''). (ch12-a-F008)
- Moderate, 12.5: The box states as fact that influenza and SARS-CoV-2 'spread in the aerosols that ultrasonic scalers produce'. (ch12-b-F001)
- Moderate, 12.7: 'Most of them are detrimental' is a common but misleading statement. (ch12-b-F022)
- Moderate, 12.7: The table lists gout as a genetic disease caused by hypoxanthine-guanine phosphoribosyl transferase. (ch12-b-F024)
- Moderate, 12.7: The sentence says unrepaired thymine dimers 'cause skin cancer'. (ch12-b-F025)
- Moderate, 12.8: Two problems in one sentence. (1) It says RNA viruses 'work much as DNA viruses do', but the page has not yet said how DNA viruses work (that comes only in the Lecture Connection), so the comparison … (ch12-b-F036)
- Moderate, 12.8: 'HIV infects helper T cells and gradually destroys the immune system (AIDS)' is stated without the qualifier that this is the course of untreated infection. (ch12-b-F038)
- Moderate, 12.8: The box says folic acid 'in early pregnancy' lowers the risk of neural tube defects. (ch12-b-F039)
- Moderate, 12.9: Step 3 says the plasmid goes into "bacteria (or yeast)", and step 4 then says factor VIII, erythropoietin and the hepatitis B and HPV vaccine proteins "are all made this way". (ch12-c-F001)
- Moderate, 12.9: The summary says "host bacteria then make the protein" and the next bullet lists factor VIII and the hepatitis B and HPV vaccines as "made this way". (ch12-c-F002)
- Moderate, 12.9: The paragraph has a broken first sentence ("...diagnose a defective gene..., as well as ancestry studies or forensic studies"), uses "congenital" where "inherited" is meant (BRCA-related cancer is … (ch12-c-F004)
- Moderate, 12.10: The summary says "bacteria make the human protein: insulin, growth hormone, factor VIII, vaccine proteins". (ch12-c-F025)
- Moderate, 12.10: "Only base pairing happens on the ribosome" is false as written: the peptide bond also forms on the ribosome. (ch12-c-F026)
- Moderate, 12.10: "Only retroviruses run transcription backward" is too absolute. (ch12-c-F027)
- Moderate, 12.11: Part (b) asks why tetracycline discolors developing teeth. (ch12-d-F002)
- Minor: editorial 28, science 17, alt 4, assessment 4, accessibility 4, pedagogy 2, equity 1, figure 1.

### Chapter 13 (94 fixes)

- Major, 13.2: The question asks 'Which type of bond holds that energy?' and the answer says 'The energy is in the phosphoanhydride bonds'. (ch13-a-F040)
- Major, 13.3: 'none of the enzymes in the table above can hydrolyze a β link' is false. (ch13-a-F054)
- Moderate, 13.1: The digestive-system picture sits inside the h4 heading 'Stage 1'. (ch13-a-F006)
- Moderate, 13.1: Item 2 describes phosphate-group transfer as ATP 'releases phosphate (Pi)' and the reverse reaction 'consumes phosphate'. (ch13-a-F008)
- Moderate, 13.1: The caption says the picture shows the active site 'with bound malate', but the drawing catches the reaction part-way: the H of the OH group is drawn already attached to His195 (which carries a + … (ch13-a-F020)
- Moderate, 13.1: The alt text says 'the nicotinamide ring of NAD plus sits below it ready to accept the hydrogen', but in the picture the hydrogen is already drawn on the ring and the ring has no positive charge. (ch13-a-F021)
- Moderate, 13.1: 'Vitamins are coenzymes.' is too broad and not what the book teaches elsewhere. (ch13-a-F026)
- Moderate, 13.2: 'The energy released on hydrolysis ranks ATP > ADP > AMP' contradicts the table on the same page, where ATP -> ADP + Pi and ADP -> AMP + Pi release the same amount (-7.5 and -7.5), and Section 13.1, … (ch13-a-F041)
- Moderate, 13.2: The problem says 'Use the table above to find ΔG°′', but the table lists ATP -> ADP + Pi as -7.5 kcal/mol. (ch13-a-F042)
- Moderate, 13.2: The table footnote is coded as a header cell (<th colspan=3 scope='colgroup'> in tfoot). (ch13-a-F045)
- Moderate, 13.4: The text says lactate forms in strenuous exercise 'when not enough O2 is inhaled'. (ch13-b-F001)
- Moderate, 13.5: The tip gives the clue for oxidation as 'NAD+ became NADH and a C=O appeared'. (ch13-b-F012)
- Moderate, 13.7: The answer says ATP and G6P 'fall during work' and so stop inhibiting phosphorylase. (ch13-c-F001)
- Moderate, 13.8: The rule 'a kinase adds phosphate from ATP and belongs to the energy-releasing direction' does not fit the page's own content. (ch13-c-F013)
- Moderate, 13.9: The text and Figure 13.9.2 put the switch to a ketone-burning brain at the start of the 'days to weeks' phase (the figure's solid ketone bar and the label 'brain uses mostly ketones' begin at about 2 … (ch13-d-F001)
- Moderate, 13.9: Type 2 diabetes is described as 'linked to excess body weight and inactivity' only. (ch13-d-F007)
- Minor: editorial 31, science 25, pedagogy 7, alt 3, accessibility 3, assessment 3, figure 2, source 2, equity 2.

### Chapter 14 (59 fixes)

- Moderate, 14.1: The text says "fat (broken down to acetyl CoA) cannot be turned into glucose". (ch14-a-F006)
- Moderate, 14.3: The paragraph says the GTP-forming reaction "ultimately reverses to transfer its energy to make ATP", and that the oxidations are coupled to "conversions of ADP to high-energy ATP". (ch14-a-F023)
- Moderate, 14.3: Part (a) asks "Which coenzyme is involved: FADH2, FAD, NAD+, or NADH + H+?" Both NAD+ (used) and NADH + H+ (formed) are involved in this step, so two of the four choices can be defended. (ch14-a-F027)
- Moderate, 14.3: The alt text for the step 1 structure figure names the compounds and the change but gives no structures, so a screen-reader user never learns what the reactant and product look like. (ch14-a-F038)
- Moderate, 14.3: The alt text for the step 2 structure figure names the compounds and the change but gives no structures, so a screen-reader user never learns what the reactant and product look like. (ch14-a-F039)
- Moderate, 14.3: The alt text for the step 3 structure figure names the compounds and the change but gives no structures, so a screen-reader user never learns what the reactant and product look like. (ch14-a-F040)
- Moderate, 14.3: The alt text for the step 4 structure figure names the compounds and the change but gives no structures, so a screen-reader user never learns what the reactant and product look like. (ch14-a-F041)
- Moderate, 14.3: The alt text for the step 5 structure figure names the compounds and the change but gives no structures, so a screen-reader user never learns what the reactant and product look like. (ch14-a-F042)
- Moderate, 14.3: The alt text for the step 6 structure figure names the compounds and the change but gives no structures, so a screen-reader user never learns what the reactant and product look like. (ch14-a-F043)
- Moderate, 14.3: The alt text for the step 7 structure figure names the compounds and the change but gives no structures, so a screen-reader user never learns what the reactant and product look like. (ch14-a-F044)
- Moderate, 14.3: The alt text for the step 8 structure figure names the compounds and the change but gives no structures, so a screen-reader user never learns what the reactant and product look like. (ch14-a-F045)
- Moderate, 14.4: The answer says the lactate is high only because CO binds Complex IV. The main reason in carbon monoxide poisoning is that much less O2 reaches the tissues (CO on hemoglobin); the Complex IV effect … (ch14-b-F001)
- Moderate, 14.7: Every finding in the stem (smoke exposure, normal pulse oximeter, high arterial oxygen, high lactate, bright red venous blood) also fits carbon monoxide as the book itself teaches it in Section 14.4, … (ch14-c-F023)
- Moderate, 14.7: The question asks, 'Using Chapter 11 language, what kind of inhibitors are they?' The answer never gives cyanide's Chapter 11 class. (ch14-c-F028)
- Moderate, 14.7: Print answer-key copy of the same text: The question asks, 'Using Chapter 11 language, what kind of inhibitors are they?' The answer never gives cyanide's Chapter 11 class. (ch14-c-F029)
- Moderate, 14.7: The answer explains that DNP's anion crosses the membrane because 'the molecule is a large, nonpolar aromatic ring'. (ch14-c-F030)
- Moderate, 14.7: Print answer-key copy of the same text: The answer explains that DNP's anion crosses the membrane because 'the molecule is a large, nonpolar aromatic ring'. (ch14-c-F031)
- Minor: editorial 26, science 6, assessment 5, accessibility 2, alt 1, source 1, curriculum 1.

### Chapter 15 (59 fixes)

- Major, 15.9: 'Both are managed partly by limiting dietary protein' is out of date for hepatic encephalopathy. (ch15-c-F008)
- Moderate, 15.1: The text says chylomicrons carry lipids 'into the blood and eventually to the liver'. (ch15-a-F006)
- Moderate, 15.1: The VLDL bullet says the liver builds its triglycerides 'mostly from excess carbohydrate'. (ch15-a-F007)
- Moderate, 15.1: The IDL bullet says IDLs 'transport a variety of fats and cholesterol left from VLDLs from the tissues to the liver where they are transformed into low-density lipoprotein'. (ch15-a-F008)
- Moderate, 15.1: The LDL bullet says that 'once inside the cell' the cholesterol is used for membranes, steroids, 'or if in excess forming arterial plaques'. (ch15-a-F009)
- Moderate, 15.1: The bullet says 'Micelles of free fatty acids and monoacylglycerols pass through the membranes of intestinal cells.' Micelles do not cross the membrane. (ch15-a-F011)
- Moderate, 15.2: The table says 'liver glycogen is largely gone after an overnight fast'. (ch15-a-F024)
- Moderate, 15.2: The step says three fatty acyl groups are transferred onto glycerol 3-phosphate and then the phosphate is removed. (ch15-a-F025)
- Moderate, 15.3: 'A nurse who knows where the shuttle sits can explain why skipping meals is the danger, not the fat itself' does not match standard care. (ch15-a-F040)
- Moderate, 15.8: The box says the aminotransferases 'appear in blood only when cells are damaged and leak'. (ch15-c-F001)
- Moderate, 15.8: 'When transamination fails or the liver fails ... blood ammonia rises.' High blood ammonia comes from a failing liver (or a urea cycle defect), not from failed transamination. (ch15-c-F002)
- Moderate, 15.9: 'A patient with a high BUN and a normal ammonia has a kidney problem' is stated as a diagnosis. (ch15-c-F009)
- Moderate, 15.13: Part (a) asks how many glucose molecules have the same number of carbons as one palmitic acid. (ch15-d-F001)
- Moderate, 15.13: The answer says acetyl CoA and acetoacetyl CoA 'can only go to fatty acids or ketone bodies'. (ch15-d-F002)
- Minor: editorial 22, science 12, alt 6, pedagogy 3, assessment 1, accessibility 1.

### Back matter (44 fixes)

- Moderate, Glossary: On the live page the glossary list is re-sorted by the first term of each row, and only that first term is shown. (back-a-F007)
- Moderate, Glossary: On the live page the glossary list is re-sorted by the first term of each row, and only that first term is shown. (back-a-F008)
- Moderate, Glossary: On the live page the glossary list is re-sorted by the first term of each row, and only that first term is shown. (back-a-F009)
- Moderate, Glossary: On the live page the glossary list is re-sorted by the first term of each row, and only that first term is shown. (back-a-F010)
- Moderate, Back Matter: This page never says which license the adapted pages carry in this book. (back-b-F009)
- Minor: editorial 32, science 5, license 2.

### question bank (198 fixes)

- Major, fb-3B-0646: The question asks which labeled carbon (a, b, c or d) is chiral, but the screen-reader description of the structure does not say where the labels are. (bank-chirality-1-F013)
- Major, fb-3B-0647: Same gap as fb-3B-0646: the labels a–d are not in the screen-reader description, so the question cannot be answered without seeing the picture. (bank-chirality-1-F014)
- Major, fb-3B-0881: Two panels are defensible. The stem asks which panel 'illustrates the reason for this specificity'. (bank-enzymes-1-F001)
- Major, fb-3B-0853: The stem says "Pancreatic lipase breaks every ester bond". (bank-lipids-1-F001)
- Major, fb-3B-0764: The three glycerol carbons and the two outer ester oxygens are drawn on one straight vertical line. (bank-lipids-1-F004)
- Major, fb-3B-0854: The three glycerol carbons and the two outer ester oxygens are drawn on one straight vertical line. (bank-lipids-1-F005)
- Major, fb-3B-0855: The question asks which lettered position (a–d) is in the nonpolar interior, but the screen-reader description never mentions the letters or where they are. (bank-lipids-1-F006)
- Major, fb-3B-0945: The question asks which letter marks the β carbon, but the screen-reader description gives no letters. (bank-lipids-1-F007)
- Major, fb-3B-0946: Same drawing as fb-3B-0945: the question asks which letter is the omega carbon, and the screen-reader description gives no letters. (bank-lipids-1-F008)
- Major, fb-3B-0844: The question asks "which labeled group is removed", but the spoken description of the nucleotide never says where labels a, b, c and d are. (bank-nucleic-1-F001)
- Major, fb-3B-0845: The question asks "which labeled position bonds to the next phosphate", but the spoken description of the nucleotide never says where labels a, b, c and d are. (bank-nucleic-1-F002)
- Major, fb-3B-0846: The question asks "which labeled position proves DNA", but the spoken description of the nucleotide never says where labels a, b, c and d are. (bank-nucleic-1-F003)
- Major, fb-3B-0847: The flow diagram is announced to screen readers only as "metabolic pathway". (bank-nucleic-1-F004)
- Major, fb-3B-0848: Same defect as fb-3B-0847: the diagram is announced only as "metabolic pathway", so a screen-reader user never hears DNA → pre-mRNA → mature mRNA → Protein or which arrow is step 1, 2 or 3. (bank-nucleic-1-F005)
- Major, fb-3B-0849: The melting-curve graph is announced to screen readers only as "graph". (bank-nucleic-1-F006)
- Moderate, fb-3B-0534: The spoken description of the stem drawing cannot tell isopropyl from propyl, and that difference is the whole question. (bank-acids_esters-1-F004)
- Moderate, fb-3B-0909: The spoken description of a drawn carboxylic acid does not say that the C=O and the O–H are on the same carbon. (bank-acids_esters-1-F005)
- Moderate, fb-3B-0529: The screen-reader description of alcohol II (the keyed answer, 1-methylcyclopentanol) is "skeletal structure, 6 carbons, 5-membered ring, OH on a ring carbon". (bank-alcohols-1-F001)
- Moderate, fb-3B-0902: The feedback for the distractor "3-ethyl-2-butanol" says it is this molecule named with a chain that is too short ("A longer chain through the C–OH carbon is possible if you follow the branch"). (bank-alcohols-1-F002)
- Moderate, fb-3B-0383: The feedback for the 1° distractor gives a false reason. (bank-amines-1-F001)
- Moderate, fb-3B-0383: The right-answer explanation repeats the same false reason: 'Calling it 1° comes from using the alcohol rule'. (bank-amines-1-F002)
- Moderate, fb-3B-0710: The stem says amphetamine 'is sold as a salt made by the reaction shown' (HCl). (bank-amines-1-F003)
- Moderate, fb-3B-0712: The spoken description of the stem amide (field s) does not say that the group on N is branched. (bank-amines-1-F009)
- Moderate, fb-3B-0591: The question depends on the labels a and b, but the spoken description of lidocaine never says which nitrogen is a and which is b. (bank-amines-1-F010)
- Moderate, fb-3B-0368: The right-answer explanation refers to "the last choice", but the widget shuffles the choices, so the last choice on screen is usually a different compound (and sometimes the correct one). (bank-carbonyls-1-F001)
- Moderate, fb-3B-0516: The right-answer explanation refers to "the last choice", but the widget shuffles the choices, so the wording points at the wrong drawing most of the time. (bank-carbonyls-1-F002)
- Moderate, fb-3B-0687: The right-answer explanation refers to "the last choice", but the widget shuffles the choices, so the wording points at the wrong drawing most of the time. (bank-carbonyls-1-F003)
- Moderate, fb-3B-0058: The feedback for the ether choice says it is wrong because it "has lost the original carbonyl oxygen". (bank-carbonyls-1-F004)
- Moderate, fb-3B-0929: A screen-reader user cannot answer this question. (bank-carbonyls-1-F006)
- Moderate, fb-3B-2295: The hint says "Human digestive enzymes fit α links only." That is false: lactase is a human digestive enzyme and it hydrolyzes the β(1→4) link of lactose. (bank-carbs-1-F001)
- Moderate, fb-3B-0935: Two of the four screen-reader labels for the drawn choices are ambiguous. (bank-carbs-1-F007)
- Moderate, fb-3B-0777: The hint tells the student to ask whether the molecule has an internal mirror plane. (bank-chirality-1-F006)
- Moderate, fb-3B-0786: The hint asks 'does it have an internal mirror plane?', a meso test the book does not teach. (bank-chirality-1-F007)
- Moderate, fb-3B-0649: The screen-reader description says '2 × OH on an end carbon' and '2 × OH on a chain carbon', which reads as two OH groups on one carbon. (bank-chirality-1-F015)
- Moderate, fb-3B-0530: The screen-reader description does not say what the ring substituents are, so the chiral carbons cannot be counted from it. (bank-chirality-1-F016)
- Moderate, fb-3B-0824 to 0832, 0836, 0837, 0874 to 0895: The 33 graph, pathway and enzyme-cartoon questions in this packet have no usable text description. (bank-enzymes-1-F016)
- Moderate, fb-3B-0576: The stem gives the answer away. It opens with the name 'cis-3-Hexen-1-ol', then asks for the name of the same skeleton without the OH. A student can pick 'cis-3-hexene' by matching words, without … (bank-hydrocarbons-1-F003)
- Moderate, fb-3B-2125: The safety sentence is too broad: 'fuel-burning devices must never be run indoors'. (bank-hydrocarbons-1-F004)
- Moderate, fb-3B-0533: For four draw-and-name questions the spoken description of the stem structure gives only the carbon count and the longest chain, not where the branches are, so a screen-reader user cannot work out … (bank-hydrocarbons-1-F005)
- Moderate, fb-3B-0792: The question is tagged to Section 4.6 (Glycols and Glycerol), but it needs wedge/dash reading and offers 'enantiomers' and 'diastereomers' as choices. (bank-isomers-1-F002)
- Moderate, fb-3B-0564: The two stem drawings get the same spoken description, 'skeletal structure, 7 carbons, longest carbon chain 6', with no branch position. (bank-isomers-1-F011)
- Moderate, fb-3B-0984: The stem does not say the hydrogenation is complete. (bank-lipids-1-F009)
- Moderate, fb-3B-0759: The screen-reader description gives the carbons on each side of each C=C but not which side is the COOH end, so it fits the key (omega-6) and a distractor (omega-9) equally. (bank-lipids-1-F010)
- Moderate, fb-3B-0760: Same gap: the description fits "three cis, omega-3" (key) and "three cis, omega-9" (choice 2) equally. (bank-lipids-1-F011)
- Moderate, fb-3B-0851: Same gap: the description of EPA fits omega-3 (key) and omega-5 (choice 3) equally. (bank-lipids-1-F012)
- Moderate, fb-3B-0761: The screen-reader description says "4 carbons, longest carbon chain 2" for an 18-carbon fatty acid, and "double bond with 1 and 1 carbons on its two sides". (bank-lipids-1-F013)
- Moderate, fb-3B-0155: The explanation for the wrong choice 'oxaloacetate and aspartate' says both compounds form when aspartate is the amino acid partner. (bank-metabolism-1-F001)
- Moderate, fb-3B-0321: On the urea cycle figure the label '← Carbamoyl phosphate' is cut off at the right edge and reads '← Carbamoyl phospha'. (bank-metabolism-1-F007)
- Moderate, fb-3B-0313, fb-3B-0314, fb-3B-0321: On the left half of every cycle figure the arrow glyphs point the wrong way to the eye. (bank-metabolism-1-F008)
- Moderate, fb-3B-0310, fb-3B-0312, fb-3B-0313, fb-3B-0314, fb-3B-0321: The pathway and cycle figures have no usable text alternative. (bank-metabolism-1-F009)
- Moderate, fb-3B-0479: The explanation says each turn of the citric acid cycle releases "both carbons of the acetyl group" as CO2. (bank-metabolism-2-F001)
- Moderate, fb-3B-0479: Same statement in the wrong-answer line for "12 NADH and 4 CO2": it says the 2 CO2 are "both carbons of the acetyl group". (bank-metabolism-2-F002)
- Moderate, fb-3B-2030: The explanation says "No water splits a bond (not a hydrolase)". (bank-metabolism-2-F003)
- Moderate, fb-3B-0494: The figure label "Carbamoyl phosphate" is cut off at the right edge of the cycle drawing (it shows "Carbamoyl phospha"). (bank-metabolism-2-F007)
- Moderate, fb-3B-0495: Same cut-off label as fb-3B-0494: "Carbamoyl phospha". (bank-metabolism-2-F008)
- Moderate, fb-3B-0496: Same cut-off label as fb-3B-0494: "Carbamoyl phospha". (bank-metabolism-2-F009)
- Moderate, fb-3B-0475: Cycle and pathway figures have no usable text alternative. (bank-metabolism-2-F012)
- Moderate, fb-3B-0842: Thymine (I) and uracil (II) differ only by the methyl group, and that is the point of the question, but the spoken descriptions never say "methyl" or "CH3". (bank-nucleic-1-F007)
- Moderate, fb-3B-0633: The question asks 'which labeled carbon', but the screen-reader description of the estradiol drawing never mentions the labels a, b, c and d, so a student who cannot see the picture has no way to … (bank-properties-1-F002)
- Moderate, fb-3B-0866: The spoken description of the drawn dipeptide is the same whether the structure is Ser–Ala or Ala–Ser, so a screen-reader user cannot tell the keyed choice from the 'Ala–Ser' distractor. (bank-proteins-1-F001)
- Moderate, fb-3B-0751: The question asks which two labeled atoms (a, b, c, d) the peptide bond joins, but the spoken description of the structure never mentions the labels. (bank-proteins-1-F002)
- Moderate, fb-3B-0873: The oxygen-binding curve has no text alternative. (bank-proteins-1-F003)
- Moderate, fb-3B-0872: Same gap as fb-3B-0873: the two-curve plot is announced only as 'graph', so a screen-reader user cannot tell which way curve 2 is shifted. (bank-proteins-1-F004)
- Moderate, fb-3B-0862: The spoken description of structure IV (arginine) says the guanidinium carbon 'starts with a C=O'. (bank-proteins-1-F005)
- Moderate, fb-3B-0550: The spoken description of the stem drawing fits two answer choices equally: the keyed CH2=CHCH(CH3)2 and the distractor CH2=C(CH3)CH2CH3. (bank-structure-1-F001)
- Moderate, fb-3B-0555: The question asks about a lettered atom, but the letter is not in the spoken description of the drawing, so a screen-reader user cannot tell which atom is meant and cannot answer. (bank-structure-1-F002)
- Moderate, fb-3B-0556: The question asks about a lettered atom, but the letter is not in the spoken description of the drawing, so a screen-reader user cannot tell which atom is meant and cannot answer. (bank-structure-1-F003)
- Moderate, fb-3B-0557: The question asks about a lettered atom, but the letter is not in the spoken description of the drawing, so a screen-reader user cannot tell which atom is meant and cannot answer. (bank-structure-1-F004)
- Moderate, fb-3B-0559: The question asks about a lettered atom, but the letter is not in the spoken description of the drawing, so a screen-reader user cannot tell which atom is meant and cannot answer. (bank-structure-1-F005)
- Moderate, fb-3B-0562: The question asks about a lettered atom, but the letter is not in the spoken description of the drawing, so a screen-reader user cannot tell which atom is meant and cannot answer. (bank-structure-1-F006)
- Moderate, fb-3B-0584: The spoken description of nicotine leaves out the C=N double bond in the six-membered ring. (bank-structure-1-F007)
- Minor: editorial 62, assessment 41, science 23, alt 1.

### whole book (14 fixes)

- Moderate, whole book: Heading levels skip (an h3 followed by an h5) inside Example and Exercise boxes on these pages. (lead-global-F005)
- Moderate, whole book: 31 saved page snapshots in the repo were behind the live book: the 15 chapter pages (Rosa illustrations added), the 15 Practice Games pages (a whole "Review Games" section added December 16) and How … (lead-global-F012)
- Moderate, whole book: On 13 Practice Problems pages, 152 entries in the print answer key give only the short answer ("C.", "True.", "lactase") while the tap-to-open answer on the web gives the answer and its explanation. (lead-global-F014)
- Minor: editorial 5, accessibility 3, license 2, technical 1.

## Batch GY (published December 25, 2026, "Publish batch 5")

- 11 wording points found while updating the recordings: 13 changes on 11 pages (2.8, 3.6, 4.8, 4.10, 6.4, 9.2, 10.6, 11.3, 12.9, 13.7, 15.9). All approved in review.
- 3.6 now shows a halogen adding to an alkyne. 6.4 no longer names amines in its objective. 15.9 cites the 2014 AASLD and EASL guideline.
- One line recorded again in 2.8, 3.6, 4.8, 6.4, 13.7 and 15.9.
- Release list: `tools/release_2026-12-25i.json`. The PDFs still have the old wording.

## Work after publishing

1. Done: pages saved on LibreTexts and `pages/live/` synced.
2. Replace the page summaries.
3. Copy the changed questions to ADAPT and Final Boss. Copy the `js/fbx.js` changes to the inline copies in the carbohydrates, aminoacids, functionalgroups and organicreactions games.
4. Done 2026-12-26: full PDF rebuilt (1,652 pages), 17 chapter PDFs replaced, version number and page counts updated.
5. Done: recorded again and published on 2026-12-25 (batch GX, 5b104b1): 124 sections (batches GU, GV and GW). Section 3.9 was on the first list by mistake: it is the chapter summary page and has never had a recording. 3.6, 8.4, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.1, 3.2, 3.3, 3.4, 3.5, 3.7, 3.8, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 4.10, 5.1, 5.2, 5.3, 5.4, 5.5, 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7, 6.8, 6.9, 6.10, 7.1, 7.2, 7.3, 7.4, 7.5, 7.6, 7.7, 7.8, 7.9, 7.10, 7.11, 8.1, 8.2, 8.3, 8.5, 8.6, 8.7, 9.1, 9.2, 9.3, 9.4, 9.5, 9.6, 10.1, 10.2, 10.3, 10.4, 10.5, 10.6, 10.7, 10.8, 10.9, 10.10, 11.1, 11.2, 11.3, 11.4, 11.5, 11.6, 11.7, 12.1, 12.2, 12.3, 12.4, 12.5, 12.6, 12.7, 12.8, 12.9, 13.1, 13.2, 13.3, 13.4, 13.5, 13.6, 13.7, 13.8, 13.9, 14.1, 14.2, 14.3, 14.4, 14.5, 15.1, 15.2, 15.3, 15.4, 15.5, 15.6, 15.7, 15.8, 15.9, 15.10.

## Scripts that can undo a fix

Do not run these before their own data is updated: `tools/glossary_terms.py`, `tools/glossary_es.py`, `tools/bank_sec_tags_2026-11-13.json` and `tools/answerkey.js` (line 51). `answerkey.js` also doubles answers if it is run on a live page.

## December 26, 2026: version 1.5 and the full-book PDF

- Version 1.5 is on the title page, the About page and the accessibility report (`tools/release_2026-12-26a.json`).
- The first version 1.5 compile left out 35 pictures on 8 pages. The cause was batch GU, which removed `role="group"` from side-by-side figures on December 25. The LibreTexts PDF maker needs it.
- Batch 7 put the mark back on 18 figures on 10 pages, set the four sugars in 8.5 two by two in print, and added a note to the accessibility report (`tools/release_2026-12-26b.json`).
- The second compile is the public full PDF: 1,652 pages, 2,604 figures, all with descriptions, no picture missing.
- The 17 chapter PDFs were cut from it, and every page matches the full book. On his approval they replaced the version 1.3 files in `pdf/`, and the download page and README were updated (`tools/update_download_page.py`).
