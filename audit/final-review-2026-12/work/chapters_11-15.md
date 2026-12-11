# CHEM 3B final review: Chapters 11–15 and back matter (reviewer C)

Scope: every page of Chapters 11–15 (openers, sections, Chapter Guides, Practice Problems, Practice Games) plus the Glossary (488232), Index (488231) and Source Attributions (597271). The review was read-only, using the snapshots in `pages/live/<id>.html`. I formed my own view first. Afterwards I checked earlier reviews only to mark findings as already known.

Files:
- `chapters_11-15.csv`: 35 findings, CH-C-001 to CH-C-035.
- `claims_11-15.csv`: 131 claims, CL-C-001 to CL-C-131. These are logged only, not researched.

## Counts and denominators

| Measure | Count |
|---|---|
| Pages reviewed | 64 (Ch 11: 11, Ch 12: 13, Ch 13: 13, Ch 14: 9, Ch 15: 15, back matter: 3) |
| Answered items (inline answers, examples, exercises, problems, case questions) | 582. I worked each one before reading its key; inline and print keys were compared by script, with 0 conflicts |
| Alt texts read | 317 |
| Glossary rows | 330 total; about 110 biochemistry and metabolism rows checked against the chapters |
| Index entries | about 360, checked for section numbers |
| Genetic-code items (Ch 12) | Every codon, complement, transcription, translation and mutation answer checked by script (standard code) and by hand. 0 errors |
| ATP and carbon tallies recomputed | All in 13.2, 13.4, 13.7, 13.8, 14.2–14.7 and 15.2–15.13. 0 arithmetic errors |
| Findings | 35: **S1 = 0, S2 = 9, S3 = 26** |
| By type | CONFIRMED ERROR 7, AMBIGUOUS 12, PEDAGOGY 10, FEEDBACK 6 |
| Claims logged | 131: 59 clinical/health, 43 drug/dose, 21 regional statistics, 8 professional roles |

Not verified (out of scope, or needs the source):
- Any external statistic. The brief says not to research claims.
- The penicillin wording (CH-C-003) was judged from the CDC statistic as I remember it. Re-read the CDC page before editing.
- Online Try It widgets and games (QR links) were not opened.
- Images were judged from their alt text and captions only.

Withdrawn before writing up:
- My draft PKU-incidence flag (12.7, "1 in 25,000"). The 2026-11-18 source audit fetched MedlinePlus Genetics, which gives 1 in 25,000 for the U.S. The page is correct. It stays only as a claim.

Already known (checked afterwards):
- The "synthase = lyase except citrate synthase" sentences (CH-C-001/002) were written on purpose during the citrate-synthase-as-transferase change (BATCH_AH, RELEASE_BLOCKERS). The contradiction with glycogen synthase and fatty acid synthase was **not** noted there, so this finding is new.
- The penicillin sentence (CH-C-003) was introduced in BATCH_AP / srcaudit_t4.
- Licensing (CH-C-034) may already be tracked in LICENSING-AND-ATTRIBUTION-QA.md; I did not check.

## S1 / S2 findings

There is no S1: no answer key is wrong and no taught number is wrong. The S2 items are:

| ID | Page | Issue |
|---|---|---|
| CH-C-001 | 11.1 (597166) | "synthase (no ATP) is a lyase ... The one exception ... is citrate synthase". But glycogen synthase (13.7) and fatty acid synthase (15.6) are transferases in this same book, and ATP synthase is neither. The rule will misclassify them. |
| CH-C-002 | 11.8 (597173) | The same rule appears in the Chapter Guide's Common Mistakes. |
| CH-C-003 | 11.4 (597169) | Penicillin: "fewer than 1% of them are truly allergic" misreads the CDC figure. It is under 1% of the whole population, so about 90% of people who report the allergy are not allergic. |
| CH-C-004 | 13.2 (597189) and echoes | "The energy is in the phosphoanhydride bonds ... More phosphoanhydride bonds means more stored energy" conflicts with the house rule "bond breaking costs energy". |
| CH-C-005 | 14.3 (597202) | "phosphate ester or thioester ... high-energy groups ... reactions 7 and 10 remove phosphate ester". Wrong: plain phosphate esters are low-energy. The substrates of steps 7 and 10 are an acyl phosphate and an enol phosphate. |
| CH-C-006 | 11.4 / 11.8 vs 14.7 | Chapter 11 says cyanide is a noncompetitive inhibitor "at a site other than the active site". Chapter 14 (Cumulative 14.4c) says it binds "the very site where O2 is reduced". The two chapters contradict each other, and the Chapter 14 answer never gives the classification it asks for. |
| CH-C-007 | 15.1 (597211) | "VLDLs ... are made in the liver from remnants of chylomicrons" is wrong. It also contradicts the same page's Professor Tip, 15.2 and 15.6. |
| CH-C-008 | 15.13 Cum. 15.6(c) | The brain "burns [ketone bodies] instead of glucose" after "a day or two" of fasting. This contradicts 13.9 Exercise 4 and 15.5. |
| CH-C-009 | 14.4 (597203) | "Water movement from ... higher to lower concentration ... is called osmosis" does not say which concentration, so it can be read backward against CHEM 3A. |

## Learner walk (a CHEM 3A graduate entering CHEM 3B metabolism)

**Chapter 11, Enzymes.**
- The route box and readiness check (protein structure, denaturation) are a good recall step.
- Rosa's case gives a reason to care: doxycycline as a collagenase inhibitor, and the ALT check before a statin.
- Every worked example ends with a Check step. The six-class tables and the four-question approach model the thinking well, and the inhibitor table is a strong organizer.
- Fading is good. Examples become section exercises, then the 11.9 problems, then cumulative problems.
- Recovery feedback is mostly specific. The exceptions are the over-broad naming rules (CH-C-001/002, and "deaminase = lyase" in CH-C-012). A student who memorizes those shortcuts will be marked wrong in Chapters 13 and 15, by the book's own keys.
- Overload is moderate. 11.4 carries many clinical boxes (chlorpyrifos, penicillin, lead in candies, warfarin) whose regional facts need checking (claims file).
- All three Rosa case questions can be answered from the chapter.
- No ATP convention is used here.

**Chapter 12, Nucleic acids.**
- This is the cleanest chapter. Sequences, complements and the genetic code are all correct, mutation consequences are traced codon by codon, and the F508del and sickle-cell examples tie back to Chapter 10.
- Recall (Chargaff, hydrogen-bond counts) is followed by modeling (5′→3′ direction rules), then faded practice.
- The one recovery gap is accessibility. A screen-reader student cannot find the 5′ end in the 12.2 exercises (CH-C-013).
- Rosa's glargine case can be answered from the chapter.
- Overload is moderate in 12.8 and 12.9, which have many drug and biotechnology facts (claims).

**Chapter 13, Carbohydrate metabolism.**
- Good bridges from CHEM 3A: q = n·ΔH-style coupling arithmetic in 13.2, and the hydrolysis link from Chapter 8 to digestion in 13.3.
- The four-question table (type, tell, class, coenzyme) is modeled in every section and faded through 13.10 and 13.11 very well.
- The ATP convention is clearly labeled in 13.4 ("ATP numbers in this course"; older books 36–38) and used consistently (30–32).
- Two weak spots:
  - The "energy is in the bond" language in 13.2 (CH-C-004), which a CHEM 3A student who learned bond enthalpies will find contradictory.
  - Load in 13.6 to 13.9. Pentose phosphate, glycogen, gluconeogenesis and hormones arrive back to back, and each has its own clinical boxes. "Background" tips help but the pages are long.
- Rosa's hypoglycemia case questions (13.1–13.3) can all be answered.
- Small timing inconsistencies (Stephan curve 20 vs 20–40 min; "90% in liver") are S3.

**Chapter 14, Citric acid cycle and electron transport.**
- The carbon-count warm-up in 14.1 is excellent modeling. The student predicts 2 decarboxylations per turn before learning any step.
- The convention box opens 14.2. 14.5 explains why older books say 36–38. Tallies are correct everywhere (10 per acetyl CoA, 32/30 per glucose, 35% efficiency).
- Feedback is strong: the blocker vs uncoupler data problem (14.49) and the find-the-error problem (12 vs 10 ATP).
- Gaps:
  - The adapted-text "high-energy groups" rule in 14.3 (CH-C-005) undercuts the careful glycolysis table.
  - The osmosis sentence in 14.4 (CH-C-009).
  - The cyanide classification, which conflicts with Chapter 11 (CH-C-006).
- Overload: 14.4 is very long (Malik's ATP synthase machinery plus a Valley box plus clinical boxes). The Professor Tip properly marks most of it as background.
- Rosa's lactic-acidosis case questions can all be answered.

**Chapter 15, Lipid and protein metabolism.**
- The route box recalls Chapter 9 fatty acids and Chapter 10 amino acids.
- 15.1 links lipase to Chapter 9 saponification ("same ester hydrolysis, but at body pH with an enzyme") and spells out the four-question table for the lipase step. However, there is no worked example where students draw the products, and nothing links back to Chapter 6 ester hydrolysis. That is the bridge drafted below.
- β-oxidation counting is modeled twice (slice-and-count, and 7n − 6), is consistent (palmitate 106, stearate 120, activation −2, oleate 118.5), and is faded through about 20 practice tallies, all correct.
- The urea cycle uses "equivalent of 3 ATP", noting that some texts count 4. Ten essential amino acids, with arginine counted.
- Gaps:
  - The VLDL error in adapted text (CH-C-007).
  - The brain-fuel timeline in one cumulative key (CH-C-008).
  - Thin alt text on the glycerol and deamination equations.
- Rosa's ketosis-vs-DKA case questions can all be answered, and the opener models the distinction well.
- Overload: 15.1 to 15.5 come first and carry the most clinical material.

**ATP convention labeling.** Students meet the convention in four places:
- 13.4: box, plus "older books 36–38".
- 14.2: box ("Older sources ... 12 ATP per acetyl CoA").
- 14.5: a full explanation.
- 15.3: box ("Older sources ... 129 ATP for palmitic acid").

14.6 Key Idea 3 mixes the two conventions into one range, "30–38" (CH-C-023, S3). No unlabeled 36/38 was found. Problem 13.3 and Cumulative 13.1 use "36 ATP" only as a distractor.

## Drafted bridges

### Chapter 11: classify by what happens, not by the name (CH-C-001/002)

**Worked step: "Synthase" is a name, not a class**

Enzyme names were given long before the six classes existed, so a name can mislead you. Ask the two questions from the table instead: *Did a group move from one molecule to another?* and *Was ATP spent to join two molecules?*

- Citrate synthase moves the acetyl group from acetyl CoA onto oxaloacetate. No ATP is spent, so it is a **transferase**.
- Glycogen synthase moves a glucose from UDP-glucose onto the end of a glycogen chain. No ATP is spent in this step, so it is a **transferase**.
- Acetyl CoA carboxylase (a "carboxylase") joins CO2 to acetyl CoA and spends ATP, so it is a **ligase**.

Check: the answer never came from the ending "-ase". It came from what happened to the atoms.

**Transfer question.** In fatty acid synthesis (Chapter 15), 3-ketoacyl ACP synthase joins an acetyl group to a malonyl group, and CO2 leaves. No ATP is used. A student says "synthase, so lyase". What class is it, and why?

*Answer:* Transferase. The acetyl group is moved onto the malonyl unit. No ATP is spent, so it is not a ligase. No double bond is made or broken by adding or removing a group, so it is not a lyase.

*Feedback if "lyase":* Lyases add or remove a group at a double bond, like fumarase adding water. Here an acyl group changes partners, and that is a transfer.

### Chapter 12: make the 5′ end visible to every student (CH-C-013)

Add to the alt text of both 12.2 exercise segments: "The phosphate at the top is attached to the 5′ carbon of the first sugar; the sugar at the bottom ends in a free 3′ –OH."

**Transfer question.** A strand is read aloud as "5′-phosphate–A–T–G–C–3′-OH". Write its complementary strand with both ends labeled.

*Answer:* 3′-T–A–C–G-5′, which is written 5′-GCAT-3′.

*Feedback:* Pair each base first (A–T, G–C). Then flip the labels, because the strands run antiparallel.

### Chapter 13: where ATP's energy "is" (CH-C-004), building on CHEM 3A bond enthalpies

**Worked step: Why does ATP hydrolysis release energy if breaking a bond costs energy?**

In CHEM 3A you learned that breaking any bond costs energy and forming bonds releases it. ATP hydrolysis does both:

| What happens | Energy |
|---|---|
| A P–O–P bond and an O–H bond of water break | Energy in |
| New P–O and O–H bonds form in ADP and Pi | Energy out |
| The crowded negative charges on ATP's three phosphates separate | Energy out |

The products are more stable than the reactants. Overall, 7.3 kcal/mol is released. "High-energy bond" is biochemists' shorthand for "its hydrolysis releases a lot of energy". The energy is not stored inside the bond.

**Transfer question.** Glucose 6-phosphate + H2O → glucose + Pi releases only about 3 kcal/mol. ATP + H2O → ADP + Pi releases 7.3. Using the idea above, why can't the cell use glucose 6-phosphate to make ATP from ADP?

*Answer:* Hydrolyzing the phosphate ester releases less energy than it takes to make ATP. Its products are not much more stable than its reactants, so it cannot pay the 7.3 kcal/mol needed to phosphorylate ADP.

*Feedback if a student says "it has no high-energy bond":* Correct conclusion, but say why: compare the energy released, 3 vs 7.3 kcal/mol.

### Chapter 14: one inhibitor, two chapters (CH-C-006); and osmosis vs chemiosmosis (CH-C-009)

**Transfer question.** Cyanide binds the iron at cytochrome c oxidase's O2 site and holds it so tightly that breathing 100% O2 does not help. CO also binds that iron, but high-flow O2 does push CO off hemoglobin. Using Chapter 11 terms, classify each inhibitor's behavior and explain why cyanide needs an antidote.

*Answer:*
- CO behaves like a competitive inhibitor. Raising [O2] (the "substrate") overcomes it.
- Cyanide behaves like a noncompetitive inhibitor. More O2 does not overcome it, so the inhibitor itself must be removed. Hydroxocobalamin binds cyanide, which frees the enzyme.

*Feedback if "cyanide binds a different site":* It binds the same metal center. What makes it noncompetitive in practice is that adding substrate cannot displace it.

**Worked step (osmosis vs chemiosmosis).**
- In osmosis, water moves toward the side with more dissolved solute: the water is moving from where it is more concentrated.
- In chemiosmosis, the moving species is the ion itself. H+ flows from high [H+] (the intermembrane space) to low [H+] (the matrix), through ATP synthase.

Both move "downhill", but in osmosis the water is the thing moving, not the solute.

### Chapter 15: from ester hydrolysis (Chapter 6) to lipase and bile salts (required bridge)

**Worked example: Digesting one fat molecule.**

Tripalmitin is glycerol esterified with three palmitic acids.

1. **Recall Chapter 6.** An ester + water → carboxylic acid + alcohol. With acid, the reaction is slow and reversible. With base (saponification, Chapter 9), you get the carboxylate salt, a soap.
2. **Lipase does the same reaction.** It uses water at body pH, at 37 °C, in seconds. Pancreatic lipase is a **hydrolase**. It cuts the two outer ester bonds (C1 and C3) and leaves 2-monopalmitoylglycerol plus two palmitic acids. At intestinal pH the acids are mostly palmitate ions.
   - Type: hydrolysis.
   - How can I tell? An ester became a –COOH plus an –OH.
   - Class: hydrolase.
   - Coenzyme: none.
3. **Why bile salts first?** Lipase is a water-soluble protein, and tripalmitin is a nonpolar blob. The enzyme can only reach esters at the oil–water surface.
   - Bile salts have a nonpolar steroid face and an ionic group, like a soap.
   - They break one big drop into many tiny ones, which gives the enzyme far more surface.
   - No bond breaks. This is a physical change.

Check: count the products. One glycerol backbone keeps one ester. Two ester bonds were hydrolyzed, two waters were used, and two fatty acids were released.

**Transfer question.** A patient has had the gallbladder removed and has trouble with a fatty meal. In a stool sample, are the undigested fats mostly triacylglycerols or fatty acids? Explain using what bile salts and lipase each do.

*Answer:* Mostly triacylglycerols. Lipase is still made, but without enough bile salts the fat is not emulsified. The enzyme reaches only the surface of large drops, so many ester bonds are never hydrolyzed.

*Feedback if "fatty acids":* That would mean lipase worked. The step that failed is emulsification, which comes before hydrolysis.

**Second Chapter 15 bridge: the brain's fuel timeline (CH-C-008).** Add one line to the 15.12 Common Mistakes:

> Saying the brain switches to ketone bodies after a day of fasting. For the first days it still runs mostly on glucose from gluconeogenesis. The share from ketone bodies grows over days to weeks (13.9, 15.5).

## Things checked and found correct

These follow the house conventions and were not flagged:
- 30–32 ATP per glucose, and 10 per acetyl CoA.
- Palmitate 106, stearate 120, activation −2, oleate 118.5.
- Urea cycle "equivalent of 3 ATP".
- Ten essential amino acids, with arginine counted.
- Citrate synthase as a transferase; aconitase and fumarase as lyases.
- PEPCK as a lyase; pyruvate carboxylase as a ligase.
- Glycogen phosphorylase as a transferase with PLP.
- Thiolase as a transferase.
- Cofactor and coenzyme definitions.
- Point mutation as substitution.
- Gluconeogenesis cost: 6 ATP-equivalents plus 2 NADH; Cori cycle −4.
- The 13.7 glycogen round trip.
- Complex I/III/IV equations and the 10 H+ / 4 H+ bookkeeping.
- Efficiency of 35% (both the 1.14 V route and the 670 kcal route).
- The DKA anion gap of 28.
- Every Ch 12 sequence answer.
