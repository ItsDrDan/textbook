# 04 Rights inventory (to the item students receive)

Method: I parsed every `<img>`/inline-SVG placement in the 201 live pages (`work/image_placements_raw.csv`, 1,376 placements and 1,351 unique assets, each with page, page license tag, src, file id, alt length and any credit words in its figure or caption). I read the license tags of all 201 book pages and of all **115 upstream source pages** anonymously through the LibreTexts API. I fetched the 115 upstream pages and searched them for nested third-party credits (Thinkstock, ©, CC BY-SA, Flickr, "courtesy of", Wikimedia). I checked three hotlinked Commons files through the Commons API. Grouped rows below are used only where the basis is shared and the file list can be enumerated from the CSV.

## Verified license bases

| Group | Placements / items | Creator / source | Upstream license (verified 2026-12-10) | Book's label | Verdict |
|---|---|---|---|---|---|
| Ball, Hill & Scott, *Basics of GOB* (LibreTexts copy of the Saylor edition): adapted text | 84 sections | Ball, Hill, Scott | `license:ccbyncsa`, `licenseversion:30` on every one of the 84 source pages | Source shown as CC BY-NC-SA 3.0; the adapted page is licensed CC BY-NC-SA 4.0 "as the source's ShareAlike terms require" | **OK.** BY-NC-SA 3.0 allows adaptations under a later version with the same elements. TASL and the modification notice are present on each page (sample 1.1 read in full). |
| *Fundamentals of GOB* (LibreTexts): adapted text | 11 sections | LibreTexts | BY-NC-SA 3.0 on all 11 | Same as above | **OK** |
| Malik, *Introduction to Organic and Biochemistry*: adapted text | 20 sections | Muhammad Arif Malik (Hampton University) | `license:publicdomain` on the book and on all 20 source pages. The LibreTexts footer says "shared under a Public Domain license". **No CC0 instrument found.** | "CC0 / public domain" (Source Attributions page: "Public domain (CC0)"); `LICENSE.md`: "public domain (CC0)" | **Fix wording (R-01).** A public-domain designation by the host is not CC0. Use "Public domain (as marked by the author on LibreTexts)". The adapted pages may stay CC BY 4.0. |
| Own text and figures | Front matter, Guides, Problems, Games pages, 10 original sections, Lecture Connections | Daniel Kwasniewski | n/a | CC BY 4.0 | OK as to license. **Ownership** under SCCCD AR 3710 / faculty contract not documented (01b A9). |
| Own GitHub-hosted figures (`figures/`, structures, pathways, concept maps, slides) | 397 placements | Daniel Kwasniewski (author confirmed slides 2026-11-11) | n/a | CC BY 4.0 | OK |
| Question bank (`bank/`, ADAPT 4605) | 1,188 items | Daniel Kwasniewski | n/a | CC BY 4.0 (LICENSE.md, ADAPT fields) | OK |
| Study games, `js/engine.js`, `js/fbx.js` | Linked or embedded on Practice Games pages and in Try It frames | ItsDrDan | All rights reserved | Stated as such in About, Source Attributions, LICENSE.md | **OK, but tell adopters.** Embedding is not redistribution. A downstream adopter cannot copy these into their own remix, and the Try It frames will not work in a fork that leaves GitHub Pages. See R-05. |
| Other code (`widget.js`, `embed.js`, CSS, tools) | — | Author | "free for educational use; contact the author" | not CC | **Ambiguous (R-06).** This is not an open license, so the 5Rs do not apply. Consider MIT or CC BY for the widget code an adopter needs. |
| `tools/axe.min.js` | 1 | Deque | MPL-2.0 | Noted in LICENSE.md | OK (repository-only, not student-facing) |
| YouTube videos | 75 unique IDs (78 embeds) | Author's channel plus credited channels | Platform terms (embed) | Linked, not part of the license | OK as embeds. Do not download or redistribute copies. |
| Chapter-opener photos | 15 | Wikimedia Commons | Per file (`figures/openers/CREDITS.md`, checked 2026-11-11) | Per-file credit lines | OK (earlier check, not repeated) |

## Nested third-party items found upstream, and their status in this book

| Upstream page | Upstream item | Upstream credit | In this book? | Status |
|---|---|---|---|---|
| Ball 1.8 (book 1.8, 597061) | Diamond photo; NaCl photo | "© Thinkstock" (not openly licensed) | Replaced: USGS public-domain diamond photo + own network SVG (512651); PD halite + own lattice (512652/512655) | **Cleared** |
| Ball 6.1 (book 6.1, 597109) | Household carboxylic acids photo | "© Thinkstock" | Replaced with credited composite (512662: Auckland Museum CC BY 4.0 etc.) | **Cleared** |
| Ball 8.3 (book 8.3, 597136) | Hexose food photos | "© Thinkstock" | Not present (no Thinkstock credit and no matching figure in 597136) | **Cleared** |
| Malik 5.3, 5.4, 9.4 | Wikimuzg, Smokefoot, LHcheM, BruceBlaus images | CC BY-SA 3.0/4.0 | None present (strings absent from all 201 pages) | **Cleared** (earlier batch E3 / AS) |
| Ball 1.8 (book 1.8, 597061) | **Gecko feet figure** | "(credit photo: modification of work by 'JC*+A!'/Flickr)", i.e. an OpenStax *Chemistry* figure inserted by LibreTexts editors, not Ball's art | **Present.** Credited in the book as "Figure from *The Basics of GOB* by Ball, Hill and Scott, CC BY-NC-SA 3.0" | **R-02: provenance mis-stated.** Remedy: (a) credit it as an OpenStax *Chemistry* figure (check the 1e/2e figure number and the license of that edition: Chemistry 2e is now BY-NC-SA 4.0, which is compatible with this NC-SA page), keeping the Flickr credit; or (b) replace it with an original drawing of setae and dispersion forces. Status: **unresolved until the OpenStax locator is checked.** |
| Ball 1.6, 2.6, 2.8; Malik 5.2 | USDA MyPlate, NASA oil-spill and ozone images, Krebs Glas "Silvering" photo | Courtesy credits (US government works are PD; the Commons file has its own license) | Present (597059, 597070, 597071/72, 597103) with credits | Keep. For "Silvering.jpg", record the actual Commons license in the caption (R-03). |
| Malik 9.3, 14.4 | `Lipid_bilayer_section.gif`, `ATPsyn.gif` (hotlinked from upload.wikimedia.org) | No credit near either figure | Present | Commons API: both **Public domain** (Bensaccount; US gov). Not a rights problem. Add a courtesy credit (R-04). They are also unpausable animations (05). |

## Residual risk class (needs a human provenance check, not a rights failure)

- **Malik-derived figures without item credit: 120 placements on 14 pages** (1.7, 5.3, 5.4, 5.5, 9.3, 9.4, 10.6–10.8, 10.10, 12.4, 13.1, 14.4, 15.4; list in `image_placements_raw.csv`, filter page_license = `ccby 40`, file id < 500000, no credit). Their basis is the host book's public-domain mark. Most are Malik's own ChemDraw-style drawings, which are low risk. The photographic or illustrative ones are worth one look each, because a PD book can still contain unmarked third-party images: snake fangs (9.3), alveoli (9.3), sickle-cell red blood cells (10.6), the ATP synthase "mushroom" (14.4) and the α-helix model (10.7). Remedy if a source is not open: redraw, or swap in a PD/CC0 Commons image (precedent: batches E3 and AS).
- **Ball-derived figures without item credit: 382 placements** on NC-SA pages. The upstream pages show no separate credit for these figures. Covered by Ball's BY-NC-SA 3.0, with the residual risk that the Saylor original carried a credit LibreTexts dropped. I did not compare against the Saylor original; an adopter who needs certainty should spot-check the photos.

## Adopter clarity (can a downstream instructor tell what may be reused?)

Mostly yes: each adapted page has its own notice, the Source Attributions page gives TASL per section, and About explains the games' status. Three gaps:
1. **R-01** Malik wording (above).
2. **R-05** The PDF carries the CC BY / NC-SA mix, but nothing in the book tells an adopter that the PDF is a **mixed-license collection**. If they extract a chapter, they inherit NC-SA for the Ball/Fundamentals pages. Add one sentence to Licensing / About (draft below).
3. **R-07** `figures/CREDITS.md` "Other images" section is stale: All_atp_9_steps and the ethane image are no longer used, and Lipid_bilayer is PD. Update it (repository document, not student-facing).

### Draft book-level exception language (verified facts only)

> Unless otherwise indicated, this book is licensed CC BY 4.0. Exceptions: the 95 sections adapted from *The Basics of General, Organic, and Biological Chemistry* (Ball, Hill and Scott) and *Fundamentals of General, Organic, and Biological Chemistry* (LibreTexts), both CC BY-NC-SA 3.0, are licensed CC BY-NC-SA 4.0 and are listed on the Source Attributions page. The 20 sections adapted from *Introduction to Organic and Biochemistry* (Malik), which its author marked as public domain on LibreTexts, are licensed CC BY 4.0 for the changes made here. Images keep the license shown in their credit lines. The linked study games and the Try It drawing engine are not openly licensed. If you copy a chapter or a PDF, you copy that mix: check each page's notice before reusing it commercially.

### Specimen item credits

* Gecko figure (proposed, pending verification of the OpenStax figure number): "Figure adapted from OpenStax, *Chemistry 2e*, Figure 10.x, CC BY-NC-SA 4.0 (photo: modification of work by 'JC*+A!'/Flickr). Used here under the page's CC BY-NC-SA 4.0 license."
* `Lipid_bilayer_section.gif`: "Animation: Bensaccount, via Wikimedia Commons, public domain."
* `ATPsyn.gif`: "Animation: U.S. government work, via Wikimedia Commons, public domain."

## Counts

| Type | Total | Basis verified this session | Item-level human check still advised |
|---|---|---|---|
| Upstream source pages | 115 | 115 (API tags) | 0 |
| Image placements / unique assets | 1,376 / 1,351 | All grouped by basis; 3 hotlinked Commons files verified; 4 known third-party upstream credit types traced | 120 Malik placements (photo-like subset ≈ 10); 382 Ball placements (spot-check) |
| Unresolved redistribution conflicts | — | **1 (R-02 gecko figure, mis-credited)** | — |
