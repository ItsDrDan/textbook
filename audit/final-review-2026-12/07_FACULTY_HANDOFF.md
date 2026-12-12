# 07 Faculty handoff: what only the authors and offices can do

Reviewer work ends at local patches and these documents. Nothing was pushed, published or signed off. Each item below names the owner, what to do and how to show it is done.

## Before adopting for Spring 2027

| # | Item | Owner | Action | Evidence of completion |
|---|---|---|---|---|
| 1 | **Fix the S1/S2 chemistry items** (06, section B) | Author | Review `patches/page_edits_2026-12-10.json` (33 edits, 26 pages). Decide CH-B-501 (pI lecture rule) and CH-C-006 (cyanide example). Apply in LibreTexts by hand or with the current tool, never an old sync script. Open item CH-A-016 (polymer claim) and BANK rows already have text. | Re-run `build_page_edits.py` on a fresh download: every `old` now shows 0 hits |
| 2 | **Signed-out navigation** (PUB-01) | Author + LibreTexts | Ask LibreTexts to make the book Public or fix the anonymous TOC and Previous/Next. Until then, give students Canvas links to each chapter. | Signed-out browser: TOC shows 15 chapters; Next on 10.2 goes to 10.3 |
| 3 | **Chapter PDFs** (PUB-02) | Author | Upload the re-cut PDFs now in `pdf/` (branch), then recompile and re-cut after item 1 | Download page dates ≥ the full PDF date |
| 4 | **Chemistry Department approval** of the OER as a substitute text (COR 12851) | Department chair | Agenda item; minutes | Minutes or chair's email |
| 5 | **Bank copies** | Author | Copy the 19 patched items to ADAPT 4605, `adapt/CHEM3B_ADAPT_question_list.csv`, Final Boss 3B and questionbank exports | Spot-check fb-3B-0969 and 2020 in each |

## Accessibility (owner: author with the FCC DSPS/Alternate Media office)

6. **District size and Title II date.** Confirm whether SCCCD counts as a public entity of 50,000 or more (deadline April 26, 2027) or under (April 26, 2028). Plan to the earlier date until told otherwise.
7. **PDF alt text** for 29 figures (ACC-01); **animations** with no pause (ACC-03); **six videos** with auto captions only (ACC-04). **Update 2026-12-11: alt text and animations done; the author's two videos now have corrected captions; four on other channels remain.**
8. **Listening test** (AT-01): VoiceOver in Safari and NVDA in Firefox on 3 pages (one with math, one with Try It, one with answer toggles) and one chapter PDF. Record the date, tester and results in 05. This review did not do it and does not claim it.
9. **Revise the ACR** (ACC-05) so it matches 05. **Done 2026-12-11.**

## Rights and attribution (owner: author; license changes are the author's decision)

10. **Gecko figure** in 1.8 (RTS-01): fix the credit or replace the image.
11. **Malik license wording** (RTS-02) and **one license statement per adapted page** (RTS-03); add a mixed-license note (CC BY 4.0 + CC BY-NC-SA 4.0) on the PDF download page. **Done 2026-12-11.**
12. **Malik photo provenance**: the Silvering photo and other Malik images carry their own licenses; confirm each before a print run.
13. **Code license** (R-06): decide whether widget/embed code gets an open license (e.g., MIT) or stays "free for educational use".
14. **SCCCD AR/BP 3710** (intellectual property) and the **FCC OER Award** terms: confirm ownership and any required license or acknowledgment wording. The award document is not in the repository, so the review could not check it.

## Equity and ZTC

15. **ZTC marking** (Ed Code 66406.9): the book is free, but the course requires a calculator, goggles and a lab coat. Ask the scheduling office whether the section can still be marked ZTC, or whether the lab fee/materials rule applies (Title 5 §59400).
16. **Offline route**: the PDF has the practice problems and keys; Try It games need a connection. Mention this in the syllabus.

## Quality items to schedule (not blockers)

17. **Bilingual check** of the 329-term Spanish glossary by a fluent chemistry reader. The reviewer found no errors, but a human review is still advised.
18. **Six COR items without a worked example** (02): heterocyclic amines, recombinant DNA/viruses, carbohydrate digestion, citric acid cycle, lipogenesis, pathway overlap.
19. **SLO 5 evidence** comes from the lab manual and lab reports, not the book. Keep that evidence for program review.
20. **Comparison follow-ups** (`work/comparison.md`): reorder 13.4/13.5 and remove the repeated ten-step glycolysis figures; answer every practice prompt on the page (e.g., two reactions in 9.2 figures); merge the two rule lists in 2.5; fix the 6.8 attribution, which says Ball's text is "reproduced unchanged" though it was edited.
21. **146 S3 findings** in the reviewer CSVs; start with the 28 minor confirmed errors.
22. **Author record**: the LibreTexts author field (PDF cover "Unknown"). **Email to LibreTexts drafted 2026-12-11: `review/04_LIBRETEXTS_EMAIL.md`.**
