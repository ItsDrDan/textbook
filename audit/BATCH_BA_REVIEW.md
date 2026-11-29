# Batch BA review (2026-11-29): front matter and print QR for the virtual labs

**Published 2026-11-29** (all 31 pages read back identical). Branch `content/2026-11-29-batchBA`. Built by `tools/batchBA_build.py` from `pages/live` (the batch AZ state).
34 edits on 31 pages; 17 new short links (`t/vl*.html`) and QR images (`qr/vl*.svg`).

Decisions used (author, 2026-11-29): the Virtual Lab Hub is CC BY 4.0; the review copy stays version 1.3 with a dated update line.

## Apply order

1. Merge this PR, so `t/vl*` and `qr/vl*` are live on GitHub Pages (the QR codes point there).
2. Merge the chem3blabs branch `docs/2026-11-29-cc-by-license` (LICENSE file, README, hub and instructor-guide footers), so the license the book states is on the hub.
3. Publish the 31 pages (dry run against the `before` hashes in `tools/batchBA_sha_2026-11-29.json`, save, read back).
4. About This Book says "last updated November 29": change the date in the build if it is published later.
5. Next full PDF: 30 new QR blocks print on the 28 In the Lab pages, none show on screen; For Instructors and About print the new text.

## Checks done

- All 17 QR codes decode (OpenCV) to `itsdrdan.github.io/textbook/t/vl<lab>`, and each short link forwards to `chem3blabs/labs/<lab>/`; all 17 labs, the instructor guide, Final Boss 3B, the Class Game and INSTRUCTORS.md return 200.
- QR markup and settings copy batches AK/AV exactly (`div.showprint`, 96 px, segno error M, scale 4, border 2). Boxes that link two experiments (10.3: Exp 11 + 12; 13.3: Exp 8 + 13) get one block per lab with the lab named, so the codes cannot be mixed up.
- Not checked: how the blocks print (needs a compile after publishing); the pages in a browser (screen view should be unchanged because `showprint` is hidden on screen).

## Not in this batch

- The per-lab footer and "About this simulation" text in chem3blabs `shared/lab.js` still say only "Free for instructors and students to use". Another session has uncommitted edits to that file, so it was left alone; the LICENSE file covers the whole repo.
- The chemistry check of the 17 simulations against the book's conventions (item 7 of the pre-review list).

## Edits

### 1.5 (597058)

- Virtual lab print QR: vle01: print-only block after the Virtual lab line.

### 2.1 (597065)

- Virtual lab print QR: vle03: print-only block after the Virtual lab line.

### 2.4 (597068)

- Virtual lab print QR: vle02: print-only block after the Virtual lab line.

### 3.7 (597084)

- Virtual lab print QR: vle03: print-only block after the Virtual lab line.

### 4.3 (597092)

- Virtual lab print QR: vle04: print-only block after the Virtual lab line.

### 4.5 (597094)

- Virtual lab print QR: vle04: print-only block after the Virtual lab line.

### 4.7 (597096)

- Virtual lab print QR: vle04: print-only block after the Virtual lab line.

### 4.10 (597099)

- Virtual lab print QR: vle04: print-only block after the Virtual lab line.

### 5.2 (597103)

- Virtual lab print QR: vle05: print-only block after the Virtual lab line.

### 5.4 (597105)

- Virtual lab print QR: vle05: print-only block after the Virtual lab line.

### 5.5 (597106)

- Virtual lab print QR: vlwchir: print-only block after the Virtual lab line.

### 6.4 (597112)

- Virtual lab print QR: vle06: print-only block after the Virtual lab line.

### 6.6 (597114)

- Virtual lab print QR: vle06: print-only block after the Virtual lab line.

### 6.7 (597115)

- Virtual lab print QR: vle10: print-only block after the Virtual lab line.

### 6.8 (597116)

- Virtual lab print QR: vle06: print-only block after the Virtual lab line.

### 7.3 (597123)

- Virtual lab print QR: vle07: print-only block after the Virtual lab line.

### 7.7 (597127)

- Virtual lab print QR: vle07: print-only block after the Virtual lab line.

### 8.4 (597137)

- Virtual lab print QR: vlwcarb: print-only block after the Virtual lab line.

### 8.5 (597138)

- Virtual lab print QR: vle08: print-only block after the Virtual lab line.

### 8.7 (597140)

- Virtual lab print QR: vle08: print-only block after the Virtual lab line.

### 9.2 (597145)

- Virtual lab print QR: vle09: print-only block after the Virtual lab line.

### 10.3 (597156)

- Virtual lab print QR: vle11, vle12: print-only block after the Virtual lab line.

### 10.10 (597163)

- Virtual lab print QR: vle12: print-only block after the Virtual lab line.

### 11.3 (597168)

- Virtual lab print QR: vle13: print-only block after the Virtual lab line.

### 11.5 (597170)

- Virtual lab print QR: vle14: print-only block after the Virtual lab line.

### 12.3 (597177)

- Virtual lab print QR: vle15: print-only block after the Virtual lab line.

### 13.3 (597191)

- Virtual lab print QR: vle08, vle13: print-only block after the Virtual lab line.

### 15.7 (597215)

- Virtual lab print QR: vle12: print-only block after the Virtual lab line.

### Course Outline Alignment (597272)

- **Alignment: hub address in the text so it prints**
  - Before: interactive simulation in the CHEM 3B Virtual Lab Hub, for practice
  - After: interactive simulation in the CHEM 3B Virtual Lab Hub (itsdrdan.github.io/chem3blabs), for practice

### For Instructors (597396)

- **For Instructors: Virtual Lab Hub and Final Boss bullets**
  - Before: simulated-urine analysis is not yet in the manual.
  - After: simulated-urine analysis is not yet in the manual.
The CHEM 3B Virtual Lab Hub at itsdrdan.github.io/chem3blabs (Daniel Kwasniewski, CC BY 4.0) has an interactive simulation of every experiment and workshop in the manual. Students run each test, write their own observations, call the results (an answer is shown only after three tries), sort their waste, answer the manual’s questions and print the report sheet. Use it for pre-lab practice, excused make-ups, remote or hybrid sections, or review before a lab practical. Each “In the Lab” box has a “Virtual lab:” link under its lab-manual link, and the Course Outline Alignment table has a Virtual lab column. The hub’s instructor guide explains how to assign a lab and, if you want, collect copies of finished reports in your own Google Sheet. Simulated results are modeled on typical class data and published values, so real results in your lab will vary.
Final Boss! at itsdrdan.github.io/finalexam/?course=3B is a review game built on the book’s question bank: topic practice, an Organic Midterm and a Biochem Final practice exam. Its Class Game (itsdrdan.github.io/finalexam/class/?course=3B) runs a team review from the classroom projector. Like the other study games it is free to use but not openly licensed; notes for instructors list its links and options.

### About This Book (597270)

- **About: last-updated date**
  - Before: (last updated November 20, 2026)
  - After: (last updated November 29, 2026)
- **About: version-history entry**
  - Before: 1.3 (November 20, 2026).
  - After: Update (November 29, 2026). Every experiment and workshop in the CHEM 3B Laboratory Manual is now also an interactive simulation in the free CHEM 3B Virtual Lab Hub (CC BY 4.0). Each “In the Lab” box has a “Virtual lab:” link under its lab-manual link (a QR code in print), and the Course Outline Alignment table has a Virtual lab column. For Instructors describes the hub and the Final Boss! review game.
1.3 (November 20, 2026).
- **About: AI-use list names the simulations**
  - Before: code the Try It boxes and study games, and format the web and PDF versions.
  - After: code the Try It boxes, the study games and the virtual lab simulations, and format the web and PDF versions.
- **About: Licensing names the simulations as CC BY 4.0**
  - Before: They are linked, not part of the licensed text, and may be replaced or removed without affecting the book.
  - After: They are linked, not part of the licensed text, and may be replaced or removed without affecting the book. The simulations in the CHEM 3B Virtual Lab Hub are different: like the lab manual they follow, they are openly licensed (Daniel Kwasniewski, CC BY 4.0), except the Fresno City College name and logos.
