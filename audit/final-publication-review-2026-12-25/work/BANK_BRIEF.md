# Reviewer brief: Try It question bank (CHEM 3B final publication audit, 2026-12-25)

First read `REVIEWER_BRIEF.md` in this folder (course, level, author decisions, severity scale, tools). This file replaces its "Files", "What to check" and "Output" parts for question-bank packets.

The book embeds "Try It" multiple-choice sets drawn from this bank (also used in the ADAPT homework course and a study game). Your packet is a text file of questions:
`/private/tmp/claude-501/s/408440171239/scratchpad/bank/packets/<packet>.txt`

Each question shows: id, topic, the section that first teaches it, difficulty (1–5), the stem, any stem structures (with the screen-reader description the widget speaks), each choice with its feedback, the keyed choice (`[KEYED]`, always stored first; the widget shuffles choices), and the hint. If a line says `CARD IMAGE (view it): /path.png`, **open that picture with the Read tool**: it shows the question as students see it, with drawn structures; the keyed choice is shaded green.

Source data, if you need exact strings: `/Users/dan/Desktop/Study Games/CHEM3B-FINAL-PUBLICATION-AUDIT-2026-12-25/bank/<topic>.json` (fields: q stem, c choices, k calculator flag (1 = show the calculator chip; it is NOT the key: the keyed choice is always c[0], and the widget shuffles choices on screen), w why-right, x per-choice why-wrong, h hint, s stem structures, cs choice structures, f figures, sec section, d difficulty).

## For EVERY question

1. Cover the key in your mind: read the stem (and picture), solve it yourself from first principles.
2. Judge every choice. Exactly one best answer? Is the keyed choice right? Is any distractor also defensible? Are distractors real misconceptions (not nonsense or grammar tricks)?
3. Check the drawn structures: valence, H count, charges, carbons, names match drawings, wedges.
4. Check the right-answer explanation, each wrong-answer explanation, and the hint: correct, and consistent with the book's conventions? Does the hint give the answer away outright?
5. Stem wording: clear, enough information, uses only content from its section or earlier, GOB level, no unstated assumption. Does the screen-reader description of a stem structure leak the answer to a "what is this compound/functional group" question?
6. Duplicates or near-duplicates inside your packet; repeated number templates.
7. Equity/clinical: scenario wording respectful and medically sound.

## Output (valid JSON, written as you go)

`<AUDIT>` = `/Users/dan/Desktop/Study Games/CHEM3B-FINAL-PUBLICATION-AUDIT-2026-12-25/audit/final-publication-review-2026-12-25`

1. `<AUDIT>/work/assessment/<packet>.json` : one object for EVERY question:
```
{"item":"fb-3B-0036","section":"4.2","type":"bank MC","topic":"short topic",
 "my_answer":"your own answer in a few words","book_answer":"the keyed choice text, short",
 "verdict":"correct|incorrect|partly correct|ambiguous","note":"'' or the problem",
 "bloom":"remember|understand|apply|analyze|evaluate","fix_needed":"'' or the correction"}
```
2. `<AUDIT>/work/findings/<packet>.json` : one object per problem found:
```
{"item":"fb-3B-0036","file":"bank/alcohols.json","field":"q|c[1]|w|x[2]|h|s|cs[0]|sec",
 "category":"ASSESSMENT|SCIENCE|FIGURE|ALT|EQUITY|EDITORIAL","severity":"Critical|Major|Moderate|Minor",
 "issue":"...","evidence":"your working","fix":"...",
 "old":"exact current string of that field (or the part to change), or \"\"","new":"replacement, or \"\"",
 "confidence":"high|medium|low","author_call":true|false}
```
3. `<AUDIT>/work/coverage/<packet>.json` :
```
{"packet":"...","questions_total":N,"questions_solved":N,"cards_viewed":N,"cards_total":N,
 "not_reviewed":[],"limits":"","summary":"5 to 10 lines"}
```

Reply with a short summary: counts by verdict and severity, each Critical/Major finding in one line, anything not reviewed.
