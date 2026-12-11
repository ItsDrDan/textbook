# 01 Edition record and authorities

Review date: 2026-12-10. Reviewer: Claude (AI), working in Dr. Dan's local workspace. This review is **not** an independent human peer review.

## What was reviewed

| Item | Identifier | Evidence | Notes |
|---|---|---|---|
| Repository | `ItsDrDan/textbook`, branch `main`, commit `04ee6aa` (2026-12-09 10:30 −0800) | `git log`; clean working tree at start | Local clone `github.nosync/textbook` |
| Live book | chem.libretexts.org page 488223, path `Workbench/CHEM_3B:_Introductory_Organic_and_Biochemistry` | deki API, read signed out | **Still in Workbench**, `noindex,nofollow`, every page restriction **Semi-Private** |
| Live pages | 201 pages (front matter, 15 chapters, back matter) | `live_page_register.csv` (id, title, revision, last edit, restriction) | Last edit on any page: 2026-12-04 06:04 UTC (batch BF) |
| Repo vs live | `pages/live/<id>.html` | Each page's last live edit is older than the last commit of its snapshot: **0 drift candidates of 201** | Byte hash not possible signed out (raw mode needs edit rights). Date check only. |
| Full PDF | `~/Downloads/CHEM3B-Full-2026-12-04.pdf`, 1,388 pp., Prince 16.2, file time 2026-12-04 03:56 −0800 | PyMuPDF/pikepdf | Compiled after the last live edit. Self-identifies as "Version 1.3, November 2026". Tagged (StructTreeRoot, Marked, Lang en, DisplayDocTitle). Cover author prints "Unknown". |
| Chapter PDFs (download page) | `pdf/*.pdf`, 17 files, 1,386 pp., last committed 2026-11-30 (15f2e65) | Text probe against batch BF (2026-12-04) | **Stale**: 24 of 27 probed BF rewrites still print the old wording. A re-cut from the 12-04 compile is prepared (see 06, issue PUB-02). |
| Question bank | `bank/*.json`, 1,188 items, 16 files | All re-solved (see 03) | Correct answer is always `c[0]`; `k` is the calculator flag |
| Lab manual | `ItsDrDan/chem3b-lab-manual` commit `8b4cf03` (2026-12-03) | `audit/EXPERIMENT-MATRIX.md` | 15 experiments + 2 workshops; read for COR lab alignment only |

## Authoritative source per item type

| Item | Authoritative editable source | Must not be regenerated from |
|---|---|---|
| Page text, figures attached to pages, tags | Live LibreTexts page (edit through the deki API, surgical replacements) | `drafts/`, `sections/`, `pages/*.html` builds, `tools/sync-libretexts.js`, `build_pages.py` (all older than live) |
| Figures hosted on GitHub Pages (`figures/`) | This repo, `main` | — |
| Try It items | `bank/*.json` on `main` (served by GitHub Pages) | ADAPT export zips (derived) |
| ADAPT homework | ADAPT course 4605 (live) | Repo export CSV/QTI (derived, may lag) |
| Full PDF | LibreTexts compile of the live book | — |
| Chapter PDFs | Cut from the latest full compile with `tools/cut_chapter_pdfs.py` | Older compiles |

## Course Outline of Record (obtained; no request needed)

| Field | Value |
|---|---|
| Document | CHEM 3B – Introductory Organic & Biological Chemistry, Course Outline Report |
| Locator | https://fresno.curriqunet.com/DynamicReports/AllFieldsReportByEntity/12851?entityType=Course&reportId=238 (public, retrieved 2026-12-10) |
| Status in CurriQunet | **Active** (the only active record of 9; the other 8 are Historical) |
| Term effective | **2027 Spring Semester** |
| Approvals | Curriculum Committee 03/23/2026; Board of Trustees 06/09/2026 |
| Control number | CCC000557718; TOP 1905.00; C-ID CHEM 102 (2015FA) |
| Superseded version | Entity 11823, term effective Fall 2025 (CC 10/07/2024, Board 11/12/2024); same objectives |
| Copy | `work/COR_CHEM3B_12851_SP2027.txt` |

The repository's `tools/COR_outline.md` matches the approved record in objectives, SLOs and lecture content. It omits a few lab-content details: vitamin C heat destruction by titration, and the "physical properties and electrolyte concentrations" line of the urine analysis. It also leaves out the evaluation and textbook clauses below, which matter for adoption.

* **Textbook clause.** The listed text is Timberlake, *GOB: Structures of Life* (2021). The note reads: "The latest edition or other suitable texts (including OER) selected by the teaching faculty **and approved by the Chemistry Department** may be substituted." Substitution therefore needs a Chemistry Department approval record. No such record is in the repository.
* **Evaluation clause.** The midterm and final must be ACS exams. There must be at least 12 hands-on experiments with safety training, and students must pass lab to pass the course. The book is not, and does not claim to be, the instrument for either requirement.

Approval of the course, coverage in the textbook, and evidence that students attain the outcomes are three different things. This review addresses only the second. The crosswalk in 02 marks where only lab or exam evidence can close an item.
