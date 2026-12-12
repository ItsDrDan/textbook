# 05 Formats and accessibility test register

**Baseline:** WCAG 2.1 AA, which is the ADA Title II rule standard. The applicable compliance date is April 26, 2027 or April 26, 2028; see 01b A1. **Design goals beyond that baseline** (WCAG 2.2, PDF/UA) are labeled as such.

**Environment:** Claude in-app browser (Chromium), **signed out** of LibreTexts. This was confirmed: the login link was present and no user menu appeared. PDF checks used PyMuPDF and pikepdf on the delivered files. Date 2026-12-10.

**Not performed:** any assistive-technology listening test (VoiceOver, NVDA, JAWS), real-device iPhone testing, print-to-paper, and a low-bandwidth throttle test. Each of these is marked "pending" below with an owner.

## Results

| ID | Check | WCAG / basis | Method | Result | Status |
|---|---|---|---|---|---|
| F-01 | **Signed-out Table of Contents** (page 488228) | 2.4.5 Multiple Ways; 2.4.8 (AAA, goal) | Signed-out browser: count of book links in main content | **0 links. The TOC is empty.** The book home (488223) lists no chapters (1 link). Chapter 1's landing page lists no sections. Anonymous `subpages` API returns 0. | **FAIL (platform setting)**. Cause: all 201 pages are **Semi-Private**. A student who arrives at the book without a Canvas link cannot browse it. |
| F-02 | **Signed-out Previous/Next** | 2.4.5 / usability | Raw HTML and the live DOM on 597121 and 597155 | Previous is disabled. **Next reads "CHEM V101 Textbook Ventura College"** and leads to another college's book. | **FAIL (platform setting)**. Same cause as F-01. Still open since 2026-11-14 (N1). |
| F-03 | Search engines | Discoverability (not WCAG) | `<meta name="robots" content="noindex,nofollow">` | The book is not indexable while it stays in Workbench | Expected before publication |
| F-04 | Answer reveal, keyboard | 2.1.1, 4.1.2 | Focused the first `<summary>` on 10.2 and pressed Enter | Opens; native details/summary | PASS (one page; earlier sweep covered all) |
| F-05 | Reflow at 320 px | 1.4.10 | 10.2 at 320×800: document scrollWidth = 320; no element wider than the viewport | PASS on this page. The 2026-11-14 sweep found all 199 pages at 375 px pass. | PASS (sample) |
| F-06 | Try It, Hands-on Lab, video frames | 4.1.2 (frame titles) | DOM on 10.2 | All 5 iframes have descriptive titles | PASS (sample) |
| F-07 | **Glossary pop-ups** (LibreTexts glossarizer) | 2.1.1, 4.1.2 | DOM on 10.2: 115 `[aria-expanded]` elements; the accessibility tree splits sentences ("how an [amino acid] can act") | Mouse-only definitions (from earlier); text order is preserved for screen readers, but each term becomes a separate node | **Open (platform).** Equivalent route: the Glossary page. Owner: LibreTexts. Listening test pending. |
| F-08 | Floating elements | 2.4.11 (2.2, goal), 1.4.10 | Fixed/sticky elements: support widget, `sbHeader`, donation reminder (`dbox-reminder-widget`) | Platform elements. Whether they obscure focused content at 400% zoom was **not tested**. | Pending manual check |
| F-09 | **Four animations with no pause** | 2.2.2 Pause, Stop, Hide (A) | Hotlinked GIFs `Lipid_bilayer_section.gif` (9.3), `Biology_of_ventilation.gif` (9.3), `ATPsyn.gif` (14.4); 10.7 insulin model (per ACR) | Still present, auto-playing, no control | **FAIL (A) if they loop longer than 5 s.** Remedy: a static first frame plus a link "Play animation" that opens the GIF (proposed patch A11-01). **Closed 2026-12-11 (batch BO):** redrawn with a Pause button (`anim.html`); starts paused under reduced motion. |
| F-10 | **Six videos with automatic captions only** | 1.2.2 Captions (Prerecorded) (A) | ACR 598376 (checked 2026-11-29); videos ckrRl0L3sr4 and xMjXa2mliZA confirmed by the author earlier as lacking uploaded captions | Not rechecked this session (YouTube caption tracks need the channel owner) | **Open.** Videos are optional (the section text teaches the same content). Upload corrected captions in YouTube Studio. Owner: author. **2026-12-11:** 69 of 75 have uploaded captions; two of the six are the author's (corrections in `audit/captions/`), four belong to other channels. |
| F-11 | Low-bandwidth / offline route for **required** practice | Equity (not WCAG) | Inventory | Practice Problems with answer keys are in the PDF (offline). Graded ADAPT homework needs an internet connection. Try It and games need a connection. | Acceptable if instructors accept PDF practice as the offline route. **Department decision.** |
| P-01 | Full PDF: tagging | PDF/UA (goal), 1.3.1 | pikepdf structure walk | Tagged; Marked=true; Lang=en; DisplayDocTitle; XMP present. 196 H1, 1,040 H2, 519 H3, 210 tables with 842 TH, 1,363 Figures, 1,713 Formulas | Structure present |
| P-02 | **PDF figures without /Alt** | 1.1.1 | Walk of /Figure elements | **29 of 1,363** have no alt, on pp. 105, 130, 166–167, 259, 269–270, 279–280, 303, 310, 322. All are **inline SVG structures** whose web alt is an `aria-label`, which Prince does not carry into tags. | **FAIL in PDF only** (the web is fine). Remedy: add `<title>` inside each inline SVG, or convert to `<img alt>`. Proposed, untested: compile one page to confirm. |
| P-03 | PDF formulas without alt | 1.1.1 | /Formula walk | 31 of 1,713 have no Alt/ActualText | Minor; same remedy route |
| P-04 | Non-standard tag `/DD` | PDF/UA (goal) | Structure types | 39 `/DD` elements (from HTML `<dd>`), which are not standard PDF structure types | Goal only. Role-map if pursuing PDF/UA. |
| P-05 | PDF reading order | 1.3.2 | — | **Not tested with assistive technology.** The structure tree follows document order. | **Pending:** Acrobat reading-order panel or a screen reader on ~5 pages (a figure page, a table page, a Practice Problems key, a pathway page, a QR page). Owner: FCC DSPS / alt-media or the author. |
| P-06 | Cover credit "Unknown" | Accuracy | p. 1 text | Still prints "Unknown". The PDF metadata author is also empty. | **Open (LibreTexts author record).** The title page (p. 2) credits the author correctly. |
| P-07 | Chapter PDFs current? | Accuracy | Probe of batch BF edits | Download-page chapter PDFs are from 2026-11-30, before BD/BE/BF. **24/27 probes show old wording.** | **FAIL → fixed locally.** Re-cut from the 12-04 compile: 1,388 pp., text and pixels identical to the full PDF, tags and bookmarks kept, `verify_chapter_pdfs.py` reports 0 problems, 25/27 probes new (same as the full PDF). Staged, not pushed. |
| P-08 | PDF bookmarks | Navigation | TOC entries | 1,777 bookmarks in the full PDF; each chapter cut keeps its own | PASS |
| A-01 | **Chemistry task without sight** | 1.1.1, 1.3.3 | Chapter reviewers read all alt text against tasks | **Alt text gives away the answer in 10.13 Problem 10.60** (names alanine, cysteine, glycine). Other answer leaks are listed in chapter findings. | **FAIL (item).** Patch drafted (06, CH-B-503). |
| A-02 | Color-only cues | 1.4.1 | Not re-swept this session (2026-11-20 sweep passed) | — | Assumed from the earlier pass |
| AT-01 | VoiceOver/NVDA listening test: math, Try It, figures, Answer toggles | 1.3.1, 4.1.2 | — | **Pending** (planned in the ACR) | Owner: author with FCC DSPS. Suggested pages: 10.2, 13.5, 14.5, 6.12 Practice Problems |

## The December ACR's open items, one by one

| ACR item | Current result | Next action / owner |
|---|---|---|
| 6 auto-captioned videos | Unchanged (not verifiable without channel access) | Author: upload corrected .srt in YouTube Studio |
| 4 animations without pause | Unchanged (F-09) | Patch A11-01, author publishes |
| Glossary pop-ups and signed-out navigation | Glossary unchanged. **Signed-out navigation is worse than the ACR says: the TOC is empty, not just the arrows.** | Author: change the page restriction to Public (cascade) at publication. LibreTexts: glossary. |
| Floating buttons | Platform elements present; zoom-overlap not tested | Manual 400% zoom check (author or DSPS) |
| VoiceOver listening test | Not done | DSPS / author |
| PDF reading order / PDF/UA | Tagged; 29 figures without alt (new finding); reading order untested | Patch for P-02; DSPS check |

**ACR alignment (page 598376):**
- The PDF section says "the only figures without alternative text are the continuation strips of split figures". That is **inaccurate for the 12-04 PDF**. The 29 untagged figures are inline SVG structures carrying their own names (e.g., 2-bromo-5-chlorocyclopentanol, 6-methylheptan-3-ol in 4.2), not continuation strips. Correct the ACR, or apply P-02 and recompile.
- Row 2.4.5 Multiple Ways says "Supports ... table of contents". For signed-out readers the TOC is empty (F-01). Change it to "Partially supports" until the restriction is Public.
