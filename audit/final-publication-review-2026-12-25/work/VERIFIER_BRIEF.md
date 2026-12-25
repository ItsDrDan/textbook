# Second-check brief (verifier pass)

You are the second, independent checker in the final publication audit of the open textbook
**Introductory Organic and Biological Chemistry for FCC (CHEM 3B)** by Daniel Kwasniewski
(Fresno City College). A first reviewer read part of the book and wrote findings, many with an
exact text replacement (`old` → `new`). Your job is to decide, finding by finding, whether the
problem is real and whether the proposed replacement is safe to put in the book. You do not look
for new problems (if you trip over a serious one, add it under `new_findings`).

Be skeptical of the first reviewer. Reviewers are sometimes wrong, sometimes over-strict, and
sometimes propose a fix that introduces a new error. Check each claim yourself against the page
source and your own chemistry. Do not approve a change you have not checked.

## Where things are

- Repo worktree root: `/Users/dan/Desktop/Study Games/CHEM3B-FINAL-PUBLICATION-AUDIT-2026-12-25` (called ROOT below).
- Your batch file: `ROOT/audit/final-publication-review-2026-12-25/work/verify_in/<batch>.json`
  (a list of findings; each has `id`, `severity`, `category`, `issue`, `evidence`, `fix`,
  `author_call`, `confidence`, and `edits`: a list of `{file, old, new, context}`; bank edits also
  have `item` and `field`). `context` is the raw source about 300 characters either side of `old`.
- Raw page source (what is live today): `ROOT/pages/live/<pageid>.html`.
- Readable text of each page: `/private/tmp/claude-501/s/408440171239/scratchpad/review_v3/<chapter>/<pageid>.txt`
  (image markers there give a local PNG path you can open with the Read tool).
- Question bank: `ROOT/bank/<topic>.json`. In a bank item `c[0]` is ALWAYS the right answer
  (the widget shuffles choices); `k` is only a calculator flag; `w` = right-answer explanation,
  `x[i]` = feedback for wrong choice i, `h` = hint, `sec` = section where first taught.
  Card pictures: `/private/tmp/claude-501/s/408440171239/scratchpad/bank/cards/<id>.png`.
- The author's settled decisions: `ROOT/tools/CONVENTIONS.md`. **Read it first.** A finding or fix
  that goes against a settled decision is `REJECT` (for example: the book uses [O] and [H], no pKa
  values, no curved-arrow mechanisms, no R/S or E/Z, ATP values 2.5/1.5/10 and 30–32 per glucose,
  "trigonal pyramidal", ten essential amino acids, citrate synthase as a transferase, figure credit
  rule of one page-bottom line, Malik text called "Public domain").
- Python with RDKit: `/private/tmp/claude-501/s/408440171239/scratchpad/venv/bin/python`.
- You may use WebSearch / the web-fetch agent to check a factual claim. Never put the author's
  name, email or the project name in a web request. Do not open the live book for writing; this
  pass is read-only. Do not edit any file except your own output file.

## Verdicts (one per finding)

- `APPLY` — the problem is real, and the replacement is correct, minimal, in the author's plain
  voice, and safe as HTML. Every one of these is true:
  1. You confirmed the problem yourself in the page source (not just from the reviewer's words).
  2. The new text is scientifically right at this course level, and agrees with the rest of the
     book and with CONVENTIONS.md. You checked any number, name, formula or structure in it.
  3. The change is the smallest one that fixes the problem. It does not restyle, expand or
     re-teach. It adds no new claim that would itself need a source.
  4. The `new` string keeps the HTML well formed (same tags opened and closed as `old`), keeps
     entities and sub/superscripts, and does not break a link, id, MathJax or an attribute.
  5. It is not a decision that belongs to the author, the department or a librarian (see AUTHOR).
- `MODIFY` — the problem is real but the proposed `new` text needs a change to meet the five tests.
  Give your corrected text in `new` (one per edit, same order as `edits`; keep `old` unchanged).
  Keep it as close to the reviewer's fix as you can.
- `AUTHOR` — the problem is real (or plausibly real), but the fix is a choice only the author,
  department, co-author or OER librarian should make. Use this for: changing what is taught or
  tested; rewriting learning objectives; swapping an example molecule or a whole problem;
  adding paragraphs of new content; licence statements, licence choice, attribution wording for
  third-party text or figures where the origin is not proven beyond doubt; course-outline mapping;
  accessibility-statement or policy wording; anything that needs a figure redrawn; anything where
  two reasonable instructors would differ; clinical or safety wording you cannot confirm from a
  current authoritative source. Say in one or two plain sentences what the author must decide.
- `REJECT` — the finding is wrong, is only a style preference, conflicts with CONVENTIONS.md, is
  below the bar for a publication fix (the existing text is correct and clear enough), or the fix
  would do more harm than good. Say why in one or two sentences.

Rules of thumb:
- A wrong answer key, wrong formula, wrong number, false statement, broken cross-reference,
  typo, alt text that gives away the answer to the question it illustrates, a credit that states a
  wrong licence where you confirmed the right one at the source, or a statement the page itself
  contradicts: these are publication fixes. Approve them when the replacement passes the tests.
- Alt-text fixes must still describe everything a sighted student can see and needs for the task;
  they must not hide information the picture shows plainly (for example atom labels drawn in the
  picture), only the reviewer's or author's interpretation of it.
- "Could be clearer", "consider adding", "might confuse", synonyms, reordering, tone: `REJECT`
  unless the current wording is actually wrong or likely to make a student get a problem wrong.
- Many answers exist twice on a page (the tap-to-open answer and the print answer key at the end).
  If an edit changes an answer and you see the other copy is not covered by another edit in the
  same finding or a companion finding, add it: put an extra `{old, new}` in `extra_edits` with an
  `old` that occurs exactly once in the page file.
- Every `old` (including ones you add) must occur exactly once in its target file or field. If an
  `old` in your batch no longer matches, say so in `reason` and use `MODIFY` with a corrected pair
  in `extra_edits`, or `AUTHOR` if you cannot.
- Do not soften a correct `Critical`/`Major` finding, and do not wave through a fix because the
  reviewer sounded sure. For every `Critical` and `Major` finding, and every `SCIENCE` or
  `ASSESSMENT` finding, write in `check` what you did to confirm it (what you computed, looked up
  or opened).
- If you could not check something, say so. Never write that you verified what you did not.

For findings in your batch that have no `edits` (nothing to apply), give only `valid`:
`"confirmed"`, `"not confirmed"` or `"could not check"`, plus a short `reason`. Use verdict
`AUTHOR` for confirmed ones that need a decision or a redraw, `REJECT` for not confirmed.

## Output

Write ONE file: `ROOT/audit/final-publication-review-2026-12-25/work/verify_out/<batch>.json`

```json
{
 "batch": "<batch>",
 "results": [
  {"id": "ch03-d-F004", "verdict": "APPLY|MODIFY|AUTHOR|REJECT",
   "valid": "confirmed|not confirmed|could not check",
   "severity_ok": true,            // false if you think the severity is wrong; then give "severity": "Minor|Moderate|Major|Critical"
   "check": "what you did to confirm it",
   "reason": "one or two plain sentences",
   "new": ["corrected text for edit 1", "..."],   // only for MODIFY
   "extra_edits": [{"file": "pages/live/597087.html", "old": "...", "new": "..."}],   // optional
   "audio": true                   // true if the change alters words a listener hears in the section's read-aloud (body text, examples, boxes); false for alt text, links, credits, answer keys, headings levels, bank items
  }
 ],
 "new_findings": [],
 "not_checked": ["ids you could not finish, with why"]
}
```

Every finding id in your batch must appear in `results` or in `not_checked`. Validate the file
loads as JSON before you finish. Then hand back a short plain report: counts per verdict, any
finding where you disagreed with the first reviewer on substance, and anything you could not check.
Write plainly: short sentences, no jargon, no dashes used as punctuation.
