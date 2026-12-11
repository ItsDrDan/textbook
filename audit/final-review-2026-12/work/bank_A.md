# Bank review A: structure, properties, isomers, hydrocarbons, aromatic (2026-12-10)

Reviewer: independent agent. Read-only; outputs are this file and `bank_A.csv`.

## Scope and counts

| File | Items reviewed | Items with drawn structures interpreted |
|---|---|---|
| structure.json | 72 | 42 |
| properties.json | 65 | 43 |
| isomers.json | 46 | 18 |
| hydrocarbons.json | 87 | 28 |
| aromatic.json | 30 | 17 |
| **Total** | **300** | **148** |

Method: I wrote a parser for the `{a,b}` structure format, without RDKit (it was not installed). It handles bond order 0 as an H-bond dot, 4/5 as wedge/hash, atom field 3 as lone pairs and field 4 as charge. It turns each drawing into SMILES plus a molecular formula. I checked every drawn H-bond dot (0595–0606) at both ends (donor H's parent atom and the acceptor atom). I checked every labeled atom (a/b/c/d) against its neighbors. I also computed cis/trans geometry from the 2-D coordinates for every acyclic C=C (0573, 0574, 0577–0580, 0575, 0576, 0663, 0899, capsaicin, retinol). I solved each stem and then compared it with c[0] (the correct answer, per the coordinator's correction), w, h and every x. I recalculated all molar masses (0234, 0235, 0409, 0581–0588, 0908), including every distractor's stated origin, and all of them are arithmetically right.

**Items I could not fully verify: 0.** One caveat: I checked the literature values quoted in explanations (boiling and melting points, solubilities in g/L, dipole moments in D) from memory of standard handbook values, not against a source. All are within normal handbook ranges except the small point in BANK-A-002.

## Key-field note

`k` = 1 on 13 in-scope items (0026, 0352, 0234, 0235, 0409, 0908, 0581–0588). In all of them x is null only at index 0, and c[0] is chemically correct. Per the coordinator's correction, `k` is a calculator flag, so these are **not** findings.

## Findings

- S1: **none**
- S2: **none**
- S3: 6 (BANK-A-001 to 006; see CSV)
  - 001 fb-3B-0659: a vinylcyclohexane distractor would also give the keyed product through a hydride-shift rearrangement. This is beyond the course, so it is low risk. The w name is also not in IUPAC form.
  - 002 fb-3B-0227: diethyl ether solubility is "about 8 g/100 mL"; it is closer to 6–7.
  - 003 fb-3B-0228: the "like water ... 105° in water" wording contradicts itself.
  - 004 fb-3B-0897: x[3] "Cl and O are the only non-carbon atoms besides N" ignores H.
  - 005 fb-3B-0354: the hint mnemonic differs from the "rich get richer" mnemonic in fb-3B-0024.
  - 006 fb-3B-0661: "1-bromo-1-phenylethane" should be (1-bromoethyl)benzene.

Everything else held up: all IUPAC and common names, isomer counts (C5H12 3, C6H14 5, C4H10O 7, C3H6Cl2 4, C4H9Cl 4, C4H8 alkenes 4, C5H10 alkenes 5, C5H11Br 8, C4H8O carbonyls 3, C2H2Cl2 3), Markovnikov products, halogenation and aromatic substitution products, bp/solubility/IMF rankings, H-bond pictures, bond angles and polarity items.

## Duplicates

**No exact duplicates.** That means no pair with the same normalized stem, the same choices and the same drawn structures, checked with difflib across all 1,188 items for any pair touching this scope. The templated series (0535–0544, 0551–0554, 0563–0580 "How are I and II related?", 0595–0606) share stems but differ in structures, so they are not duplicates.

Near-identical in content (same question asked twice, worded or drawn differently). In every group the keys and feedback agree:

| Group | Items | Keys / feedback |
|---|---|---|
| Lidocaine functional groups | fb-3B-0407 (condensed) / fb-3B-0528 (drawn) | both amide + 3° amine; consistent |
| Lidocaine molar mass | fb-3B-0409 (formula) / fb-3B-0588 (drawn) | both 234.34; different distractor logic |
| Acetaminophen molar mass | fb-3B-0234 / fb-3B-0582 | both 151.16; consistent |
| Lactic acid molar mass | fb-3B-0235 / fb-3B-0586 | both 90.08; consistent |
| Butanal vs butanone relationship | fb-3B-0392 / fb-3B-0569 | both constitutional isomers |
| cis vs trans 2-butene relationship | fb-3B-0216 / fb-3B-0579 | both cis–trans isomers |
| Ether C–O–C angle | fb-3B-0228 (dimethyl) / fb-3B-0558 (diethyl) | both ~109.5° bent; consistent |

These could be thinned if the bank wants variety. None is an error.
