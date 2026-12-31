# CHEM 3B homework in LibreTexts ADAPT

## What is already set up (Nov 4, 2026)

- **Course:** "CHEM 3B: Introductory Organic and Biochemistry" in ADAPT (course 4605).
- **15 chapter assignments,** named "CHEM 3B Chapter N: …", with 449 multiple-choice questions in total:
  - Chapter 1: 19
  - Chapter 2: 31
  - Chapter 3: 36
  - Chapter 4: 25
  - Chapter 5: 42
  - Chapter 6: 20
  - Chapter 7: 22
  - Chapter 8: 40
  - Chapter 9: 41
  - Chapter 10: 36
  - Chapter 11: 35
  - Chapter 12: 31
  - Chapter 13: 31
  - Chapter 14: 20
  - Chapter 15: 20
- **Assignment template:** "CHEM 3B Chapter Homework". All 15 assignments use it:
  - real-time grading
  - 3 attempts per question, with no attempt penalty
  - hints on, with no hint penalty
  - late work accepted but marked late
  - assignment group: Homework
- **Feedback:** a wrong answer shows a hint. A right answer shows the full explanation.
- **Question bank:** the questions are also in My Questions, in one folder per chapter ("CHEM 3B Ch 01 …"). They are public under CC BY 4.0, with Daniel Kwasniewski as author (instructor decision 2026-11-11: the question bank is CC BY 4.0).
- **Already in the course:** the two older "… Import" assignments were there before this setup and were left alone.

- **Now in the course (Nov 4, after the structure questions):** 914 questions across the 15 assignments: Ch1 101, Ch2 52, Ch3 60, Ch4 51, Ch5 121, Ch6 46, Ch7 52, Ch8 69, Ch9 66, Ch10 66, Ch11 76, Ch12 51, Ch13 31, Ch14 38, Ch15 34. Each student gets a random 50 (Ch 1, 3, 5, 8–11), 40 (Ch 2, 4, 6, 7, 12) or 25 (Ch 13–15) of them, worth 100 points per chapter. 515 questions have one of Dr. Dan's videos in the Hint button.

## What you still need to do in ADAPT

1. Set **available on / due dates** for each assignment, either in the assignment's properties or by bulk editing on the course's assignment list.
2. Check **points per question**. The default is 10; change it if you want 1 point each.
3. Link the course to Canvas: **Course Properties → LMS**. The FCC Canvas admin may need to turn on the ADAPT LTI tool once. After that, scores flow into the Canvas gradebook.
4. Make the course **shown** to students when you are ready.

## Files here

- **`CHEM3B_ChNN_…_QTI.zip`:** the same question sets in Canvas QTI format. Use them to re-import into ADAPT (**My Questions → Bulk Import → Canvas QTI**), or into Canvas (**Settings → Import Course Content → QTI .zip file**).
- **`CHEM3B_ADAPT_question_list.csv`:** every question with its correct answer, for review.
- **To rebuild after editing the Try It bank:** run `python3 tools/adapt_export.py`.

## Extra questions (added Nov 4)

- `CHEM3B_Ch03_extra_QTI.zip`, `CHEM3B_Ch13_extra_QTI.zip` and `CHEM3B_Ch15_extra_QTI.zip` hold 44 more questions:
  - questions that use drawn structures and figures, as images with written descriptions (alt text);
  - 12 new Chapter 13 questions, which are also in the Try It bank (`fb-3B-1001` to `fb-3B-1012`).
- They are built by `tools/render_thin.js` and `tools/adapt_thin.py`.
- They were added to the Chapter 3, 13 and 15 assignments.

## Structure and figure questions for every chapter (added Nov 4)

- `CHEM3B_ChNN_more_QTI.zip` (Chapters 1–12, 14 and 15) hold 479 more questions that use drawn structures, graphs, pathways, Fischer and Haworth projections:
  - Chapter 1: 82, Chapter 2: 21, Chapter 3: 38 (including 14 re-imported, see below), Chapter 4: 26, Chapter 5: 79, Chapter 6: 26, Chapter 7: 30, Chapter 8: 29, Chapter 9: 25, Chapter 10: 30, Chapter 11: 41, Chapter 12: 20, Chapter 14: 18, Chapter 15: 14.
  - Every drawing is an image with a written description (alt text) for screen readers. The descriptions are written from the drawing data by `tools/struct_alt.py`: atoms, rings, positions, wedges, cis/trans layout, condensed formulas, and graph shapes. They describe the drawing without naming the answer.
  - Tables and equations that stand alone are real text, not images.
- `more_by_chapter.json` lists which questions go in which chapter.
- To rebuild: `python3 tools/adapt_more.py ids <imgdir>`, then `node tools/render_thin.js <imgdir>/ids.json <imgdir>`, then `python3 tools/adapt_more.py build <imgdir>`.

## Questions that were left out

These questions are still in the Try It widgets and the Final Boss game:

- Questions taken from your Canvas quizzes (40 items tagged `src: "canvas-quiz"` in bank/*.json; written by the instructor, confirmed 2026-11-12).

## Shuffled structure choices

When the answer choices are drawn structures, the A–D grid is shuffled for each question, so the right answer is not always "Structure A". Fourteen Chapter 3 questions from the first extra set had the right answer always in position A; they are re-imported in `CHEM3B_Ch03_more_QTI.zip` with a shuffled grid, and the old copies were taken out of the Chapter 3 assignment.

## Update of 2026-11-12 (fresh-eyes review, Tier 6)

- **Live course now holds 1,031 questions:** Ch1 106, Ch2 65, Ch3 79, Ch4 54, Ch5 93, Ch6 59, Ch7 57, Ch8 76, Ch9 75, Ch10 75, Ch11 82, Ch12 58, Ch13 53, Ch14 51, Ch15 48. Random-draw sizes per student are unchanged.
- **Added (100 new ADAPT questions, created through the ADAPT API and placed in the chapter folders, CC BY 4.0):**
  - 65 new bank items, fb-3B-2061 to 2125: course-outline gaps and Central Valley / current-clinical contexts.
  - 35 older text items that the exporter never picked up.
- **Updated in place (13, "automatically update" for own assignments, reason recorded):** fb-3B-0161, 0199, 0237, 0238, 0239, 0246, 0445, 0641, 0914, 0915, 0916, 0917, 0926. 0914–0916 are now text-only.
- **Moved:** fb-3B-0237 and 0238 (now alkene/alcohol items) from Chapter 2 to Chapter 3.
- **Removed from assignments (32; still in the bank and in My Questions):** 18 chirality wedge/dash near-duplicates (Ch 5), 9 fatty-acid ATP variants (Ch 15), 5 molar-mass drill items (Ch 1). The list is in `adapt_target_2026-11-12.json` ("retire").
- **Exporter:** `tools/adapt_export.py` now reads only `PLAN` from `build_pages.py`; it no longer runs the page build. An explicit `{id: chapter}` map places items that no widget regex catches. The run prints a warning if any usable item is left in no chapter. `adapt_target_2026-11-12.json` is the per-chapter target, and the live course matches it. The one exception: fb-3B-1011 and 1012 stay in Chapter 13, where they were already live, although the exporter files them under Ch 14 and Ch 15.
- The new questions have no video hint yet. The "Watch Dr. Dan's lesson" hints on older questions are unchanged.

## Update of 2026-11-12 (night): live check after the review
- **Licence fields:** checked all 1,031 live questions. Each is CC BY 4.0, author Daniel Kwasniewski, with no attribution needed.
- **pKa removed live:** five questions still had the pre-11-11 pKa wording in ADAPT, although the bank had been rewritten. They were updated in place to the bank version (reason recorded, "automatically update", hints unchanged):
  - fb-3B-0078 (ADAPT 354359)
  - fb-3B-0864 (355041)
  - fb-3B-0865 (355042)
  - fb-3B-0870 (355047)
  - fb-3B-0871 (355048)
- **Re-scan:** no question text, hint or solution in the course mentions pKa, and every assignment uses the latest revision of each question.
- **Video hints:** the 537 "Watch Dr. Dan's lesson" hints are left as they are (instructor decision). The QTI LICENSE.txt notes that linked videos are not covered by CC BY.
- **Editing note:** PATCH /api/questions/{id} only saves when the body is built from the open editor form (CreateQuestion questionForm, server fields removed) with qti_prompt, qti_randomize_order, qti_simple_choice_N, qti_json_type, folder_id, tags: [] and the unwrapped hint. A body built from the API view returns "We were not able to save this question."

## Update of 2026-11-13: live course brought in line with the bank
- **22 questions updated in place** in course 4605 ("automatically update" for own assignments, reason recorded: "Wording aligned with the textbook conventions and question bank (2026-11-13)."). Each was read back after saving and matches the bank on stem, choices, key, feedback and hint. Video hints were not touched.
  - Wording fixes made in the bank on 2026-11-13: fb-3B-0147 (ADAPT 354550), 0151 (354585), 0227 (354232), 0228 (355789), 0456 (354537), 0599 (354730), 0629 (354921), 0974 (354604), 0983 (354542).
  - Live copies that were older than the bank: fb-3B-0195 (355024), 0301 (355118), 0725 (354976), 0727 (354978), 0754 (355035), 0755 (355036), 0756 (355037), 0872 (355049), 0887 (355082), 0889 (355084), 0934 (354969), 0952 (355052), 2013 (355208).
  - fb-3B-0872 and 0887 got new answer choices as well as a new stem (0887 no longer asks for Km). The others changed only in stem or feedback wording; no key changed.
- **Not updated:** fb-3B-0979, which is retired from the assignments (it is still in My Questions with its old feedback).
- **Re-scan of all 1,031 live questions:** no pKa, Km, "hydride", meso, sp3 or "ion–dipole" wording, and no assignment is waiting on a question revision.
- **Export files:** all 36 QTI zips, the payloads and the CSV were rebuilt from the bank the same day (see tools/BANK_FIX_2026-11-13.md), so they now match the live course for every id.
- **How the save works (for next time):** open the question in an assignment's question view, click the pencil, and the request the editor sends is PATCH /api/questions/{id} with the get-question-to-edit object, where attachments, learning_outcomes, media_uploads, tags and clone_history are arrays (not JSON strings), qti_answer_json is left out, and these are added: qti_prompt, qti_randomize_order, qti_simple_choice_0..3, qti_json, reason_for_edit, changes_are_topical "", session_identifier (a UUID), source_url_required true, framework_item_sync_question {descriptors: [], levels: []}, webwork_attachments [], automatically_update_revision "1", assignment_id 0, revision_action "notify". A body in that shape saves from a plain fetch; "propagate" is refused when the question text changes.


## Update of 2026-11-13 (evening): 78 new questions created live

- **Live course now holds 1,109 questions:** Ch1 114, Ch2 75, Ch3 85, Ch4 64, Ch5 93, Ch6 69, Ch7 57, Ch8 86, Ch9 75, Ch10 80, Ch11 82, Ch12 58, Ch13 58, Ch14 51, Ch15 62. Random-draw sizes per student are unchanged.
- **Added:** fb-3B-2238 to 2315 (78 bank items: Lewis structures, alkene and alkyne naming, ketone bodies, and the thin-topic set). Chapter comes from each item's `sec` tag: Ch1 8, Ch2 10, Ch3 6, Ch4 10, Ch6 10, Ch8 10, Ch10 5, Ch13 5, Ch15 14.
- Each was created through the ADAPT API straight into its chapter assignment and chapter folder, public, CC BY 4.0, author Daniel Kwasniewski, no video hint. Points follow each assignment's default.
- **Read back:** every one of the 78 is in its assignment, with stem, choices, key and feedback identical to the bank. None of the titles existed before, and no assignment has a duplicate title.
- **How creation works (for next time):** POST /api/questions with the same editor-shaped body as the PATCH above, minus the server fields (id, page_id, iframe_id, dates, revision fields, qti_answer_json), with `assignment_id` set to the chapter assignment and `folder_id` to the chapter folder (14979 + chapter). The reply names the assignment the question was added to.

## Update of 2026-11-13 (late): Show Hint for the 78 new questions

- Checked the course on a phone (iPhone 17 simulator, Student View): question text, choices, Submit, page buttons, the hint dialog and the video hints all fit and work. The 78 new questions (fb-3B-2238 to 2315) had no Show Hint button, because their hint field was empty; their hint appeared only after a wrong answer.
- Each of the 78 now has its bank hint (`h`) in the hint field, as `<p>…</p>`, so Show Hint appears (no penalty, same as the course setting). The wrong-answer feedback is unchanged. Saved with PATCH /api/questions/{id} (editor-shaped body, "automatically update", reason "Hint added to the Show Hint button (2026-11-13).").
- Read back: all 78 hints match the bank text (ADAPT stores some characters as entities such as `&ndash;`; the displayed text is identical), question text and correct answer unchanged, CC BY 4.0 / Daniel Kwasniewski / public unchanged, and every assignment shows the current revision. Checked on the phone: Show Hint appears on fb-3B-2238 and opens the hint.

## Update of 2026-11-14: citrate synthase is a transferase

- fb-3B-2030 (ADAPT 355222, Chapter 14 assignment 223795) updated in place to match the bank: new stem, key **transferase**, distractors ligase / hydrolase / oxidoreductase with per-choice feedback, bank hint in Show Hint. Same PATCH recipe as above, "automatically update", reason "Citrate synthase reclassified as a transferase to match the textbook (2026-11-14)." Read back: stem, choices, key and hint match; the assignment shows the new revision; CC BY 4.0, public.
- The QTI zips still hold the old (ligase) version of this one item; the CSV row is current.

## Update of 2026-11-29: 15 questions brought in line with the bank

- Found by the live check in `audit/ADAPT_LIVE_CHECK_2026-11-29.md`. Updated in place with "automatically update", reason "Brought in line with the textbook question bank (2026-11-29).": fb-3B-2102 (355882; fatty acid activation now "at the outer mitochondrial membrane"), 0197 (354520), 0113 (354441), 0193 (354487), 0205 (354558), 0182 (354404), 0186 (354443), 0278 (354494), 0958 (354541), 0155 (354606), 0156 (354607), 0162 (354610), 0117 (354474), 0170 (354590), 0274 (354490).
- Changed: stem, choices, key (always the bank's first choice), correct feedback and wrong-answer hint text. Hint field (video hints), license, author and public flag were left as they were.
- Read back: all 15 match the bank on displayed text (ADAPT stores some characters as entities). CC BY 4.0 and public. No assignment is waiting on a revision. Course total still 1,109.
- **Save method that works (2026-11-29):** the bare get-question-to-edit body returned a 500 from a plain fetch. What worked: open the editor once (pencil on /assignments/{aid}/questions/view/{qid}), let `CreateQuestion.initSaveQuestion()` and `saveQuestion()` save one question, and record the PATCH body. Then for each question, PATCH /api/questions/{id} with the get-question-to-edit fields limited to that body's keys (keep id, page_id, created_at and similar; drop qti_answer_json), array fields parsed, plus qti_prompt, qti_randomize_order (from the old qti_json's randomizeOrder), qti_simple_choice_N, qti_json, reason_for_edit, changes_are_topical "", session_identifier, source_url_required true, framework_item_sync_question, webwork_attachments [], automatically_update_revision "1", assignment_id = the chapter assignment, revision_action "notify".
- Choice identifiers end in the bank index (`ifb3BNNNN_n`): `_0` is the correct answer. In the bank, `k` is the calculator flag, not the key.

## Update of 2026-12-11: final publication review fixes

- 15 live questions updated in place to match the bank fixes from `audit/final-review-2026-12/patches/bank_patch_2026-12-10.py` ("automatically update", reason "Brought in line with the final publication review (2026-12-11)."): fb-3B-0969 (355144), 2020 (355213), 0835 (355066), 0902 (354831), 0161 (354577), 2101 (355881), 0827 (355058), 0462 (354568), 0891 (355086), 0826 (355057), 2109 (355868), 0228 (355789), 0591 (354948), 2278 (356009), 2091 (355857). 19 text edits: stems, choices, correct feedback and the hint text.
- Not in ADAPT: fb-3B-0307, 0320, 0329. Not applied: the per-choice wrong reasons (`x`) for 0462 and 0897, because ADAPT stores only one "incorrect" feedback, so 0897 needed no change.
- Read back: every edit present, the old wording gone, keys unchanged, CC BY 4.0 and public. Course total still 1,109; no duplicate titles; no assignment waiting on a revision.
- Save method: the editor (pencil, Save, reason, Submit) was opened once on 355144 with the PATCH blocked to record its body; then each question was PATCHed with that body's keys filled from get-question-to-edit, `automatically_update_revision` "1" and `assignment_id` set to the chapter assignment. Note that the success message says "added to" the chapter assignment even though no copy is made.

## Update of 2026-12-11: assignment instructions say CC BY 4.0

- The instructions on all 15 chapter assignments (223782–223796) said "Questions by Dr. Dan (Daniel Kwasniewski), CC BY-NC-SA 4.0." That did not match the questions (CC BY 4.0) or the textbook's homework boxes. All 15 now end "CC BY 4.0."; nothing else in the instructions changed.
- Saved from each assignment's Properties page: the page's own Save request was recorded with the PATCH blocked, then sent with only the license text changed. Read back: all 15 say CC BY 4.0, none say NC-SA; every other field of each assignment summary unchanged (dates, points, 3 attempts, questions drawn, shown). Course total still 1,109.
- Same day, batch BH: the "Graded Homework in ADAPT" boxes in the book now give each assignment's live bank size.

## Update of 2026-12-11: minor (S3) review fixes

- 14 live questions updated in place to match `audit/final-review-2026-12/patches/bank_patch_2026-12-11_s3.py` (same save method and reason as above): fb-3B-0659, 0960, 0227, 0661, 0681, 0682, 0692, 2003, 0855, 0354, 0652, 2274, 2295, 0445.
- fb-3B-0681, 0682 and 0692: the reaction images were redrawn with [H] over the arrow (files in `adapt/images-2026-12-11/`), uploaded to ADAPT, and the image src in each stem replaced.
- Read back: every edit present, keys unchanged, CC BY 4.0 and public. Course total still 1,109.

## Update of 2026-12-11: two triacylglycerols redrawn (BANK-C-001/002)

- fb-3B-0764 (355005) is now triolein, with three 18:1 cis-9 chains. fb-3B-0854 (355013) is now stearoyl (left), oleoyl (top) and linoleoyl (bottom), so it still takes 3 mol H₂.
- New images (`adapt/images-2026-12-11b/`) were uploaded, and each stem's image src and alt text replaced. The alt text comes from `tools/struct_alt.py` (C₅₇H₁₀₄O₆ for both). The stems, choices, keys and feedback are unchanged.
- Saved with the same method as above: the editor's save body was recorded again on 355005 with the PATCH blocked. Read back: both images load, the keys are unchanged, both are CC BY and public, Chapter 9 still has 75 questions, and none has a revision pending.

## Update of 2026-12-11: export files synced with the bank

- The QTI zips and `CHEM3B_ADAPT_question_list.csv` had missed fixes already in the bank. The most important: `CHEM3B_Ch14_nov5_QTI.zip` still keyed citrate synthase (fb-3B-2030) as a ligase; it is now transferase. Anyone who imported an older copy of that file should re-import it.
- 17 zips updated: 16 with `tools/adapt_sync_exports.py`, and one sentence of fb-3B-0659 by hand in `CHEM3B_Ch03_extra_QTI.zip`. Images replaced: fb-3B-0681, 0682, 0692, 0764 and 0854. `LICENSE.txt` restored in the 15 main chapter zips: `adapt_export.py` and `adapt_nov5.py` do not write it, so use the sync script instead of copying their output over.
- Checked: all 1,235 exported questions match the bank's answer and explanation. Live ADAPT was not touched.

## Update of 2026-12-26: 189 questions brought in line with the corrected book

- 189 live questions updated in place from `audit/final-publication-review-2026-12-25/drafts/copies/adapt_changes_checked_2026-12-26.json` (reason "Brought in line with the textbook question bank (2026-12-26)."): question text, choices, explanations, wrong-answer hints, 6 data tables, 24 pictures and 13 Show Hint boxes. The pictures are in `drafts/copies/adapt_pictures/` in the same audit folder, with their alt text.
- One question (fb-3B-0659, ADAPT 354789) was saved first and checked on its page: the hint, the new picture, the key and the explanation. Then the rest.
- Read back: all 189 match the bank (question, choices, key, explanation, hint, tables, pictures and alt text). CC BY 4.0 and public. Course total still 1,109, same questions in the same assignments, no duplicate titles, nothing waiting on a revision. The question text, choices and feedback of the other 920 did not change.
- **Garbled hints, cause and fix:** 13 Show Hint boxes held symbols such as `&acirc;&euro;&trade;` in place of an apostrophe after the saves of 2026-12-11. The hint field was sent as raw UTF-8. Send it as plain ASCII with numeric entities (`&#8217;`): all 189 hints saved that way came back clean.
- **Pictures:** POST the PNG as form field `upload` to `/api/ckeditor/upload?responseType=json`; the answer holds the image address. Put that address in the `src` in `qti_json` and `qti_prompt`.
- **Save order:** the editor first calls POST `/api/questions/set-question-updated-at-session` with `loaded_question_updated_at` (seconds, from `updated_at`), then PATCHes the question. `assignment_id` was 0 this time, as the editor itself sends from an assignment page.
- **Speed limit:** saves one at a time (about 4 seconds each) were fine. Reading 6 questions at a time brought up "Too Many Requests" and signed the tab out. Read one at a time, or no more than 4.
- **Exports:** 35 QTI zips and the CSV updated to match. The files keep their own question list (1,235 items; the newer bank questions fb-3B-2324 to 2376 are not in ADAPT or in these files). `tools/adapt_sync_exports.py` stops when the question lists differ, so the changed questions were swapped in one by one. All 1,235 exported questions were then checked against the bank: no mismatches. In the Chapter 3 files, the answer pictures of 0659 and 0719 use the same A to D order as the live course.

## Update of 2026-12-26 (later): 61 newer questions created live

- **Live course now holds 1,170 questions:** Ch1 114, Ch2 83, Ch3 91, Ch4 70, Ch5 98, Ch6 73, Ch7 65, Ch8 89, Ch9 75, Ch10 84, Ch11 82, Ch12 61, Ch13 61, Ch14 56, Ch15 68. Random-draw sizes per student are unchanged.
- **Added:** fb-3B-2316 to 2376 (ADAPT 366934 to 366994, in the same order), each in the chapter of its `sec` tag. Public, CC BY 4.0, author Daniel Kwasniewski, bank hint in Show Hint. 2316 to 2323 have a drawn structure with alt text. The list is `adapt_added_2026-12-26.json`.
- fb-3B-2316 was created first and checked on its page. Then the rest, one at a time (about 4 seconds each).
- **Read back:** all 61 match the bank (question, choices, key, feedback, hint, pictures), no duplicate titles, and the other 1,109 did not change.
- The picture address holds a 7-day expiry, but ADAPT writes a fresh one each time a question is opened. A picture from November 4 still loads.
- **Exports:** `CHEM3B_ChNN_dec26_QTI.zip` (12 chapters) and 61 new rows in the CSV, built by `tools/adapt_dec26.py`. Same choice order as the live course.
- The "Graded Homework in ADAPT" box on 12 chapter pages gives the bank size, so it changes with every addition (saved on LibreTexts 2026-12-26, edits in `tools/release_2026-12-26c.json`; the v1.5 PDFs still show the old sizes).

## Update of 2026-12-30: links to the reaction animations

- 44 live questions got one line at the end of the correct-answer explanation: "See it happen: … (animation, opens in a new tab)", linking to `https://itsdrdan.github.io/textbook/anim.html?a=<scene>`. Students see it only after a right answer. Reason recorded: "Added a link to the matching reaction animation in the explanation (2026-12-30)."
- doors: 0021, 0346, 0916 · friends: 0024 · hunt: 0044 · hemiacetal: 0368 · snake: 0101 · haworth: 0091 · oxidation: 0045, 0047, 2343 · condensation: 0253 · hydrolysis: 0074, 0381, 0387 · soap: 0106, 0430 · disulfide: 2273 · transamination: 0155 · betaox: 0486 · amine: 0084, 2348 · benzene: 0034, 0414, 2329 · denature: 0125 · enzyme: 0135, 0983 · aaph: 0116, 0438 · protein: 0146, 0202, 0289, 0201 · glycolysis: 0153, 1004, 2010 · cac: 0294, 0295, 0296 · etc: 0156, 0171, 0172, 0173.
- Read back: question, choices, key, wrong-answer hint, Show Hint, license and public flag unchanged on all 44.
- **The bank does not hold these links.** Any later sync that writes the explanation (`w`) from the bank must add the line back.
- `CHEM3B_ADAPT_question_list.csv` is not the full list of live questions (725 rows). Use GET `/api/assignments/{223782..223796}/questions/summary` for what is live.

## Update of 2026-12-31: urea costs the equivalent of 4 ATP
- fb-3B-2314 (ADAPT 356045, Chapter 15 assignment 223796): the question now reads "Making one urea uses 3 ATP molecules, at a cost equal to 4 ATP. Where are the 3 ATP molecules used?" and the explanation adds that the ATP split to AMP counts as 2. Choices, key and hint are unchanged. Reason recorded: "Urea cost given as the equivalent of 4 ATP to match the textbook (2026-12-31)."
- Read back: text matches the bank, public, CC BY 4.0, 68 questions in the assignment, nothing waiting on a revision. The first save got a 502 error from the server and changed nothing; the second went through.
- fb-3B-2311 changed in the bank only (a reason for one wrong choice). ADAPT does not hold per-choice reasons, so its copy (356042) needed no edit.
- The CSV row and the Chapter 15 QTI zip match.

## Update of 2026-12-31: 9 questions match the second corrections

- 9 live questions updated in place (reason "Brought in line with the textbook question bank (2026-12-31)."): fb-3B-2300 (356031; cysteine is nonpolar, so the correct choice changed), 0652 (354850), 0935 (354996), 0936 (355051), and the hints of 0745 to 0749 (355026 to 355030).
- Not changed: 14 other bank questions of that release changed only in per-choice notes, which ADAPT does not store. fb-3B-0313 is not in ADAPT.
- fb-3B-2300 was saved first and checked. Read back: all 9 match the bank, pictures, license and author unchanged. Course total still 1,170, no duplicate titles, nothing waiting on a revision.
- **Recording the save body:** block only `/api/questions` and `/api/questions/{id}`. If `/api/current-question-editor/{id}` is blocked too, the editor opens blank and Save tries to create a new question. Check that `isEdit` is true and the form id is right before calling `initSaveQuestion()`.
- **Exports:** four QTI zips (Ch 5 more, Ch 8 more, and both Ch 10 files) and the CSV updated to match.
