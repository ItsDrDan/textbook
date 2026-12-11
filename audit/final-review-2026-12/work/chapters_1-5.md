# CHEM 3B v1.3: independent review of Chapters 1–5 (reviewer A)

Scope: every live page of Chapters 1–5 (`pages/live/<id>.html`). That covers the chapter landing pages (openers), all numbered sections, the Chapter Guides, the Practice Problems with their Cumulative Reviews, and the Practice Games pages.

Method:
- Each page was turned into text, keeping img alt, svg aria-label, captions and `<details>` answers.
- Every worked example, exercise and problem was solved before its printed answer was read.
- Every non-QR alt text and aria-label was read against its question.
- Embedded Try It and game iframes were not played: they are live bank items outside page text.
- Earlier AI reviews in `audit/` were checked only after the findings were written, to mark "already known". Only two overlaps were found:
  - CH-A-005: the pedagogy review names the same example.
  - CH-A-028: BATCH_AQ cites the DKA criteria, but not for this page.

Findings: `chapters_1-5.csv` (37 findings: 0 S1, 8 S2, 29 S3). Claims: `claims_1-5.csv` (43 claims).

## Counts (honest denominators)

| Chapter | Pages read | Items re-solved (examples, exercises, problems, case Qs, readiness Qs) | Keys that disagreed | Alt texts / aria-labels read (non-QR; wide and phone copies counted) |
|---|---|---|---|---|
| 1 | 12 (597039, 597054–597063, 597232) | 181 (incl. 78 practice problems) | 0 | 192 |
| 2 | 13 (597040, 597065–597075, 597231) | 151 (incl. 83 + 6 cumulative) | 0 | 71 |
| 3 | 12 (597041, 597078–597087, 597233) | 167 (incl. 78 + 6 cumulative) | 0 | 102 |
| 4 | 14 (597042, 597090–597101, 597234) | 149 (incl. 70 + 6 cumulative) | 0 | 87 |
| 5 | 9 (597043, 597102–597108, 597235) | 151 (incl. 73 + 6 cumulative) | 0 | 88 |
| Total | 60 | 799 | 0 | 540 |

Things I re-checked as part of the "items" work:
- every balanced equation in these chapters (combustion, Tollens' ×3, dichromate ×2, iodoform, thiol/O2);
- the eAG arithmetic (A1c 8.4% → 194 mg/dL);
- the ionization fraction in 4.10 Ex 8 (about 0.8%);
- boiling-point and solubility data against standard values.

No answer key in Chapters 1–5 is wrong, so there are no S1 findings. The S2 findings are of three kinds:
- Accessibility: alt text that omits the needed feature (3.2) or gives away the answer (4.5, 4.8).
- A practice set with no answer (5.4).
- Two clinical overstatements in 5.2 and 5.4 (urine ketone strips; glucose meters).

The remaining two S2 findings are formal charge being graded but not taught on any section page (1.10), and an unsourced, doubtful industry statistic (3.5).

## Step 2: learner walks

**Chapter 1 (Structure and properties).**

*Opener and recall.* The opener is well chosen. Rosa's metformin and atorvastatin give a real reason to care about polarity, the chart data are sourced, and the three readiness questions test exactly the CHEM 3A skills the chapter needs: Lewis structures, electronegativity and VSEPR. Sections 1.1–1.5 model those skills heavily. Every page has a book example, an exercise and a Lecture Connection example, and each is solved step by step with a check.

*Where help fades.* By 1.10 the student meets 78 problems with one-line keys.

*Gaps.*
- Formal charge is the first serious gap. Problem 1.2 and Problems 1.22–1.24 grade it, Chapter 2 relies on it for CO, and 1.1 uses NH4+ and H3O+. Yet no section page teaches it in text: it appears only as a video title in 1.3, and the formula first appears inside the answer to 1.22 (CH-A-001).
- A second trap is the "only nonmetals means molecular" rule in 1.2, which the same page breaks with NH4Cl (CH-A-002).
- 1.6 asks a first-week student to memorize all 14 functional-group rows (CH-A-009).
- 1.7 teaches conformations, which the course excludes (CH-A-004). Both add load without adding recovery.

*Feedback.* Mostly good. The Find the Error and Common Mistakes lists target the right errors (counting lone pairs, mixing bond and molecular polarity). But the guide's Nursing box promises "injected versus swallowed" and never delivers (CH-A-007).

*Claims needing a source.* Pharmacy technician role; Pauling; saturated-fat studies; USDA dates; lab-scientist degree requirements; the gecko model; "take with food".

**Chapter 2 (Alkanes and cycloalkanes).**

*Opener and recall.* The anesthesia opener and readiness questions recall tetrahedral carbon and dispersion forces. Naming is modeled well in 2.5: the parent chain, then numbering, then alphabetical order, with a check step. The Common Mistakes list catches the most likely error, a "longest chain" hidden around a bend.

*Where help fades.* Help fades cleanly into 2.11 (83 problems plus 6 cumulative), and every key I checked agreed.

*Gaps.* The opening definition of an alkane as "a continuous chain" contradicts the branched alkanes two pages later (CH-A-011). Cumulative 2.4 describes CO with "a lone pair on each atom" but never mentions the formal charges a student who applies Chapter 1 will find (CH-A-013). Both are small, but they are exactly the places where a careful student doubts a correct structure.

*Accessibility.* The 2.5 and 2.8 example alts read the answer name aloud before the solution (pattern finding CH-A-037).

*Claims needing a source.* The clinical dental claims (petrolatum before bleaching, PTFE isolation tape, relief-wax carbon range), the pulse-oximeter claim and the "200 times / a few hundred ppm" CO figure.

**Chapter 3 (Alkenes, alkynes, aromatics).**

*Opener and recall.* The opener's sealant story motivates addition polymers. It also says "the hygienist places a liquid monomer" for composites and sealants, a scope-of-practice claim that needs a source or rewording. The student must recall 120° trigonal planar geometry and Chapter 2 naming.

*Cis/trans (3.2).* Modeled with a clear "two different groups on each carbon" test. But a blind student cannot answer the sorbic-acid "cis or trans in the drawing?" question, because the alt text omits the geometry (CH-A-014, S2).

*Markovnikov and Zaitsev (3.4).* Modeled with memorable rules and a "Markovnikov vs Zaitsev point opposite ways" contrast. The Find the Error item (1-bromopropane) gives good recovery feedback. The message on reversibility, however, is inconsistent: 3.4 correctly says addition and elimination "do not always retrace the same path", while the 3.65 key says they are "the same reaction run in opposite directions" (CH-A-017).

*Transfer.* Transfer items (benzocaine, geraniol, the three-vial test) are strong.

*Claims needing a source.* "More than half the compounds produced by the chemical industry are synthetic polymers" (CH-A-016); the smoking/gingival bleeding claim; the DEHP neonatal practice; coal-tar cancer.

**Chapter 4 (Alcohols, phenols, ethers, thiols).**

*Opener and recall.* The mouthwash opener and readiness questions recall hydrogen bonding and hydration well. The chapter models its four core skills clearly, each with a check:
- the naming checklist;
- "count C–C bonds on the OH carbon";
- "classify first, then oxidize";
- Zaitsev in open chains and rings.

4.10 builds acidity by ranking and bench tests without pKa, as the conventions require, and its exercises fade nicely to the phenol/octanol separation.

*Gaps.*
- The lab runs the Lucas test (Experiment 4), but no practice problem asks students to interpret Lucas results. Problem 4.54 uses the chromate test, which the lab deliberately avoids. That is the most consequential transfer gap (bridge below).
- The Exercise 1 alts in 4.5 and 4.8 hand screen-reader students the class or the name (CH-A-021, CH-A-023).
- 4.3 and 4.11 give the C–O–H angle as 109.5°, against the book's own 105° convention (CH-A-019).

*Feedback.* The 4.70 Find the Error item (oxidizing a 3° alcohol) targets the most common mistake.

*Claims needing a source.* The methanol blindness volume; the 1-pint ethanol figure; the "pure IPA evaporates" rationale; "40% of East Asians", where the cited source is a California Indian study; xylitol and sorbitol cariogenicity; triclosan removal; zinc rinses; the xerostomia/phenolic-rinse tolerance claim.

**Chapter 5 (Aldehydes, ketones, chirality).**

*Opener and recall.* The A1c opener is excellent: sourced, quantitatively correct (8.4% → 194 mg/dL) and tied to the aldehyde of open-chain glucose. The student must recall 1°/2°/3° oxidation from Chapter 4, and the readiness questions check exactly that. The chapter models:
- naming with a priority table;
- the "carbon needs 4, oxygen needs 2" reading of condensed formulas;
- the Tollens'/Benedict's comparison;
- the "goggle-eyed carbon" for hemiacetals;
- a very good "count the flips" rule for enantiomers versus diastereomers.

*Gaps.* Help fades too abruptly in 5.3, which has no on-page exercise at all. In particular, nothing makes students tell a cyclic hemiacetal from a cyclic acetal or a ring ether, the exact skill Chapter 8 needs (CH-A-030; bridge below). The 5.4 lecture practice figure asks "which give a mirror?" with no answer anywhere (CH-A-031, S2).

*Clinical precision.* Two clinical sentences would teach future nurses something wrong:
- urine ketone strips "detect the ketone bodies": they miss β-hydroxybutyrate (CH-A-028);
- glucose "meters ... respond to glucose only": GDH-PQQ meters do not (CH-A-033).

*Claims needing a source.* The sterile-processing role; camphorquinone in "most" composites; acetaldehyde causing all hangover effects; the menthol enantiomer smelling "musty".

## Step 3: drafted bridges

### Chapter 1, bridge 1: formal charge in one line (for Section 1.3, before Problem 1.2)

> **Formal charge: is this atom "happy" with its electrons?**
> After you draw a Lewis structure, check each atom with one line of arithmetic:
>
> **formal charge = valence electrons − lone-pair electrons − bonds**
>
> Count every electron in a lone pair (a lone pair is 2), and count each bond line once (a double bond is 2).
>
> *Worked step: the N in NH4+.* Nitrogen has 5 valence electrons. In NH4+ it has 0 lone-pair electrons and 4 bonds. 5 − 0 − 4 = **+1**. That +1 is the charge on the ammonium ion, and it sits on the nitrogen.
>
> *Shortcuts you will use all semester:*
>
> | Atom | No charge | +1 | −1 |
> |---|---|---|---|
> | C | 4 bonds, 0 lone pairs | 3 bonds, 0 lone pairs | 3 bonds, 1 lone pair |
> | N | 3 bonds, 1 lone pair | 4 bonds, 0 lone pairs | 2 bonds, 2 lone pairs |
> | O | 2 bonds, 2 lone pairs | 3 bonds, 1 lone pair | 1 bond, 3 lone pairs |
>
> **Try it.** In the hydronium ion, H3O+, what is the formal charge on O? And in carbon monoxide, :C≡O:, what are the formal charges on C and on O?
>
> *Answer.* H3O+: O has 6 − 2 − 3 = **+1**. CO: C has 4 − 2 − 3 = **−1**, and O has 6 − 2 − 3 = **+1**. The two charges add up to zero, so the molecule is neutral overall.
>
> *If you got 0 for the O in H3O+,* you probably counted the lone pair as 1 electron instead of 2. Count both electrons of every lone pair.

### Chapter 2, bridge 1: transfer question on the "hidden" longest chain (for 2.5, after Exercise 2)

> **Try it.** A student names this alkane 2-ethylbutane: CH3–CH(CH2CH3)–CH2–CH3. Is the name right? If not, give the correct name.
>
> *Answer.* Not right. Follow the longest path through the molecule. If you go into the ethyl group instead of stopping at the branch, you find a five-carbon chain: CH3–CH2–CH(CH3)–CH2–CH3. The parent is pentane, and the one-carbon branch sits on C3. The correct name is **3-methylpentane**, C6H14.
>
> *If you wrote 2-ethylbutane,* you took the chain exactly as it was drawn in a straight line. An ethyl group on C2 is always a warning sign: it means the longest chain turns the corner into that "branch."

### Chapter 3, bridge 1: replacement alt text for Figure 3.2.6 (sorbic acid)

> Line structure of sorbic acid: a six-carbon zigzag chain ending in a carboxylic acid group, C(=O)OH. Double bonds are between carbons 2 and 3 and between carbons 4 and 5. At each double bond the chain continues on opposite sides of the bond (both double bonds are drawn trans).

### Chapter 3, bridge 2: addition and elimination do not always retrace the same path (for 3.4 or 3.10)

> **Try it.** 1-Butene is hydrated (H2O, H+). The alcohol that forms is then heated with concentrated H2SO4. (a) Name the alcohol. (b) Name the major alkene that forms in the second step. (c) Did you get back the alkene you started with?
>
> *Answer.* (a) Markovnikov puts the OH on C2, so the alcohol is **2-butanol**. (b) In dehydration, Zaitsev's rule takes the H from C3, the neighbor with fewer H atoms, so the major product is **2-butene**, not 1-butene. (c) No. The two rules point in opposite directions, so running addition and then elimination moved the double bond from the end of the chain to the middle.
>
> *If you answered "1-butene" in (b),* you assumed elimination simply undoes addition. Apply Zaitsev's rule to the alcohol you actually have: count the H atoms on each neighbor of the OH carbon.

### Chapter 4, bridge 1: reading the Lucas test you run in Experiment 4 (for 4.5 or 4.12)

> **Try it.** You have three unlabeled alcohols: 1-butanol, 2-butanol and 2-methyl-2-propanol. You add Lucas reagent (ZnCl2 in concentrated HCl) to each tube at room temperature.
>
> | Tube | What you see |
> |---|---|
> | A | Cloudy almost at once |
> | B | Still clear after 15 minutes |
> | C | Cloudy after about 5 minutes |
>
> (a) Identify each alcohol. (b) What makes the tube cloudy? (c) Which tube would also stay orange in the chromate test, and why do the two tests rank the alcohols in opposite orders?
>
> *Answer.*
> (a) A is the 3° alcohol, **2-methyl-2-propanol**. C is the 2° alcohol, **2-butanol**. B is the 1° alcohol, **1-butanol**.
> (b) The Lucas reagent replaces the –OH with –Cl. The alkyl chloride does not dissolve in the aqueous reagent, so it clouds the tube.
> (c) Tube A. The chromate test is an oxidation, which needs an H on the OH carbon, and a 3° alcohol has none. The Lucas test is a substitution, and 3° alcohols react fastest. The two tests measure different things, so their orders are reversed.
>
> *If you called A the 1° alcohol,* you used the chromate-test order. The Lucas order is 3° fastest, then 2°, and 1° does not react at room temperature.

### Chapter 5, bridge 1: spotting a cyclic hemiacetal (for 5.3, after the 5-hydroxypentanal figures)

> **Try it.** Each molecule below is a six-membered ring that contains one oxygen. Classify each as a **cyclic hemiacetal**, a **cyclic acetal** or **just a ring ether**. For any hemiacetal, name the open-chain compound it comes from.
> (a) The ring carbon next to the ring O carries an –OH.
> (b) The ring carbon next to the ring O carries an –OCH3.
> (c) The ring carbon next to the ring O carries only H atoms. An –OH sits on a different ring carbon, two carbons away from the O.
>
> *Answer.* Find the ring carbon bonded to the ring oxygen and ask what else that carbon holds.
> (a) That carbon has two single-bonded oxygens: the ring O and an OH. It is a **cyclic hemiacetal**. Opened up, it is 5-hydroxypentanal.
> (b) That carbon again has two single-bonded oxygens, but neither has an H. It is a **cyclic acetal**, made when the hemiacetal in (a) reacts with methanol.
> (c) No carbon holds two oxygens, so there is no "goggle-eyed" carbon. The ring O is **just an ether**, and the OH is an ordinary alcohol on a different carbon.
>
> *If you called (c) a hemiacetal,* you found an O and an OH in the same molecule. They must be on the **same carbon**. This is the check you will use on every sugar ring in Chapter 8.

### Chapter 5, bridge 2: answer text for the Figure 5.4.4 practice set

> **Answer.** Ethanal and 3-oxobutanal give a silver mirror, because each has a –CHO group whose carbon still holds an H that Tollens' reagent can replace with OH. Butanone and 3-pentanone are ketones, with no H on the C=O carbon, so they give no mirror. Acetyl-CoA is a thioester (C=O bonded to S), so it gives no mirror either. A C=O by itself is not enough: look for the H on the carbonyl carbon.
