"""Batch FL: Chapters 11-13 examples show structures; every solution opens with a Solution button.
python3 build.py   (paths: ROOT holds tb = textbook clone, fl = this work folder)"""
import re, json, hashlib, os, html
ROOT = os.environ.get('FL_ROOT', '/private/tmp/claude-501/s/965555656762/scratchpad/'); LIVE = ROOT + 'tb/pages/live/%s.html'; U = 'https://itsdrdan.github.io/textbook/figures/'
sha = lambda x: hashlib.sha256(x.encode()).hexdigest(); rd = lambda p: open(LIVE % p, encoding='utf-8', newline='').read()
STY = re.match(r'<style type="text/css">.*?</style>\n?', rd('597169'), re.S).group(0); assert 'details > summary' in STY
USED = set()
def img(n):
    d = 'batchFL'; f = n.replace('FH/', 'ch8-'); s = open(ROOT + 'fl/figs/' + f + '.svg', encoding='utf-8').read(); USED.add(f)
    w, h, a = re.search(r'width="(\d+)" height="(\d+)" role="img" aria-label="([^"]*)"', s).groups(); a = a.replace('α', 'alpha').replace('β', 'beta'); a.encode('ascii')
    return f'<img alt="{a}" width="{w}" height="{h}" style="display:inline-block;max-width:100%;height:auto;margin:4px 8px;" src="{U}{d}/{f}.svg" />'
def fig(names, cap, credit=True, kind='Structures'):
    return '<figure class="figure" style="text-align:center;">' + ''.join(map(img, names.split())) + '<figcaption>' + cap + (f' ({kind}: Daniel Kwasniewski, CC BY 4.0.)' if credit else '') + '</figcaption></figure>'
def close(t, i, tag='div'):
    n = 0
    for g in re.finditer(r'<(/?)%s\b[^>]*>' % tag, t[i:]):
        n += -1 if g[1] else 1
        if n == 0: return i + g.end()
SOL = lambda b: '<details><summary>Solution</summary><div>' + b + '</div></details>'
def into_li(b, figs):
    """put figs[i] at the end of the i-th li of the first list in b"""
    parts = b.split('</li>'); assert len(parts) == len(figs) + 1
    return ''.join(p + (('\n' + f) if f else '') + '</li>' for p, f in zip(parts, figs)) + parts[-1]
# page -> title -> dict(p = figure after the problem, s = figure at the top of the solution, at = [(text, figure put before it)], ed = [(old, new)], pl / sl = figures per list item)
L6 = ['(a) The starting material and the product.', '(b) The open-chain form of the six-carbon sugar, and the two products.', '(c) The starting material and the product.', '(d) The starting material and the product.', '(e) The two starting materials, then the two products.', '(f) The two starting materials, then the product. CoA is short for the rest of coenzyme A.']
EX = {
'597166': {'Example 1: Classifying reactions you will meet in metabolism': dict(
   pl=[fig(n, c, i == 5) for i, (n, c) in enumerate(zip(['g3p bpg', 'f16bp-open dhap g3p', '3pg 2pg', 'fumarate malate', 'glutamate oxaloacetate akg aspartate', 'fatty-acid coa acyl-coa'], L6))])},
'597167': {}, '597168': {'Example 1: Reading the temperature effect': {}, 'Example 2: Predict the effect of each change on rate': {}, 'Example 3: Read the enzyme panel': {}},
'597170': {'Example 1: From symptom to vitamin to coenzyme': dict(s=fig('thiamine tpp', 'Thiamine becomes the coenzyme TPP when two phosphate groups (shaded) are added to its OH.'))},
'597171': {'Example 1: Where should the end product act?': {}},
'597172': {'Example 1: Predict the effect of a kinase': {}, 'Example 2: Classify the regulation': {}, 'Example 3: An enzyme inducer and a second drug': {}},
'597173': {'Example 1: Classify the enzyme': dict(p=fig('lactate pyruvate', '(a) Lactate and pyruvate.', False) + '\n' + fig('FH/maltose FH/alpha-D-glucose', '(b) Maltose and glucose. The H atoms on the maltose rings are left out.', False) + '\n' + fig('FH/alpha-D-glucose g6p', '(c) Glucose and glucose-6-phosphate.'),
     s=fig('lactate-hl pyruvate-hl', '(a) The shaded alcohol carbon loses two H and becomes a C=O.', False) + '\n' + fig('FH/maltose-hl', '(b) Water breaks the link at the shaded bridging O.', False) + '\n' + fig('g6p-hl', '(c) The phosphate (shaded) came from ATP.')),
   'Example 2: Type of inhibition': {}, 'Example 3: Name the regulation': {}, 'Example 4: Match the enzyme name to the reaction': {}},
'597175': {'Example 1: Name the nucleotide': dict(p=fig('nucleotide-x', 'Nucleotide X.'), s=fig('dgtp-hl', 'dGTP. Shaded: the chain of three phosphates, and the two H atoms on C2&prime; where ribose would have an OH.') + '\n<p>The molecule contains guanine, a sugar with no OH on C2&prime;, and three phosphate groups on C5&prime;.</p>',
     ed=[('A molecule contains guanine, a sugar with no OH on C2&prime;, and three phosphate groups on C5&prime;. Name it,', 'Look at the structure of Nucleotide X. Identify the base, the sugar and the number of phosphate groups. Then name the molecule,')])},
'597176': {"Example 1: Chargaff's rules": {}}, '597177': {},
'597178': {'Example 1: Coding strand to protein': {}, 'Example 2: Template strand to protein': {}},
'597179': {'Example 1: From mRNA to a peptide drawn at pH 7': dict(at=[('<p><strong>Check:</strong>', fig('gly-glu-lys', 'Gly-Glu-Lys at pH 7.4. The two positive and two negative charges are shaded.') + '\n')])},
'597180': {'Example 1: The sickle-cell mutation': dict(s=fig('glu-side val-side', 'Glutamate (normal) and valine (sickle cell), drawn as free amino acids. The side chains are shaded: charged and polar in glutamate, nonpolar in valine.')), 'Example 2: Classify the mutations': {}, 'Example 3: An in-frame three-base deletion': {}},
'597183': {'Example 1: Identify the RNA': {}, 'Example 2: From anticodon to amino acid': {}, 'Example 3: Why RNA viruses change so fast': {}},
'597184': {'Example 1: Complementary DNA': {}, 'Example 2: Transcription and translation': {}, 'Example 3: Mutation effect': {}, 'Example 4: Identify the type of change in the DNA': {}},
'597188': {'Example 1: Identify the coenzyme': dict(p=fig('malate oxaloacetate', 'Malate and the product, oxaloacetate.'), s=fig('malate-hl oxaloacetate-hl', 'The shaded alcohol carbon loses two H and becomes a C=O.')),
   'Example 2: Anabolic or catabolic?': dict(p=fig('glycogen-end g1p', '(a) The end of a glycogen chain (ring H atoms left out; the dashes lead to the rest of the chain) and glucose-1-phosphate.', False) + '\n' + fig('lactate FH/alpha-D-glucose', '(b) Lactate and glucose.'))},
'597189': {'Example 1: Coupling to ATP': dict(p=fig('FH/alpha-D-glucose', 'Glucose.'), s=fig('g6p-hl', 'Glucose-6-phosphate. The phosphate that ATP supplied is shaded.')),
   'Example 2: Making ATP from creatine phosphate': dict(p=fig('creatine-p', 'Creatine phosphate.'), s=fig('creatine-p-hl creatine', 'The shaded phosphate moves to ADP and leaves creatine.'))},
'597192': {'Example 1: Fate of pyruvate': dict(p=fig('pyruvate', 'Pyruvate.'), s=fig('pyruvate-hl lactate-hl', 'The C=O of pyruvate (shaded) becomes the C&ndash;OH of lactate (shaded).')),
   'Example 2: A lactate result': dict(p=fig('lactate', 'Lactate.'), s=fig('pyruvate-hl lactate-hl', 'Without enough O<sub>2</sub>, pyruvate is reduced to lactate. The carbon that changes is shaded.'))},
'597193': {'Example 1: Reading enzyme names for enzyme class': {}},
'597194': {'Example 1: Classify the entry enzymes': dict(s=fig('FH/D-fructose f1p-hl', '(a) Fructose and fructose-1-phosphate. The new phosphate is shaded.', False) + '\n' + fig('f1p-cut dhap glyceraldehyde', '(b) The C3&ndash;C4 bond (dashed line) breaks to give two three-carbon molecules.', False) + '\n' + fig('udp-galactose-hl udp-glucose-hl', '(c) Only the OH on C4 (shaded) changes, from up to down.', False) + '\n' + fig('g1p-hl g6p-hl', '(d) The phosphate (shaded) moves from C1 to C6.')),
   'Example 2: Trace the carbons': dict(p=fig('FH/D-fructose', 'Fructose, six carbons.'), s=fig('pyruvate', 'Pyruvate, three carbons. One fructose gives two of these.')),
   'Example 3: Predict what accumulates': dict(p=fig('FH/D-galactose', 'Galactose, the sugar that comes from the lactose in formula.'), s=fig('gal1p-hl galactitol', 'Galactose-1-phosphate (the phosphate is shaded) and galactitol, the two compounds that build up.')),
   'Example 4: The first enzyme of the pathway': dict(p=fig('g6p', 'Glucose-6-phosphate.'), s=fig('g6p-c1 lactone-hl 6pg-hl', 'C1 (shaded) goes from hemiacetal to lactone to acid.'))},
'597195': {'Example 1: After a meal versus after an overnight fast': {}, 'Example 2: Explain a lab result': {}, 'Example 3: Classify hormone effects': {}},
'597196': {'Example 1: The ATP cost of a glycogen round trip': {}, 'Example 2: Classify the enzymes': dict(p=fig('glycogen-end g1p g6p udp-glucose', 'Molecules these enzymes work on: the end of a glycogen chain (ring H atoms left out), glucose-1-phosphate, glucose-6-phosphate and UDP-glucose.'),
     s=fig('g6p-hl g1p-hl', 'Glucose-6-phosphate and glucose-1-phosphate. The phosphate is shaded: (b) removes it from C6, and (c) moves it between C6 and C1.')), 'Example 3: The liver 10 hours after dinner': {}},
'597197': {'Example 1: Which step does this enzyme bypass?': dict(s=fig('f16bp-hl f6p-hl', '(a) Water removes the phosphate from C1 (shaded).', False) + '\n' + fig('pyruvate oxaloacetate-co2', '(b) CO<sub>2</sub> is added to pyruvate as the shaded COO<sup>&minus;</sup>.', False) + '\n' + fig('oxaloacetate-co2 pep-hl', '(c) The shaded COO<sup>&minus;</sup> leaves as CO<sub>2</sub>, and GTP supplies the shaded phosphate.')),
   'Example 2: Why fasting drinkers become hypoglycemic': dict(p=fig('ethanol', 'Ethanol.'), s=fig('acetaldehyde acetate', 'Ethanol is oxidized to acetaldehyde and then to acetate. The oxidized carbon is shaded.', False) + '\n' + fig('pyruvate-hl lactate-hl oxaloacetate-hl malate-hl', 'Extra NADH turns pyruvate into lactate, and oxaloacetate into malate. The carbon that changes is shaded.')),
   'Example 3: Trace a lactate from muscle to glucose': dict(p=fig('lactate FH/alpha-D-glucose', 'The start, lactate, and the finish, glucose.'), s=fig('pyruvate oxaloacetate pep f16bp f6p g6p', 'The main stops between lactate and glucose, in order.'))},
'597198': {'Example 1: Counting glycolysis products': {},
   'Example 2: Classify a glycolysis step': dict(p=fig('g3p bpg', 'Glyceraldehyde-3-phosphate and 1,3-bisphosphoglycerate.'), s=fig('g3p-hl bpg-hl', 'C1 (shaded) loses its H and gains a bond to a second oxygen.')),
   'Example 3: Set up the table from a word description': dict(p=fig('ribulose-5p ribose-5p', 'First step: ribulose-5-phosphate and ribose-5-phosphate.', False) + '\n' + fig('g6p', 'Second step: the starting material, glucose-6-phosphate.'), s=fig('ribulose-5p-hl ribose-5p-hl', 'The C=O (shaded) is a ketone in ribulose-5-phosphate and an aldehyde in ribose-5-phosphate.')),
   'Example 4: Glycolysis forward, gluconeogenesis backward': dict(p=fig('f6p f16bp', 'Fructose-6-phosphate and fructose-1,6-bisphosphate.'), s=fig('f16bp-hl f6p-hl', 'In gluconeogenesis, water removes the phosphate from C1 (shaded).')),
   'Example 5: Match the coenzyme to its description': {}}}
def example(t, title, v):
    ks = [k for k in ('<div class="box-example">\n<p class="boxtitle">%s</p>' % title.replace('\u03b1', '&alpha;'), '<div class="box-example">\n<p class="boxtitle" style="page-break-after:avoid;break-after:avoid">%s</p>' % title) if k in t]
    if not ks: i = [m.start() for m in re.finditer(r'<div class="box-example"[^>]*>\s*<p class="boxtitle"[^>]*>' + re.escape(title) + '</p>', t)]
    else: i = [m.start() for m in re.finditer(re.escape(ks[0]), t)]
    assert len(i) == 1, (title, i); i = i[0]; e = close(t, i); b = t[i:e]
    for a, c in v.get('ed', []): assert b.count(a) == 1, (title, a); b = b.replace(a, c)
    m = list(re.finditer(r'<p(?: style="[^"]*")?><strong>Solution[.:]?</strong>(</p>)?', b)); assert len(m) == 1, (title, len(m)); m = m[0]
    head, rest = b[:m.start()].rstrip('\n'), b[m.end():]; assert rest.endswith('</div>'); rest = rest[:-6].strip('\n')
    if not m[1]: rest = '<p>' + rest.lstrip()
    if 'pl' in v: head = into_li(head, v['pl'])
    for a, f in v.get('at', []): assert rest.count(a) == 1, (title, a); rest = rest.replace(a, f + a)
    if v.get('p'): head += '\n' + v['p']
    return t[:i] + head + '\n' + SOL((v['s'] + '\n' if v.get('s') else '') + rest) + '\n</div>' + t[e:]
P = {}; LOG = {}
for p, v in EX.items():
    t = rd(p)
    for ti, x in v.items(): t = example(t, ti, x)
    while True:  # source-text examples (asparagine picture in 11.2)
        m = re.search(r'(<span id="Solution(?:_\d+)?"></span>)<div class="mt-section"><h4[^>]*>Solution</h4>', t)
        if not m: break
        s = t.index('<div class="mt-section">', m.start()); e = close(t, s); x = t[m.end():e - 6].strip('\n')
        if p == '597167': x = fig('oh-asparagine', 'The OH group of a substrate and the amide side chain of asparagine, held by a hydrogen bond (dotted line).') + '\n' + x
        pre = fig('substrate-oh', 'A substrate with an OH group. R is the rest of the molecule.') + '\n' if p == '597167' else ''
        t = t[:m.start()] + pre + m[1] + SOL(x) + t[e:]
    P[p] = t
# practice answers: a picture in the inline answer and in the printed key copy
def ans(p, anchor, f, after=False):
    t = P.get(p) or rd(p); assert t.count(anchor) == 2, (p, anchor, t.count(anchor)); P[p] = t.replace(anchor, anchor + '\n' + f if after else '<div>' + f + '\n' + anchor[5:])
def word(p, a, c): t = P.get(p) or rd(p); assert t.count(a) == 1, (a, t.count(a)); P[p] = t.replace(a, c)
G = lambda n, c: fig(n, c, kind='Graph')
ans('597174', '<div>Rate rises quickly at low [S]', G('rate-substrate', 'Rate versus substrate concentration, with the amount of enzyme held constant.'))
ans('597174', '<div>Rate versus enzyme concentration (with excess substrate) is a', fig('rate-enzyme rate-substrate', 'Rate versus enzyme concentration, and rate versus substrate concentration.', kind='Graphs')); word('597174', 'Sketch (or describe) the graph', 'Sketch the graph')
ans('597183', '<div>The first six bases (GGCAUC)', fig('hairpin', 'The hairpin. The unpaired loop is shaded.', kind='Diagram')); word('597183', 'Draw (or describe) what happens', 'Draw what happens')
ans('597185', "serine's O&ndash;H and methionine's thioether are neutral. Net charge <strong>&minus;1</strong>.", fig('met-ser-asp', 'Met-Ser-Asp at pH 7.4. The one positive and two negative charges are shaded.'), True)
ans('597199', '<div>Each sip supplies sucrose/fructose/glucose', G('plaque-ph', 'Plaque pH while the patient keeps sipping. The shape is a sketch, not measured data.')); word('597199', 'Sketch in words what the plaque pH does', 'Sketch a graph of what the plaque pH does')
def practice(p, n, qf, af, ed=()):
    """qf / af: figures per list item in the question, and in both copies of the answer; ed: (old, new, count)"""
    t = P.get(p) or rd(p)
    for a, c, k in ed: assert t.count(a) == k, (p, a, t.count(a)); t = t.replace(a, c)
    i = next(m.start() for m in re.finditer(r'<div class="box-exercise"[^>]*>', t) if n + '</p>' in t[m.start():m.start() + 300]); e = close(t, i); b = t[i:e]; j = b.index('<details')
    ol = lambda s, f: (lambda x: s[:x] + into_li(s[x:close(s, x, 'ol')], f) + s[close(s, x, 'ol'):])(s.index('<ol'))
    t = t[:i] + ol(b[:j], qf) + ol(b[j:], af) + t[e:]
    x = t.index('<strong>' + n + '</strong>', i); P[p] = t[:x] + ol(t[x:], af)
practice('597170', 'Practice 11.5', ['', '', '', fig('vitamin-k1', 'Vitamin K<sub>1</sub>. The long chain is drawn folded back to save space.')], ['', '', '', fig('vitamin-k1-hl', 'Vitamin K<sub>1</sub>. The O atoms of the two C=O groups are shaded. Everything else is hydrocarbon.')])
practice('597175', 'Practice 12.1', [fig('nucleotide-y', 'Nucleotide Y.'), '', ''], [fig('ump-hl', 'UMP. The OH on C2&prime; and the phosphate group are shaded.', False), fig('damp-hl', 'dAMP. The two H atoms on C2&prime; and the phosphate group are shaded.', False), fig('uridine', 'Uridine: base and sugar, with no phosphate.')],
    [('A molecule contains uracil, a sugar with an OH on C2&prime;, and one phosphate group on C5&prime;. Name it and give', 'Look at the structure of Nucleotide Y. Name it and give', 1), ('<li>Uridine 5&prime;-monophosphate, UMP. An OH', '<li>The molecule contains uracil, a sugar with an OH on C2&prime;, and one phosphate group on C5&prime;. It is uridine 5&prime;-monophosphate, UMP. An OH', 2)])
os.makedirs(ROOT + 'fl/preview', exist_ok=True)
for p, t in sorted(P.items()):
    st = 'details > summary' not in t; t = STY + t if st else t; o = rd(p); open(ROOT + f'fl/preview/{p}.html', 'w', encoding='utf-8', newline='').write(t)
    LOG[p] = {'before': sha(o), 'after': sha(t)}; print(p, 'solutions', t.count('<summary>Solution</summary>'), 'pictures', t.count('/batchFL/') + t.count('/batchFH/'), 'style added' if st else '')
json.dump({'pages': LOG}, open(ROOT + 'fl/batchFL_2026-12-23.json', 'w'), indent=1)
json.dump(sorted(USED), open(ROOT + 'fl/used.json', 'w'))
have = {f[:-4] for f in os.listdir(ROOT + 'fl/figs')}; print('drawn but unused:', sorted(have - USED))
