# 00 Release decision: *Introductory Organic and Biological Chemistry for FCC* (CHEM 3B), v1.3

**Reviewed:** 2026-12-10. Live LibreTexts book (201 pages, `live_page_register.csv`), repo `ItsDrDan/textbook` main 04ee6aa, CHEM3B-Full-2026-12-04.pdf, COR CurriQunet 12851 (active Spring 2027).

## Decision: ready for Spring 2027 adoption **with conditions**. Not an unconditional release.

The book covers every required COR objective and lecture item (6/6 objectives and 65/71 lecture items full, 6 partial, 0 absent). No answer key in the book or in the 1,188-item bank is wrong. It does better than its main comparators in three places checked: naming rules, ester → saponification, and ATP accounting (`work/comparison.md`). But the review found material errors and barriers, and the prompt rules out an unconditional release while those remain:

| Condition | Why it blocks | Where |
|---|---|---|
| C1. Apply the S1/S2 chemistry fixes (2 S1, 26 S2) | Students would learn wrong explanations: sugar alcohols and bacteria (S1), "synthase = lyase", VLDL source, phosphate ester "high-energy", the pI definition, fats "mostly saturated", the penicillin-allergy figure, DKA ketone strips, glucose meters | 06 §B; `patches/page_edits_2026-12-10.json` (33 edits); bank already patched locally |
| C2. Signed-out students can navigate the book | The Table of Contents is empty for signed-out readers, and Next leads to another college's book | 06 PUB-01 |
| C3. Current chapter PDFs on the download page | The posted chapter PDFs predate three batches of edits | 06 PUB-02 (re-cut ready in `pdf/`) |
| C4. Answer-leak alt text removed and the formal-charge gap closed | Screen-reader students get answers; a graded skill is never taught | 06 ACC-02, CH-A-001 |
| C5. Chemistry Department approval of the substitution | Required by the COR | 07 #4 |

## By edition and format

| Format | Status | What must happen |
|---|---|---|
| Live web book (LibreTexts) | **Conditional** | C1, C2, C4 |
| Full PDF (2026-12-04) | **Conditional** | Recompile after C1; add alt to 29 figures (ACC-01) before April 2027 |
| Chapter PDFs | **Hold** until replaced | C3, then re-cut after C1 |
| Question bank / ADAPT 4605 / Final Boss copies | **Conditional** | Bank patch is local; copy the 19 items to each (07 #5) |
| Try It games and frames | Ready | Code is "all rights reserved"; disclose (RTS-04) |

## Not blockers, but due before the accessibility deadline (April 26, 2027 or 2028)

PDF figure alt text, four animations without pause, six videos with auto captions only, an assistive-technology listening test (**not done**; not claimed), and ACR corrections. See 05 and 07 #6–9.

## Rights

No license change is needed to adopt. One redistribution problem remains: the 1.8 gecko figure is credited to Ball but is an OpenStax/Flickr image (RTS-01). Fix the credit or replace the figure before the next PDF. Malik wording and the double license statements are minor (RTS-02/03).

## Claims

407 factual claims were listed; 277 were checked against current sources, and every regional statistic was checked (`03_CLAIM_SOURCE_LEDGER.md`). None of the regional numbers is wrong. Three claims are contradicted: the mouth-rinse pH (4.10) and thyroid collars (12.7), both now in the edit set and part of C1, and the ADAPT pool sizes in the chapter boxes, which the author must re-read in ADAPT. About 67 partial claims (dated numbers, denominators, out-of-date guidance such as "metformin first-line") have proposed revisions; they are not blockers. 130 low-priority Ch 6–10 claims were not checked.

## Who signs off

The author (content, rights, publishing), the Chemistry Department (substitution), and the DSPS/Alternate Media office (accessibility). The reviewer prepared reversible local patches only.
