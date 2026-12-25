#!/usr/bin/env python3
"""Write the eight Markdown reports and AUTHOR_DECISIONS.md from the ledgers. Run after rebuild.sh."""
import csv, json, re, os, collections
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = os.path.dirname(W)
rd = lambda n: list(csv.DictReader(open(f'{A}/{n}', encoding='utf-8-sig')))
L, Q, S = rd('MASTER_AUDIT_LOG.csv'), rd('ASSESSMENT_VERIFICATION.csv'), rd('SOURCE_VERIFICATION.csv')
reg = {r['id']: r for r in json.load(open(f'{W}/inventory/register.json'))}
cur = {x: json.load(open(f'{W}/curriculum/cur-{x}.json')) for x in 'abc'}
blurbs = json.load(open(f'{A}/corrections/page_summaries.json'))
man = json.load(open(f'{A}/corrections/manifest.json'))
C = collections.Counter
def st(x):
    s = x['Final status']
    if s.startswith('Fixed'): return 'fixed'
    if s.startswith('Merged'): return 'open' if 'author decision' in s else 'fixed'
    return 'open' if 'author decision' in s else 'rejected' if s.startswith('Closed') else 'note' if s.startswith('Recorded') else 'open'
for x in L: x['st'] = st(x)
sev = ['Critical', 'Major', 'Moderate', 'Minor']
def n(**k): return sum(all(x[a] == b for a, b in k.items()) for x in L)
def first(t, m=230):
    t = re.sub(r'\s+', ' ', t).strip(); i = re.search(r'(?<=[a-z0-9)”"\'])\. (?=[A-Z])', t[40:])
    t = t[:40 + i.start() + 1] if i else t
    return (t[:m].rsplit(' ', 1)[0] + ' …' if len(t) > m else t).replace('|', '/')
def table(h, rows): return '| ' + ' | '.join(h) + ' |\n|' + '---|' * len(h) + '\n' + '\n'.join('| ' + ' | '.join(str(c).replace('|', '/').replace('\n', ' ') for c in r) + ' |' for r in rows) + '\n'
def loc(x):
    p = x['Page id']; return f"{reg[p]['title']} ({p})" if p in reg else (x['Bank item'] or 'whole book')
def out(name, t): open(f'{A}/{name}', 'w', encoding='utf-8').write(t.strip() + '\n')
sevtab = table(['Severity', 'Found', 'Fixed in the batch', 'Open: your decision', 'Rejected by the second check', 'Minor notes, no change'],
  [[s, n(Severity=s)] + [n(Severity=s, st=k) for k in ('fixed', 'open', 'rejected', 'note')] for s in sev] + [['**All**', len(L)] + [n(st=k) for k in ('fixed', 'open', 'rejected', 'note')]])
def cat(c): return [x for x in L if x['Category'] in c]
def cattab(cs): return table(['Area', 'Found', 'Fixed', 'Open', 'Rejected', 'Notes'], [[c.title(), len(cat([c]))] + [sum(x['st'] == k for x in cat([c])) for k in ('fixed', 'open', 'rejected', 'note')] for c in cs])
def lst(cs, state, sv=('Critical', 'Major')): return '\n'.join(f"- **{x['ID']}** ({x['Severity']}, {loc(x)}): {first(x['Issue'], 260)}" for x in L if x['st'] == state and x['Severity'] in sv and (cs is None or x['Category'] in cs)) or '- None.'
v = C(x['Verdict'] for x in Q); aft = C(re.split(r'[(:]', x['After this audit'])[0].strip() for x in Q)
sc = C((x['Kind'], x['Status']) for x in S); links = sum(v for (k, _), v in sc.items() if k == 'outside link')
audio = sorted({x['Page id'] for x in L if x['Read-aloud needs re-recording']}, key=lambda p: [int(k) if k.isdigit() else 0 for k in re.split(r'[.:]', reg[p]['title'])[:2]])
audio = [p for p in audio if re.match(r'\d+\.\d+', reg[p]['title'])]
B = C(b['verdict'] for b in blurbs); npages, nbank = len(man['pages']), len(man['bank'])
pics = 0
for fn in os.listdir(f'{W}/coverage'):
    d = json.load(open(f'{W}/coverage/{fn}')); pics += sum(d.get(k) if isinstance(d.get(k), int) else len(d.get(k) or []) for k in ('images_viewed', 'cards_viewed'))
two = [x for x in L if x['Severity'] != 'Minor' and x['Second check'] == 'not second-checked']
cur2 = sum(x['ID'].startswith('cur-') for x in two); lead2 = len(two) - cur2
scores = [('Scientific accuracy', 20, 94, 'Every section, figure and answer was read against first principles. 3 Critical and all chemistry Major findings in page text are fixed. Two wrong source figures (7.5, 7.6) and some depth choices are open.'),
 ('Problem and answer verification', 15, 95, f"{len(Q):,} items solved or worked through. 1 wrong key and {v['partly correct'] + v['ambiguous']} partly correct or ambiguous items found; 96 of those 112 are fixed. The 22 left are open tasks, small wording points or your decisions."),
 ('Curriculum alignment and completeness', 10, 88, 'All lecture content in the approved outline is covered. Soap making and most of the urine lab exist only as simulations. Many objectives do not name skills that the book teaches and tests.'),
 ('Pedagogical quality', 10, 90, 'Clear steps, worked answers and per-choice feedback throughout. 13 of 268 objectives have no practice.'),
 ('Accessibility and UDL', 10, 78, 'Automated checks are clean after the batch, and widget drawings are now described. No screen reader or keyboard test by a person was done, and the public accessibility report describes an older book.'),
 ('Equity and inclusion', 10, 90, 'Respectful, local and varied contexts. A few framing choices are open. The review could not include students.'),
 ('Source quality and verification', 8, 77, f"{sc[('claim', 'sourced')]} claims have a source and {sc[('claim', 'unsourced')]} standard facts have none. {links - 20:,} of {links:,} outside links open."),
 ('OER licensing and attribution', 7, 74, 'Page licenses are clear. Text from OpenStax and CK-12 is not fully credited in a few sections, and the CK-12 license question is open.'),
 ('Editorial consistency', 5, 92, 'Glossary, Key Terms and sections now agree. Headings are in order on every changed page.'),
 ('Technical publication quality', 5, 86, 'Widgets, links and page code pass. The full PDF, the read-aloud and the copies in ADAPT and Final Boss must be updated after publishing.')]
total = sum(w * s for _, w, s, _ in scores) / 100
stamp = '*Audit date: December 25, 2026. Branch: `audit/2026-12-25-final-publication`. The correction batch (GU) was published to LibreTexts and GitHub on December 25, 2026, with the author\'s approval.*'

out('FINAL_PUBLICATION_REPORT.md', f"""# Final Publication Report: CHEM 3B OER Textbook

{stamp}

## Decision

**Conditionally ready.** The book is complete and strong. The correction batch is live. The items under "Must be settled by a person" remain before you call it final.

- **Before the batch:** the book did not pass the gate "no incorrect answer keys". Problem 3.59 (c) and (d) taught something wrong, Problems 3.70 (c) and 6.65 (e) had key errors, and one Try It question on fat digestion (fb-3B-0853) had a wrong statement in its question.
- **Live book now:** no known wrong answer key and no known Critical science error remains. Four gates still need a person: licensing, accessibility testing, the lab coverage decision, and two source figures.

Quality score with the batch published: **{total:.0f} out of 100**. This is an internal measure, not a certification. No law or standard is certified here.

## What was reviewed

- All 201 pages: 15 chapters, front matter and back matter, read from the stored page source.
- All 1,249 Try It questions, each solved before the key was read.
- {len(Q):,} assessment entries in all, {sc[('claim', 'sourced')] + sc[('claim', 'unsourced')] + sc[('claim', 'doubtful')]:,} claims, {sc[('credit', 'credit complete')] + sc[('credit', 'credit incomplete')]} figure and photo credits, and {links:,} outside links.
- All {pics:,} pictures and question cards, each viewed.
- Every Critical, Major and Moderate finding from the page and question review was read again by a second, separate reviewer. The exceptions are the {cur2} curriculum findings and {lead2} findings the lead reviewer added.
- Reviewers and second reviewers were AI. No human expert took part.

## Findings

{sevtab}
"Fixed" means the correction is made and checked in the files of this branch: {npages} pages and {nbank} question files. All of it is live. Every page was read back after saving. 184 matched exactly, and 2.9 differs only in section wrappers that LibreTexts added.

## Major strengths

- The chemistry is reliable. {v['correct']:,} of {len(Q):,} answers matched, and no wrong key was found in the 1,249 bank questions.
- Every practice problem has a worked answer, and every bank question explains why each wrong choice is wrong.
- The Valley Connection boxes and health examples are specific and cited.
- The book covers the whole lecture outline and has no paywall.

## Critical findings (all fixed in the batch)

{lst(None, 'fixed', ('Critical',))}

## Major findings fixed in the batch

{lst(None, 'fixed', ('Major',))}

## Major findings still open

{lst(None, 'open', ('Major',))}

## Please look at this one yourself

**Problem 6.65 (e).** The key called 2-methylbutanoic and 3-methylbutanoic acid skeletal isomers. They have the same skeleton, so the batch changes the pair to 2-hydroxybutanoic and 3-hydroxybutanoic acid, keyed Positional. This changes your question, not only the answer.

## Must be settled by a person

| Who | What |
|---|---|
| You and the OER librarian | Credit for OpenStax text in 1.3 and 1.8, the CK-12 text in 7.10, and which OpenStax license applies |
| Accessibility specialist | Listening test with a screen reader, keyboard test of the games, and an updated accessibility report |
| You and the department | Whether soap making and urine analysis as simulations meet the outline |
| You | Two figures to redraw (7.5.1 and 7.6.1) and the rest of `AUTHOR_DECISIONS.md` |
| A chemistry colleague | A fresh human read. This audit was done by AI |

## Limits of this audit

- Videos were not watched and the recordings were not listened to. YouTube confirms that the videos exist.
- The study games and virtual labs were not played. Only their links were checked.
- The live ADAPT assignments and Final Boss were not opened.
- No screen reader was used, and no student took part.
- {n(st='note')} Minor notes that propose no change did not get a second check.
- The live accessibility scan reached 163 of 201 pages. LibreTexts then refused the scanner. All 201 pages were scanned from their stored source.
- The full PDF and the 17 chapter PDFs were not rebuilt. The chapter PDFs on GitHub date from December 11.

## Scores

{table(['Category', 'Weight', 'Score', 'Evidence and limits'], [[a, f'{w}%', s, e] for a, w, s, e in scores] + [['**Weighted total**', '100%', f'**{total:.1f}**', 'With the batch published']])}
## Recommended order

1. Done: the batch was approved and published. The page saves, the question bank and the widget fixes are live.
2. Settle the licensing questions with the librarian.
3. Test with a screen reader and update the accessibility report.
4. Record the changed sections again and rebuild the PDFs.
5. Then call it the final edition.
""")

out('SCIENTIFIC_ACCURACY_REPORT.md', f"""# Scientific Accuracy Report

{stamp}

## Result

The chemistry and biochemistry are sound at the level of the course. All 3 Critical findings came from one problem (3.59, benzocaine and bromine). With the batch applied, no known Critical science error remains.

{cattab(['SCIENCE', 'ASSESSMENT', 'FIGURE'])}
## How it was checked

- Each section was read line by line against first principles, and numbers were recalculated.
- Structures, formulas and names were compared with each other and with their alt text. Some were checked with chemistry software (RDKit).
- Each problem was solved before its key was opened.
- A second reviewer worked every Moderate or higher finding on pages and questions again. {n(st='rejected')} findings were rejected at that step.
- Your conventions in `tools/CONVENTIONS.md` were kept.

## Critical and Major corrections

{lst(['SCIENCE', 'ASSESSMENT', 'FIGURE'], 'fixed')}

## Moderate science corrections

{lst(['SCIENCE', 'FIGURE'], 'fixed', ('Moderate',))}

## Open, needs you or a subject expert

{lst(['SCIENCE', 'FIGURE', 'ASSESSMENT'], 'open', ('Critical', 'Major', 'Moderate'))}
""")

lic = ['LICENSE', 'SOURCE']
out('OER_LICENSING_REPORT.md', f"""# OER and Licensing Report

{stamp}

*This is not legal advice. The open questions belong to you and the OER librarian.*

## Result

The book is free and openly licensed, and each adapted page carries its own license note. It is **not yet clear of licensing questions**, because a few sections reuse text whose source is not fully credited.

{cattab(['LICENSE'])}
- Figure and photo credits checked: {sc[('credit', 'credit complete')] + sc[('credit', 'credit incomplete')]}. Complete: {sc[('credit', 'credit complete')]}. Incomplete before the batch: {sc[('credit', 'credit incomplete')]}.
- The batch corrects wrong credits on figures and notes that said "reproduced unchanged" when the text had been edited.

## Open questions, most important first

1. **CK-12 text in 7.10.** Most of the adapted text comes from CK-12. The LibreTexts copy labels it with the CK-12 license, which is not a Creative Commons license. Either rewrite the short passage or confirm the license.
2. **OpenStax text in 1.3 and 1.8.** Parts of these sections match OpenStax Chemistry 2e word for word. The page notes are corrected where the source was certain. The full list on the source page (597271) needs your wording.
3. **Which OpenStax license.** OpenStax now shows CC BY-NC-SA 4.0 for Chemistry 2e and Biology 2e. It announced the change on April 22, 2026. Text copied while the book was CC BY can stay CC BY. Your own source log has to show when each part was copied.
4. **Mixed licenses.** Pages adapted from CC BY-NC-SA sources must stay CC BY-NC-SA. They cannot become CC BY. The pages already say this.
5. **Widgets and games are "all rights reserved".** The book had a state-funded award. Ask whether the award requires CC BY for new work.
6. **Small inline pictures.** About 1,160 have no caption, so a reader cannot tell their license.

## Major findings

Fixed:

{lst(['LICENSE'], 'fixed')}

Open:

{lst(['LICENSE'], 'open')}

## Moderate findings still open

{lst(['LICENSE'], 'open', ('Moderate',))}

## Compatibility rules used

| Rule | Type |
|---|---|
| CC BY-NC-SA material can only be adapted under CC BY-NC-SA | Binding license term |
| CC BY-NC-SA 3.0 material may be adapted under 4.0 | Binding license term |
| Title, author, source and license in each credit | Recommended form. Giving credit is binding |
| "Public Domain" on the Malik book | Label read on LibreTexts. Its legal basis is not shown there |

Sources and dates read are in `work/STANDARDS_RESEARCH.md`, section 6.
""")

ax = json.load(open(f'{W}/merged/axe_before_after.json')); bf, af = C(), C()
for x in ax.values(): bf.update(x['before']); af.update(x['after'])
out('ACCESSIBILITY_REPORT.md', f"""# Accessibility Report

{stamp}

## Result

Automated checks are clean on every page in the batch. **This is not a claim that the book meets WCAG 2.1 AA.** Automated tools find only part of the problems, and no person tested the book with a screen reader.

{cattab(['ACCESSIBILITY', 'ALT'])}
## The rule that applies

The federal ADA Title II web rule asks public colleges for WCAG 2.1 AA. The large-entity date is April 26, 2027. Before that date, general ADA duties and California Education Code 66406.9 already apply. Which date fits the district is for its counsel. See `work/STANDARDS_RESEARCH.md`, section 5.

## Automated testing done

| Test | Coverage | Result |
|---|---|---|
| axe-core on page source, before and after the batch | {len(ax)} changed pages | Before: {bf['heading-order']} heading-order, {bf['aria-allowed-role']} role and {bf['empty-table-header']} empty header issues. After: {sum(af.values())} |
| axe-core on page source | 201 pages, before the batch | The same three kinds of issue, plus 24 pages with link contrast flags. Those came from the scan's own stand-in link color |
| axe-core on live pages | 163 of 201 pages | No contrast failures. One extra issue comes from the LibreTexts glossary tool, not your pages. LibreTexts then refused the scanner, so 38 pages were not scanned live. Only these totals were kept |
| Try It widget and practice page | 8 pages at 2 screen widths | Run before the batch |
| Spoken descriptions of question drawings | 541 drawings, 58 letter tags | Every tag and figure is described. No description gives away the key by its words |
| Changed questions in the real widget at phone width | 125 questions | All answer correctly, none overflow |

The color contrast test was left out of the before and after run, because that run does not load the site's styles.

## Manual testing done

- Alt text of every figure was read next to the figure.
- Link contrast was measured on the live site, where the real color is used. It is 4.84 to 1 and passes.

## WCAG criteria looked at

1.1.1 text alternatives, 1.3.1 structure, 1.3.2 order, 1.4.1 color, 1.4.3 contrast, 1.4.10 reflow (widgets only), 2.4.4 link purpose, 2.4.6 headings, 3.1.1 language, 4.1.2 name, role and value.

## Corrected in the batch

- Alt text that gave away an answer, on question pictures in Chapters 1, 3, 5, 8 and 11.
- Heading order on {len(man['book_wide_passes']['headings'])} pages.
- **Try It drawings.** Screen-reader users could not answer questions about lettered atoms, graphs, flow charts, cycles or enzyme cartoons. All of these are now described in words.
- The label "Carbamoyl phosphate" was cut off in the urea cycle, and arrows on the left side of cycles pointed the wrong way.

Major items corrected:

{lst(['ACCESSIBILITY', 'ALT'], 'fixed')}

## Remaining barriers

{lst(['ACCESSIBILITY', 'ALT'], 'open', ('Critical', 'Major', 'Moderate'))}

## Needs a qualified person

1. Listen to a full section, a table, an equation and a Try It set with VoiceOver and NVDA.
2. Check that the new drawing descriptions are clear and not too long. Some large molecules take a while to hear.
3. Play each study game with only the keyboard.
4. Check caption accuracy. Four videos have only automatic captions.
5. Test the read-aloud player, then correct the accessibility report. It still says the book has no audio.
6. Check the tagged PDF after it is rebuilt.
""")

eq = [x for x in cat(['EQUITY', 'PEDAGOGY'])]
out('EQUITY_PEDAGOGY_REPORT.md', f"""# Equity and Pedagogy Report

{stamp}

## Result

The book teaches clearly and respects its readers. Rigor is kept while help is always close by. Most findings are small.

{cattab(['EQUITY', 'PEDAGOGY'])}
## Strengths

- Short sections, stated goals, worked examples, then practice with full answers.
- Each bank question has a hint, a reason for the right answer and a reason for each wrong one.
- Contexts come from the San Joaquin Valley and from nursing and allied health.
- Spanish terms in the glossary and a read-aloud on all 125 sections.
- No cost to students, and pages work on phones.

## Learning goals and practice

- 268 objectives in 125 sections. 247 are fully taught, 21 partly. 193 are fully practiced, 62 partly and 13 not at all.
- 22 objectives use a verb that cannot be measured, such as "understand".
- 110 sections teach something useful that no objective names.
- Thinking level of all assessment entries: {', '.join(f'{k} {c:,}' for k, c in C(x['Thinking level'] for x in Q).most_common(6) if k)}. There is enough recall and application. "Evaluate" and "create" are rare.

Objectives with no practice: 1.8, 3.8, 4.8, 5.2, 6.9, 7.3, 7.9, 9.4, 10.5 (two), 10.10, 13.1 and 14.2.

## Equity findings

{lst(['EQUITY'], 'fixed', sev)}

Open:

{lst(['EQUITY'], 'open', sev)}

## Pedagogy: Major and Moderate

Fixed:

{lst(['PEDAGOGY'], 'fixed', ('Major', 'Moderate'))}

Open:

{lst(['PEDAGOGY'], 'open', ('Major', 'Moderate'))}

## Limits

The IDEA review used the ASCCC OERI framework (March 2025). Framework use is required for OERI-funded work and recommended otherwise. No students or community members were asked.
""")

rows = {x: cur[x]['cor_rows'] for x in 'abc'}
name = {'a': 'Chapters 1 to 5', 'b': 'Chapters 6 to 10', 'c': 'Chapters 11 to 15'}
errs = [e for x in 'abc' for e in cur[x]['alignment_page_errors']]
secs = [s for x in 'abc' for s in cur[x]['sections']]
lab = [r for r in cur['c']['lab_content_coverage'] if r['coverage'] != 'full']
out('CURRICULUM_ALIGNMENT.md', f"""# Curriculum Alignment Matrix

{stamp}

**Authority:** the approved Course Outline of Record for CHEM 3B (12851, Spring 2027), saved in `work/COR_CHEM3B_12851_SP2027.txt`.

## Result

- **Lecture content: complete.** Every lecture topic in the outline is taught in the book.
- **Thin spots:** ranking by melting point (5.2, 6.3 and 7.2), phenyl as a group name (3.8), and the outline's term "nucleophilic acyl substitution" (7.6). The book describes that reaction without the term, which follows your no-mechanism rule.
- **Lab content:** {sum(r['coverage'] == 'full' for r in cur['c']['lab_content_coverage'])} of {len(cur['c']['lab_content_coverage'])} lab lines are fully named in the book, {sum(r['coverage'] == 'partial' for r in cur['c']['lab_content_coverage'])} partly, {sum(r['coverage'] == 'none' for r in cur['c']['lab_content_coverage'])} not at all. Only keyword checks were made in the lab manual.
- **Section depth:** {', '.join(f'{c} {k}' for k, c in C(s['depth'] for s in secs).most_common())}.
- **C-ID:** Fresno City College CHEM 3B is already listed as approved for C-ID CHEM 102.

## Decision for you and the department

The outline lists soap making and urine analysis as labs. The book offers both as simulations. The alignment page (597272) says only urine analysis is missing from the manual. Soap making is missing too.

### Lab lines not fully covered

{table(['Outline line', 'Coverage', 'Gap'], [[r['cor_lab_item'], r['coverage'], first(r['gap'], 300)] for r in lab])}
## Errors on the book's own alignment page (597272)

These are for you to correct, because the page speaks for the department.

{table(['Row', 'Problem'], [[first(e['row'], 160), first(e['problem'], 300)] for e in errs])}
## Matrix

Objectives and outcomes appear in each part, so "none" in one part means that other chapters cover it. Objectives 5 and 6 are taught in Chapters 11 to 15.
""" + ''.join(f"\n### {name[x]}\n\n" + table(['Outline item', 'Sections', 'Coverage', 'Examples, practice and assessment', 'Gap'], [[r['cor_item'], ', '.join(r['sections']), r['coverage'], r['assessed_where'], r['gap']] for r in rows[x]]) for x in 'abc')
 + "\n## Sections and objectives\n\n" + table(['Section', 'Objectives', 'Practiced', 'Depth', 'Taught but not named in an objective'], [[f"{s['section']} {s['title']}", ' / '.join(o['text'] for o in s['objectives']), C(o['practiced'] for o in s['objectives']) and ', '.join(f'{c} {k}' for k, c in C(o['practiced'] for o in s['objectives']).items()), s['depth'], first('; '.join(s['taught_but_no_objective']) if isinstance(s['taught_but_no_objective'], list) and all(isinstance(t, str) for t in s['taught_but_no_objective']) else json.dumps(s['taught_but_no_objective'], ensure_ascii=False) if s['taught_but_no_objective'] else '', 260)] for s in secs])
 + "\n## All curriculum findings\n\n" + '\n'.join(f"- **{x['ID']}** ({x['Severity']}, {x['Section'] or 'whole book'}): {first(x['Issue'], 260)} *{x['st']}*" for x in L if x['Category'] == 'CURRICULUM') + '\n')

ch = lambda x: x['Chapter']; order = sorted({ch(x) for x in L}, key=lambda c: (c == 'whole book', c == 'question bank', not c.startswith('ch') and c != 'front', c != 'front', c))
clog = ''
for c in order:
    f = [x for x in L if ch(x) == c and x['st'] == 'fixed']
    if not f: continue
    big = [x for x in f if x['Severity'] != 'Minor']; small = C(x['Category'].lower() for x in f if x['Severity'] == 'Minor')
    clog += f"\n### {c.replace('ch0', 'Chapter ').replace('ch', 'Chapter ').replace('front', 'Front matter').replace('back', 'Back matter')} ({len(f)} fixes)\n\n" + '\n'.join(f"- {x['Severity']}, {x['Section'] or x['Bank item'] or 'whole book'}: {first(x['Issue'], 200)} ({x['ID']})" for x in big) + ('\n' if big else '') + (f"- Minor: {', '.join(f'{k} {v}' for k, v in small.most_common())}.\n" if small else '')
out('FINAL_CHANGELOG.md', f"""# Final Change Log

{stamp}

Every line describes the problem that was corrected. The new wording is in the "Actual correction" column of `MASTER_AUDIT_LOG.csv` and in `corrections/`.

## Where the changes are

| Part | Files |
|---|---|
| Page text | {npages} pages in `corrections/pages/`. Saved to LibreTexts on December 25, 2026. Fingerprints are in `tools/release_2026-12-25e.json` |
| Question bank | {nbank} files in `bank/`, 125 questions |
| Widget | `js/fbx.js` (spoken descriptions, cycle labels) and `js/engine.js` (combustion no longer offers "Oxidation" as a wrong choice) |
| Figure | `figures/batchFL/met-ser-asp.svg` (aspartate side chain) |
| Repository text | `LICENSE.md`, `README.md`, `figures/CREDITS.md`, `sections/reactions/roadmap_table.html` (7 missing reactions) |
| New check | `tools/check-fbx-a11y-stem.js` |
| Page summaries | {B['partly wrong'] + B['wrong'] + B['empty']} of 170 need new text. Drafts are in `corrections/page_summaries.json` |

`pages/live/` was first brought up to date with the public site (31 stale copies), in commit fece02b.

## By chapter
{clog}
## Work after publishing

1. Done: pages saved on LibreTexts and `pages/live/` synced.
2. Replace the page summaries.
3. Copy the changed questions to ADAPT and Final Boss. Copy the `js/fbx.js` changes to the inline copies in the carbohydrates, aminoacids, functionalgroups and organicreactions games.
4. Rebuild the full PDF and the 17 chapter PDFs, and update the version number and page count.
5. Record these {len(audio)} sections again: {', '.join(re.match(r'[0-9.]+', reg[p]['title']).group(0) for p in audio)}.

## Scripts that can undo a fix

Do not run these before their own data is updated: `tools/glossary_terms.py`, `tools/glossary_es.py`, `tools/bank_sec_tags_2026-11-13.json` and `tools/answerkey.js` (line 51). `answerkey.js` also doubles answers if it is run on a live page.
""")

gate = [('No known Critical science errors', 'Fails', 'Pass', 'Problem 3.59'), ('No incorrect examples or keys', 'Fails', 'Pass', '3.59, 3.70, 6.65 and one pancreatic lipase item'),
 ('No required content missing', 'Decision', 'Decision', 'Lecture complete. Soap and urine labs are simulations'), ('No material licensing concerns', 'Open', 'Open', 'CK-12 text in 7.10, OpenStax text credit'),
 ('No fabricated or misused sources', 'Fails', 'Pass', 'One citation in 9.2 did not support its sentence. Fixed. None was fabricated, but not every cited page was read in full'),
 ('No critical accessibility barriers', 'Fails', 'Not proven', 'Known barriers in question drawings are fixed. No listening test was done'), ('Essential functions work', 'Pass', 'Pass', 'Try It widget and links. Games and labs were not played'),
 ('Nothing required behind a paywall', 'Pass', 'Pass', 'None found'), ('No unreviewed chapters or problem sets', 'Pass', 'Pass', 'All 201 pages and 1,249 questions'),
 ('No material contradictions between chapters', 'Open', 'Mostly', 'Glossary and Key Terms agree. Ether angle, aspartic acid pI and vitamin K as a coenzyme await your choice'),
 ('No unverified compliance claims', 'Open', 'Open', 'The accessibility statement and report, and the zero-textbook-cost sentence, claim more than was tested')]
out('PUBLICATION_CHECKLIST.md', f"""# Publication Checklist

{stamp}

## Publication gates

{table(['Gate', 'Before the batch', 'Live book now', 'Why'], gate)}
## Done

- [x] All 201 pages and 1,249 questions reviewed
- [x] Every Moderate or higher page and question finding checked a second time
- [x] {n(st='fixed'):,} findings fixed and live
- [x] {npages} corrected pages pass the structure check, with no failures
- [x] 125 changed questions answer correctly in the live widget
- [x] Correction batch approved by the author and published
- [x] Print answer keys match the tap-to-open answers
- [x] Glossary matches Key Terms

## Blockers, before calling it final

- [ ] **You:** check the new Problem 6.65 (e)
- [ ] **You and the librarian:** settle the CK-12 text in 7.10 and the OpenStax credits
- [ ] **You:** replace Figures 7.5.1 and 7.6.1
- [ ] **You:** save the new page summaries. {B['wrong']} are wrong and {B['partly wrong']} partly wrong today
- [ ] **You:** correct the accessibility statement and report (597270, 598376)

## Needs another person

- [ ] Accessibility specialist: screen reader, keyboard, captions and PDF
- [ ] Department or curriculum committee: soap and urine labs
- [ ] District counsel: which ADA date applies, if it matters to you
- [ ] Chemistry colleague: a human read of the book

## After publishing

- [x] Sync page copies in the repository
- [ ] Update ADAPT, Final Boss and the four inline widget copies
- [ ] Record {len(audio)} sections again
- [ ] Rebuild the full PDF and chapter PDFs
- [ ] Open the 20 links a machine could not confirm (filter `SOURCE_VERIFICATION.csv` by "open by hand")
""")

op = [x for x in L if x['st'] == 'open']
out('AUTHOR_DECISIONS.md', f"""# Decisions for Dr. Dan

{stamp}

{len(op)} findings need your judgment. They were not changed. The {sum(x['Severity'] in ('Major', 'Moderate') for x in op)} Major and Moderate ones are listed here by chapter. The {sum(x['Severity'] == 'Minor' for x in op)} Minor ones are in `MASTER_AUDIT_LOG.csv` (filter "Open: author decision"). Suggested wording is in the "Proposed fix" column.

## Decide these first

1. **CK-12 text in 7.10** and **OpenStax credits** (back-b-F004, back-b-F001, ch01-d-F001).
2. **Figure 7.5.1**: the hydrogen bond is drawn from oxygen to oxygen, with no hydrogen. **Figure 7.6.1**: the equation leaves out water.
3. **Page summaries**: approve the drafts in `corrections/page_summaries.json`. The ones for 14.1 and 15.1 are wrong on the live site.
4. **Accessibility statement and report** (front-a-F001, F002, F005).
5. **Soap and urine labs** (cur-b-F001).
6. **One value for each**: ether oxygen angle (105° or 109°), aspartic acid pI (3.0 or 2.8), and whether vitamin K is listed as a coenzyme.
7. **Learning objectives**: name the skills you already teach and test, such as Markovnikov's rule.
""" + ''.join(f"\n## {c.replace('ch0', 'Chapter ').replace('ch', 'Chapter ').replace('front', 'Front matter').replace('back', 'Back matter').replace('question bank', 'Question bank')}\n\n" + '\n'.join(f"- **{x['ID']}** ({x['Severity']}, {x['Section'] or x['Bank item'] or 'whole book'}): {first(x['Issue'], 240)}" for x in op if ch(x) == c and x['Severity'] in ('Major', 'Moderate')) + '\n' for c in order if any(ch(x) == c and x['Severity'] in ('Major', 'Moderate') for x in op)))
print('score', round(total, 1), '| open', len(op), C(x['Severity'] for x in op), '| fixed', n(st='fixed'), '| audio', len(audio), '| verdicts', v, aft)
