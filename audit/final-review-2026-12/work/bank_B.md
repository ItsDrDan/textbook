# Bank review B: alcohols, carbonyls, chirality, acids_esters, amines

Reviewer: independent (final review 2026-12-10). Output: `bank_B.csv`.

## Counts
- Items reviewed: **287 of 287** (alcohols 62, carbonyls 48, chirality 61, acids_esters 65, amines 51).
- Items with drawn structures (`s` and/or `cs`) interpreted: **135**. Each was converted to a connection table and SMILES-like string with a script (RDKit not available).
- Wedge/dash items: **47** (all in chirality). For each, a script computed CIP R/S at every stereocenter from the 2D coordinates and wedges (narrow end = b[0], 4 = solid, 5 = hashed, y axis down) and checked how the drawings relate (same, rotated 180°, mirrored, wedges swapped). Every keyed relationship (enantiomer, diastereomer, identical, constitutional isomer) and every geometric description in the feedback checked out. Spot checks against known configurations agreed: L-threonine (2S,3R), ephedrine (1R,2S), pseudoephedrine (1S,2S), D-erythrose (2R,3R), D-threose, L-DOPA (S), (R)-carvone shown as the spearmint form.
- Items I could not verify: **0**. Literature numbers I checked by memory (boiling points, solubilities, carvone rotation ±61°) all agree.
- Key: the brief correction says the key is always c[0]. In my scope every item has k = 0 and x[0] = null, so nothing changes. **No wrong keys found.**

## Findings
| Severity | Count |
|---|---|
| S1 | 0 |
| S2 | 1 |
| S3 | 7 (2 convention/wording, 1 garbled sentence, 4 pedagogy/duplicate notes) |

- **BANK-B-001 (S2, FEEDBACK, fb-3B-0902):** the explanation says "numbering from the right" gives 2-methyl-3-pentanol, but the drawing has the branched end on the left. Numbering from the right gives the distractor, 4-methyl-3-pentanol. Fix: say "from the left (the branched end)".
- BANK-B-002 (S3): fb-3B-0681, 0682 and 0692 label the carbonyl-reduction arrow "H2, Ni"; the house convention is [H].
- BANK-B-003 (S3): fb-3B-2003 says acids are soluble "up to about 4 carbons"; the book's cut-off is about five.
- BANK-B-004 (S3): fb-3B-2278 explanation has a garbled sentence.
- BANK-B-005 (S3): fb-3B-0591 says amides are "much less basic"; the course teaches that amides are not basic.
- BANK-B-006, BANK-B-007 (S3, low): thalidomide simplification (fb-3B-0652); "thiols cannot hydrogen bond" (fb-3B-2274).
- BANK-B-008: near-duplicate clusters. There are no exact duplicates, and keys and feedback agree within each cluster.

## Focus areas checked, no errors found
- Alcohol classification (1°/2°/3°, including rings, linalool, and branching that is not on the C–OH carbon).
- Oxidation: 1° → aldehyde (mild) → acid (excess); 2° → ketone; 3° → no reaction.
- Zaitsev products, including 2-methylcyclohexanol, 2,3-dimethyl-2-butanol and 2-methyl-3-pentanol.
- Tollens (Ag mirror) and Benedict (Cu2O) tests.
- Hemiacetal/acetal/hemiketal/ketal identification and the cyclic hemiacetal ring-size items.
- Chiral-center counts: glucose, fructose, menthol, ibuprofen, thalidomide, epinephrine, pseudoephedrine, threonine.
- Fischer D/L, and the D-glucose → L-idose, D-mannose, D-altrose explanations.
- Ester and amide naming.
- Hydrolysis products: acid gives the free acid (and NH4+/RNH3+ salts for amides); base gives the carboxylate and free amine/NH3.
- Amine classification, kept separate from the alcohol rule, including amide N vs amine N (lidocaine, acetaminophen, N,N-dimethylacetamide).
- Quaternary ammonium vs protonated amine.
- Acid strength ranking with NaHCO3 and NaOH (consistent with the no-pKa convention).
- Every distractor checked: none is also correct.
