# Bank review E: bank/metabolism.json (final review 2026-12-10)

Reviewer: independent biochemistry reviewer (Claude). Read only; the only files written are bank_E.csv and bank_E.md.
I solved every item from stem + choices (keys hidden) before reading k/w/h/x.

## Method note: where the key is stored

In this bank the field `k` is **not** the keyed index. In `js/fbx.js` the correct option is always choice 0: line 509 marks `+b.dataset.k===0` as right, and the x entry at index 0 is null in all 200 items. `q.k` only shows the "Calculator" chip (line 492). The 32 items with `k: 1` are all numeric calculation items. I graded every item against choice 0. Other reviewers whose brief says "k = keyed index" should know this.

## Counts

| | n |
|---|---|
| Items reviewed (all of bank/metabolism.json) | 200 / 200 |
| Items where my independent answer matched the key (choice 0) | 200 / 200 |
| Items with drawn structures interpreted (`s`): fb-3B-0966–0971 | 6 (all correct: malate→OAA, acetaldehyde→acetate, succinate→trans-fumarate, glycerol→glycerol 3-P, pyruvate→lactate, pyruvate→acetaldehyde) |
| Items with figure data checked (tables, eq, glycolysis/CAC/ETC/β-ox/urea diagrams, read from JSON) | 46 |
| ATP / count arithmetic items recomputed (incl. every distractor's stated error path) | 33 |
| Items I could not verify | 0 (figures were checked from their JSON data, not from the rendered image) |
| Findings | 6 total: S1 = 1, S2 = 2, S3 = 3 |
| By type | CONFIRMED ERROR 2, AMBIGUOUS 1, FEEDBACK 2, PEDAGOGY 1 |
| Already known from earlier reviews (checked afterwards in audit/ and tools/) | 0 of 6 |

ATP convention check: every item uses 2.5 / 1.5 / 10 per acetyl CoA, 32 (or 30 by shuttle) per glucose, 106 palmitate, 120 stearate, −2 activation. 36/38 and 3/2 appear only as distractors or explanations labeled "older". Recomputed: palmitate 106 (108/110/129 distractor paths correct), lauric 78 (80/82/95), capric 64 (66/68/114), arachidic 134 (136/138/140) and 39 NADH, lignoceric 162 (164/166/197), oleic 118.5, pyruvate 12.5 (13.5/15/25), acetyl CoA 10 (7.5/8.5/9), glucose 32 (34/36/38), glucose→2 acetyl CoA 12, ETC table 13 (15/16/18), one β-ox turn 4, palmitoyl spiral 28, kcal 201 and 42% (47/58/71), 30 g, 3.7 kcal. All correct.

## Findings (details and exact replacement text in bank_E.csv)

- **BANK-E-001 (S1, confirmed error, high), fb-3B-0969:** The stem says "Fat cells attach a phosphate group to glycerol". The book says adipocytes lack glycerol kinase (15.2 text, Exercise 2, Problem 15.50c). Change it to liver cells. The key (ATP→ADP) and the structures are fine.
- **BANK-E-002 (S2, confirmed error, high), fb-3B-2020:** The key says epinephrine raises *blood* glucose by glycogen breakdown "in liver and muscle". Muscle glycogen cannot raise blood glucose (no glucose-6-phosphatase), which contradicts fb-3B-0161, fb-3B-2028 and the 13.9 table. Key → "in the liver"; rewrite w.
- **BANK-E-003 (S2, ambiguous, medium), fb-3B-0307:** For a stomach removed, the item keys protein as the nutrient whose starting point is lost. But the book (15.1) says gastric lipase hydrolyzes about 10% of TAG in the stomach, so "Triacylglycerols" is defensible. Swap the distractor for "Sucrose".
- **BANK-E-004 (S3, feedback), fb-3B-0161:** The stem and w say glycogen breakdown "releases glucose-6-phosphate". Phosphorylase gives glucose 1-phosphate, as fb-3B-2022 keys and the book says.
- **BANK-E-005 (S3, feedback), fb-3B-0320:** The hint, choice C and xC put fatty acid activation "in the cytosol". The book and fb-3B-2102/2308/2309 say the outer mitochondrial membrane.
- **BANK-E-006 (S3, pedagogy), fb-3B-2101:** The linoleic acid item follows the course rule "one fewer FADH2 per C=C" without saying so. Add "In this course, ..." as in fb-3B-2100.

Checked and not flagged (house conventions or acceptable simplifications): citrate synthase = transferase (2030); urea cycle "equivalent of 3 ATP" with ATP→AMP at step 2 (2314, 2311 xC; the book states this convention and notes that some texts say 4); "two electrons and an H+" wording; three-stage naming; 30 vs 32 by shuttle (2037); the ketone-body "two acetyl CoA" hint (0159); leucine → acetyl CoA + acetoacetyl CoA (0322); DKA pH ≤ 7.30 (2254); ADA cut-offs (2114).

## Duplicates and near-duplicates (all keys agree unless noted)

| Topic | Items | Keys / feedback differ? |
|---|---|---|
| Net ATP of glycolysis / ATP invested | 0153, 0480, 0311, 1004 | consistent |
| Purpose of pyruvate → lactate (regenerate NAD+) | 0167, 0483, 1006 (plus 0154, 0970) | consistent |
| Alcoholic fermentation products | 0165, 1007 (plus 0971) | consistent |
| PPP products | 0164, 1011 (plus 2024) | consistent |
| Cori cycle | 0163, 1010 | consistent |
| Glucagon → glycogenolysis | 0160, 1008 | consistent |
| Insulin → glycogenesis | 0472, 2015, 0965 | consistent |
| No net glucose from even-chain fatty acids / acetyl CoA | 0162, 1012 | consistent |
| Location of glycolysis | 0168, 1002 | consistent |
| Why FADH2 gives 1.5 vs 2.5 | 0174, 0492 | consistent |
| Complex IV blocked (cyanide / CO) | 0156, 2034 | consistent |
| Final electron acceptor | 0171, 0491 | consistent |
| Stearic acid: acetyl CoA / turns | 0158, 0486 | consistent |
| Myristic acid: cycles / NADH, FADH2 | 0302, 0487 | consistent |
| Ketone body identity | 0159, 2047 (plus 2252) | consistent |
| Salivary amylase → starch | 0152, 1005 | consistent |
| Oxidative decarboxylation (isocitrate) | 0296, 0476 | consistent |
| Malate → OAA uses NAD+ | 0294, 0966 | consistent |
| Succinate → fumarate uses FAD | 0478, 0968 | consistent |
| Hexokinase = transferase | 1001, 2012 | consistent |
| Carnitine shuttle | 0320, 2102, 2308 (plus 2309) | **feedback differs**: 0320 says activation is "in the cytosol"; the others say the outer mitochondrial membrane (BANK-E-005) |
| Glycogen breakdown product | 0161 vs 2022 (plus 0160 w) | **feedback differs**: 0161 says G6P is released; 2022 says G1P (BANK-E-004) |
| Muscle glycogen and blood glucose | 0161, 2028 vs 2020 | **science differs**: 2020 credits muscle (BANK-E-002) |
| Activation cost 2 ATP | 0977, 2306 | consistent |
| Ketoacidosis acids vs acetone | 0179, 2255 | consistent |
| BUN / ammonia | 2054, 2055, 2315 | consistent |
| Glucogenic vs ketogenic | 0322, 0471, 2058 | consistent |
| Lipogenesis vs β-oxidation | 0169, 0324 | consistent |
| Muscle contraction energy | 0474, 0975 | consistent |
| PDH products | 0166, 0484 | consistent |
