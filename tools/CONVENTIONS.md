# CHEM 3B textbook — conventions record (brief item L06)

One place to see every convention the book teaches, where it is taught, and what depends on it.
If you change a convention, update every "Depends on it" location in the same pass and add an errata line in About This Book.

| Convention | Taught (authoritative) | Depends on it |
|---|---|---|
| ATP: 2.5 per NADH, 1.5 per FADH2, 10 per acetyl CoA; 30–32 per glucose (32 malate–aspartate, 30 glycerol-3-phosphate); 106 palmitate, 120 stearate; activation −2 | 13.4 "ATP numbers in this course" box; 14.5 tally | 13.4 table, 14.2 table, 14.4 efficiency, 14.1 per-carbon, 15.3 box, 15.4, 14.6/15.12 guides, 14.7/15.13 problems, bank/metabolism.json (fb-3B-0157, 0175, 0177), Find-the-Error 14.67, 15.69, concept maps ch14/15 |
| ATP hydrolysis 7.3 kcal/mol (30.5 kJ/mol); "releases energy overall" (bond breaking costs energy) | 13.2 | 13.1, 13.4 efficiency (35%), 14.4 (35%) |
| Three stages of catabolism; "cytosol" for glycolysis and lipogenesis | 13.1, 9.5 | 13.5, 15.6, Chapter 13–15 guides |
| Six traditional enzyme classes (EC 7 translocases mentioned, not assessed); citrate synthase = transferase (switched from ligase 2026-11-14, batch AH); aconitase = lyase | 11.1; 14.3 table | 14.6 guide, Glossary (ligase, transferase), bank fb-3B-2030, ADAPT ch14 copy, Final Boss copy |
| Cofactor = inorganic ion; coenzyme = organic, usually vitamin-derived | 11.5 | 11.4 tip, 11.8 guide, Glossary |
| Feedback inhibition = allosteric regulation (11.6), not filed under noncompetitive inhibition | 11.6 | 11.4 tip |
| Heavy metals: irreversible **and** noncompetitive inhibitors that bind –SH (also disrupt disulfides/salt bridges); never cofactors | 11.4, 10.10 | 11.8 guide, bank fb-3B-0895 |
| IUPAC names on exams; common names recognized; pent-2-ene and 2-pentene both accepted | 2.3, 2.5, 3.1, 7.1, 7.5 | Practice Problems naming sections |
| Hydrolyzable / non-hydrolyzable lipids (= saponifiable / nonsaponifiable) | 9.6 | 9.7 guide, concept map ch09 |
| Omega numbering and 18:1 shorthand | 9.1 | 9.7, 9.8 |
| Oligopeptide 2–20, polypeptide 21–40, protein >40 aa | 10.4 | 10.6, 10.11 |
| Four R-group interactions: hydrophobic, H bonds, salt bridges, disulfides (no metal coordinate bonds) | 10.5, 10.8 | 10.10, 10.11 |
| No pKa (instructor, 2026-11-11). Acid strength is a ranking: carboxylic acid > phenol ≈ thiol > alcohol ≈ water, shown by NaHCO3 (acids only) and NaOH (acids, phenols, thiols). At body pH, –COOH → –COO⁻ and amines → –NH3⁺; phenols and alcohols stay neutral; in strong acid, –COOH keeps its H | 4.10, 6.10 | 4.7, 4.11, 6.11, 6.12, 13.4, 14.7 |
| Side chain charge at pH 7.4 by category: acidic (Asp, Glu) −, basic (Lys, Arg) +, His mostly neutral; pI gives net charge of the free amino acid only | 10.1, 10.2 | 10.12 problems (C02), Find-the-Error 10.81 |
| Point mutation = substitution; insertion and deletion separate | 12.7 | 12.10 guide |
| DNA written 5′-GTAC-3′ (no "d"); template read 3′→5′, RNA built 5′→3′; coding strand | 12.2, 12.4 | 12.3, 12.11 problems, Find-the-Error 12.76 |
| Ten essential amino acids (arginine counted) | 15.11 | 15.12 guide |
| Urea cycle: entry step + four steps; "equivalent of 4 ATP" per urea (3 ATP molecules, the one split to AMP counts as 2; decided 2026-12-31) | 15.9 | 15.10 tip |
| Oxidation = more C–O / fewer C–H; [O]/[H] over arrows | 5.4 | 4.5, 13.x pathway tables |
| Water bent ~105°, amine ~107°; ideal angle by electron groups | 1.5 | 1.9 guide |
| IMF = dispersion, dipole–dipole, H bonding only (ionic and network solids compared separately) | 1.8 | 1.2, 2.x–9.x property rankings |
| Solubility cut-offs: alcohols ≤4 C, carboxylic acids ≤~5 C, amines up to about 5–6 C (2026-12-11, CH-B-209) | 4.3, 6.3, 7.2 | 4.12, 6.12 problems, 7.12 summary |
| No curved-arrow mechanisms, no R/S, no E/Z, no Henderson–Hasselbalch, no conformer analysis (no Newman projections, no axial or equatorial positions). Allowed exception (instructor, 2026-11-13): the one arrow on the 8.4 ring-closure slide (Figure 8.4.3), which shows which atoms join. "Hydride" is not used; say "two electrons and an H⁺" (the NaBH₄ "hydride reagent" in 5.4 stays) | For Instructors page | all chapters |
| Spanish only as glossary term equivalents ("Español: …"); never Spanish sentences or passages | Glossary intro (488232) | any new page or box; glossary_es.py |


Section numbers above follow the 2026-11-12 renumbering (12.9→12.5, 12.5–12.8→12.6–12.9; 13.7→13.9, 13.8–13.9→13.7–13.8; Chapter 15 reordered into a lipid block 15.1–15.6 and a protein block 15.7–15.11). Map: tools/section_moves_2026-11-12.json.

Index: the printed Index in the full-book PDF comes from the tags on each page, not from the list on the Index page. When a term moves to another section, move its tag as well (see tools/index_tag_moves_2026-11-13.json). A tag with a plain hyphen does not print; add a copy of the tag with an en dash (omega–3 fatty acid) beside it.

Side-by-side pictures and the PDF: a figure that holds a row of pictures is written `<figure role="group"><div class="row">`. Keep `role="group"`, even if an accessibility checker flags it on a figure with a caption: without it the LibreTexts PDF maker can leave the pictures out (35 were missing on December 26, 2026). After every compile, run tools/check_pdf_figures.py; it must report 0 dropped pictures. A compile replaces the public full PDF at once.
