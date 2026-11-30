# Batch BC review (2026-11-30): print space use

**Published 2026-11-30** (8.3 first as a test, then the other 119 pages; PR #118). Branch `content/2026-11-30-batchBC-print`. Built by `tools/batchBC_build.py`: 256 edits on 120 pages, all print-only (the screen view does not change). From the Nov 30 full-PDF check: `audit/pdf_spacing_2026-11-30/FINDINGS.md`.

## A. Figures that leave the bottom of a page blank (90 pages)

- One print-only style, placed last on each page that has a figure outside a box: `figure { float: top unless-fit; }`.
- **Effect in the PDF:** a figure that fits stays where it is. One that does not fit moves to the top of the next page, and the text after it fills the rest of the current page. Today the page is left blank instead: 69 pages, about 21 pages of blank space in all.
- This is the same rule the CHEM 3A book has used since November 19. It was confirmed in that book's PDF (Full (36)).
- Figures inside boxes, lists, tables and Hint/Answer blocks stay in place.
- **Trade-off:** a moved figure can print a few lines after the sentence that mentions it. Every figure is numbered, so the reference still works.
- **8.3 Important Hexoses:** the three food photos (grapes, cows, honey) print in one row instead of stacked down a whole page. They now sit in a one-row layout table, which also shows them three across on screen, as before.

## B. Video boxes (78 embeds, 75 videos, 52 pages)

- The LibreTexts placeholder ("This interactive element is not available in this format…", about 100 pt and half empty) no longer prints.
- In its place: one line, "Video: scan the QR code or go to **youtu.be/…**", with a small QR code (`qr/yt<ID>.svg`, same style as the book's other QR codes).
- The video title, description, Jump-to list, credit line and "Watch it on YouTube" link still print as before.
- Expected saving: about 40 to 50 pt per video, about 5 pages.

## C. In the Lab boxes (30 virtual-lab QR codes)

- The QR code moves to the top right of the box, so the box text wraps beside it. Before, it sat alone under the last line.
- The "This simulation runs online… t/vle04" line stays.
- Expected saving: about 2 pages.

## Checked

- The build is exact: each edit's old text occurs exactly once. Every YouTube embed on every page is covered, with none missed.
- The style text contains no Glossary term (the 3A book's glossary script broke a style that contained "solid").
- Print-mode render in Chromium of 8.3 (597136), 4.x In the Lab (597099) and 12.x Videos (597179): the layout is as intended.

## 8.3 test (2026-11-30, single-page compiles of 597136)

1. **Figure rule only:** works. The photo figure moved to the top of page 2, and page 1 filled with text: 7 pages became 6. The CSS row rule (inline-block) did not hold, and the photos still printed stacked.
2. **Flex row:** worse. The floated figure shrank to a narrow column and squeezed the photos. Dropped.
3. **Layout table, figure kept out of the float:** works. The photos print in one row under the opening paragraph, and 8.3 is 6 pages. On screen the photos are three across, as before.

LibreTexts moves the page's final style inside the last section div and adds `/*<![CDATA[*/` markers. The rule still applies. `pages/live/597136.html` is not yet synced; the full publish must skip 8.3's edits, which are already live, and sync it from the live read-back.

## Not checked (needs LibreTexts)

- `float: top unless-fit` works only in LibreTexts' PDF engine (Prince). Chromium ignores it.
- Next: publish the other 119 pages, merge the branch first so the 75 `qr/yt*.svg` images are live, and recompile the full book.
