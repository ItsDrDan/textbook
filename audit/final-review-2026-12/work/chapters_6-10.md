# Chapters 6–10 independent review (CH-B), 2026-12-10

Scope: every live page of Chapters 6–10 (openers, sections, Chapter Guides, Practice Problems, Practice Games): 67 pages, stripped from `pages/live/*.html` with img alt text, captions and answer blocks kept. 13.3, 15.1 and 15.2 were read only for the vertical trace. Earlier reviews in `audit/` and `tools/*REVIEW*` were not read, so no finding is marked "already known". Read-only; nothing in the repo was edited.

Files: `chapters_6-10.csv` (68 findings, CH-B-101…514), `claims_6-10.csv` (233 claims, CLM-6-01…CLM-10-43), this file.

## Counts

| Ch | Pages | Items re-solved before reading key | Alt texts/structures checked | Wrong keys | Findings | S1 | S2 | S3 | Claims |
|---|---|---|---|---|---|---|---|---|---|
| 6 Carboxylic acids/esters | 15 | 119 | ~70 | 0 | 11 | 0 | 0 | 11 | 38 |
| 7 Amines/amides | 15 | 142 | ~75 | 0 | 12 | 0 | 1 | 11 | 44 |
| 8 Carbohydrates | 11 | 127 | 55 | 0 | 13 | 1 | 0 | 12 | 44 |
| 9 Lipids | 11 | ~115 | ~45 | 0 | 14 | 0 | 1 | 13 | 64 |
| 10 Amino acids/proteins | 15 | ~126 | 6 structures interpreted (5 via alt text, 1 image viewed); other alt texts read but not counted | 0 | 18 | 0 | 3 | 15 | 43 |
| **Total** | **67** | **~629** | **~245 + Ch 10** | **0** | **68** | **1** | **5** | **62** | **233** |

By type (all chapters, from the CSV): CONFIRMED ERROR 19, FEEDBACK 21, AMBIGUOUS 9, PEDAGOGY 19. (The Ch 10 section text below says 7 confirmed errors / 5 feedback; the CSV, which has 6 / 6, is authoritative.)

Not verifiable from the snapshot (all chapters): the online Try-It widgets, Practice Games, ADAPT sets, videos and virtual labs (not in page HTML); raster/SVG figures were judged mainly from alt text (image pixels not inspected except where noted), so an alt text that disagrees with its image would be missed (flagged risk: 8.6 sucrose Haworth figure). Sourced statistics were listed, not researched.

## S1/S2 findings

- **CH-B-301 (S1, Ch 8, 597138 8.5 Dental Hygiene box; 597142 Problem 8.63(c), Cumulative 8.6(a)):** teaches that sugar alcohols resist fermentation *because they have no C=O* ("Reduction of one carbon is the whole difference between a sugar that feeds plaque and one that does not"). S. mutans ferments sorbitol and mannitol (the box itself says sorbitol "slowly"); xylitol is spared because bacteria lack the pathway, not because of the missing carbonyl. Conclusions about xylitol are right; the stated cause is wrong and reusable. (Could be argued S2.)
- **CH-B-202 (S2, Ch 7, 597132 Health Career Connection):** "periodontal odor is diamines" overstates; volatile sulfur compounds dominate, diamines contribute (as 7.2 says).
- **CH-B-401 (S2, Ch 9, 597145/597144/597150):** "A fat is solid … because most of its fatty acids are saturated (beef tallow, butter, lard)"; the page's own Table 1 gives lard 42% and tallow 46% saturated. Make it relative.
- **CH-B-501 (S2, Ch 10, 597155 Professor Tip; 597164 Key Idea 2):** unhedged "below the pI protonated, above deprotonated" conflicts with the same page's "zwitterion from about pH 3 to 8"; alanine at pH 5 or glycine at pH 7 gets two defensible drawings.
- **CH-B-502 (S2, Ch 10, 597155 text and Summary; 597164):** pI defined as the pH where the amino acid "exists as a zwitterion"/"(pure zwitterion)"; contradicts zwitterion at pH 7.4. Use "no net charge".
- **CH-B-503 (S2, Ch 10, 597165 Problem 10.60):** figure alt text names alanine, cysteine, glycine, giving away part (a) and through it (b)–(e) for screen-reader users.

## Vertical trace: ester recognition (Ch 6) → ester hydrolysis (6.8) → triacylglycerol hydrolysis/saponification (9.2) → lipid digestion (13.3/15.1)

1. **Recognizing the carbonyl/ester (6.1, 6.5): strong.** Figure 6.1.3 contrasts acid/ester/amide/acid chloride; "find the C=O; that side came from the acid"; Problem 6.49 with per-choice feedback.
2. **Predicting ester hydrolysis (6.7–6.8): strong and well scaffolded.** Acid (catalyst, reversible) vs base (reactant, salt, complete) table, the "cut the bond between the carbonyl C and the O next to it" step, drilled about 9 times in 6.12. One slip: the 6.11 summary writes acid hydrolysis with a one-way arrow (CH-B-104).
3. **Ch 6 → Ch 9 joint: present as statements, missing as practice.** 6.8 shows tristearin + 3 NaOH (Figure 6.8.2) and says "esterases and lipases do the same job at pH 7.4", but it gives no section pointer to 9.2/13.3/15.1, never says the product is a carboxylate at pH 7.4 (6.10 teaches that rule), and no Ch 6 item asks for hydrolysis of a di- or triester or for counting waters/NaOH (CH-B-108). Amide hydrolysis (7.7) says "works just like esters" but never cites 6.8 or contrasts which product becomes a salt (Ch 7 Bridge 1).
4. **TAG hydrolysis/saponification (9.2): good conceptually, weak procedurally.** "Everything you learned about esters in Chapter 6 applies"; saponification as hydrolysis + neutralization, 1 mol base per ester. But the 6.8 cut is never shown on a TAG, and three in-figure "predict the products" reactions have no answers (CH-B-403, CH-B-413).
5. **Ch 9 → digestion: asides forward, explicit links back.** Forward: only "(Chapter 15)" asides (9.2 lipase "stops partway … monoacylglycerol", Guide WE5, 9.65(c), 9.6 bile salts); no Ch 9 item asks for pancreatic-lipase products. Back: 13.3 (bile salts emulsify, lipase hydrolyzes), 15.1 ("Compare saponification in Chapter 9: same ester hydrolysis, but at body pH with an enzyme instead of hot NaOH", the best single link), 15.2.
6. **Convention conflict to settle:** 13.3 and Cumulative 9.1 tell students to write fat digestion as glycerol + 3 fatty acids; 9.2, WE5, 9.65, 15.1, 15.2 teach that pancreatic lipase stops at a 2-monoacylglycerol (CH-B-412). Suggested CONVENTIONS.md line: "complete hydrolysis (acid, NaOH, or lipase in fat cells) → glycerol + 3 fatty acids/salts; pancreatic lipase in digestion → 2 fatty acids + 2-monoacylglycerol."

Bridges that close the chain: Ch 6 Bridge A (hydrolyzing a triester, triacetin/tributyrin), Ch 9 Bridge B (the 6.8 cut on a TAG, then pancreatic lipase on a mixed TAG), Ch 9 Bridge A (tube-feeding emulsion, physical vs chemical change before lipase).

## Drafted bridges (index)

| Ch | Bridge | Placement |
|---|---|---|
| 6 | A: Hydrolyzing a triester (triacetin: acid / NaOH / lipase at pH 7; tributyrin transfer) | 6.8, after Example 2 |
| 6 | B: Case Question 6.4, the aspirin burn | 6.11 Clinical Update |
| 7 | 1: Same cut, different salts: esters (6.8) vs amides | 7.7 after products table |
| 7 | 2: Which nitrogen picks up H⁺? (procaine; lidocaine transfer) | 7.3 or Guide |
| 8 | A: Why bacteria can't use xylitol (enzymes, not the missing C=O); sorbitol vs xylitol transfer | 8.5 box (fixes CH-B-301) |
| 8 | B: Maltodextrin in sports drinks / tube-feeding formula (enzymes, osmotic particles, weak Benedict's) | 8.7 or 8.9 |
| 9 | **A (required): oil, water and lecithin in a tube-feeding formula (polarity, IMFs, emulsifier)** | end of 9.3 or 9.8 Clinical |
| 9 | B: Cutting a TAG the 6.8 way, then pancreatic lipase on a mixed TAG | 9.2 Example 1 + 9.8 |
| 10 | A: Case Question 10.4, why albumin stays in the blood | 10.11 Clinical Update |
| 10 | B: "How far from the pI?" (alanine at pH 1, 5, 7.4) | 10.2 (fixes CH-B-501) |

Full text of each bridge, with answers and feedback, is in the chapter sections below.

---

## Chapter 6: Carboxylic Acids and Esters

### Counts
- Pages reviewed: 15 of 15 (opener 597044; sections 6.1–6.10, 597109–597118; Chapter Guide 597119; Practice Problems 597120; Practice Games 597236).
- Items I solved myself before reading the printed answer: 119 in total.
  - 3 readiness checks on the opener.
  - 25 worked Examples and Exercises in the sections: 6.1 ×4, 6.2 ×1 (the ladder example), 6.3 ×1, 6.4 ×4, 6.5 ×8 (including Think-about-it and the three Lecture examples), 6.6 ×1, 6.8 ×5, 6.9 ×1.
  - 13 in the Chapter Guide: 5 Worked Examples, 3 Case Questions, 5 Practice exercises.
  - 78 in Practice Problems: 72 problems plus 6 cumulative.
- Disagreements with the printed answers: none on the key. Three issues with answer text or wording: CH-B-101, CH-B-104, CH-B-110.
- Data I checked: about 70 alt texts and captions, the 6.3 and 6.6 data tables (mp, bp and molar mass of 18 compounds), the enamel dissolution equation (atoms and charge balance), and the PET and aspirin-synthesis schemes.
- Not verifiable from the snapshot:
  - The Try-It widgets (t/5971xxa) and the Practice Games / Final Boss / Proton Patrol / Bond Voyage! sets on 597236, because they load from external pages not in pages/live.
  - The ADAPT set (55 items).
  - The videos.
  - The Experiment 6 and 10 lab manuals and simulations. This is why CH-B-101 is only medium confidence.
- Findings: 11 in total (S1 0, S2 0, S3 11).
  - CONFIRMED ERROR: 2 (both S3).
  - AMBIGUOUS: 2.
  - FEEDBACK: 3.
  - PEDAGOGY: 4.
- Claims listed: 38 (claims_6-10 ids CLM-6-01 to CLM-6-38).

The chemistry of Chapter 6 is sound. Every name, equation, product, bp/solubility ranking and table value I checked is right, to within normal handbook variation. The findings are about consistency, accessibility and the missing bridge to digestion.

### Learner walk (Chapter 6)
A CHEM 3A graduate opens the chapter and meets three readiness checks:
- ethanol → acetic acid;
- acid + NaOH → salt + water;
- aldehyde recognition.

Each has an answer and a review pointer, so the recall needed (oxidation ladder, neutralization) is surfaced and repaired at the start. Rosa's case (aspirin burn, vinegar-smelling aspirin, plaque lactic acid) and the Pharmacist spotlight (esters, prodrugs, pH-dependent charge) set up three threads, and the chapter really does resolve two of them:
- the vinegar smell (ester hydrolysis, 6.8, with a "Your turn" right at the aspirin box);
- lactic acid at the enamel (weak-acid ionization, 6.4, with the hydroxyapatite equation and the 5.5 critical pH).

The burn itself is never asked about (CH-B-109).

Modeling is strong:
- Every reaction family gets a source Example, an Exercise with a hidden answer, a Lecture Connection restatement, a Professor Tip naming the classic error ("Treating H⁺ like NaOH"), and a Try-It.
- The "find the C=O, split at the single-bonded O" heuristic is repeated in 6.5, 6.7, 6.8 and the Guide. That makes the step from naming to hydrolysis nearly automatic.

Help fades properly in 6.12:
- single-step naming and products (6.14–6.48);
- then analysis (6.49–6.56);
- then multi-part clinical and integrative items (6.57–6.62, 6.70–6.71) with no scaffold.

Feedback for recovery is good where it exists: the MC items have per-choice reasons (6.49–6.52, 6.66), and Find-the-Error 6.72 ends with "Review: Section 6.5". The short-answer items give only the final answer, so a student who gets 6.36 wrong sees "sodium propanoate + 1-pentanol" with no reason. Adding a short "why" to the 6.29–6.38 answers would help, but this is minor.

The one place a student is truly asked to transfer to a new structure is 6.70 (a hydroxy ester with an alkene). It is well built.

What is missing is any practice on a molecule with more than one ester. Students need that skill in Chapter 9 (CH-B-108).

### Vertical trace, Chapter 6 part: carbonyl/ester recognition → ester hydrolysis
1. **Recognizing the group.** 6.1 introduces the acyl family. Figure 6.1.3 contrasts acid, ester, amide and acid chloride, and the condensed-formula rule ("first O after the C is the C=O") is stated. 6.5 adds two-word naming and "find the C=O; that side came from the acid". Problem 6.49 tests recognition, with per-choice feedback. Solid.
2. **Making it (6.7).** Fischer esterification, the water bookkeeping, Le Chatelier, lactones and thioesters, and the aspirin synthesis. The Professor Tip "erase –OH, erase H, join" is the mirror of the hydrolysis rule.
3. **Predicting hydrolysis (6.8).**
   - The source examples cover acid hydrolysis (ethyl butyrate) and KOH hydrolysis (methyl benzoate).
   - The acid-versus-base comparison table states catalyst versus reactant, products, reversibility, and the HCl step to recover the acid.
   - Professor Tip; Exercises.
   - 6.12 drills it ×9 (6.33–6.38, 6.53, 6.61, 6.70).
   - Clear and well scaffolded.
4. **Forward links that exist.**
   - 6.8 table: "Making soap from fats (Chapter 9)".
   - 6.8 text and Figure 6.8.2: tristearin + 3 NaOH → glycerol + 3 sodium stearate, with "One NaOH is used up for each ester", plus soap and micelles.
   - 6.8 text: "In the body, enzymes called esterases and lipases do the same job at pH 7.4".
   - 6.11 Summary 7 repeats that line. The Key Term "hydrolysis" says "Digestion is hydrolysis."
   - 6.9 points ahead to phospholipids (Chapter 9).
5. **Forward links that are missing.**
   - No section pointer from 6.8 to 9.2 (fats/saponification), 13.3 (Stage I digestion) or 15.1 (lipid digestion).
   - The pH-7.4 enzyme sentence never says the acid product is a carboxylate there, even though 6.10 teaches that rule two pages later.
   - Figure 6.8.2 (the triester) is shown but never practiced. No Example, Exercise or Practice Problem in Chapter 6 asks for the products of hydrolyzing a molecule with two or three esters, or for how many waters or NaOH it uses.

   The ideas a student needs in 9.2 and 15.1 are all present in Chapter 6, but students are not asked to connect them. (In the other direction, 9.2 does call back to "the same salt-solubility idea from Chapter 6", and 15.1 states the incomplete lipase hydrolysis to a 2-monoacylglycerol. Those belong to the Ch 9 and Ch 15 reviews.)

### Drafted bridges

**Bridge A (Section 6.8, after Figure 6.8.2, or as a 6.12 problem): Three esters, one molecule** (fixes CH-B-108)

> **Example: Hydrolyzing a triester**
>
> **Problem.** Triacetin (glyceryl triacetate) is a small fat-like molecule used as a food additive: glycerol, HOCH₂–CH(OH)–CH₂OH, with each –OH esterified by acetic acid. Give the products when triacetin is (a) heated with water and an acid catalyst, (b) heated with excess NaOH, and (c) hydrolyzed by a lipase in the small intestine at about pH 7. How many water molecules or NaOH units are used in each case?
>
> **Solution.** Find each C=O and cut the single bond between that carbon and the oxygen next to it, three times. The C=O side of each cut is an acid part (acetate, two carbons). The other side of all three cuts is the same molecule, glycerol.
> (a) Triacetin + 3 H₂O ⇌ glycerol + 3 CH₃COOH (acetic acid), with H⁺ as a catalyst. It uses three waters and is reversible.
> (b) Triacetin + 3 NaOH → glycerol + 3 CH₃COO⁻Na⁺ (sodium acetate). Three NaOH are used up, one per ester, and the reaction goes to completion.
> (c) The enzyme does the same three cuts with water, but at pH 7 each acetic acid gives up its H⁺ (Section 6.10), so the products are glycerol and three acetate ions.
>
> **Check.** Count carbons: glycerol has 3 and three acetates have 6, so 9 in all, which is the same as triacetin, C₉H₁₄O₆. The alcohol part always comes out as the free alcohol, whatever the reagent.
>
> **Looking ahead.** Replace each two-carbon acetate with a long fatty acid chain and you have a triacylglycerol, a fat or oil. Making soap from one is Section 9.2. Digesting one is Section 15.1, where pancreatic lipase usually cuts only the two outer esters.

**Transfer question (for 6.12):** A triester of glycerol carries three butanoate groups (tributyrin, found in butter). Write the products of its saponification with NaOH and state how many NaOH are consumed.
*Answer:* Glycerol + 3 sodium butanoate (CH₃CH₂CH₂COO⁻Na⁺); 3 NaOH, one per ester.
*Feedback if a student writes butanoic acid:* "NaOH is a reactant, not a catalyst. Any acid that forms is neutralized at once, so base hydrolysis gives the salt (Section 6.8)."
*Feedback if a student writes one product molecule per ester for the alcohol side:* "All three ester oxygens belong to the same glycerol, so there is only one alcohol product."

**Bridge B (Clinical Update, Rosa Part 6): the aspirin burn** (fixes CH-B-109)

> **Case Question 6.4.** Rosa held an aspirin tablet against her gum until it dissolved there. Aspirin is a weak acid (its –COOH group). Use Section 6.4 to explain why a tablet held in one spot can burn the tissue, while the same tablet swallowed with a glass of water does not burn the mouth.
>
> *Answer.* The –COOH group of aspirin gives up H⁺ to water: RCOOH + H₂O ⇌ RCOO⁻ + H₃O⁺. Only a small fraction ionizes at any moment, but as H⁺ is used up, more aspirin ionizes to replace it. Held against the gum, the solid tablet keeps feeding acid into the small amount of moisture on that one patch, so the pH there stays low long enough to damage the surface cells. Swallowed with water, the acid is diluted and carried away, so no single spot stays acidic.
>
> *Feedback if a student says "because aspirin is a strong acid":* "Aspirin is a weak acid, like every carboxylic acid. The damage comes from a weak acid held in one place for a long time, not from complete ionization."

## Chapter 7: Amines and Amides

### Counts

- Pages reviewed: 15 (opener 597045; sections 7.1 to 7.11, 597121 to 597131; Chapter Guide 597132; Practice Problems 597133; Practice Games 597237).
- Re-solved before reading the printed answer: 29 worked examples (section examples, Lecture Connection examples, "Check yourself", "Think about it", "Your turn", and the five Chapter Guide examples), 30 exercises (3 readiness checks, 7.1 Ex 1 to 6, 7.3 Ex 1, 7.4 Ex 1, 7.7 Ex 1, 7.11 Ex 1 to 8, 3 Rosa case questions, 7 Chapter Guide practice items) and 83 practice problems (7.1 to 7.77 plus Cumulative 7.1 to 7.6). That is 142 items in all. My answers disagreed with the key on 0 items for chemistry. 2 keys have feedback or stem problems: 7.54(b) and 7.58(a).
- Structures and alt texts interpreted: about 75 image alt texts, plus about 10 data tables, which I checked against literature boiling and melting points. No answer leaks in a Try-It or exercise. The alt text for Example 3 in 7.1 says "(meta)", but it belongs to a worked example, so that is acceptable.
- Could not verify:
  - The rendered SVG structures. They are not in the repo. I judged them by alt text only, so I could not check whether glutamate and GABA in 7.11 are drawn with consistent charges.
  - The interactive Try-It sets, the ADAPT bank of 52 items, the games and the virtual lab.
  - The numbers in the sourced statistics. I did not research them; they are listed in claims_6-10 (CLM-7-xx).
- Findings: 12 (S1 0, S2 1, S3 11). By type: 4 CONFIRMED ERROR, 2 AMBIGUOUS, 1 FEEDBACK, 5 PEDAGOGY. Claims logged: 44.

### Learner walk (Chapter 7)

A CHEM 3A graduate opens the chapter with Rosa. She gets lidocaine hydrochloride for a deep cleaning, and it works poorly next to an inflamed pocket. The Career Spotlight (dental hygienist) names lidocaine, articaine and benzocaine. The readiness check makes the student recall the Brønsted–Lowry base, esterification and NH3 + H+ → NH4+. That is exactly the 3A chemistry the chapter needs.

Section 7.1 models classification by counting the carbons on N. The Professor Tip contrasts this with how alcohols are classified, which heads off the most common transfer error.

Section 7.3 is where the model is richest. It gives the amine + water and amine + HCl equations, a fully worked diphenhydramine hydrochloride example, and the Dental Hygiene box with the qualitative lidocaine bar chart (cartridge, then tissue at pH 7.4, then abscess). Rosa's Case Question 7.3 can be answered completely with that box, so the case question is answerable with this chapter's chemistry.

Help fades in a sensible order: worked example, then Try-It, then the Chapter Guide's five exam-style examples, then 83 practice problems. Problem 7.56 (periapical abscess) is a near-transfer of the Rosa case. Cumulative 7.5 (PABA at pH 7.4) is a true far-transfer: it makes the student combine "acid → carboxylate" with "aromatic amine stays neutral".

For feedback, every answer explains its reasoning and many explain why the distractors are wrong (7.47, 7.48, 7.61, 7.62, 7.72). That lets a student recover from a specific misconception. However, only the Find-the-Error item points back to a section ("Review: Section 7.6"). A student who misses 7.12 or 7.52 is not told to reread 7.7.

The weakest point is the move from "an amine is basic" to "which nitrogen in this drug is basic?". The rules (aromatic amines are weak, amide N is not basic, ring N–H is not basic) are spread over 7.3, 7.4 and 7.8 with no decision step. The student meets that decision cold in 7.54(d), in Cumulative 7.5, and then in Chapter 10.

**Does 7.7 link back to ester hydrolysis (6.8)?** Only implicitly. The Professor Tip says "It works just like esters", and the text says amides need harsher conditions than esters. But 7.7 never cites Section 6.8 or Chapter 6; only 7.6 and 7.10 mention Chapter 6. It also never sets the two reactions side by side to show where they differ: in acid, an ester gives no salt and the acid is a catalyst, while an amide gives an ammonium salt and the acid is used up.

### Drafted bridges

#### Bridge 1 (for 7.7, after the products table): "Same cut, different salts: esters (Section 6.8) vs amides"

You already know how to hydrolyze an ester (Section 6.8). An amide is cut in exactly the same place, the bond between the C=O carbon and the atom after it. What changes is what the second piece does afterward.

| | Ester: methyl acetate, CH3COOCH3 | Amide: N-methylacetamide, CH3CONHCH3 |
|---|---|---|
| Cut | C(=O)–O | C(=O)–N |
| In acid (HCl, H2O, heat) | CH3COOH + CH3OH. Neither piece is a salt: methanol is not a base. The acid is only a catalyst. | CH3COOH + CH3NH3+ Cl−. Methylamine is a base, so it grabs H+. The acid is used up. |
| In base (NaOH, H2O, heat) | CH3COO− Na+ + CH3OH | CH3COO− Na+ + CH3NH2 |
| In the body (enzyme, pH 7.4) | CH3COO− + CH3OH | CH3COO− + CH3NH3+ |

The rule: after the cut, ask "is either piece an acid or a base?" A carboxylic acid is neutralized by base. An amine is neutralized by acid. An alcohol is neither, so it never becomes a salt.

**Try it.** Ethyl propanoate and N-ethylpropanamide are each heated with HCl in water. Which one gives a salt? Give all the products.

**Answer.** Only the amide gives a salt. Ethyl propanoate gives propanoic acid + ethanol. N-ethylpropanamide gives propanoic acid + ethylammonium chloride, CH3CH2NH3+ Cl−.

**If you missed it.** If you wrote "ethyl chloride" or "ethanol hydrochloride" for the ester, remember that an alcohol O–H is not basic enough to keep an H+ (Section 6.10). If you wrote free ethylamine next to HCl, the amine is a base and the acid is right there to protonate it (Section 7.3).

**Looking ahead.** This is the reaction your digestive enzymes carry out on every peptide bond (Chapter 10; protein digestion in Chapter 15). It is also why the fats in Chapter 9 come apart like esters, not like amides.

#### Bridge 2 (for 7.3, or as Chapter Guide Example 6): "Which nitrogen picks up H+?"

Not every nitrogen is a base. Before you put a + charge on an N, run three checks:

1. **Is the N bonded to a C=O?** Then it is an amide N. The C=O holds its lone pair, so it is not basic.
2. **Is the N bonded directly to a benzene ring, or is it an N–H inside a five-membered aromatic ring (pyrrole, indole)?** The ring shares the lone pair. An aniline-type N is a very weak base and stays neutral at pH 7.4. A pyrrole-type N–H is not basic at all.
3. **Otherwise (an alkyl amine, 1°, 2° or 3°)** it is basic. At pH 7.4 it is mostly –NH3+ (or R3NH+). A quaternary N+ is already charged and is not a base.

**Worked example: procaine.** Procaine is H2N–C6H4–C(=O)–O–CH2CH2–N(CH2CH3)2. It has two nitrogens.
- The H2N on the ring fails check 2. It stays –NH2 at pH 7.4.
- The N(CH2CH3)2 at the end is a 3° alkyl amine (check 3). It is the basic site, and it is the N that is protonated in procaine hydrochloride.
- So at pH 7.4 most procaine is H2N–C6H4–COO–CH2CH2–NH+(CH2CH3)2: one + charge, on the chain nitrogen only.

**Your turn.** Lidocaine has an amide N (bonded to the C=O and to the ring) and an N(CH2CH3)2 group. Which nitrogen carries the H+ in lidocaine hydrochloride?

**Answer.** The N(CH2CH3)2, a 3° alkyl amine. The amide N fails check 1.

**If you missed it.** If you protonated the amide N, look for the C=O next to it; that is the "amides are not basic" rule of Section 7.4. If you put a + on a ring NH2, recall from Section 7.3 that aniline-type amines are much weaker bases. That is why benzocaine, which has only that kind of N, cannot be sold as an injectable hydrochloride.

## Chapter 8: Carbohydrates

### Counts
- Pages reviewed: 11 (597046 opener; 597134–597140 sections 8.1–8.7; 597141 Chapter Guide; 597142 Practice Problems; 597238 Practice Games).
- Items re-solved before reading the printed answer: 127 (readiness check 3; section Examples/Exercises/Try-It-style worked problems and "Your turn"/"Think about it" items 24; Chapter Guide 5 worked examples + 3 Rosa case questions + 8 exercises; Practice Problems 8.1–8.81, 3 board-style case questions, 6 cumulative problems). Printed answers agreed with mine on all keyed items; no wrong key found. One stem is underdetermined (8.56, CH-B-303).
- Structures / alt texts interpreted: 55 non-QR images (54 distinct; Figure 8.7.6 has a wide and a phone copy with identical alt text, which is a responsive pair, not a defect). All Fischer and Haworth descriptions used in problems (Sugar X, Sugar Y, Disaccharides W and Z, maltose, cellulose, amylopectin, β-D-fructofuranose, α-L-galactose, β-L-glucose, α-D-mannose) were checked position by position: all consistent with D/L, right→down/left→up, and α = trans / β = cis to the CH2OH.
- Not verifiable: the actual image pixels (I worked from alt text). In particular Figure 8.6.3 (sucrose): the alt text gives the fructose ring as "OH up on carbon 3, down on carbon 4", which is correct for β-D-fructofuranose drawn in standard orientation; if the image uses the common flipped drawing of the fructose unit, the alt text would need to match it. Interactive Try-It sets and games (t/597135a etc.) were not opened.
- Findings: 13 (S1: 1; S2: 0; S3: 12). By type: CONFIRMED ERROR 5, AMBIGUOUS 1, FEEDBACK 4, PEDAGOGY 3. Claims logged: 44 (CLM-8-01 … CLM-8-44).

### S1/S2 findings
- CH-B-301 (S1, high): 8.5 dental box, Problem 8.63(c) and Cumulative 8.6(a) teach that sugar alcohols are not fermented *because* they have no C=O ("Reduction of one carbon is the whole difference between a sugar that feeds plaque and one that does not"). False cause: S. mutans ferments mannitol and sorbitol (a standard ID test), and the same box says sorbitol is fermented slowly. Xylitol's benefit is about missing bacterial enzymes, not a missing carbonyl.

### Learner walk (Chapter 8)
A CHEM 3A graduate opens Chapter 8 with Rosa learning carbohydrate counting (starch → glucose, cellulose fiber not digested, sucrose → glucose + fructose, xylitol gum) and a Registered Dietitian spotlight. The readiness check correctly recalls Chapter 5 (hemiacetal, chiral carbon, Tollens'), and the Lecture Connection promises "all the chemistry is chemistry you already own", which the chapter keeps: 8.2 models classification and D/L with two fully worked Fischer examples that include a Check step, 8.4 models Fischer → Haworth in a named three-step routine with α/β, ketose and L-sugar examples, and 8.5–8.6 reduce "reducing sugar" to one question (is there a free hemiacetal?). Help fades well: the Chapter Guide gives five worked examples, then bare exercises, then 8.9 moves from recall MC to figure-analysis items (Sugar X, Disaccharide Z) and integrative items (8.66–8.67) that ask for reasoning, each with a full explanation and many with a "why the other choices are wrong" line, so a student who misses one can recover. Two places weaken recovery: the 8.4 Haworth → Fischer back-conversion has no worked example on the section page (only a one-line galactose prompt), yet 8.62 and Disaccharide W require it; and the only feedback a student gets on *why* xylitol helps teeth is the wrong causal rule (CH-B-301), which they will reuse on any "can bacteria ferment X" question. The Rosa questions (8.1 how a sugar alcohol is made; 8.2 why starch but not cellulose is digested; 8.3 is sucrose reducing) are all answerable from the chapter and the answers are correct; the xylitol part of her story is resolvable only to the level "xylitol is a reduced sugar", and the chapter currently attaches the wrong reason to that. The "new problem" a student is ready for at the end: an unseen disaccharide drawn in Haworth form (monomers, link, reducing or not, hydrolysis products). The book's transfer items (cellobiose W, isomaltose Z, lactulose) prepare them for this well. The chapter does not connect glycosidic hydrolysis forward to Stage I digestion (13.3) beyond enzyme names in tables, and it never asks why formulas and drinks use partly hydrolyzed starch rather than glucose (Bridge B below).

### Drafted bridges

**Bridge A (replaces the xylitol reasoning; worked step + transfer question; place in 8.5 after the Dental Hygiene box)**

*Why can't plaque bacteria use xylitol?* It is tempting to say "no C=O, so nothing to ferment", but that only explains the lab test. Benedict's reagent needs a C=O to oxidize, so every sugar alcohol tests negative. Bacteria are different: they ferment whatever their enzymes can handle. Many bacteria first oxidize a sugar alcohol back to a sugar, and Streptococcus mutans does this with sorbitol and mannitol, slowly. What S. mutans does not have is a working pathway for xylitol, so xylitol gives it no energy and no acid.

Try it. Sorbitol and xylitol are both sugar alcohols with no C=O. (a) Which one gives a positive Benedict's test? (b) A hygienist says sorbitol gum is "less harmful than sugar gum but not as good as xylitol gum." Explain using enzymes, not functional groups.

Answer. (a) Neither. With no aldehyde or ketone there is nothing for Cu²⁺ to oxidize. (b) Plaque bacteria have enzymes that ferment sorbitol slowly, so a little acid forms. They have no useful pathway for xylitol, so almost no acid forms.

Feedback if a student answers "neither can be fermented, because neither has a C=O": "Check the box above. Sorbitol has no C=O, yet bacteria still ferment it slowly. Whether a test tube turns red depends on the functional group. Whether a bacterium can use a molecule depends on its enzymes."

**Bridge B (transfer question linking glycosidic hydrolysis and osmosis to Chapter 13 digestion; place at the end of 8.7 or in 8.9 Clinical and Integrative)**

Many sports drinks and tube-feeding (enteral) formulas use maltodextrin, a short starch chain of about 5 to 20 glucose units joined α(1→4), in place of an equal mass of glucose.
(a) Which enzymes will hydrolyze maltodextrin in the small intestine, and what is the final product?
(b) 10 g of glucose and 10 g of maltodextrin give the same glucose after digestion. Which solution has more dissolved particles in the bottle, and why does that matter for water movement in the gut? (Hint: the lactose-intolerance box in 8.6 and osmosis in 9.5.)
(c) Would maltodextrin give a strong or a weak Benedict's test compared with the same mass of glucose?

Answer. (a) Pancreatic amylase cuts the α(1→4) links into maltose and short pieces; maltase (and the other brush-border enzymes) finishes the job, giving glucose (Section 13.3 covers this as Stage I of catabolism). (b) Glucose. Each maltodextrin molecule carries many glucose units but counts as one particle, so the same mass gives far fewer particles. Fewer particles means a lower osmotic pull, so less water is drawn into the gut. This is the same reason undigested lactose causes diarrhea. (c) Weak. Each chain has only one free hemiacetal (the reducing end) for 5 to 20 glucose units, so there is much less aldehyde per gram than in glucose, where every molecule can open.

Feedback for the common error "they have the same number of particles because they give the same glucose": "Count particles before digestion. Hydrolysis happens later, in the intestine. In the bottle, one chain of ten glucose units is one particle, not ten."

## Chapter 9 (Lipids): review fragment

### Counts

- Pages reviewed in full: 11 (597047 opener, 597144–597149 sections 9.1–9.6, 597150 Chapter Guide, 597151 Practice Problems, 597239 Practice Games). Read only for the vertical trace: 597191 (13.3), 597211 (15.1), 597212 (15.2).
- Items I solved before reading the printed answer: about 115. That covers 3 readiness checks; 9.1 Examples 1–4 and the melting-point Tip; 9.2 Examples 1–2 and "Think about it"; 9.3 Example 1 and "Your turn"; Practice 9.4 (3 parts); 9.6 Example 1 (Rosa's panel); Guide Worked Examples 1–5, Exercises 1–8 and Case Questions 9.1–9.3; Problems 9.1–9.73; Case Set 9.1–9.3; Cumulative 9.1–9.6.
- Printed answers wrong: 0. Every printed key and worked number checked out (carbon counts, omega numbers, mol H2, mol base, Friedewald 226 and 152 mg/dL, products).
- Structures interpreted: about 45 figure alt texts and condensed formulas (fatty acids, TAGs, waxes, phospholipids, sphingomyelin, steroids, eicosanoids). I checked the alt texts and condensed formulas for atom counts and charges. I did not look at the images themselves. No alt text gives away a practice answer. The duplicate alts on the MS and RBC figures are phone/wide variants, and one of each pair is hidden with display:none, so a screen reader reads it once.
- Not verifiable: the embedded Try It sets, Lipid Lab, Final Boss and the ADAPT set (66 items) run online and are not in the page HTML.
- Findings: 14 (CH-B-401 to 414). S1: 0. S2: 1. S3: 13. By type: CONFIRMED ERROR 3 (401 S2, 402, 407), FEEDBACK 7, AMBIGUOUS 1, PEDAGOGY 3.
- Claims needing a source: 64 (CLM-9-01 to 64). About 20 of these already have an inline source. The ones with no source that matter most:
  - MS prevalence (CLM-9-42)
  - "Heart disease ... one in five deaths" (CLM-9-50)
  - Propofol "most common drug" (CLM-9-36)
  - Butter saturated fat and the LDL claim (CLM-9-25 and 26), sourced only to a Harvard blog article

### S2 finding

- CH-B-401 (597145 9.2 Lecture; 597144; 597150): the page says "A fat is solid ... because most of its fatty acids are saturated (beef tallow, butter, lard)". The page's own Table 1 shows lard is 42% saturated and tallow 46% saturated, so neither is mostly saturated. The rule should be relative: a fat has a higher proportion of saturated chains than an oil.

### Learner walk (Chapter 9)

The readiness check asks a CHEM 3A + Ch 1–8 student to recall three things: saponification (6.8), "nonpolar chains don't dissolve" (2.6), and cis versus trans (3.2). These are exactly the tools the chapter uses.

Rosa's Part 9 opener gives real numbers: LDL 142, HDL 38, TG 230. The Career Spotlight (clinical laboratory scientist) ties every value on that report to a lipid. 9.1 rebuilds melting point from dispersion forces and packing, and then adds the new notation (18:1, the omega count, α/β/ω). Each example has a "Check" step, and help fades well from there:

- Example 2 (omega numbering) is fully worked with a two-way figure.
- Example 3 (palmitoleic acid) asks the student to do all four labels.
- Guide WE2 (EPA from a supplement label) and Problem 9.54 (erucic acid, from a table) are true transfer.

The TAG strand goes from the 9.2 Lecture (condensation, then hydrolysis, then saponification) to Example 1 (a mixed TAG with KOH) to Guide WE5 (lipase in a fat cell) to Problem 9.65 (a mixed TAG, acid versus NaOH, plus a note about intestinal lipase). Feedback is strong: most practice answers explain the reason, and Common Mistakes and Find-the-Error 9.73 target the "salts versus acids" slip directly.

The weak spots are:

- three in-figure "predict the products" reactions in 9.2 that have no answers (CH-B-403);
- the main fat-versus-oil statement, which the student's own table contradicts (CH-B-401).

The Rosa case can be resolved with chapter chemistry. 9.6 Example 1 uses the Friedewald formula to get her total cholesterol (226) and compares every value with the targets, and Case Questions 9.1–9.3 ask what a triglyceride is, what omega-3 means, and what LDL versus HDL means. Her literal question, though ("why is cholesterol called 'bad' when my body needs it?"), is never answered in so many words in Ch 9. The clinching sentence, "the cholesterol molecule is the same in both", only appears in 15.1 (CH-B-405).

Two further links are left for the student to make alone:

- why her high TG (230) and the omega-3 advice belong together (9.2 says "prescription omega-3 lowers triglycerides", and 15.1 says it again);
- why "high triglycerides and low HDL are common in type 2 diabetes" (explained only in 15.1).

### Vertical trace, Ch 9 part: ester → TAG hydrolysis/saponification → lipid digestion

- **Reuse of 6.8.** 9.2 states the link in general terms: "This is Fischer esterification three times over, so everything you learned about esters in Chapter 6 applies." Saponification is then explained as "two steps in one: hydrolysis ... followed by an acid–base neutralization", with "One mole of base is used per ester". 9.1 Example 4 (wax) checks itself with "the same rule as for every ester in Chapter 6", and Problem 9.59 is labeled "Integrative (Chapter 6 esters)". The opener's readiness check points to Section 6.8.
- **What is missing.** The 6.8 procedure ("Find the C=O and cut the single bond between that carbon and the oxygen next to it") is never applied visibly to a triacylglycerol. Example 1 says "Each of the three ester bonds is split by one OH−" but never shows which bond, or that the glycerol O stays on glycerol (CH-B-413). Students can memorize "glycerol + 3 salts", but they have nothing to work from for partial hydrolysis (pancreatic lipase) or for phospholipids.
- **Bridge forward to digestion, in Ch 9.** It exists, but only as asides:
  - 9.2: "During digestion, pancreatic lipase in the small intestine stops partway: it releases 2 fatty acids and leaves a monoacylglycerol (Chapter 15)."
  - Guide WE5 Check: "Digestion in the small intestine is different: pancreatic lipase removes only the two outer fatty acids (from C1 and C3) and leaves a monoacylglycerol (Chapter 15)."
  - Problem 9.65(c): "In the intestine, pancreatic lipase would stop partway, leaving a monoacylglycerol (Chapter 15)."
  - 9.6 Bile Salts: "Bile salts emulsify dietary fat, breaking large globules into tiny droplets so that water-soluble lipase can reach the ester bonds", with Problems 9.58 and Cumulative 9.6 on steatorrhea.

  No Ch 9 item asks the student to write the products of pancreatic lipase (two fatty acids plus a 2-monoacylglycerol). Cumulative 9.1 even tells students to write complete hydrolysis for intestinal lipase (CH-B-412).
- **Bridge back from Ch 13/15.** It is explicit:
  - 13.3: "Fat digestion happens in the small intestine, where bile salts emulsify the fat and pancreatic lipase hydrolyzes the ester bonds of triacylglycerols ... fats in Section 15.1", plus a bookkeeping note: "write the products of fat digestion as fatty acids + glycerol".
  - 15.1: "the triesters of glycerol and three fatty acids from Chapter 9", "No bonds are broken yet; this is a physical change", and "Compare saponification in Chapter 9: same ester hydrolysis, but at body pH with an enzyme instead of hot NaOH."
  - 15.2: "Compare the incomplete hydrolysis by pancreatic lipase during digestion, which stops at a monoacylglycerol."

  The 15.1 sentence is the best single link in the sequence.
- **Verdict.** The chain is intact at the level of statements, and it is linked in both directions. The weak joint is procedural: 6.8's "cut this bond" skill is not shown on a TAG, and partial (lipase) hydrolysis is never practiced in Ch 9. Bridge B below closes that gap.
- **Inconsistency to reconcile.** 13.3 and Cumulative 9.1 say "write glycerol + 3 fatty acids". 9.2, WE5, 9.65, 15.1 and 15.2 say "monoacylglycerol". One sentence in the course conventions would settle it: "complete hydrolysis → glycerol + 3 FA; pancreatic lipase in digestion → 2 FA + monoacylglycerol".

### Drafted bridge A (required): oil, water and an emulsifier in a tube-feeding formula

Placement: the end of 9.3, after "Molecule in the Clinic: Propofol", or as a Problem in 9.8 under "Clinical and Integrative".

**Problem (Nursing / Dietetics).** A liquid enteral (tube-feeding) formula is mostly water, with dissolved sugars, proteins and salts. It also has a vegetable oil (a mixture of triacylglycerols such as triolein) and a small amount of soy lecithin (phosphatidylcholine).

(a) Suppose the same oil were stirred into the water with no lecithin and the container were left to stand. Predict what you would see, and explain it with polarity and intermolecular forces.

(b) Shaking the lecithin-free mixture hard breaks the oil into small droplets for a few minutes. Why do the droplets merge again?

(c) Describe how lecithin molecules arrange themselves on the surface of an oil droplet in the real formula. Say which part of lecithin faces the oil and which faces the water, and why.

(d) Why do lecithin-coated droplets stay spread through the liquid instead of merging?

(e) Is any covalent bond made or broken when lecithin disperses the oil? Compare this with what pancreatic lipase does to the same oil (Section 9.2).

**Answer.**

(a) The oil separates into a layer on top. Each TAG is almost entirely long nonpolar hydrocarbon chains, so oil molecules attract each other only by dispersion forces. Water molecules attract each other by strong hydrogen bonds. For oil to dissolve, water would have to give up some of its hydrogen bonds, and it would get back only weak dispersion contacts with the oil. So the water molecules stay together, the oil molecules stay together ("like dissolves like"), and the less dense oil (about 0.9 g/cm³) floats.

(b) Each droplet surface is oil touching water, where water has lost hydrogen-bonding partners. When two droplets touch and merge, there is less oil–water surface, so more water molecules get their hydrogen bonds back. The mixture keeps moving toward fewer, bigger droplets until the oil is one layer again.

(c) Lecithin is amphipathic. Its two nonpolar fatty-acid tails sink into the oil droplet, where they attract the TAG chains by dispersion forces. Its polar, charged head (phosphate −, choline +) stays in the water, where it is strongly attracted to polar water molecules and hydrogen-bonds with them. So the droplet ends up coated: tails in, heads out. This is the same head-and-tail logic as a soap micelle (9.2) and bile salts (9.6).

(d) The surface of each droplet is now polar and charged, so it attracts water instead of oil, and the coated droplets no longer need to merge to "hide" from water. The heads facing out also keep the oil cores of two droplets from touching. The result is an emulsion: tiny oil droplets spread evenly through water. That is why the formula looks milky, like the propofol and IV lipid emulsions in this section.

(e) No covalent bond changes. Lecithin only rearranges where molecules sit, which is a physical change. Pancreatic lipase is different: it hydrolyzes ester bonds, a chemical change that turns the TAG into fatty acids and a monoacylglycerol. In the body, bile salts first emulsify fat (physical), and then lipase hydrolyzes it (chemical) (Chapter 15).

**Feedback for common wrong answers.**

- "The oil dissolves because both are liquids." Being a liquid is not the test; the attractions are. Water's hydrogen bonds would be broken and only weak dispersion forces gained, so the two stay apart.
- "The oil sinks." Oils (about 0.9 g/cm³) are less dense than water, so the layer is on top.
- "Lecithin's head goes into the oil." It's reversed. The charged phosphate–choline head is the most polar part of the molecule, so it stays in the water. The nonpolar tails go into the oil.
- "Lecithin makes the oil molecules polar." The TAG molecules do not change. Only the droplet's surface becomes polar, because of the coat of lecithin heads.
- "Lecithin breaks down (digests) the fat." No ester bond is touched. That is lipase's job. Emulsifying only makes the droplets small; it is the step that gives lipase more surface to work on.

Scope note: this is a chemistry question about why a formula is made the way it is. Feeding schedules, formula choice and handling instructions come from the product label and the patient's care team, not from this problem.

### Drafted bridge B: cutting a triacylglycerol the 6.8 way, then partial hydrolysis by pancreatic lipase

Placement: add the worked step to 9.2 Example 1, and add the transfer question after Guide WE5 or in 9.8.

**Worked step (add to 9.2 Example 1 Solution).** Use the Section 6.8 rule once for each ester. Find each C=O. Cut the single bond between that carbonyl carbon and the oxygen next to it, which is the oxygen that belongs to glycerol. That oxygen stays on glycerol and becomes an –OH again, so glycerol comes back whole. The acyl part (R–C=O) picks up the OH from water or OH−: in acid or with lipase you get a carboxylic acid, and in KOH you get the potassium carboxylate. Three C=O means three cuts, three waters (or three OH−), and three acid pieces.

**Transfer question.** A triacylglycerol carries palmitic acid (16:0) on C1, oleic acid (18:1) on C2 and stearic acid (18:0) on C3. In the small intestine, pancreatic lipase cuts only the esters on C1 and C3. (a) Write the products. (b) How many water molecules are used? (c) How would the products differ if the same fat were heated with excess NaOH?

**Answer.**

(a) Palmitic acid, CH₃(CH₂)₁₄COOH, and stearic acid, CH₃(CH₂)₁₆COOH, are released. The oleic acid stays on the middle carbon as a 2-monoacylglycerol: HOCH₂–CH(O–C(=O)(CH₂)₇CH=CH(CH₂)₇CH₃)–CH₂OH.

(b) Two, one per ester cut.

(c) All three esters are cut, giving glycerol + sodium palmitate + sodium oleate + sodium stearate. That uses 3 NaOH, and the products are salts because the solution is basic.

**Feedback.**

- If you wrote glycerol + 3 fatty acids for part (a): that is complete hydrolysis, which happens with acid or inside fat cells (Guide WE5). Intestinal lipase stops at the monoacylglycerol, and the middle ester stays.
- If you wrote sodium salts for part (a): no NaOH is present. Lipase works at body pH, so write the acids (Section 9.2).
- If you put the C1 oxygen on the fatty acid: the oxygen between C=O and glycerol belongs to glycerol and stays with it. The cut is on the carbonyl side of that oxygen (Section 6.8, Example 2).

## Chapter 10: Amino Acids and Proteins

### Counts
- Pages reviewed: 15 of 15 (597048 opener; 597154–597165 = 10.1–10.12; 597240 = 10.13 Practice Games). Read from stripped text; HTML checked for 4 figures.
- Items re-solved before reading the printed answer: about 126. That is 20 worked examples, Try-It/Your-turn/Think-about-it and Practice boxes in 10.1–10.10; 16 Chapter Guide items (5 worked examples, 3 Rosa case questions, 8 exercises); and 90 Practice Problems (10.1–10.81, Case Set 10.1–10.3, Cumulative 10.1–10.6). All printed keys agree with my answers. No wrong key found.
- Structures I interpreted: 6. Five are Bond Voyage drawings read through their alt text (Fig 10.1.3 threonine, Fig 10.4.4 GDA, Problem figs 10.1 and 10.2, Fig 10.2.1 alanine). I viewed one image directly (GHK, local PNG).
- Not verified:
  - Ball and Malik raster figures. They are not stored locally, so I judged them by their alt text only. This matters for CH-B-506.
  - Interactive Try-It widgets, Hands-on Labs and games. They run online and I did not open them.
- Findings: 18 in total, by severity: S1 0, S2 3, S3 15.
  - By type: 7 CONFIRMED ERROR, 3 AMBIGUOUS, 5 FEEDBACK, 3 PEDAGOGY.
  - The 7 confirmed errors: 1 S2 (CH-B-502) and 6 S3.
- Claims listed: 43 (CLM-10-01 … 43).

### Learner walk (Chapter 10)
A CHEM 3A graduate starts at the readiness check, which asks for exactly the right recall: –COOH becomes –COO⁻ and amines become –NH₃⁺ at pH 7, and amide formation.

**The opener.** Rosa's Part 10 brings two hooks: albumin in her urine, and collagen breakdown in periodontitis. The Career Spotlight is a respiratory therapist and hemoglobin.

**How help fades.** Modeling is strong and fades in a sensible order:
- 10.1 classifies side chains, with a worked example on reading the R group.
- 10.2 draws alanine and lysine at three pH values.
- 10.4 gives a build-the-backbone-first drawing routine for Gly-Asp-Ala.
- 10.6 names peptides and gives their hydrolysis products.
- 10.8 pairs side chains to name the interaction.
- 10.10 matches each denaturing agent to the interaction it breaks.

Help then fades through the Chapter Guide's short exercises into the Practice Problems. These run from recognition MC, to analyze/compare items (10.59–10.62), to clinical integratives (10.63–10.68), a board-style case set, a find-the-error item and cumulative problems.

**Where a student gets stuck.** The main weak spot is the pI rule. The Professor Tip ("below the pI … protonated") is stated without a hedge, but the same page says the zwitterion dominates from pH 3 to 8. A student drawing glycine at pH 7, or alanine at pH 5, can't tell which statement wins (CH-B-501/502).

**Feedback for recovery.** It is good on MC and analyze items, which explain each wrong choice. It is thin on the 30-odd drill items, whose answers are bare ("net positive").

**Does the Rosa case resolve?** Case Questions 10.1 and 10.2 can be answered with chapter chemistry: globular albumin has polar groups outside, and collagenases hydrolyze peptide bonds. 10.3 (A1c) leans on glycation from elsewhere but is defensible.

The opener's central fact is never explained: why is albumin in urine a warning sign? The chapter already has the tools for this (pI, net charge at 7.4, globular size), so the case is left half-used. Bridge A below closes it.

### Drafted bridges

**Bridge A: Case Question 10.4 (add to the 10.11 Clinical Update; it uses 10.2 and 10.5)**

*Why does albumin stay in the blood?* Rosa's kidneys filter her blood plasma through tiny openings in a filter whose surface carries many negative charges. Serum albumin is a large globular protein with a pI of about 4.7.
(a) At blood pH 7.4, is albumin's net charge positive, negative or zero?
(b) Give two reasons a healthy filter keeps albumin in the blood.
(c) High blood sugar and high blood pressure slowly damage the filter: the openings widen and some negative charge is lost. Use your answer to (b) to explain why a little albumin shows up in Rosa's urine.
(d) Glucose and urea pass through a healthy filter easily. Why are they not held back the same way?

> **Answer.** (a) Negative. A pH of 7.4 is well above the pI of 4.7. The many Asp and Glu side chains are –COO⁻ and outnumber the –NH₃⁺ groups, so albumin carries a net negative charge. (b) It is large: a folded globular protein of about 585 amino acids, too big for the openings. And it is negative, so the negative filter surface repels it (like charges repel). (c) With bigger openings and fewer negative charges, both barriers weaken and a small amount of albumin slips through. That is why a urine albumin test is an early warning. (d) They are small and carry no charge, so neither size nor charge holds them back.
> **If you missed (a):** compare the pH with the pI first. Above the pI the net charge is negative, the same rule you used for glutamate in a gel at pH 6 (Section 10.2).
> **If you missed (b):** think about the protein's size (globular protein, Section 10.5) and about how charged particles behave in electrophoresis.

**Bridge B: worked step "How far from the pI?" (insert after the 10.2 Professor Tip)**

*Problem.* Alanine has pI ≈ 6.0. Which form do you draw at pH 1, at pH 5 and at pH 7.4?

*Solution.*
- pH 1 is far below the pI: strong acid, so every group holds its H⁺: ⁺H₃N–CH(CH₃)–COOH, net +1.
- pH 5 is only one unit below the pI. That is not strong acid, so the carboxyl group stays –COO⁻ and you still draw the zwitterion. On average the sample is very slightly positive, because a small fraction of molecules carry the extra H⁺.
- pH 7.4 is a little above the pI, so you draw the zwitterion again, slightly negative on average.

*Check.* The sign of the average charge always follows the pI (below the pI positive, above it negative). The drawing changes only in strong acid or strong base. This is the same reason a protein moves in a gel at a pH near its pI: it needs only a small average charge to move.
