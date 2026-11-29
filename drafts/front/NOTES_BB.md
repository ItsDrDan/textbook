# Notes: draft Front Matter pages (2026-11-29)

Drafts only. Nothing published, pushed or committed. Files:
- `drafts/front/how_to_use_this_book.html`
- `drafts/front/accessibility_conformance_report.html`

Models: `github/CHEM3Atextbook/drafts/front/how_to_use_this_book.html` and `accessibility_conformance_report.html` (built by `tools/build_acr.py` + `tools/acr_template.html`). The 3B drafts keep their section order, tone and the 50-row VPAT table, with these markup changes for 3B:
- Internal links are `/@go/page/<id>` with `style="text-decoration:underline"`, as on For Instructors (597396).
- The ACR table does **not** use `mt-responsive-table` (batch AD: it hides header cells on phones). It sits in the same sideways-scroll region as the batch BB Key Terms tables (`div` with `tabindex="0" role="region" aria-label`), and drops the `data-th` attributes.
- Both pages end with the Attribution box copied from 597396, minus "with AI assistance; reviewed by the author".
- No Spanish sentences; no AI mention; no "Dr. Dan" credit lines.

Key: P = `pages/live/<id>.html`; FV = `audit/FINAL_VERIFICATION_2026-11-20.md`; QA = `audit/WEB-PDF-ACCESSIBILITY-QA.md`; GV = `audit/GAMES-AND-TRYIT-VALIDATION.md`; DS = `review/01_DEPARTMENT_SUMMARY.md`; CP = `audit/NEXT-SESSION-CHECKPOINT.md`; BB = `tools/batchBB_build.py` + `tools/batchBB_2026-11-29.json`.

## How to Use This Book: claims and sources

| Claim | Source |
|---|---|
| Free, works on phones; students headed into nursing, dental hygiene, radiologic technology, respiratory therapy, other health professions | P597270 "Who this book is for"; DS "Audience", "Cost" |
| 15 chapters; landing page, sections, Chapter Guide, Practice Problems, Practice Games | P597270 "How this book is organized"; DS table; `pages/LIVE_SNAPSHOT.md` |
| "Your Route Through Chapter N": prerequisites, three-question readiness check, suggested study path; starts Rosa's Story | P597396 (landing pages); P597039 (Ch 1 landing: "Before you start", 3 readiness questions, "Meet the Patient: Rosa's Story, Part 1 of 15") |
| Section pages list their learning objectives | P597270 "Alignment with the course outline" |
| Lecture Connection: course emphasis, worked examples, figures, Professor Tips; read it before lecture; "at the bottom" | P597270 "How this book is organized", "How to use it"; P597396 |
| Chapter Guide worked examples in Problem/Solution/Check form | P597270 ("exam-style worked examples in Problem/Solution/Check form"); P597062 (Ch 1 guide examples end with "Check") |
| Professor Tips | P597396, P597270; 139 boxes titled "Professor Tip" (grep of pages/live) |
| Clinical Connection boxes (Nursing, Dental Hygiene) and Health Career Connection boxes | box titles in pages/live: "Clinical Connection: Nursing" 54, "Clinical Connection: Dental Hygiene" 44, "Health Career Connection" 18 |
| Exam questions are often written as scenarios | P597270 Professor Tip ("Exam questions ... increasingly written as scenarios") |
| Valley Connection boxes, at least one per chapter, each with "Think about it" | P597270 ("at least one per chapter", "ends with a 'Think about it' question"); DS (25 boxes) |
| Rosa: fictional adult with type 2 diabetes; dental and medical care; medicine polarity in Ch 1 to ketones and BUN in Ch 15 | P597270 "How this book is organized" |
| 78 video lessons from the CHEM 3B playlist, every one captioned (CC button) | DS "Media" (78, captioned); P597270 ("video lessons from the instructor's CHEM 3B playlist"; "Every video has captions (use the CC button)"); 78 YouTube iframes in pages/live (75 distinct ids) |
| Summary closes many sections | P597396 ("a short Summary"); P597270 version 1.1 ("Added a summary to 31 sections"); 31 boxes titled "Summary" |
| Exercises and practice problems have an Answer button (no Hint button on page exercises) | 1,640 `<summary>Answer` controls in pages/live; FV (1,640 Answer controls); no "Hint" control on section pages (grep 597094) |
| About 120 Try It boxes; ungraded; Hint gives a clue without the answer; every wrong choice explained; no login; progress in this browser only; nothing graded or tracked | 120 "Try It" box titles in pages/live; DS ("about 120 ... every answer choice explained, no login"); GV ("Hint gives a concept cue without the answer; a wrong choice gets feedback written for that choice and 'Try again'"); P597270 ("Progress is saved only in your browser; nothing is graded or tracked") |
| 11 Hands-on Lab boxes; examples 1.3, 1.5, 9.2, 6.10, 10.9 | 11 box titles "Hands-on Lab:" in pages/live (1.3, 1.5, 4.1, 6.10, 9.2, 10.2, 10.4, 10.9, 11.3, 11.4, 15.5), mapped with LIVE_SNAPSHOT.md |
| Predict, try, explain (Hands-on Lab advice) | Wording is the 3A model's advice, not a stated 3B rule; it matches the predict-first framing of the 3B lab boxes (e.g. 597118 text). Editorial, not a factual claim. |
| 30 In the Lab boxes; 28 with "Virtual lab:" link to itsdrdan.github.io/chem3blabs; run tests, record own observations, answer the manual's questions | DS "Lab tie-ins"; P597396 Supplements; 30 "In the Lab" box titles in pages/live; CP 2026-11-18 (13.9 and 15.5 urine boxes have no experiment) |
| Use virtual lab for pre-lab, practical review, approved make-up | P597396 ("pre-lab practice, excused make-ups, remote or hybrid sections, or review before a lab practical") |
| Instructor tells which experiments your section runs | P597270 "Companion lab manual" |
| Practice Problems: 67 to 83 original problems per chapter, worked answers behind Answer button, not graded | P597396 ("67–83 original problems per chapter"); P597270 ("They are not graded") |
| Graded Homework in ADAPT box at top of each Practice Problems page; auto-graded; three attempts; hint after wrong answer; open from Canvas so score reaches gradebook | P597396 Supplements; P597063 box; 15 boxes titled "Graded Homework in ADAPT" |
| Practice Games page: free study games with suggested order | P597232 ("How to use this page", "Suggested order") |
| Final Boss!: topic practice, Organic Midterm, Biochem Final practice exam | P597396 Supplements |
| Matching game gives fresh versions of the same skill | P597270 "How to use it" |
| Chapter Guide contents: learning objectives, Chapter Summary, concept map, video lessons, worked examples, Common Mistakes to Avoid, Rosa's Story part, Try It practice | headings of P597062 ("Chapter Summary", "Concept Map", "Video Lessons", "Worked Examples", "Common Mistakes to Avoid", "Clinical Update: Rosa's Story", "Practice"); P597270 |
| Key Terms table in every Chapter Guide: every term the chapter defines, teaching order, meaning, Spanish equivalent, section link | BB docstring and output (pending batch, described as present per the brief). **Not yet live.** |
| Weekly routine (read before lecture incl. Lecture Connection; worked examples covered; Try It; Practice Problems then ADAPT; games) | P597270 "How to use it" (order reused); the "spread-out practice" sentence is from the 3A model (study advice, not a book fact) |
| "If you work, care for family, or are still learning English" box: one or two sections at a time; Chapter Summary as short version; Glossary plain-English definitions with Spanish; YouTube can translate captions; browser read-aloud and translate | P597270 "How to use it" (same paragraph; "Key Ideas" renamed "Chapter Summary" to match the guide heading) |
| Whole book downloads as a free PDF | P597270 "Free to use" ("free to download") |
| In print, answers in a key at the end of each page | P597396 ("in print they move to an answer key at the end of each page"); QA §4 (print keys on every page with exercises) |
| Print: QR code and short web address for each Try It, Hands-on Lab, virtual lab; 162 in all | 162 `qr/` images in pages/live; CP batches AK/AL; `audit/BATCH_BA_REVIEW.md` (virtual-lab QR); DS ("162 QR codes") |
| Pop-up definitions on tap or hover; Glossary 329 terms with Spanish; Index | QA A2 (pop-ups); DS (329 terms); QA §1 (329 entries); pages 488232, 488231 |
| Search box searches the whole book | LibreTexts platform feature (not in a 3B source; same sentence as the 3A model) |
| Previous/Next arrows can point to another college's book for signed-out readers while in Workbench | DS ("Two notes for readers"); CP "Check after publishing" item 1 |
| Accessibility statement is in About This Book; DSPS can provide other formats | P597270 "Accessibility statement" |

## Accessibility Conformance Report: claims and sources

| Claim | Source |
|---|---|
| 199 pages | FV scope; `pages/live` has 199 files |
| Platform pieces outside the book's control (glossary pop-ups, floating buttons, Previous/Next) | FV "Not covered"; FV iPhone row |
| 16 game pages + reaction lab loaded at 420 px on 2026-11-13: title, h1, lang, reduced-motion rule, no sideways scroll, no unlabeled visible button, no image without alt | GV §2 row "All 16 game pages and the reaction lab load" |
| Games not fully scanned, not played keyboard-only, no screen-reader test | GV "Not tested in this pass"; FINAL_PUBLICATION_QA line 48 |
| Hands-on Lab boxes frame parts of the games | CP batch AJ (`?view=lab`); 597118 (Equilibrium Park! lab) |
| Virtual Lab Hub linked, not framed; 17 simulations; axe WCAG 2.1 A/AA on the first station of each; no overflow at 375 px | `github/chem3blabs/tools/check.js` header and code (axe `wcag2a, wcag2aa, wcag21aa` at 1280 px; overflow at 375 px); `labs/` has 17 labs; In the Lab boxes use a plain link ("Virtual lab: ... (simulation)", 597094). The pass result is from the brief; no run log was found in the repo. |
| YouTube, ADAPT, lab manual files are separate products | P597270 licensing; P597396 |
| axe-core 4.10.2, WCAG 2.0/2.1/2.2 A+AA + best practice, all 199 pages at 320 px, hidden answers opened; 0 errors in book content after AT/AT2 | FV table and "After publishing batch AT" |
| Reflow at 320 px: only wide equations on 5 pages; 375 px sweep of all pages | FV "Reflow"; CP "Book-wide phone sweep (2026-11-14)" |
| 1,264 images with alt; 34 empty on purpose; 262 titled iframes; 194 tables with header cells; caption fixed on the one missing | FV "Static structure" |
| 875 inherited figures with rewritten descriptions; long descriptions for lecture-slide figures | P597270 "Accessibility statement" |
| MathJax speech; 11.6 (597171) spacing fixed | FV "Screen-reader math" |
| 116 SVG figures, 12 red/green, 11 labeled in text, collagen by weave; every "in red/green" sentence names the part | FV "Color" |
| Try It axe scan before/after answering, 0 violations; hint, feedback, aria-live score by hand | QA §2; GV §2 |
| PDF tagged, Lang en, title shown, headings/tables/figures tagged; 29 figures without alt are continuation strips; PDF/UA and reading order not checked | FV "PDF" row (Full (33).pdf); QA §4 "Not tested" |
| iPhone simulator signed-out Safari test | FV "iPhone Safari" row |
| Last tested November 20, 2026 | FV |
| Summary: 39 S / 7 P / 4 NA | counted from the table in the draft |
| Hidden answers use details/summary | 1,640 `<summary>` "Answer" controls in pages/live |
| Scroll boxes are named regions, keyboard reachable | FV batch AT/AT2 notes; P597270 version 1.3 ("can now be reached and scrolled with the keyboard, and each is named for a screen reader") |
| Headings do not skip; 3.2 and 15.4 skips fixed | QA A4 (3.2); FV (15.4, fixed in AT); 597079 headings now run 2,3,4,5,2,2,3,2 |
| No contrast failures; text over images/gradients "needs review"; picture text not measured | FV "Automated WCAG scan" (696 needs-review nodes) and "Not covered" |
| Answer button outline about 5.4:1 and focus ring about 8.6:1 | colors in the live page style (`#2f6f9f` inset ring; `summary:focus-visible` ring `#1d4f7a`), ratios computed against white in this session |
| **Try It focus ring about 2:1** (finding, not in any audit) | `css/widget.css` and `github/games/brand/itsdrdan.css`: `:focus-visible{outline:3px solid #9fb0ff}`; computed 2.07:1 on #fff, 1.92:1 on #f5f6fb. Rated 1.4.11 Partially supports. |
| **Animated GIFs** (finding, not in any audit) | `<img src=...gif>` on 9.3 (597146: Lipid_bilayer_section.gif, Biology_of_ventilation.gif), 10.7 (597160: insulin.gif, caption says "it rotates in the online book"), 14.4 (597203: ATPsyn.gif). Only 10.7 is confirmed animated (its caption). Rated 2.2.2 Partially supports. |
| No single-key shortcuts in the Try It boxes | no `keydown` handlers in `js/fbx.js`; `js/widget.js` has only a text input |
| Try It uses a separate Check button; per-choice feedback; try again | GV §2 ("Check, New Question"; "feedback written for that choice and 'Try again'") |
| Distinct spoken descriptions for drawn answer choices | QA A1 (fixed, live with PR #50) |
| Spanish marked lang="es" in Glossary and Key Terms | 330 `lang="es"` spans in P488232; BB rows use `<span lang="es">` |
| One duplicate id, one invalid list fixed | FV "Static structure", "Fixed in batch AT" |
| aria-allowed-attr on LibreTexts glossary markup | QA §2 and A2; FV |
| Previous/Next Workbench bug | CP item 1; DS |
| Floating side buttons cover letters on phones | FV iPhone row |
| VoiceOver listening test planned | FV "Not covered"; DS "What is still open" 2 |
| Report a barrier: instructor, GitHub issues, DSPS | P597270 "Accessibility statement" |

## Not verified: marked [confirm] in the pages

1. **How to Use, last bullet:** the ACR's page id (`/@go/page/[confirm: ACR page id]`). It does not exist until the page is created.
2. **ACR Scope:** page count. 199 today; 201 once these two pages are added.
3. **ACR Scope:** date of the last full `chem3blabs/tools/check.js` run. The brief says all 17 labs passed axe, but no saved run output was found.
4. **ACR How Tested:** pages changed since November 20 (batch AV, AZ and BA Virtual lab lines and QR codes; batch BB Key Terms tables, which will add 15 tables) have not been rescanned. Rescan, then update the counts (tables 194 to 209 if BB is live) and the date.
5. **ACR 1.2.2:** whether all 75 distinct videos have uploaded captions, not only YouTube's automatic ones. The 3A ACR checked caption tracks for its 107 videos; no 3B caption-track check was found, and FV says caption accuracy was not checked. If any video is auto-captions only, change 1.2.2 to Partially supports and the summary to 38/8/4.
6. **ACR 1.4.11:** the Try It focus ring (#9fb0ff, about 2:1). Measure it in the browser. If it is darkened (for example to the Answer buttons' #1d4f7a), 1.4.11 can become Supports (summary 40/6/4). It lives in the shared `games/brand/itsdrdan.css`, so the change would reach the games too.
7. **ACR 1.4.12:** text spacing was not tested for 3B (the 3A ACR tested four pages). Run the WCAG text-spacing bookmarklet on a Practice Problems page, a figure-heavy section, a Chapter Guide and a page with math.
8. **ACR 2.1.2:** no person has done a keyboard-only pass through a 3B page with frames (QA "Not tested": keyboard-only traversal of a LibreTexts page end to end).
9. **ACR 2.2.2:** which of the GIFs on 9.3 and 14.4 are animated. Not downloaded to check (only the 10.7 caption confirms animation).
10. **ACR Known Issues:** the planned fixes (darker Try It focus ring; still images or a pause control for the animated figures) are my proposal, not his decision.

## Left out (could not verify for 3B)

- 3A claims with no 3B evidence: contrast "measured in every state"; 200% zoom tested by hand; "after an answer is checked, focus moves to the next control"; tap-to-place in labs; uploaded captions; a caption-track check; 83 game frames scanned (that was the 3A game audit).
- An email contact for barriers (the 3A ACR lists one; no 3B page gives an address). The 3B channels (instructor, GitHub issues, DSPS) are used instead.
- Reference sheets and calculator model (3A only), a "Preparing for the ACS Final" page (3A only), "Going Further" boxes (none in 3B), Key Equations (batch BB: CHEM 3B guides have none).
- An exact ADAPT question total (DS marks it [confirm]); per-chapter bank sizes vary, so the page says only "three attempts per question and a hint after a wrong answer".
- Whether the print PDF also shows hidden answers beside the questions (QA §4 says it did on 2026-11-13). The page says only that each page's answers are in a key at its end.

## Other notes

- 3B has no separate Accessibility Statement page; the statement is a section of About This Book (597270), so both drafts link there.
- The ACR counts the Try It boxes as the book's own content (they are served from this repo, `practice.html` + `js/fbx.js`); the Hands-on Lab frames are games and are out of the table's scope, like the 3A ACR's Explore It games.
- If these pages are published, add them to About This Book's version history and to the Front Matter order (suggest How to Use This Book right after About This Book, and the ACR after For Instructors) [his call].
