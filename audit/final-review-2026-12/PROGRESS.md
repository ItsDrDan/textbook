# Progress ledger: final publication review (started 2026-12-10)

Resume from here. Local branch: `review/2026-12-final-publication` in `github.nosync/textbook`, committed 0f55be0 (2026-12-11), pushed to origin. The fixes were published on 2026-12-11: see "Publishing log" at the end.

| Step | Status | Output |
|---|---|---|
| Edition reconciliation (repo / live / PDF) | Done | 01_EDITION_AND_AUTHORITIES.md, live_page_register.csv |
| Approved COR obtained (CurriQunet 12851, Spring 2027) | Done | work/COR_CHEM3B_12851_SP2027.txt |
| Applicability register | Done (several rows need institutional answers) | 01b_APPLICABILITY_REGISTER.md |
| COR crosswalk | Done 2026-12-10 (scan + reviewer reading) | 02_COR_CROSSWALK.md, work/crosswalk_scan.csv |
| Bank re-solve, all 1,188 items | Done (5 reviewers) | work/bank_A–E.csv/.md |
| Chapter reading, Ch 1–5 | Done | work/chapters_1-5.* |
| Chapter reading, Ch 6–10 | Done | work/chapters_6-10.* |
| Chapter reading, Ch 11–15 + back matter | Done | work/chapters_11-15.* |
| Claim ledger | Done 2026-12-10: 407 claims, 277 checked, 3 contradicted (2 now in the edit set) | 03_CLAIM_SOURCE_LEDGER.md, work/claims_*.csv, work/ledger_*.csv |
| Comparison with published texts | Done (Timberlake inaccessible → substitution documented) | work/comparison.md |
| Rights inventory | Done | 04_RIGHTS_INVENTORY.md, work/image_placements_raw.csv |
| Formats / accessibility | Done for automated + keyboard + reflow + PDF tags; AT listening pending | 05_FORMATS_AND_ACCESSIBILITY_REGISTER.md |
| Bank patch (local) | Applied on branch, 27 fields / 19 items | patches/bank_patch_2026-12-10.py |
| Chapter PDF re-cut (local) | Done: copied into pdf/ on the branch (17 files) | patches/README.md |
| Page edit set | Done: 33 edits / 26 pages, 0 mismatches (build_page_edits.py) | patches/page_edits_2026-12-10.json |
| Issues log, release decision, handoff | Done 2026-12-10; 00 updated with 03 results | 00_RELEASE_DECISION.md, 06_ISSUES_AND_FIXES.md, 07_FACULTY_HANDOFF.md |

## Publishing log, 2026-12-11 (author asked for all fixes and for the book to be Public)

| What | Result |
|---|---|
| Batch BG (tools/batchBG_2026-12-11.json) | 64 edits on 45 pages: the 33 review edits + RTS-01 gecko credit + RTS-02 Malik public-domain wording. Before/after SHA dry run 45/45; saved and read back identical (597097 after LibreTexts stored "–" as `&ndash;`). pages/live synced. |
| Batch BG2 | 5.4 (597105): shared Answer-button style added before the new Tollens answer. Read back identical. Checked on iPhone Air, signed out: styled ▸ Answer button, opens to the answer. |
| Batch BG3 | Two echoes found in the new PDF: 11.8 Common Mistakes "synthase = lyase" rule (597173) and 4.4 sugar alcohols "cannot ferment" (597095). Read back identical; live for signed-out readers. |
| Book made Public | All 201 pages Public; Manager grants kept. Signed out: TOC lists 17 subpages; Next on 10.2 goes to 10.3. |
| Phone check | 1.3 formal-charge box + Answer toggle, 5.4 Answer button (iPhone Air simulator). 375 px reflow sweep of 64 pages (45 BG + BD–BF sample): no sideways scroll. |
| ADAPT course 4605 | 15 live questions updated (19 edits), read back; see adapt/README.md. |
| Final Boss | data/bank-3B.json, 11 items, pushed as finalexam 441016d. |
| PDF | Full compile 785f7482 (after BG): every BG probe prints. Final compile d316beec after BG2/BG3 → chapter re-cut below. |

## Publishing log, 2026-12-11 (minor fixes: S3 findings and "partly right" claims)

| What | Result |
|---|---|
| Bank (Try It) | 19 edits on 14 items (patches/bank_patch_2026-12-11_s3.py); 0764 and 0854 left for redraws. |
| ADAPT course 4605 | The same 14 questions updated and read back; 3 new [H] images (fb-3B-0681, 0682, 0692). See adapt/README.md. |
| Final Boss | 12 items, finalexam a52a1a4. |
| Batch BI (tools/batchBI_2026-12-11.json) | 313 edits on 115 pages from patches/s3_edits_*.json; 5.3 (597104) also got the shared Answer-button and answer-key styles. SHA dry run 115/115; saved; read back 115/115 identical; pages/live synced. Skipped items are listed in 06 section C. |
| Phone check | iPhone Air simulator, signed out: 5.3 Exercise 1 and 9.2 saponification Answer buttons are styled and open to the new answers; answer key hidden on screen. |
| PDF | Full compile 04c7975b after BI (1,395 pp; ~/Downloads/CHEM3B-Full-2026-12-11-BI.pdf). 209 of 241 printed-text probes found as new text; the other 32 were alt text or MathJax, which do not print as text (checked one by one). Chapter PDFs re-cut into pdf/ (17 files): verify_chapter_pdfs.py 0 problems, 1,395/1,395 pages text and pixels same, QR 135/135. |
| Index tags (CH-C-033) | 10.2 "pi" removed; "ubiquinone" 14.2 → 14.4; "essential amino acids" added to 15.11. PUT the full tag list, read back 4/4. |
| Batch BJ (tools/batchBJ_2026-12-11.json) | Plaque-pH recovery 30–60 min with the CDHA source: 13.5 (597193) and Ch 13 problems (597199), 4 edits (6 replacements). SHA dry run, saved, read back 2/2; pages/live synced. |
| PDF | Full compile 90310d2c after BJ and the tag changes (1,395 pp): printed index has no "pi", ubiquinone → 14.4, essential amino acids → 10.1, 15.11; "30–60 minutes" prints 4 times, no "20–40" left. Chapter PDFs re-cut into pdf/, 0 problems. |
| Batch BK (tools/batchBK_2026-12-11.json) | The five open sources, opened in the browser or downloaded: 7.3 cartridge pH 3.3–6.8 (DailyMed labels; text, alt and figure SVG re-uploaded as file 512790 rev 2), 7.11 DPR SprayDays source, 10.10 NWS Hanford heat line (sources renumbered 1–5); 8.7 fiber 6% and 9.2 almonds $1.46 billion confirmed as written. SHA dry run, saved, read back 3/3; checked on iPhone Air (7.3 text and figure). Full compile 12cdb36a: all print; chapter PDFs re-cut, 0 problems. |
| Bank + ADAPT + Final Boss (BANK-C-001/002) | fb-3B-0764 redrawn as triolein (3 × 18:1 cis-9); fb-3B-0854 as stearoyl/oleoyl/linoleoyl (0 + 1 + 2 = 3 mol H₂, matching its explanation). Bank PR #134; ADAPT 355005 and 355013 (new image and alt, read back); Final Boss finalexam 96a72fe (validate_bank 0 errors). |
| Batch BL (tools/batchBL_2026-12-11.json) | Figure 3.2.5 cropped to its top row (alt and caption trimmed), methanol removed from Figure 5.5.8 (alt sentence removed), 10.4 peptide-bond alt rewritten from the image (file 25914). New figure files went live on Pages first (PR #134). Then a SHA dry run, save and read-back, 3/3; pages/live synced. iPhone Air: 3.2 and 5.5 figures checked. |
| PDF | Full compile 4e8da1a7 after BL (1,395 pp; ~/Downloads/CHEM3B-Full-2026-12-11-BL.pdf): the new 3.2.5 caption prints, "drawing practice" no longer prints. Chapter PDFs re-cut into pdf/ (17 files), 0 problems. |
| Batch BM (tools/batchBM_2026-12-11.json) | CH-A-018: Figure 4.2.2 (597091) slide and alt relabeled "carbolic acid". Figure on Pages first (PR #136), then SHA dry run, save and read-back 1/1; pages/live synced. iPhone Air: Figure 4.2.2 and Try It fb-3B-0764 and 0854 checked (0854: 3 mol graded correct). |
| ADAPT export files | 17 QTI zips and the CSV synced with the bank (including the fb-3B-2030 key); LICENSE.txt restored in 15 zips; 1,235 questions checked. |
| PDF | Full compile 836bd096 after BM (1,395 pp; ~/Downloads/CHEM3B-Full-2026-12-11-BM.pdf): Figure 4.2.2 prints "carbolic acid". Chapter PDFs re-cut into pdf/ (17 files), 0 problems. |
| Batch BN (tools/batchBN_2026-12-11.json) | Author decisions: Figure 4.2.2 "Phenol"; CH-A-006 (46 structures, 5 pages); CH-C-025 (597209); CH-C-034 (59 pages). Figure on Pages first (PR #138), then SHA check, save and read-back 66/66. On 597209 LibreTexts merged the emptied section wrapper and renumbered the later ones (text identical); pages/live matches the live page. iPhone Air: Figure 4.2.2 checked. |

## 2026-12-11, batches BO and BP
- **BO (live, PR #139):** four looping GIFs redrawn as animations with a Pause button; 31 inline drawings turned into pictures with descriptions; mixed-license note for the PDF; accessibility report corrected (40 Supports, 6 Partially, 4 N/A).
- **BP (live):** the first PDF after BO printed QR boxes instead of the animation stills; fixed on 9.3, 10.7 and 14.4. Figures 9.3.3 and 10.10.2 had been printing without their pictures; fixed.
- **Full PDF (job a44c49fa, 1,396 pages):** 1,363 figures, 0 without a description (was 29), 0 with a dropped picture (was 5); checked with `tools/check_pdf_figures.py`. All 17 chapter PDFs re-cut and verified, 0 problems.
- **Open:** LibreTexts email sent 2026-12-11, awaiting a reply; four videos on other channels have automatic captions only; no screen-reader listening test yet.
- **Captions (2026-12-11):** corrected English captions published on xMjXa2mliZA and ckrRl0L3sr4; 598376 updated to 71 of 75 (after SHA 7bad29e8).

## 2026-12-12, batch BQ
- **BQ (live):** virtual-lab wording on 597396, 598377, 597272 and 598376 (`tools/batchBQ_2026-12-12.json`): printed reports need a make-up link; the three new labs (soap, digestion of foods, urinalysis) are named; the accessibility report now says 20 simulations. The hub's `tools/check.js` passed for all 20 on 2026-12-12 (axe WCAG 2.1 A/AA on the opening screen, 375 px width). Saved and read back 4/4; pages/live synced. Not in the PDF yet.
- **Canvas Sandbox 154647:** 185 book links match the live titles; 36 hidden lab items published; three lab pages, three book links and the make-up link wording added; Start Here and Instructor Guide updated.

## 2026-12-13, batch BR
- **Screen links (live):** the new virtual labs are linked from the In the Lab boxes: soap 9.2, digestion 13.3, urinalysis 13.9, 15.5 and 15.7; 598377 now says all 30 boxes link a simulation. Saved and read back 6/6; pages/live synced.
- **Print QR blocks (live):** after PR #144 put the short links and QR images on GitHub Pages, the `print` edits in `tools/batchBR_2026-12-13.json` were saved to 597145, 597191, 597195, 597213 and 597215 and read back 5/5; pages/live synced. The QR images were decoded and point to the right short links. LibreTexts' page-PDF service refused requests (429), so the boxes were checked in a local print-width layout only: **check these five boxes in the next full PDF** (13.3 has three QR codes side by side).
- **Batch BS (live):** print-only captions under the QR codes in the four In the Lab boxes with more than one (9.2, 10.3, 13.3, 15.7). Saved and read back 4/4; pages/live synced. Look at these in the next full PDF too.
