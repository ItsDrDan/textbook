# Patches (local, reversible; nothing here has been published)

All work is on the local branch `review/2026-12-final-publication` of `ItsDrDan/textbook`, made from main 04ee6aa. Nothing has been pushed to GitHub or published to LibreTexts, ADAPT or GitHub Pages.

## 1. Bank patch: `bank_patch_2026-12-10.py` (applied on the branch)

- 28 exact-string edits to 27 fields of 19 items in `bank/*.json`. Covers BANK-E-001 (S1), E-002, E-003, D-001, B-001 (S2) and 14 S3 items.
- The writer keeps the files' compact format (`separators=(',',':')`, `ensure_ascii=False`). All 16 bank files round-trip byte for byte; 1,188 items intact; the correct answer stays at `c[0]` for every item.
- Undo: `git checkout main -- bank/`.
- Copies that still have the old text: ADAPT course 4605, `adapt/CHEM3B_ADAPT_question_list.csv`, Final Boss (`finalexam`) 3B items, questionbank exports.

## 2. Page edits: `page_edits_2026-12-10.json` (not applied anywhere)

- 33 edits on 26 live pages, built by `build_page_edits.py`. Each record has `finding`, `page`, `old`, `new`, `expected` (how many times `old` occurs; replace them all), `found` and `decision`.
- Check before use: from the repo root, run `python3 -I audit/final-review-2026-12/patches/build_page_edits.py`. It fails if any `old` no longer occurs the expected number of times in `pages/live`. If the live page changed after 2026-12-10, download it again before applying.
- Two edits are marked for the author's decision: CH-B-501 (the "below the pI, protonated" lecture rule) and CH-C-006 (cyanide as the noncompetitive example).
- Apply by hand in the LibreTexts editor (source view), or with the authors' current publishing tool. **Never** with an old sync script or an older snapshot.
- Then recompile the full PDF and re-cut the chapter PDFs.

## 3. Chapter PDFs (copied into `pdf/` on the branch)

- Re-cut from CHEM3B-Full-2026-12-04.pdf with `tools/cut_chapter_pdfs.py`, checked with `tools/verify_chapter_pdfs.py`: 17 files, 1,388 pages, text and rendered pixels match the full PDF, tags and bookmarks kept, 0 problems.
- They replace the 2026-11-30 cuts, which missed batches BD–BF.
- Undo: `git checkout main -- pdf/`. Uploading them to the download page is the author's step.
