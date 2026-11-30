# Full-book PDF check, 2026-11-30

Compiled 2026-11-30 10:07 (job 25108eeb…, after the LibreTexts downloads outage of Nov 29 afternoon to Nov 30 ~09:58). File: `~/Downloads/CHEM3B-Full-2026-11-30.pdf`, 1,406 pages. Analyzer: `tools/pdf_spacing.py`; full tables in `SUMMARY.md` and the CSVs here.

## November 29 additions in print

- Key Terms tables: print in all 15 Chapter Guides, with the header repeated on each continued page.
- Virtual-lab QR blocks: all 17 short links (t/vle01 … vle15, vlwcarb, vlwchir) print with QR codes.
- How to Use This Book and the Accessibility Conformance Report print in the Front Matter; the Nov 29 update line prints.
- No raw TeX; no "swipe/scrolls sideways" screen text in print.

## Space use vs. November 20 (Full (40), 1,378 pp.)

| | Nov 20 | Nov 30 |
|---|---|---|
| Pages | 1,378 | 1,406 (+28: Key Terms, 2 new pages, QR blocks) |
| Short pages before a pushed image or box | 69 (14,174 pt ≈ 21 pages) | 69 (14,151 pt ≈ 21 pages) |
| Boxes split across a page | 370 | 371 |

Nothing got worse; the open space is the same as before.

## Where the space goes (biggest first)

1. **Large figures pushed to the next page (~21 pages of blank space, 69 pages).** Worst: 8.3 (p. 634, page 19 % full, then the three food photos print stacked one above another although they sit side by side on screen), 12.4 (p. 990, 19 % full), 9.3 (p. 731), 14.4 (p. 1197), 15.1 (p. 1250). Fix: a print-only height cap on large figures (so they fit under the text above), and keep 8.3.1's three photos in one row in print.
2. **Video boxes.** About 75 embedded videos; each LibreTexts "This interactive element is not available" placeholder is about 100 pt, roughly half of it empty. A print-only replacement (one line with the title, link and a small QR) would save about 50 pt each, about 6 pages.
3. **In the Lab boxes.** About 55 pt empty under the QR code at the bottom of each box (about 30 boxes, about 2 pages).
4. Tables with tall structure drawings (10.1 amino acids, 9.6 hormones) leave white space in the text cells. That is normal for a table and not worth changing.
