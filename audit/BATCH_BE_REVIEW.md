# Batch BE review sheet (2026-12-03): DRAFT, not published

**What it adds:** one line at the end of every chapter page, on screen only:

> Was something on this page confusing or wrong? **Tell Dr. Dan** (no name is sent).

- **Where:** 155 pages, which is every page numbered N.M: sections, Chapter Guides and Practice Problems. Practice Games pages are left out.
- **Placement:** just above the print-only answer key, or at the very end of the page if it has no key. It is never inside a box. The build script checks this, and no page was skipped.
- **Print:** hidden, using the batch AL method. 66 pages also get the per-page print rule they didn't have yet.

## What the student sees

The link opens `report.html?p=<page id>` in a new tab (live at itsdrdan.github.io/textbook/report.html once merged). The page shows the section title and one question, **What happened?**, with these choices:

- Something was hard to understand *(selected to start)*
- Something looks wrong (the chemistry, an answer, or a number)
- A figure, table, video or practice box doesn't work or is hard to read
- A typo or a broken link
- Something else

Then two optional boxes: **Which part?** (a heading, example, figure or pasted sentence) and **What would help?** After that: **Send to Dr. Dan**, and a "Back to Section N.M" link.

It tells students no name is sent and asks them not to type one.

## Where the messages go

Messages go to the stats script that the TEAS and MCAT "Report a problem" buttons already use, so nothing new needs to be set up. Each message becomes a row in the **Question reports** tab of the ItsDrDan Game Stats sheet:

| Column | Value |
|---|---|
| Game | `textbook-3b` |
| Question ID | e.g. `10.2 (page 597155)` |
| Reason | e.g. `Looks wrong` |
| Note | `Where: … \| Help: …` |

The Professor Hub's report counts (`?reports=1`) will list the book by section.

## Checked

- `report.html` in the browser at 1100 px and 375 px: the section title fills in, the Back link is right, no sideways scroll, and the message is built correctly. From a local copy it shows the message instead of sending it.
- It was **not** sent to the live sheet. After merging, send one test report from the live page, marked as a test, and confirm the row appears.

## Apply order (after batch BD)

1. Publish batch BD first. BE is built on BD's result for the 29 pages they share (`after_bd` in `tools/batchBE_sha_2026-12-03.json`).
2. Merge, so `report.html` is live.
3. Send one live test report.
4. Dry-run BE against live (the before-hashes must match).
5. Publish the 155 pages and read them back.
6. Sync `pages/live`.
7. Check the next PDF: "Tell Dr. Dan" should appear 0 times.

Files: `report.html`, `tools/batchBE_build.py` → `tools/batchBE_2026-12-03.json` (221 edits) and `tools/batchBE_sha_2026-12-03.json`.
