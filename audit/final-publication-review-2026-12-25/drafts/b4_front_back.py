from b4 import *
import html as H
G, I = '488232', '488231'; TAGS = []
sec = lambda s: tuple(int(x) for x in s.split('.'))
def tag(term, old, new): TAGS.append(dict(term=term, old=old, new=new))
# ---- guide key-term tables
GUIDE = {2: '597074', 3: '597086', 4: '597100', 5: '597107', 6: '597119', 7: '597132', 9: '597150', 10: '597164', 12: '597184', 13: '597198'}
KT = re.compile(r'<tr><td><strong>(?P<t>[^<]*(?:<(?!/strong)[^<]*)*)</strong><br /><span lang="es".*?<td><a href="/@go/page/\d+">(?P<s>[\d.]+)</a></td></tr>\n', re.S)
def recount(p, ids):
    s = src(p); n = len(KT.findall(s)); m = re.search(r'The (\d+) terms this chapter defines', s)
    if int(m[1]) != n: lib.ed(p, ids, m[0], f'The {n} terms this chapter defines', 'The count.', kind='link')
def gput(ch, row, ids, why, kind='link'):
    """Put a key-term row after the last row of the same or an earlier section."""
    p = GUIDE[ch]; s = src(p); r = sec(re.search(r'>([\d.]+)</a></td></tr>', row)[1]); last = [m for m in KT.finditer(s) if sec(m['s']) <= r]
    if last: a = last[-1][0]; lib.ed(p, ids, a, a + row, why, kind=kind)
    else: a = next(KT.finditer(s))[0]; lib.ed(p, ids, a, row + a, why, kind=kind)
def gmove(ch, term, pid, new, ids, to=None):
    p = GUIDE[ch]; m = next(m for m in KT.finditer(src(p)) if m['t'] == term); row = m[0]
    lib.ed(p, ids, row, '', f'Chapter Guide table: the row for "{term}" moves to Section {new}.', kind='link')
    gput(to or ch, re.sub(r'<a href="/@go/page/\d+">[\d.]+</a>', f'<a href="/@go/page/{pid}">{new}</a>', row), ids, 'The same row in its new place.'); recount(p, ids)
    if to: recount(GUIDE[to], ids)
for g, i, term, ch, old, new, pid, to in (('028', '029', 'phenol', 4, '4.1', '4.7', '597096', None), ('030', '031', 'thiol', 4, '4.1', '4.9', '597098', None), ('032', '033', 'ester', 6, '6.1', '6.5', '597113', None), ('036', '037', 'cycloalkane', 2, '2.2', '2.9', '597073', None), ('038', '039', 'acid hydrolysis', 7, '7.7', '6.8', '597116', 6), ('040', '041', 'weak acid', 6, '6.4', '4.10', '597099', 4)):
    a, b = 'back-a-F' + g, 'back-a-F' + i
    fx(a, f'The glossary now sends “{term}” to {new}, where it is taught. The Index, the Chapter Guide table and the page tag move with it.', kind='row'); fx(b, f'Index line for “{term}”.', kind='link'); tag(term, old, new); gmove(ch, term, pid, new, a, to)
gmove(9, 'lipid', '597144', '9.1', 'ch09-c-F014'); mark('ch09-c-F014', 'drafted')
gmove(13, 'FAD, FADH2', '597188', '13.1', 'ch13-d-F020'); mark('ch13-d-F020', 'drafted')
o = re.search(r'Hydrolysis of an ester or amide with water and an acid catalyst[^<]*', src(G))[0]
lib.ed(G, 'back-a-F038', o, 'Hydrolysis with water and acid: an ester gives a carboxylic acid and an alcohol (the acid is a catalyst); an amide gives a carboxylic acid and an ammonium salt (the acid is used up).', 'Same definition as the Chapter Guide.')
# ---- new glossary rows: term, Spanish, definition, page, section, chapter
NEW = [('elimination reaction', 'reacción de eliminación', 'A reaction in which one reactant loses a small molecule, such as water, and forms a double bond, as in the dehydration of an alcohol.', '597071', '2.7', 2),
 ('hydrolyzable lipid', 'lípido hidrolizable', 'A lipid with ester or amide bonds that water can break: waxes, triacylglycerols, glycerophospholipids and sphingolipids.', '597144', '9.1', 9),
 ('non-hydrolyzable lipid', 'lípido no hidrolizable', 'A lipid with no ester or amide bonds for water to break, such as the steroids and the fat-soluble vitamins.', '597144', '9.1', 9),
 ('thromboxanes', 'tromboxanos', 'Eicosanoids made in platelets that help blood clot.', '597144', '9.1', 9),
 ('leukotrienes', 'leucotrienos', 'Eicosanoids that narrow the airways and take part in asthma and allergy.', '597144', '9.1', 9),
 ('cephalin', 'cefalina', 'A glycerophospholipid with ethanolamine on its phosphate (phosphatidylethanolamine); common in cell membranes.', '597146', '9.3', 9),
 ('sphingomyelin', 'esfingomielina', 'A sphingolipid with phosphocholine on its head; a main part of the myelin sheath around nerves.', '597147', '9.4', 9),
 ('cerebroside', 'cerebrósido', 'A sphingolipid with one sugar (glucose or galactose) as its head; it has no phosphate. Common in brain and nerve membranes.', '597147', '9.4', 9),
 ('oligopeptide', 'oligopéptido', 'A short peptide. In this course it has 2–20 amino acids.', '597157', '10.4', 10),
 ('protein', 'proteína', 'A chain, or several chains, of amino acids folded into a specific shape. In this course a protein has more than 40 amino acids.', '597158', '10.5', 10),
 ('insertion mutation', 'mutación por inserción', 'A mutation that adds one or more bases to the DNA. It shifts the reading frame unless the number added is a multiple of three.', '597180', '12.7', 12),
 ('deletion mutation', 'mutación por deleción', 'A mutation that removes one or more bases from the DNA. It shifts the reading frame unless the number removed is a multiple of three.', '597180', '12.7', 12)]
key = lambda w: re.sub(r'[^a-z0-9]', '', re.sub(r'<[^>]+>', '', H.unescape(w)).lower())
WR = re.compile(r'<tr><td data-th="Word\(s\)">(.*?)</td>.*?</tr>\n', re.S)
mark('back-a-F006 ch09-c-F006', 'drafted')
for t, es, d, pid, sc, ch in NEW:
    ids = 'ch09-c-F006' if ch == 9 else 'back-a-F006'
    nxt = next(m[0] for m in WR.finditer(src(G)) if key(m[1].split(',')[0]) > key(t))
    row = f'<tr><td data-th="Word(s)">{t}</td><td data-th="Definition">{ent(d)}<br /><span lang="es"><em>Espa&ntilde;ol:</em> {ent(es)}</span></td><td data-th="Image">&nbsp;</td><td data-th="Caption">&nbsp;</td><td data-th="Link"><a href="/@go/page/{pid}">Section {sc}</a></td><td data-th="Source">CC BY 4.0; Daniel Kwasniewski</td></tr>\n'
    lib.ed(G, ids, nxt, row + nxt, f'New glossary entry: {t}. It also goes in the Index and the Chapter Guide table.', kind='row')
    L = [m for m in re.finditer(r'<li>([^<]+(?:<(?!/li)[^<]*)*), ([\d.]+)</li>\n', src(I)) if key(m[1])[:1] == key(t)[:1]]; af = [m for m in L if key(m[1]) < key(t)]
    a = (af[-1] if af else L[0])[0]; line = f'<li>{t}, {sc}</li>\n'; lib.ed(I, ids, a, a + line if af else line + a, 'Index line.', kind='link')
    gput(ch, f'<tr><td><strong>{t}</strong><br /><span lang="es" style="font-size:0.9em;"><em>Espa&ntilde;ol:</em> {ent(es)}</span></td><td>{ent(d)}</td><td><a href="/@go/page/{pid}">{sc}</a></td></tr>\n', ids, 'Chapter Guide row.'); tag(t, None, sc); recount(GUIDE[ch], ids)
# ---- other names (F011) and section numbers (F013)
AL = {'allosteric enzyme': 'This control is called allosteric regulation.', 'alpha helix': 'Also written α-helix.', 'alpha carbon': 'Also written α-carbon.', 'aminotransferase': 'Also called transaminase.', 'ammonium salt': 'Also called amine salt.', 'aromatic compound': 'Also called aromatic hydrocarbon when it has only C and H.', 'ATP': 'Short for adenosine triphosphate.', "Benedict's test": 'The blue solution is Benedict’s reagent.', 'beta oxidation': 'Also written β-oxidation.', 'beta-pleated sheet': 'Also written β-pleated sheet.', 'carbohydrate': 'Also called saccharide.', 'chemiosmotic model': 'The process is called chemiosmosis.', 'chiral carbon': 'Also called chiral center or stereocenter.', 'cis&ndash;trans isomers': 'Also called geometric isomers.', 'citric acid cycle': 'Also called the Krebs cycle or the tricarboxylic acid (TCA) cycle.', 'coenzyme Q': 'Also called ubiquinone.', 'constitutional isomers': 'Also called structural isomers.', 'deoxyribose': 'Also called 2-deoxyribose.', 'diffusion': 'Also called simple diffusion.', 'dipole&ndash;dipole attraction': 'Also called dipole–dipole interaction.', 'DNA': 'Short for deoxyribonucleic acid.', 'facilitated transport': 'Also called facilitated diffusion.', 'feedback inhibition': 'Also called feedback control.', 'haloalkane': 'Also called alkyl halide.', 'HDL': 'Short for high-density lipoprotein.', 'intermolecular forces': 'Short form: IMF.', 'ketoacidosis': 'In diabetes it is called diabetic ketoacidosis (DKA).', 'LDL': 'Short for low-density lipoprotein.', 'lecithin': 'Also called phosphatidylcholine.', 'lipogenesis': 'Also called fatty acid synthesis.', 'lipolysis': 'Also called fat mobilization.', 'London dispersion forces': 'Also called dispersion forces.', 'lone pair': 'Also called a nonbonding pair.', 'messenger RNA': 'Short form: mRNA.', 'mitochondrion': 'Plural: mitochondria.', 'phenylketonuria': 'Short form: PKU.', 'point mutation': 'Also called substitution mutation.', 'polymerase chain reaction': 'Short form: PCR.', 'polynuclear aromatic hydrocarbons': 'Short form: PAHs.', 'ribosomal RNA': 'Short form: rRNA.', 'RNA': 'Short for ribonucleic acid.', 'sickle cell disease': 'Its most common form is called sickle cell anemia.', 'side chain': 'Also called the R group.', 'skeletal structure': 'Also called line-angle structure or line structure.', 'sugar alcohol': 'Also called alditol.', 'transfer RNA': 'Short form: tRNA.', 'triacylglycerol': 'Also called triglyceride.', 'zymogen': 'Also called proenzyme.', 'polar covalent bond': 'The uneven sharing is called bond polarity.', 'polar molecule': 'This property is called molecular polarity.', 'rancidity': 'The first kind is oxidative rancidity and the second is hydrolytic rancidity.'}
for k in ('primary', 'secondary', 'tertiary'):
    for w in ('alcohol', 'amine', 'carbon'): AL[f'{k} {w}'] = f'Also written {dict(primary=1, secondary=2, tertiary=3)[k]}° {w}.'
used = set(); first = 1; mark('back-a-F011 back-a-F013', 'drafted')
for m in list(WR.finditer(src(G))):
    row, w = m[0], m[1].split(',')[0]; sc = re.search(r'>Section ([\d.]+)</a>', row)[1]; i = row.index('<br /><span lang="es"'); al = ' ' + ent(AL[w]) if w in AL else ''; used |= {w} & set(AL); d = row[:i].rstrip()
    if al and d[-1] not in '.)': d += '.'
    nr = d + al + f' (Section {sc})' + row[i:]
    lib.ed(G, 'back-a-F011, back-a-F013' if al else 'back-a-F013', row, nr, 'The definition now gives the other names, which readers never saw, and the section number.' if al else 'The section number now shows.', kind='text' if w in ('citric acid cycle', 'triacylglycerol', 'side chain') else 'link')
assert used == set(AL), set(AL) - used
n = len(WR.findall(src(G))); print('glossary rows', n)
lib.ed(G, 'back-a-F013', 'Each entry links to the section where the term is taught.', 'Each entry gives the section where the term is taught. Select a definition to open that section in a new tab.', 'Tells readers what the links do.')
lib.ed('598377', 'back-a-F013', '(329 terms,', f'({n} entries,', 'The count.', kind='link')
json.dump(TAGS, open(D + '/batch4_tags.json', 'w'), indent=1)
# ---- 14.2 foot line
s = src('597201'); o = re.search(r'<p style="font-size:0.9em;color:#555;">Written by Daniel Kwasniewski, Fresno City College, with text adapted from.*?</p>', s)[0]
ed('597201', 'back-b-F018', o, V['ch01-a-F028'].get('new') or F['ch01-a-F028']['new'], 'Most of this page is adapted text. This is the credit line the other adapted pages use.')
# ---- About This Book
P = '597270'
done('front-a-F007', 'Batch GV added a sentence that says when the scan was run and that pages changed after it.')
ed(P, 'front-a-F006', 'This book is built to meet the Web Content Accessibility Guidelines (WCAG) 2.1 at level AA.', 'This book aims to meet the Web Content Accessibility Guidelines (WCAG) 2.1 at level AA. The Accessibility Conformance Report lists the criteria it only partly meets.', 'The report rates six criteria "Partially supports".')
fx('front-a-F009', 'A legal statement, so the wording is careful.')
fx('front-a-F010', 'Adapted sections keep some exercises from their source books.')
fx('front-a-F011', 'The old caption wordings are mostly gone from the book.', new='and the figures covered by the credit line near the foot of the page (&ldquo;Captioned figures: Daniel Kwasniewski, CC BY 4.0, unless noted&rdquo;), which include the lecture-slide figures and the drawings made with the Bond Voyage! engine. A captioned figure from another source names its source and license in its caption.')
o = '<li>Nothing in this book implies that the authors of the source texts endorse this adaptation.</li>'
ed(P, 'front-a-F012', o, '<li><strong>Pictures without a caption, and figures redrawn from a source-book figure,</strong> carry the license of the page they are on (CC BY-NC-SA 4.0 on the 95 adapted pages).</li>\n' + o, 'The license for these pictures was not stated. This is the careful choice. The OER librarian may want to check it.', kind='text')
o = 'Development of this book was supported by the Fresno City College OER Award Program, funded by the State of California.'
ed(P, 'front-a-F013', o, o + ' The study games and the Try It code were built outside that award. The code is &copy; ItsDrDan, all rights reserved. The Try It questions are CC BY 4.0.', 'The award sentence. It says what the award paid for, in the way you decided.')
fx('front-a-F016', 'The front matter never said how the recordings are made.')
o = 'tell your instructor, or report it at '
ed(P, 'front-a-F020', o, 'tell your instructor, use the “Tell Dr. Dan” link near the foot of a section page (no account needed), or report it at ', 'A GitHub issue needs an account. This link does not.')
lib.ed(P, 'front-a-F020', '<li><strong>Anyone:</strong> open an issue at', '<li><strong>Anyone:</strong> use the “Tell Dr. Dan” link near the foot of a section page (no account needed), or open an issue at'.replace('“', '&ldquo;').replace('”', '&rdquo;'), 'Same change.')
lib.ed('598376', 'front-a-F020', 'tell your instructor or open an issue at', 'tell your instructor, use the &ldquo;Tell Dr. Dan&rdquo; link near the foot of a section page (no account needed), or open an issue at', 'Same change.')
hold('front-a-F017', 'The date and the version entry are set on the day the book is published.')
# ---- Accessibility report
P = '598376'
fx('front-a-F004', 'Same line as on About This Book.')
s = src(P); o = '<p>This report states how the book meets'; lib.ed(P, 'front-a-F004', o, '<p><strong>Report date:</strong> December 25, 2026. <strong>Book version:</strong> 1.4.</p>\n' + o, 'The report had no date and no version. Set the date again on the day you publish.')
ed(P, 'front-a-F003', 'Link text says where the link goes; there are no &ldquo;click here&rdquo; links or bare web addresses as link text.', 'Link text says where the link goes, and there are no &ldquo;click here&rdquo; links. A few links show a short web address, so that print readers can type it.', 'The front matter does show some web addresses.')
lib.ed(P, 'front-a-F003', 'data tables have header cells, and all but one (on How to Use This Book) have a caption.', 'data tables have header cells and a caption.', 'The last table gets its caption in this batch.')
lib.ed(P, 'front-a-F003', '<td>Supports</td><td>Every page reflows at 320 pixels wide, the width that matches 400% zoom, so text can be enlarged to 200% without loss of content.', '<td>Supports</td><td>Every page reflows at 320 pixels wide, the width that matches 400% zoom, so text can be enlarged to 200% without loss of content. This was checked by the page width, not by zooming each page.', 'Says how it was checked.') if '<td>Supports</td><td>Every page reflows at 320' in src(P) else print('1.4.4 markup differs')
lib.ed(P, 'front-a-F003', 'Everything in the book works with a single tap or click.', 'Everything in the book&rsquo;s own pages and Try It boxes works with a single tap or click. The Hands-on Labs were not tested for this.', 'Matches the Scope part of the report.')
s = src('598377'); i = s.index('<th scope="col">Exam chapters</th>'); a = s.rindex('<table', 0, i); o = s[a:i]
lib.ed('598377', 'front-a-F003', o, o.replace('<thead>', '<caption>Exam practice games by chapter</caption>\n<thead>'), 'The one table with no caption.', kind='row')
fx('front-a-F028', 'Same line as on About This Book.')
fx('front-a-F035', 'Covers the pages adapted from Malik.', new='are CC BY-NC-SA 4.0 and must stay NonCommercial-ShareAlike in any remix. In pages that adapt <em>Introduction to Organic and Biochemistry</em> (Malik), the source text is in the public domain and the new material is CC BY 4.0.')
o = '<canvas id="canvas">' if '<canvas id="canvas">' in src('488226') else re.search(r'<canvas[^>]*>', src('488226'))[0]
fx('front-a-F037', 'A permanent link still works if LibreTexts moves the book.', kind='row')
lib.ed('488226', 'front-a-F037', o, o[:-1] + ' role="img" aria-label="QR code for the online book">', 'Text for screen readers.', kind='link')
done('front-a-F029 cur-c-F032', 'Batch GV reworded this paragraph on the Alignment page. It now names soap making and urine analysis.')
# ---- Alignment page
P = '597272'; T = {}
for r in json.load(open(D + '/../work/inventory/register.json')):
    m = re.match(r'(\d+\.\d+): (.*)', r['title'])
    if m: T[m[1]] = (str(r['id']), m[2])
def row(label, col, add, rem=(), swap=()):
    s = src(P); m = re.search(r'<tr><td data-th="' + col + r'">' + re.escape(label) + r'.*?</td></tr>', s, re.S); assert m, label; o = m[0]; i = o.index('data-th="Sections"' if col == 'Course objective' else 'data-th="Book sections"'); links = re.findall(r'<a [^>]*>[\d.]+</a>', o[i:]); have = {re.search(r'>([\d.]+)<', x)[1]: x for x in links}
    for a in add: assert a not in have, (label, a); st = links[0]; t = re.search(r' (style="[^"]*")', st); have[a] = f'<a {t[1] + " " if t else ""}title="{H.escape(T[a][1])}" href="/@go/page/{T[a][0]}">{a}</a>'
    j = o.index(links[0], i); e = o.index(links[-1], i) + len(links[-1]); lib.ed(P, 'cur-c-F055', o, o[:j] + ', '.join(have[k] for k in sorted(have, key=sec)) + o[e:], 'Adds: ' + ', '.join(add) + '.', kind='row')
row('1. Perform', 'Course objective', ['12.1']); row('5. Organize', 'Course objective', ['13.4', '13.6', '15.5', '15.6', '15.8'])
row('13.1&ndash;13.2', 'Outline item', ['12.4']); row('14.3', 'Outline item', ['13.4']); row('14.4', 'Outline item', ['14.5']); row('14.6', 'Outline item', ['13.9'])
if '13.9' not in re.search(r'>14\.7</td>.*?</tr>', src(P), re.S)[0]: row('14.7', 'Outline item', ['13.9'])
row('15.1', 'Outline item', ['14.1', '14.2']); mark('cur-c-F055', 'drafted')
lib.ed(P, 'cur-c-F055', 'Course objective</th>', 'Course objective (lightly edited)</th>', 'The wording is close to the outline but not exact.')
lib.ed(P, 'cur-c-F053', 'the analysis of simulated urine for glucose, ketone bodies and protein (Sections', 'the analysis of simulated urine for glucose, ketone bodies, protein and the other strip readings, such as specific gravity and urobilinogen (Sections', 'Matches the new lines in the 13.9 box.')
o = 'and by the amylase work in Experiment 13 (Section 13.3).'
lib.ed(P, 'cur-c-F054', o, o + ' Sections <a style="text-decoration:underline" href="/@go/page/597211">15.1</a> and <a style="text-decoration:underline" href="/@go/page/597215">15.7</a> link the simulation for the digestion of fat and protein.', 'Points to the two new lab boxes.')
# ---- Source Attributions
P = '597271'
o = '<li><strong>Try It practice widgets and the study games</strong>'
ed(P, 'back-b-F020', o, '<li><strong>&ldquo;Listen to this section&rdquo; recordings</strong> were made by the author from the page text with a computer (text-to-speech) voice and are served from itsdrdan.github.io. Each recording has the same license as its page.</li>' + o, 'The list left out the recordings.', kind='text')
o = 'The question bank used by the widgets was written by the author.'
lib.ed(P, 'front-a-F013', o, 'The questions in the widgets were written by the author and are CC BY 4.0.', 'Matches the award sentence on About This Book.')
BA = 'LibreTexts; includes text by David W. Ball, John W. Hill and Rhonda J. Scott'
for t, a in (('7.8', BA), ('10.2', BA), ('15.5', BA), ('15.7', BA), ('7.9', 'LibreTexts; includes text from OpenStax, <em>Chemistry 2e</em>'), ('15.6', 'LibreTexts; includes text by Kevin Ahern, Indira Rajagopal and Taralyn Tan')):
    s = src(P); m = re.search(r'<tr><td[^>]*>' + re.escape(t) + r': .*?</tr>', s, re.S); r = m[0]; c = re.search(r'(<td[^>]*>)LibreTexts</td>', r); lib.ed(P, 'back-b-F008', r, r.replace(c[0], c[1] + a + '</td>'), 'Names the original authors, where we could trace them. 11.6, 15.1, 15.9 and 15.11 could not be traced.' if t == '7.8' else 'Same kind of change.', kind='text' if t == '7.8' else 'link')
mark('back-b-F008', 'drafted')
# ---- held
hold('back-b-F010', 'A question for the OER librarian: whether to name the three Saylor authors.')
hold('lead-global-F001 lead-global-F002 lead-global-F008', 'Done with the new PDFs, after the last batch is live.')
hold('lead-global-F013', 'A hand check of 13 links on release day. None is known to be broken.')
hold('lead-secondcheck-F001', 'The ADAPT export script. It goes with the ADAPT update, which waits for the last batch.')
hold('lead-global-F009', 'No change proposed. Short Try It sets work. The program shows how many questions there are.')
an = open(ROOT + '/anim.html', encoding='utf-8').read(); a2 = an.replace('<div id="stage">', '<main>\n<h1 class="vh">Animation</h1>\n<div id="stage">').replace('type="button">Pause</button></div>', 'type="button">Pause</button></div>\n</main>').replace('body{display:flex;flex-direction:column}', 'main{height:100%;display:flex;flex-direction:column}\n.vh{position:absolute;width:1px;height:1px;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}').replace('anim.js?v=2', 'anim.js?v=3')
js = open(ROOT + '/js/anim.js', encoding='utf-8').read(); j2 = js.replace("document.title = S.title;", "document.title = S.title; var h1 = document.querySelector('h1'); if (h1) h1.textContent = S.title;"); assert a2.count('main>') == 2 and j2 != js and '.vh{' in a2
FILES = {'anim.html': a2, 'js/anim.js': j2}
mark('lead-global-F010', 'drafted'); lib.EDITS.append(dict(batch=4, page='597146', id='lead-global-F010', title='Animation page (anim.html)', old='<p>No main area and no heading for screen readers.</p>', new='<p>A main area and a hidden heading for screen readers. It looks the same.</p>', count=1, why='The letters on drawn choices already read "Choice A", so they need no change.', kind='row', teach=False))
if __name__ == '__main__': print(len(OUT), 'done')
