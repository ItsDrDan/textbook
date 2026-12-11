# Bank review D: bank/enzymes.json + bank/nucleic.json (final review 2026-12-10)

Reviewer: independent biochemistry reviewer (Claude). This review only read files. The only files written are bank_D.csv and bank_D.md.

## Scope and denominators

- **Items reviewed:** 155 of 155 (enzymes.json 85, nucleic.json 70). For each item I solved the stem first, then checked the key (c[0]), w, h and every x.
- **Key field:** the brief describes `k` as the keyed index. In the code it is not: `js/fbx.js` marks c[0] as correct (`+b.dataset.k===0`), and `tools/adapt_export.py` line 2 says "the correct answer is ALWAYS c[0]; the 'k' field is the calculator flag". So the 7 items in scope with k=1 (fb-3B-0832, 0892, 0141, 0147, 0327, 0459, 0460) are calculation items, not miskeys. In every item in scope, x is null exactly at index 0. I also checked the whole bank (1,188 items): every item has its single null x at index 0. Other reviewers may want this note.
- **Items with drawn structures that I interpreted:** 13. They are 0956 (lactate → pyruvate), 0957 (ethyl butanoate hydrolysis), 0770, 0771, 0772, 0773, 0841, 0842, 0843 (adenine, cytosine, thymine, uracil and guanine, each checked atom by atom from the bond lists) and 0844, 0845, 0846 (dAMP with labels a = phosphate O, b = base C2, c = C2′ with no OH, d = 3′-OH). All drawings match their stems.
- **Figure items checked from their data (graphs, tables, Haworth tags, pathways):** about 45. All plotted values quoted in w were recomputed from the series points, for example:
  - 0832: Ea values of 60 and 25 kJ/mol, so the enzyme lowers Ea by 35.
  - 0892: initial rate 5 μmol/min.
  - 0890: 74% and 68% at 25 °C.
  - 0849: Tm of 76 and 88 °C.
  - 0824/0825/0888: the curves are true Michaelis–Menten forms. The competitive inhibitor raises Km and keeps Vmax (Km 1.5 → 4.5 → 7.5 with 2× inhibitor). The noncompetitive inhibitor keeps Km and lowers Vmax to 55%.
  - The Haworth tag index mapping was checked against `fHaworth` in fbx.js (tag k marks ring carbon C(k+1)′).
- **Codon and sequence items:** checked by script against the standard genetic code (scratchpad bankD/codon.py). That covers the 22 codon-table entries in 0839, 0840 and 0982, the inline code in 0330, and the transcription, complement and anticodon items 0142, 0146, 0202, 0329, 0331, 0463 and 0982. All are correct.
- **Enzyme classes:** every named enzyme matches its IUBMB EC class:
  - hexokinase 2.7.1.1
  - ALT 2.6.1.2
  - isocitrate dehydrogenase 1.1.1.41
  - lactate dehydrogenase 1.1.1.27
  - fumarase 4.2.1.2
  - aldolase 4.1.2.13
  - glucose-6-phosphate isomerase 5.3.1.9
  - phosphoglucomutase 5.4.2.2
  - pyruvate carboxylase 6.4.1.1
  - glutamine synthetase 6.3.1.2
  - acetylcholinesterase 3.1.1.7

  The rule that ligases spend ATP is applied consistently.
- **Could not fully verify:** the 12 enzyme-cartoon items (0874–0885) and the path/plot rendering. I checked their `kind` and tag data and the logic, but did not look at the rendered images.

## Results

| Severity | Count |
|---|---|
| S1 (wrong key or wrong science) | 0 |
| S2 (misleading) | 1 |
| S3 (wording/polish) | 7 |
| **Total findings** | **8** |

By type: FEEDBACK 7, AMBIGUOUS 1, CONFIRMED ERROR 0.

No wrong keys. No distractor that is also correct (only one minor case of possible double-reading: BANK-D-007, low confidence).

### S2
- **BANK-D-001** (fb-3B-0835, 11.5): the hint defines a cofactor as "metal ions or small organic molecules". That contradicts the course definition (cofactor = inorganic ion, coenzyme = organic), on the item that tests exactly that distinction.

### S3
- BANK-D-002 (0827): w says "trypsin is destroyed ... by stomach acid". Trypsin is acid-stable, just inactive at that pH.
- BANK-D-003 (0462): "Human cells have no reverse transcriptase". Telomerase and LINE-1 are human reverse transcriptases. Reword around "the mRNA stays in the cytoplasm and is degraded".
- BANK-D-004 (0891): w puts the steep fall "above about 45 °C". The item's own graph falls from 38 °C and is at 50% by 42 °C.
- BANK-D-005 (0826): "Adding substrate would only help at point a". Point b is also on the rising part of the curve.
- BANK-D-006 (0329): x1 says a 5′→3′ complement of the coding strand "pairs base-by-base ... matches the template". It is parallel, not the template.
- BANK-D-007 (0960): row IV "DNA: nucleus" could be read as a second error (mitochondrial DNA). Low risk.
- BANK-D-008 (2109): the stem says "worker" but the choices switch to "His".

## Duplicates and near-duplicates

No exact duplicates (stem + key similarity under 0.7 for every pair). The concept clusters below have consistent keys and feedback. None contradicts another; the only clash is BANK-D-001's hint against 0456, 0894 and 11.5.

| Concept | Items |
|---|---|
| Induced fit | 0128, 0833, 0876 |
| Competitive inhibition | 0134, 0197, 0285, 0455, 0824, 0874, 0879, 0880, 0883, 0888, 0983 |
| Noncompetitive inhibition | 0135, 0454, 0825, 0875 |
| Irreversible inhibition | 0136, 2109, 0895 (heavy metal = irreversible and noncompetitive, per conventions) |
| Feedback / allosteric | 0137, 0836, 0884 (0884 reuses the noncompetitive cartoon for allosteric regulation, which fits the book's wording) |
| Saturation | 0133, 0826, 0887 |
| Rate vs [enzyme] | 0284, 0886 |
| Temperature | 0131, 0453, 0829, 0830, 0890, 0891, 0882 |
| pH | 0132, 0827, 0828, 0889 |
| Ea and ΔH | 0196, 0831, 0832, 0954 |
| Vitamin → coenzyme | 0138, 0457, 0834, 0200 |
| Fat-soluble vitamins | 0286, 0958, 0959, 0458 |
| Cofactor | 0456, 0835, 0894 |
| Digestive hydrolases | 0280, 0339, 0452, 0955 |
| Oxidoreductase | 0337, 0956 |
| Zymogen / covalent modification | 2094, 2095, 2096 |
| Chargaff | 0141, 0459 |
| G–C has 3 H bonds | 0144, 0335, 0460, 0771, 0849 |
| Nucleoside vs nucleotide | 0139, 0461, 0844 |
| Deoxyribose C2′ | 0287, 0768, 0769, 0846 |
| Purines | 0288, 0770, 0843, 0841 |
| U only in RNA | 0140, 0842, 0960, 0838, 0336 |
| Transcription | 0146, 0329, 0463, 0982 |
| Anticodon | 0202, 0331 |
| 5′→3′ replication | 0204, 0334 |
| Cell locations | 0289, 0961 |
| tRNA bonds | 0291, 0292, 0963 |
| RNA types | 0201, 0464 |
| Retrovirus | 0150, 0293 |
| Splicing | 0327, 0328, 0848 |
| Mutation types | 0148, 0149, 0203, 0332, 0333, 0840, 2117 |
| Translation | 0330, 0839, 0982 |

## Checked and found sound (selected)

- Heavy metals are described as irreversible and noncompetitive, binding –SH (0895), as the conventions require.
- Feedback inhibition is filed as allosteric regulation, not as noncompetitive inhibition (0137, 0836).
- Ligases spend ATP (0283, 0450).
- Citrate synthase does not appear in scope.
- All strand directions follow the house style (template read 3′→5′, RNA built 5′→3′, antiparallel answers labeled).
- Mutation consequences (silent, missense, nonsense, frameshift) are correct.
- The answers on recombinant DNA (restriction enzyme, ligase) and PCR (heat-stable polymerase) are correct.
