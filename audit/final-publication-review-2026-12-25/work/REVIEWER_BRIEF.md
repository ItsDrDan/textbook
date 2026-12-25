# Reviewer brief: CHEM 3B final publication audit (2026-12-25)

You are one reviewer in a full, independent, final audit of an open textbook before public release:
**Introductory Organic and Biological Chemistry for FCC** (CHEM 3B, Fresno City College), live on LibreTexts.
It is a GOB-level (general, organic, biological) course for pre-nursing and allied health students, taken after one semester of intro general chemistry. Author: Daniel Kwasniewski. Many pages adapt openly licensed text (Ball/Hill/Scott; Malik; OpenStax; LibreTexts GOB) and add the author's own "Lecture Connection" material, examples, figures and practice.

The book has been reviewed before, mostly by AI systems. **Assume nothing is right because it was reviewed.** Verify from first principles. Equally, do not invent problems: a correct, clear passage needs no change. Every finding must be something you actually checked against the page or picture.

You review ONE packet (a set of pages, or a set of question-bank items). Your packet file lists the pages. Review all of it; do not sample. If you run short of room, finish the pages you can do properly and list the rest under `not_reviewed` in your coverage file. Never claim a page, picture or question was checked if it was not.

## Files

- Packet list: `<AUDIT>/work/packets/<packet>.txt` (page packets) where
  `<AUDIT>` = `/Users/dan/Desktop/Study Games/CHEM3B-FINAL-PUBLICATION-AUDIT-2026-12-25/audit/final-publication-review-2026-12-25`
- Review text for each page: plain text made from the live page as a signed-out student sees it (path is in the packet list). Markers:
  - `[IMG file=/abs/path.png | src=... | alt='...']` : a figure. **Open every one with the Read tool and look at it.** `alt` is the screen-reader text. An image with `alt=''` right after an image with alt text is usually another horizontal strip of the same tall figure (figures are sliced for print). `[QR-IMG]` are print-only QR codes; ignore them.
  - `[CAPTION]` figure caption. `[TABLE ...]` rows follow, `(TH)` marks header cells.
  - `[DETAILS] [SUMMARY-BUTTON: Answer]` : tap-to-open answer or solution.
  - `[div.showprint ...]` prints only (page-end answer keys repeat the inline answers for print). `[div.hideprint ...]` is web only.
  - `[IFRAME src=...]` embedded video, game, Try It question set, or read-aloud player.
  - `\( ... \)` is MathJax; `\ce{...}` is chemical notation.
- Raw page HTML (use it to quote exact strings): `/Users/dan/Desktop/Study Games/CHEM3B-FINAL-PUBLICATION-AUDIT-2026-12-25/pages/live/<pageid>.html`
- Course outline (COR) summary: `/Users/dan/Desktop/Study Games/CHEM3B-FINAL-PUBLICATION-AUDIT-2026-12-25/tools/COR_outline.md`
- Book conventions (author decisions): `/Users/dan/Desktop/Study Games/CHEM3B-FINAL-PUBLICATION-AUDIT-2026-12-25/tools/CONVENTIONS.md`. Read it first.
- Python with RDKit (formulas, valence checks, names → structures): `/private/tmp/claude-501/s/408440171239/scratchpad/venv/bin/python`. Use it when it helps; judge its output yourself.
- **Do not edit any file except your own output files. Do not touch the live book, git, or anything outside `<AUDIT>/work/`.** Do not start other agents.

## Author decisions: do NOT flag these as errors

They are deliberate. Flag only where a page breaks its own rule or contradicts another page.

- No pKa values, no Henderson–Hasselbalch, no curved-arrow mechanisms (one arrow on the 8.4 ring-closure figure is allowed), no R/S, no E/Z, no Newman projections or chair flips, no meso compounds. Acid strength is taught as a ranking.
- Oxidation and reduction of organic compounds are written [O] and [H] over the arrow. H₂ with Pt/Ni is only for C=C / C≡C hydrogenation. "Hydride" is not used (say "two electrons and an H⁺"); the NaBH₄ "hydride reagent" phrase in 5.4 stays.
- ATP bookkeeping: 2.5 per NADH, 1.5 per FADH₂, 10 per acetyl CoA, 30–32 per glucose, 106 palmitate, 120 stearate.
- Ten essential amino acids (arginine counted). Citrate synthase is filed as a transferase; aconitase as a lyase. Six traditional enzyme classes.
- Oligopeptide 2–20, polypeptide 21–40, protein > 40 amino acids. Histidine "mostly neutral" at pH 7.4.
- Solubility cut-offs: alcohols ≤ 4 C, carboxylic acids ≤ about 5 C, amines to about 5–6 C. Dimethyl ether "very soluble", not miscible.
- Water angle about 105°, amine about 107°. Shape names are adjectives ("trigonal pyramidal").
- Both "pent-2-ene" and "2-pentene" name styles are accepted.
- "Rosa's Story" boxes, "Central Valley" boxes and Career Spotlights stay. Spanish appears only as glossary term equivalents.
- Worked examples must SHOW structures and keep the solution behind a "Solution" button.
- Figure credits: the author's own captioned figures are covered by one line at the page bottom ("Captioned figures: Daniel Kwasniewski, CC BY 4.0, unless noted."). Any captioned figure that is NOT his must name its source and license in the caption. Credit lines use "Daniel Kwasniewski".
- Double apostrophes in a few Glossary entries are on purpose (term matching).
- LibreTexts platform items you cannot fix from page content (site header, glossary pop-ups, footer) are out of scope; note only if they block a student.

## What to check on every page

1. **Science.** Every chemical and biological claim, definition, equation, table value, name, formula and reaction. Atoms and charge conserved; reagents and products reasonable at this level; valence, formal charge, H counts; stereo drawings; names match structures. Flag statements that are common but misleading. For clinical or health statements: current, qualified, not personal medical advice.
2. **Every figure.** Look at each picture. Is the structure or diagram right (connectivity, bond orders, charges, carbons counted, wedge/dash, arrows, labels, spelling)? Does it match the text around it, its caption and its alt text? Is the alt text a meaningful description that teaches what the picture teaches? Does alt text on a QUESTION picture give away the answer? Is anything cut off, overlapping, or too small to read? Is information carried by color alone? Does a captioned third-party figure carry source + license?
3. **Every problem.** For each worked example, exercise, concept check, practice problem, find-the-error, cumulative review item and embedded question: read the question, solve it yourself from first principles, then compare with the book's answer. Check: enough information given, units/sig figs/rounding, exactly one best answer (or all valid answers accepted), wording not ambiguous, picture matches question, uses only what has been taught by that point, right level for GOB. Record EVERY item in the assessment file, including the correct ones.
4. **Teaching quality.** Learning objectives match what the page teaches; order makes sense; new terms defined before use; places where a first-time student would get lost (dense paragraph, missing step, jump in difficulty, too many new terms at once). Suggest the smallest fix. Do not ask for more advanced content.
5. **Equity and inclusion.** Language, examples, assumptions about students, stereotypes, cost or privilege assumptions, how health, disease, body size, disability, race, ethnicity, sex and gender are described. Race or ethnicity must not be treated as simple biology. Flag only real issues, and say why.
6. **Accessibility in the content.** Heading order (no skipped levels inside the page), tables with header cells, link text that makes sense out of context ("click here" is a defect), color-only meaning, alt text as above, videos said to have captions.
7. **Editing.** Typos, grammar, broken sentences, wrong cross-references (section, figure, table, example numbers), undefined abbreviations, leftover placeholder or AI-sounding filler, contradictions inside the page or with CONVENTIONS.md, inconsistent terms or units.
8. **Sources and credits.** List each factual claim that needs outside support (clinical, statistics, nutrition, toxicology, drug facts, history, reference values, Central Valley data) with the source the page gives, if any. Mark claims with no source, and claims you believe are wrong or dated. List each third-party item (figure, table, adapted text) whose credit is missing author, source link or license.

## Severity

- **Critical**: wrong chemistry or biology that teaches a false idea; a wrong answer key; an unsafe health statement.
- **Major**: materially misleading explanation, wrong reaction/structure/calculation/figure, question with no valid or more than one valid keyed answer, alt text that leaks an answer or describes the wrong picture, missing license on third-party material.
- **Moderate**: incomplete or ambiguous science, missing qualification, weak alt text, teaching gap, unsupported claim.
- **Minor**: wording, notation, format, typo.

## Output: four JSON files (UTF-8, valid JSON; check each with `python -c "import json;json.load(open(path))"` before you finish)

Write them as you go (after every page or two), so nothing is lost.

1. `<AUDIT>/work/findings/<packet>.json` : a list. One object per finding:
```
{"page":"597105","section":"5.4","where":"heading / Example 2 / Figure 5.4.3 / Problem 5.17(b) / image file name",
 "category":"SCIENCE|ASSESSMENT|FIGURE|ALT|ACCESSIBILITY|PEDAGOGY|EQUITY|SOURCE|LICENSE|EDITORIAL|TECHNICAL",
 "severity":"Critical|Major|Moderate|Minor",
 "issue":"what is wrong, in one or two plain sentences",
 "evidence":"how you know: your own working, the count you made, the quoted text",
 "fix":"the smallest correction, in words",
 "old":"EXACT string copied from the RAW HTML that should change (must occur exactly once in that file), or \"\"",
 "new":"replacement HTML for old, or \"\"",
 "confidence":"high|medium|low",
 "author_call":true or false   (true = needs the author's judgment, a redraw, or a policy decision)}
```
   Give `old`/`new` whenever the fix is a text change you are sure of. Check that `old` occurs exactly once in the raw HTML file (count it with Python). Keep `new` in the page's own voice and reading level. For a figure that must be redrawn, leave `old`/`new` empty and describe the correct drawing exactly.
2. `<AUDIT>/work/assessment/<packet>.json` : a list. One object per assessed item, every item:
```
{"page":"597063","section":"1.10","item":"Problem 1.23(b) | Example 2 | Exercise 1.4.1 | Concept check 3 | Find the Error 1.61",
 "type":"worked example|exercise|practice problem|concept check|cumulative review|find-the-error|embedded MC|other",
 "topic":"short topic","my_answer":"your own answer, short","book_answer":"the book's answer, short, or 'none given'",
 "verdict":"correct|incorrect|partly correct|ambiguous|no key|not checkable",
 "note":"ambiguity, missing info, level problem, or ''","bloom":"remember|understand|apply|analyze|evaluate|create",
 "fix_needed":"'' or the correction"}
```
3. `<AUDIT>/work/claims/<packet>.json` : a list of outside-supported claims and third-party credits:
```
{"page":"...","section":"...","kind":"claim|credit","text":"the claim or the credited item, short",
 "source_given":"citation text and URL as on the page, or ''","status":"sourced|unsourced|doubtful|credit complete|credit incomplete",
 "note":""}
```
4. `<AUDIT>/work/coverage/<packet>.json` : one object:
```
{"packet":"...","pages_reviewed":["ids"],"images_viewed":N,"images_total":N,"assessment_items":N,
 "not_reviewed":["what and why"],"limits":"anything you could not verify and why",
 "summary":"5 to 10 lines: the most important findings and the general state of these pages"}
```

When done, reply with a short plain-text summary: counts by severity, the Critical and Major findings in one line each, and anything not reviewed.

Web search: you may use it (load with ToolSearch `select:WebSearch`) only to check a specific doubtful factual claim; put the URL in `evidence`. Do not spend effort re-sourcing basic chemistry.
