# Bank review C: carbs, lipids, proteins (final review 2026-12-10)

Reviewer: independent biochemistry pass. Scope: `bank/carbs.json` (87), `bank/lipids.json` (77), `bank/proteins.json` (82) = **246 items reviewed, 246 verified**.

## Method
- I solved each stem before reading the key, then checked the key (c[0]), W, H and every why-wrong x against it.
- **Key field:** the brief says `k` is the key. It is not. In `js/fbx.js` the answer is always c[0] (`S.sel===0`), and `k` is the 🧮 Calculator flag (`q.k?'Calculator'`); `tools/adapt_export.py` says the same. In all 246 items, x is null only at index 0. The 10 items with k=1 (0417, 0426, 0106, 0107, 0431, 0854, 0984, 0442, 0447, 0873) are calculation items, not miskeys. The coordinator confirmed this.
- **Structures interpreted: 63 items.**
  - 28 carbs figures: Fischer projections; Haworth rings; disaccharide Haworth pairs; 1 table. I checked the renderer's `HW_SUG` data: D-glc, gal, man, fru (furanose), rib and deoxyrib up/down patterns and α/β are correct, and the `flip` for fructose in sucrose is a valid 180° turn about the ring axis.
  - 1 drawn choice set in carbs.
  - 20 lipid skeletal structures (plus 4 tables). I converted each one to SMILES and checked carbon counts, C=C positions and omega numbers. I checked cis/trans from the coordinates with a script.
  - 14 protein structure stems and 7 drawn choice sets (6 tables/plots). I checked charges (atom field 4) and the letter labels (field 5) on 0855, 0945, 0946 and 0751.
  - Scripts are in `/private/tmp/claude-501/s/483862638179/scratchpad/bankC/`.
- I checked numbers against the live pages: amylopectin branches every 25–30 units and glycogen every 8–12 (8.7); fatty-acid melting points and elaidic acid 45 °C (9.1); the transport terms "facilitated transport (facilitated diffusion)" (9.5); cysteine and tyrosine filed as polar neutral, Met as nonpolar, PVT TIM HALL with Arg (10.1); Tollens/Benedict, ketose rearrangement, and aldonic/uronic/aldaric/-itol (8.5).
- Items I could not verify: 0.

## Results
| Severity | Count |
|---|---|
| S1 (wrong key / wrong science) | 0 |
| S2 (misleading / ambiguous) | 0 |
| S3 (polish / pedagogy) | 6 |

By type: CONFIRMED ERROR 0, AMBIGUOUS 0, FEEDBACK 1, PEDAGOGY 5.

I found no wrong keys, no defensible second answers, and no wrong why-wrong notes. The following all check out:
- D/L assignments, epimer/anomer/enantiomer labels and Fischer/Haworth readings, including D-sorbose, D-talose, L-galactose, D-xylulose and the D-arabinose mirror image.
- Glycosidic linkages, and the reducing/nonreducing calls.
- Omega numbers (EPA 20:5 ω3, palmitoleic ω7, oleic ω9) and melting-point trends.
- Saponification vs acid hydrolysis products.
- Amino-acid charges at pH 7.4 and far from the pI.
- N→C naming, and the interactions at each level of protein structure.

Findings (details in `bank_C.csv`):
- BANK-C-001 (S3) 0764: the drawn 8-carbon chains would be liquid even if saturated, so the drawing does not test the cis-kink reason given in W.
- BANK-C-002 (S3) 0854: the 9-carbon chains with C=C near the ester end are unrealistic. The key is right.
- BANK-C-003 (S3) 2091: the hint gives the full answer.
- BANK-C-004 (S3) 2295: "a cow gets glucose": in fact rumen microbes ferment the glucose.
- BANK-C-005 (S3) 0445: two distractors are the same idea (tertiary structure = folded 3-D shape).
- BANK-C-006 (S3) 0855: W says "long hydrocarbon tail", but the drawn tail is 7 carbons.

## Duplicates / near-duplicates (all consistent: same key logic, no contradictory feedback)
- Valine is nonpolar, with the same distractors (Ser, Lys, Asp): **0115 (text) / 0750 (drawn)**. This is the closest duplicate.
- Glycine far below its pI: 0117 / 0754. Alanine far above its pI: 0274 / 0952.
- Chiral C in β-glucopyranose = 5: 0258 / 0729.
- Sucrose linkage α,β(1→2): 0097 / 0739. Sucrose nonreducing: 0094 / 0741 / 0424.
- Maltose α(1→4): 0096 / 0425 / 0737 / 0980. Lactose β(1→4): 0259 / 0738. Lactose = galactose + glucose: 0095 / 0184 / 0743 / 2115.
- Galactose is the C4 epimer: 0093 / 0415 / 0725 / 0732.
- Glycogen/amylopectin branching: 0099 / 0183 / 0944 / 2292 / 2294. The branch frequencies (25; 10 and 8–12) match 8.7.
- 3 ester bonds + 3 H2O: 0437 / 0765. 3 NaOH per TAG: 0106 / 0431. Saponification products: 0430 / 0763 / 0948. Acid hydrolysis: 0270 / 0948.
- Oleic → stearic by hydrogenation: 0435 / 0762.
- Prostaglandin: 0113 / 0269 / 0861. Steroid nucleus: 0111 / 0766 / 0767 / 0857 / 2121. Hormones from cholesterol: 0268 / 0947.
- HDL/LDL: 0186 / 0433 / 0859. Facilitated transport: 0189 / 0950. Simple diffusion: 0271 / 0950.
- Acidic amino acid net −1 at pH 7.4: 0275 / 0864. Lysine net +1: 0438 / 0870.
- Cysteine disulfide: 0448 / 0757 / 0863. Buried nonpolar side chain: 0127 / 0862.
- The same four side-chain pairs appear in 0277 (key: salt bridge) and 0951 (key: H bond). These are deliberate siblings and they agree with each other.
- Denaturation leaves primary structure: 0125 / 0868 / 2111 / 0445.
- Polar-neutral side chain: 0745 / 0749 / 2297 (the same stem template as 0746–0748).

## Not flagged (house conventions)
- H2/Ni for C=C hydrogenation; [H] is used for carbonyl reduction (2287, 2289).
- Charges by category, with no pKa.
- Arginine counted as the tenth essential amino acid.
- Histidine counted as basic.
