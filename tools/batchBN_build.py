"""Batch BN (2026-12-11): the author's decisions on the five open S3 items.
- CH-A-018 again: Figure 4.2.2 says just "Phenol" (author: use phenol, not carbolic acid). figures/Slide9-phenol-only.png.
- CH-A-006: every structure typeset as stacked TeX gets a text alternative: <span role="img" aria-label="..."> around the formula.
  The review named 1.7 only; the same construction is in 597104, 597118, 597188 and 597202.
- CH-C-025 (15.4): the heading that repeated the Example 2 title is removed.
- CH-C-034: on the 59 pages that already say "This page is licensed CC BY-NC-SA 4.0", the clause "; the adapted text keeps its
  source license" is cut. The sentence before it (original material is CC BY 4.0) stays: on some pages it is the only CC BY notice
  for the Lecture Connection. The 9 Malik (public domain) pages are unchanged.
- No change: CH-A-009 (1.6 tip kept), CH-A-010 (example numbering; adapted examples show as "Example 7.1.1").
New figure goes to Pages (main) before the pages are saved. Run from the repo root: python3 tools/batchBN_build.py"""
import glob, hashlib, html, json, os, re
from PIL import Image, ImageDraw
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
im = Image.open('figures/Slide9.png').convert('RGB')
name = im.crop((24, 119, 130, 133)); d = ImageDraw.Draw(im); d.rectangle((24, 118, 130, 153), fill='white')
im.paste(name, (24, 135)); im.save('figures/Slide9-phenol-only.png', optimize=True)

E = {}; P = {}
def rd(p): return P.setdefault(p, open('pages/live/%s.html' % p, encoding='utf-8').read())
new = {}
def e(p, old, nw, note):
    t = new.get(p, rd(p)); assert t.count(old) == 1, (p, note, t.count(old))
    new[p] = t.replace(old, nw); E.setdefault(p, []).append({'old': old, 'new': nw, 'count': 1, 'note': 'BN ' + note})

e('597091', 'textbook/figures/Slide9-phenol.png', 'textbook/figures/Slide9-phenol-only.png', 'CH-A-018 figure')
e('597091', 'phenol (carbolic acid), a benzene ring', 'phenol, a benzene ring', 'CH-A-018 alt')
e('597209', '<h3 class="editable">Fats versus carbs, carbon for carbon</h3>\n', '', 'CH-C-025')
C = '; the adapted text keeps its source license.'
for f in sorted(glob.glob('pages/live/*.html')):
    p = f[11:17]; t = rd(p)
    if C in t and re.search(r'licensed (?:under )?(?:<[^>]*>)*CC BY-NC-SA 4.0', t): e(p, C, '.', 'CH-C-034')

H3 = 'also bonded to three H atoms'
ethane = 'Lewis structure of ethane: two carbons joined by a single bond, each ' + H3 + '.'
methanol = 'Lewis structure of methanol: a carbon bonded to three H atoms and to an O; the O is also bonded to one H.'
ethanamine = 'Lewis structure of ethanamine: a chain C–C–N. The first carbon has three H atoms, the second carbon has two, and the N has two.'
clprop = 'Lewis structure of 2-chloropropane: a chain of three carbons. Each end carbon has three H atoms; the middle carbon has one H and one Cl.'
isob = 'Lewis structure of isobutane (2-methylpropane): a chain of three carbons with a fourth carbon attached to the middle one. The middle carbon has one H; the other three carbons have three H atoms each.'
acetone = 'Lewis structure of acetone: a chain of three carbons. The middle carbon has a double bond to O and no H; each end carbon has three H atoms.'
isoc = 'Condensed formula of isobutane: CH3–CH–CH3 in a row, with a third CH3 drawn above the middle carbon and bonded to it.'
CO = 'the C has a double bond to an O drawn above it'
L = {'597060': [ethane,
  'Lewis structure of formaldehyde: a carbon bonded to two H atoms and double bonded to an O; the O has two lone pairs.',
  'Lewis structure of methanol with lone pairs shown: a carbon bonded to three H atoms and to an O; the O is also bonded to one H and has two lone pairs.',
  'Lewis structure of methanol without the lone pairs: a carbon bonded to three H atoms and to an O; the O is also bonded to one H.',
  ethane, methanol, ethanamine, clprop, isob,
  'Lewis structure of ethene: two carbons joined by a double bond, each also bonded to two H atoms.',
  'Lewis structure of propane: a chain of three carbons joined by single bonds. Each end carbon has three H atoms; the middle carbon has two.',
  isob, isoc,
  'Lewis structure of hept-2-ene: a chain of seven carbons with a double bond between carbons 2 and 3. From carbon 1 to carbon 7, the carbons have 3, 1, 1, 2, 2, 2 and 3 H atoms.',
  'Lewis structure of propene: a chain of three carbons with a double bond between carbons 1 and 2. From carbon 1 to carbon 3, the carbons have 2, 1 and 3 H atoms.',
  'Lewis structure of propyne: a chain of three carbons with a triple bond between carbons 1 and 2. From carbon 1 to carbon 3, the carbons have 1, 0 and 3 H atoms.',
  'Lewis structure of pent-2-yne: a chain of five carbons with a triple bond between carbons 2 and 3. From carbon 1 to carbon 5, the carbons have 3, 0, 0, 2 and 3 H atoms.',
  'Lewis structure of non-3-yne: a chain of nine carbons with a triple bond between carbons 3 and 4. From carbon 1 to carbon 9, the carbons have 3, 2, 0, 0, 2, 2, 2, 2 and 3 H atoms.',
  clprop, ethanamine,
  'Lewis structure of diethyl ether: an O in the middle, bonded to two ethyl groups. In each ethyl group, the carbon next to the O has two H atoms and the end carbon has three.',
  acetone,
  'Condensed formula of acetone: CH3, C, CH3 in a row, with an O drawn above the middle carbon and double bonded to it.',
  methanol, acetone, isoc],
 '597104': ['Carbonyl group, R–C–R prime, where ' + CO + '. The C is marked delta plus and the O is marked delta minus.'],
 '597118': ['Carboxylic acid, R–C–OH, where ' + CO + '.',
  'Carboxylate ion, R–C–O minus, where ' + CO + '.',
  'Amino acid, un-ionized form: R–CH–C–OH. An NH2 group is attached to the CH, and the next C has a double bond to an O drawn above it.',
  'Amino acid, zwitterion form: R–CH–C–O minus. An NH3 plus group is attached to the CH, and the next C has a double bond to an O drawn above it.',
  'Phosphodiester, un-ionized form: RO–P–OH. The P also has a double bond to an O drawn above it and a single bond to an OR drawn below it.',
  'Phosphodiester, ionized form: RO–P–O minus. The P also has a double bond to an O drawn above it and a single bond to an OR drawn below it.'],
 '597188': ['Reversible reaction catalyzed by lactate dehydrogenase: pyruvate, CH3–C(=O)–C(=O)–O minus, plus NADH plus H plus gives lactate, CH3–CH(OH)–C(=O)–O minus, plus NAD plus.',
  'Hydration of an alkene: CH3CH2CH=CHCH2CH3 plus H2O, with H2SO4 as the catalyst, gives CH3CH2CH2–CH(OH)–CH2CH3.',
  'Secondary alcohol, R–CH–R prime, with an OH on the CH.',
  'Ketone, R–C–R prime, where ' + CO + '.',
  'Ketone, R–C–CH2R prime, where ' + CO + '.',
  'Thioester, R–C–S–CH2R prime, where ' + CO + '.',
  'Alcohol: R–CH–R prime, with an OH on the CH.',
  'Carbonyl: R–C–R prime, where ' + CO + '.',
  'Single bond: RR prime C–C RR prime, with one H on each of the two carbons.'],
 '597202': ['Overall reaction of the citric acid cycle: acetyl CoA, CH3–C(=O)–S–CoA, plus 3 NAD plus, FAD, GDP, P i and 2 H2O gives HS–CoA, 3 NADH, 3 H plus, FADH2, GTP and 2 CO2.',
  'Ketone, R–C–R prime, where ' + CO + '.',
  'Thioester, R–C–S–R double prime, where ' + CO + '.',
  'Acyl group, R–C with an open bond, where ' + CO + '.']}
RX = re.compile(r'\\\((?:(?!\\\)).)*?\\\)|\\\[(?:(?!\\\]).)*?\\\]|\$\$.*?\$\$', re.S)
for p, labels in L.items():
    t = new.get(p, rd(p)); ms = [m for m in RX.finditer(t) if re.search(r'\\overset|\\underset', m.group(0))]
    assert len(ms) == len(labels), (p, len(ms), len(labels))
    for k, (m, lab) in reversed(list(enumerate(zip(ms, labels)))):
        assert '"' not in lab and '<' not in lab
        # widen the context until the old text is unique in the page as it stands
        for w in range(0, 4000, 10):
            a = max(0, m.start() - w); old = t[a:m.end()]
            if t.count(old) == 1: break
        nw = t[a:m.start()] + '<span role="img" aria-label="%s">' % html.escape(lab).replace('–', '&ndash;') + m.group(0) + '</span>'
        e(p, old, nw, 'CH-A-006 #%d' % (k + 1)); t = new[p]
h = lambda x: hashlib.sha256(x.encode()).hexdigest()
for p in new: open('audit/preview/%s.html' % p, 'w', encoding='utf-8').write(new[p])
json.dump({'batch': 'BN', 'date': '2026-12-11', 'uploads': [], 'edits': E}, open('tools/batchBN_2026-12-11.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({p: {'before': h(P[p]), 'after': h(new[p])} for p in new}, open('tools/batchBN_sha_2026-12-11.json', 'w'))
print(sum(map(len, E.values())), 'edits on', len(E), 'pages;', sum(x['note'] == 'BN CH-C-034' for v in E.values() for x in v), 'license;', sum('CH-A-006' in x['note'] for v in E.values() for x in v), 'structures')
