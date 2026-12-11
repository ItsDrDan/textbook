"""Batch BL (2026-12-11): image items from the final publication review.
- CH-A-015 (3.2, 597079): Figure 3.2.5 cropped to its top row (figures/Slide1-top.png); the alt sentence and the
  caption clause about the unrelated lower structures (drawing practice) removed.
- CH-A-034 (5.5, 597106): methanol removed from Figure 5.5.8 (figures/Slide35-no-methanol.png); its alt sentence removed.
- CH-B-506 (10.4, 597157): alt text of the peptide-bond figure (file 25914) rewritten from what the image shows:
  both amino acids drawn as zwitterions, the first one's COO- in red, the second one's H3N+ in red, the new C-N bond
  circled in green and labeled "Peptide bond", H2O in red.
New image files have new names, so no cached copy of the old slide is served. The old files stay (older snapshots use them).
Run from the repo root: python3 tools/batchBL_build.py"""
import hashlib, json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
pages, order, E = {}, [], {}
def e(p, old, new, n=1, note=''):
    if p not in pages:
        t = open('pages/live/%s.html' % p, encoding='utf-8').read(); pages[p] = [t, t]; order.append(p)
    t = pages[p][1]; assert t.count(old) == n, (p, note, t.count(old)); pages[p][1] = t.replace(old, new)
    E.setdefault(p, []).append({'old': old, 'new': new, 'count': n, 'note': 'BL ' + note})

G = 'https://itsdrdan.github.io/textbook/figures/'
e('597079', G + 'Slide1.png', G + 'Slide1-top.png', note='CH-A-015 cropped image')
e('597079', ' labeled cis equals same. The lower half of the slide shows unrelated structures used for a drawing exercise: complete structural formulas of ethane and ethene, ethyne drawn as H-C triple-bond C-H, the condensed formula of 2-butene again, and 2,3-dibromobutane as CH3-CHBr-CHBr-CH3."',
  ' labeled cis equals same."', note='CH-A-015 alt')
e('597079', 'Cis and trans isomers of 2-butene (top row); the lower structures are drawing practice.', 'Cis and trans isomers of 2-butene.', note='CH-A-015 caption')

e('597106', G + 'Slide35.png', G + 'Slide35-no-methanol.png', note='CH-A-034 image without methanol')
e('597106', ' Bottom center: the expanded structure of methanol, H3C-O-H, for comparison.', '', note='CH-A-034 alt')

e('597157', 'alt="Peptide bond formation: H2N-CH(R)-COO minus (the carboxyl OH in red) plus H3N plus-CH(R prime)-COO minus (the amino H in red), with an arrow, give a dipeptide in which the carbonyl carbon is bonded to the nitrogen (the peptide bond, labeled in tan), plus H2O (red)."',
  'alt="Peptide bond formation. Two amino acids, each drawn as a zwitterion: H3N plus-CH(R)-COO minus, with its COO minus group in red, plus H3N plus-CH(R prime)-COO minus, with its H3N plus group in red. An arrow points to the dipeptide H3N plus-CH(R)-C(=O)-NH-CH(R prime)-COO minus, in which the C=O and the NH are red and the new carbon-nitrogen bond between them is circled with a green dashed line and labeled Peptide bond, plus H2O in red."',
  note='CH-B-506 alt from the image')

h = lambda x: hashlib.sha256(x.encode()).hexdigest()
sha = {p: {'before': h(pages[p][0]), 'after': h(pages[p][1])} for p in order}
for p in order: open('audit/preview/%s.html' % p, 'w', encoding='utf-8').write(pages[p][1])
json.dump({'batch': 'BL', 'date': '2026-12-11', 'uploads': [], 'edits': E}, open('tools/batchBL_2026-12-11.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(sha, open('tools/batchBL_sha_2026-12-11.json', 'w'))
print(sum(len(v) for v in E.values()), 'edits on', len(E), 'pages')
