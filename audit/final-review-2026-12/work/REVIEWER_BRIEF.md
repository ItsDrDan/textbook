# Brief for independent reviewers (final publication review, 2026-12-10)

Book: *Introductory Organic and Biological Chemistry for FCC* (CHEM 3B, Fresno City College), version 1.3, by Daniel Kwasniewski ("Dr. Dan"). Audience: second-semester GOB students after CHEM 3A, mostly heading to nursing and other health careers in the Central Valley.

Repo root: `/Users/dan/Desktop/Study Games/github.nosync/textbook`

- `pages/live/<pageid>.html` is an exact snapshot of each live LibreTexts page (verified no drift on 2026-12-10). Titles by id: `pages/LIVE_SNAPSHOT.md`. This is the authoritative text.
- `bank/*.json`: the question bank (1,188 items). Fields: `id`, `q` stem (HTML), `c` choices (CORRECTION: the right answer is ALWAYS `c[0]`; the widget shuffles at display time), `k` = calculator flag (1 = calculator allowed), NOT the answer key, `h` hint, `w` explanation of the right answer, `x` per-choice why-wrong (null at the key), `sec` book section, `d` difficulty, `s` structure(s) drawn with the stem, `cs` structures drawn as choices, `f` figure, `src` source note. A structure is `{a:[[element,x,y,charge,?],...], b:[[i,j,order],...], skel:true}`; skeletal drawings have implicit H on C; bond order 2/3 = double/triple; extra fields may mark wedges. Labels like "OH", "NH2", "COOH" are condensed groups.
- House conventions you must NOT flag as errors (decided by the author): `tools/CONVENTIONS.md`. Key ones: carbonyl reduction is written [H] (not H2/Ni); "two electrons and an H+" instead of "hydride"; no pKa values (acid strength by ranking); ATP yields: the book uses 2.5/1.5 per NADH/FADH2 and labels 36/38 as an older convention; citrate synthase = transferase; no Newman projections or chair flips; GOB scope, not majors level.
- Earlier AI reviews exist in `audit/` and `tools/*REVIEW*`. Do not read their conclusions before forming your own; you may consult them afterwards only to mark a finding "already known".

Rules:
1. Read only. Do not edit any file except your own output files in `audit/final-review-2026-12/work/`. No git commands that change anything. No network publishing. Do not run old sync/upload scripts.
2. Solve each item yourself BEFORE looking at the key/answer. Then compare.
3. Report only what you can defend with chemistry. Separate: CONFIRMED ERROR (fact or key is wrong), AMBIGUOUS (a student with a sound reason would answer differently / two defensible answers / a distractor is also correct), FEEDBACK (explanation, hint or why-wrong is wrong or reveals the wrong idea), PEDAGOGY (improvement, not an error). Give severity: S1 = wrong key or wrong science a student will learn; S2 = misleading/ambiguous; S3 = wording/polish.
4. For each finding give: stable id (yours, e.g. BANK-A-001), item or page id + section, exact current wording (short quote), your reasoning, a proposed exact replacement text, confidence (high/medium/low).
5. Keep a count: items/pages reviewed, items with structures you interpreted, items you could not verify and why. Honest denominators matter more than volume.
6. Write a CSV with columns: finding_id,type,severity,confidence,location,item_or_page_id,current,problem,proposed,evidence AND a short Markdown summary with counts. Your final message: the counts plus the S1/S2 findings in one line each.
