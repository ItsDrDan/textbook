"""Batch FK: Chapters 7, 9 and 10 examples show their structures; each solution opens with a Solution button."""
import re, json, hashlib, os, sys, html, glob, runpy
H = os.path.dirname(os.path.abspath(__file__)); T = sys.argv[1] if len(sys.argv) > 1 else H + '/../textbook'; os.environ['FK_OUT'] = H + '/figs'; sys.path.insert(0, H)
for f in glob.glob(H + '/figs/*.svg'): os.remove(f)
import molkit
for d in ('draw7', 'draw9', 'draw10'): runpy.run_path(f'{H}/{d}.py')
FIG = molkit.FIG; L = T + '/pages/live/%s.html'; U = 'https://itsdrdan.github.io/textbook/figures/batchFK/'; sha = lambda x: hashlib.sha256(x.encode()).hexdigest(); USED = set()
rd = lambda p: open(L % p, encoding='utf-8', newline='').read()
STY = re.match(r'<style type="text/css">.*?</style>\n?', rd('597169'), re.S).group(0); assert 'details > summary' in STY
GLU = 'https://itsdrdan.github.io/textbook/figures/batchFH/beta-D-glucose.svg'
def fig(names, cap):
    """names: figure names separated by spaces; + and -> are drawn as text between pictures"""
    o = ''
    for n in names.split():
        if n in ('+', '->'): o += '<span style="font-size:1.6em;font-weight:bold;vertical-align:middle;">%s</span>' % {'+': '+', '->': '&rarr;'}[n]; continue
        if n == 'GLUCOSE':
            o += '<img alt="Haworth projection of beta-D-glucose: a six-membered ring with five OH groups in all." width="300" height="252" style="display:inline-block;max-width:100%%;height:auto;margin:4px 8px;vertical-align:middle;" src="%s" />' % GLU; continue
        USED.add(n); w, h, a = FIG[n]; o += '<img alt="%s" width="%d" height="%d" style="display:inline-block;max-width:100%%;height:auto;margin:4px 8px;vertical-align:middle;" src="%s%s.svg" />' % (html.escape(a, quote=True), w, h, U, n)
    return '<figure class="figure" style="text-align:center;">%s<figcaption>%s (Structure%s: Daniel Kwasniewski, CC BY 4.0.)</figcaption></figure>' % (o, cap, 's' if o.count('<img') > 1 else '')
SOL = lambda b: '<details><summary>Solution</summary><div>' + b.strip('\n') + '</div></details>'
def close(t, i, tag='div'):
    n = 0
    for g in re.finditer(r'<(/?)%s\b[^>]*>' % tag, t[i:]):
        n += -1 if g.group(1) else 1
        if n == 0: return i + g.end()
P = {}; EDITS = {}; LOGX = []
def page(p): return P.setdefault(p, rd(p))
def ex(p, title, pf=None, sf=None, ed=(), stop=None, mid=()):
    """box examples: pf after the problem, sf at the top of the solution, mid = [(text, figure put before the <p> or <li> that starts with it)]"""
    t = page(p); k = '<div class="box-example">\n<p class="boxtitle">%s</p>' % title; assert t.count(k) == 1, (p, title, t.count(k)); i = t.index(k); e = close(t, i); b = t[i:e]
    for a, c in ed: assert b.count(a) == 1, (p, title, a); b = b.replace(a, c); EDITS.setdefault(p, []).append((a, c))
    m = re.search(r'<p(?: style="[^"]*")?><strong>Solution\.?</strong>(</p>)?', b); assert m, title
    head = b[:m.start()].rstrip('\n'); rest = b[m.end():]; assert rest.endswith('</div>'); rest = rest[:-6].strip('\n'); tail = ''
    if not m.group(1): rest = '<p>' + rest.lstrip()
    if stop: j = rest.index(stop); rest, tail = rest[:j].rstrip('\n'), '\n' + rest[j:]
    for a, f in mid: assert rest.count(a) == 1, (p, title, a, rest.count(a)); rest = rest.replace(a, f + '\n' + a)
    if pf: head += '\n' + pf
    P[p] = t[:i] + head + '\n' + SOL((sf + '\n' if sf else '') + rest) + tail + '\n</div>' + t[e:]; LOGX.append((p, title, bool(pf or sf or mid)))
def sec(p, n, pf=None, sf=None, ed=()):
    """source-text examples: <section> with an h4/h5/h6 Solution heading"""
    t = page(p); i = t.index('<span id="Example_.5C(.5CPageIndex.7B%d.7D.5C)"></span>' % n); i = t.rindex('<section class="box-example">', 0, i); e = close(t, i, 'section'); b = t[i:e]
    for a, c in ed: assert b.count(a) == 1, (p, n, a); b = b.replace(a, c); EDITS.setdefault(p, []).append((a, c))
    m = re.search(r'<span id="Solution[^"]*"></span><div class="mt-section"><h[456][^>]*>Solution</h[456]>', b); assert m, (p, n)
    s = b.index('<div class="mt-section">', m.start()); z = close(b, s); inner = b[m.end():z - 6]
    P[p] = t[:i] + b[:m.start()] + (pf + '\n' if pf else '') + b[m.start():s] + SOL((sf + '\n' if sf else '') + inner.strip('\n')) + b[z:] + t[e:]; LOGX.append((p, 'Example \\(\\PageIndex{%d}\\)' % n, bool(pf or sf)))
def ans(p, start, f, copies=None):
    """practice answers: figure first, in every copy of the answer (on screen and in the printed key)"""
    t = page(p); ix = [m.start() for m in re.finditer(re.escape(start), t)]; assert ix and (copies is None or len(ix) == copies), (p, start, len(ix))
    for i in reversed(ix): assert t[i - 1] == '>', (p, start, t[i-30:i]); t = t[:i] + f + t[i:]
    P[p] = t; LOGX.append((p, 'answer: ' + start[:40], len(ix)))
# ============ 7.1
sec('597121', 1, None, fig('propylamine-hl ethyldimethylamine-hl diethylamine-hl methylpropylamine-hl', 'Line structures of the four amines. The N (with its H atoms) is shaded. Count the carbons bonded to it: one is primary, two is secondary, three is tertiary.'))
t = page('597121'); a = '<span class="mathphrase">CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>NHCH<sub>2</sub>CH<sub>2</sub>CH<sub>3</sub></span></span>'; assert t.count(a) == 1; P['597121'] = t.replace(a, a + fig('dipropylamine', 'Dipropylamine as a line structure.'))
sec('597121', 2); LOGX[-1] = (*LOGX[-1][:2], True)
sec('597121', 3, None, fig('bromoaniline-num', 'Start numbering at the carbon that holds the NH<sub>2</sub> and go the shorter way to the Br.')); sec('597121', 4); sec('597121', 5)
sec('597121', 6, fig('methylammonium dimethylammonium trimethylammonium tetramethylammonium', 'The four ions with every bond on nitrogen drawn.'))
ex('597121', 'Example 1: Name and classify a substituted aniline', fig('chloroaniline', 'The compound to name.'), fig('chloroaniline-num', '3-Chloroaniline. The NH<sub>2</sub> carbon is C1, and the Cl is on C3.'), [('Name and classify a benzene ring with NH<sub>2</sub> on C1 and Cl on C3.', 'Name and classify the compound shown.')])
ans('597121', '<ol style="list-style-type: lower-alpha;">\n    <li>CH<sub>3</sub>CH<sub>2</sub>NHCH(CH<sub>3</sub>)<sub>2</sub>; secondary', fig('ethylisopropylamine diethylpropylamine', 'The two amines as line structures.'))
ans('597121', '<p>A benzene ring with an NH<sub>2</sub> group and, directly across the ring (para)', fig('isopropylaniline', '<em>p</em>-Isopropylaniline.'))
ans('597121', '<p>ClCH<sub>2</sub>CH(NH<sub>2</sub>)CH(CH<sub>2</sub>CH<sub>3</sub>)', fig('chloroethylheptanamine', 'The seven-carbon chain is numbered.'))
# ============ 7.3
sec('597123', 1, fig('ethylmethylammonium acetate', 'The two ions of the salt.'), fig('ethylmethylamine-name + acetic-acid', 'The base (ethylmethylamine) and the acid (acetic acid) that formed the salt.'))
ex('597123', 'Example 1: Amine + acid', fig('trimethylamine', 'Trimethylamine.'), fig('trimethylammonium-chloride', 'The product. The new N&ndash;H bond is shaded.'))
ex('597123', 'Example 2: A drug as its hydrochloride salt', fig('diphenhydramine', 'Diphenhydramine, the free amine.'), fig('diphenhydramine-hcl', 'The salt. Only the N changed: it gained an H and a + charge (shaded).'))
ex('597123', 'Example 3: Which nitrogen picks up H<sup>+</sup>?', fig('procaine', 'Procaine.'), fig('procaine-plus', 'The chain nitrogen (shaded) carries the H<sup>+</sup>. The NH<sub>2</sub> on the ring does not change.'), stop='<p><strong>Your turn:</strong>')
t = page('597123'); i = t.index('<p><strong>Your turn:</strong> Lidocaine'); j = t.index('</p>', i) + 4; P['597123'] = t[:j] + '\n' + fig('lidocaine', 'Lidocaine.') + t[j:]
# ============ 7.4 to 7.7
sec('597124', 1)
ex('597124', 'Example 1: Name and classify an amide', fig('ethylmethylbenzamide', 'The amide to name.'), fig('ethylmethylbenzamide-hl', 'Both groups on nitrogen (shaded) get the locant <em>N</em>.'))
ex('597125', 'Example 1: Rank by boiling point', fig('N-methylethanamide butanamine dimethylethanamine', 'The three compounds to rank.'), fig('dimethylethanamine butanamine-hl N-methylethanamide-dbl', 'Lowest to highest boiling point. The groups that hydrogen bond between molecules of the same compound are shaded: none in the 3&deg; amine, NH<sub>2</sub> in the 1&deg; amine, and NH plus the C=O oxygen in the amide.'))
ex('597126', 'Example 1: Amidation', fig('acetic-acid + methylamine', 'Acetic acid and methylamine.'), fig('N-methylethanamide-amide + water', 'The products. The new amide group is shaded.'))
t = page('597127'); s = '<span id="Solution_a"></span><div class="mt-section"><h4'; assert t.count(s) == 1; i = t.index(s); k = t.index('<div class="mt-section">', i); z = close(t, k); m = re.compile(r'<h4[^>]*>Solution a</h4>').search(t, k); inner = t[m.end():z - 6]
m2 = re.search(r'<span id="Solution_b"></span><div class="mt-section"><h5[^>]*>Solution b</h5>', inner); s2 = inner.index('<div class="mt-section">', m2.start()); z2 = close(inner, s2)
inner = '<p><strong>Solution a</strong></p>' + inner[:m2.start()] + '<span id="Solution_b"></span><p><strong>Solution b</strong></p>' + inner[m2.end():z2 - 6] + inner[z2:]
P['597127'] = t[:i] + fig('butanamide benzamide', 'The two amides.') + '\n<span id="Solution_a"></span>' + SOL(inner) + t[z:]; LOGX.append(('597127', 'Example \\(\\PageIndex{1}\\)', True))
# ============ 7.10
ex('597131', 'Example 1: Functional-group scan of epinephrine', fig('epinephrine', 'Epinephrine.'), fig('epinephrine-hl', 'Every functional group in epinephrine, shaded and labeled.'))
ex('597131', 'Example 2: Acetylcholine and its hydrolysis', fig('acetylcholine', 'Acetylcholine.'), fig('acetylcholine-hl', 'The ester group and the nitrogen (bonded to four carbons) are shaded.') + '\n' + fig('acetic-acid + choline', 'The hydrolysis products: acetic acid and choline.'))
ex('597131', 'Example 3: Why L-DOPA gets into the brain and dopamine does not', fig('dopamine ldopa', 'Dopamine and L-DOPA, drawn without charges.'), fig('dopammonium ldopa-zw', 'Both molecules at blood pH. The charged groups are shaded. L-DOPA has the NH<sub>3</sub><sup>+</sup> and COO<sup>&minus;</sup> of an amino acid; dopamine has only the NH<sub>3</sub><sup>+</sup>.'))
# ============ 7.11
ex('597132', 'Example 1: Classify and name', fig('ethylmethylamine', 'The amine as a line structure.'), fig('ethylmethylamine-hl', 'The N (shaded) is bonded to two carbons.'))
ex('597132', 'Example 2: Amide hydrolysis', fig('N-ethylpropanamide', 'N-Ethylpropanamide.'), fig('N-ethylpropanamide-bond -> sodium-propanoate + ethylamine', 'Base hydrolysis of N-ethylpropanamide.'))
ex('597132', 'Example 3: Acid versus base hydrolysis of the same amide', fig('N-ethylbenzamide', 'N-Ethylbenzamide.'), fig('N-ethylbenzamide-bond', 'The C(=O)&ndash;N bond breaks in both reactions.'), mid=[('<p>(a) Acid:', fig('benzoic-acid + ethylammonium-chloride', '(a) Products in acid.')), ('<p>(b) Base:', fig('sodium-benzoate + ethylamine', '(b) Products in base.'))])
ex('597132', 'Example 4: Naming when the amine is not alone', fig('ex4a ex4b ex4c', 'The three compounds to name.'), fig('ex4a-num ex4b-num ex4c-num', 'The parent chains, numbered. The group that gives each name its ending is shaded: CHO, OH and NH.'))
ex('597132', 'Example 5: Will an amide form?', fig('propanoic-acid', 'The acid.') + '\n' + fig('ethylamine-a diethylamine-b triethylamine-c', 'The three amines.'), fig('N-ethylpropanamide-amide NN-diethylpropanamide-amide', 'The two amides. The amide groups are shaded.') + '\n' + fig('propanoate + triethylammonium', '(c) No amide: the product is the salt triethylammonium propanoate.'))
# ============ Chapter 7 practice
for s, f, c in [('CH<sub>3</sub>CONH<sub>2</sub>; ethanamide', 'ethanamide', 'Ethanamide.'), ('CH<sub>3</sub>CH<sub>2</sub>CONHCH<sub>3</sub>; N-methylpropanamide', 'N-methylpropanamide', 'N-Methylpropanamide.'), ('CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>CON(CH<sub>3</sub>)<sub>2</sub>; N,N-dimethylbutanamide', 'NN-dimethylbutanamide', 'N,N-Dimethylbutanamide.'), ('C<sub>6</sub>H<sub>5</sub>CONHCH<sub>3</sub>; N-methylbenzamide', 'N-methylbenzamide', 'N-Methylbenzamide.'),
    ('(a) Two phenol groups (OH on an aromatic ring) and one 1&deg; amine', 'dopammonium-ion', '(b) The ammonium ion of dopamine. Its counter-ion is Cl<sup>&minus;</sup>.'), ('(CH<sub>3</sub>)<sub>2</sub>CHCONHCH<sub>3</sub>. The parent is propanamide', 'N2-dimethylpropanamide', 'N,2-Dimethylpropanamide, with the chain numbered.'), ('(a) CH<sub>3</sub>CONHCH<sub>3</sub>, <strong>N-methylacetamide</strong>', 'N-methylethanamide-amide', '(a) N-Methylethanamide. The amide group is shaded.')]: ans('597133', s, fig(f, c), 2)
# ============ 9.1
ex('597144', 'Example 1: Melting points', fig('stearic-acid oleic-acid', 'The two fatty acids.'), fig('stearic-acid-s oleic-acid-hl', 'Stearic acid is straight and packs closely. Oleic acid bends at its cis C=C (shaded).'))
ex('597144', 'Example 2: Omega numbering', fig('linoleic-acid', 'Linoleic acid.'))
ex('597144', 'Example 3: Label a fatty acid and decide cis or trans', fig('palmitoleic-acid', 'Palmitoleic acid. The two H atoms on the double bond are drawn.'), fig('palmitoleic-acid-num', 'Palmitoleic acid with its carbons labeled. The C=C between C9 and C10 is shaded, and both H atoms are on the same side.'))
ex('597144', 'Example 4: Draw a wax from its parts', fig('palmitic-cond + alcohol-26', 'The acid and the alcohol.'), fig('wax-42 + water', 'The products. The new ester group is shaded.'))
# ============ 9.2
ex('597145', 'Example 1: Products of saponifying a mixed triacylglycerol', fig('tag-POS', 'The triacylglycerol.'), fig('tag-POS-cut', 'Each shaded C&ndash;O bond breaks.') + '\n' + fig('glycerol + potassium-palmitate + potassium-oleate + potassium-stearate', 'The four products.'))
ex('597145', 'Example 2: Partial versus complete hydrogenation', fig('tag-POL', 'The triacylglycerol.'), fig('tag-POL-cc', 'The three C=C bonds are shaded.'), [('(b) Describe one possible product when', '(b) Draw one possible product when')], mid=[('<p>(a) <strong>3 mol H<sub>2</sub></strong>', fig('tag-PSS', '(a) The fully saturated product.')), ('<p>(b) With only 2 mol', fig('tag-PSO', '(b) One possible product. The one C=C that is left is shaded.'))])
# ============ 9.3, 9.6
ex('597146', 'Example 1: Classify the lipid', fig('lipid-X', 'The lipid to classify.'), fig('lipid-X-parts', 'The parts of the lipid, shaded and labeled.'), [('A lipid contains glycerol, two fatty acids, a phosphate, and choline.', 'The lipid shown contains glycerol, two fatty acids, a phosphate, and choline.')])
ex('597149', 'Example 1: Read Rosa&rsquo;s lipid panel')
# ============ 9.7
ex('597150', 'Example 1: Saponification', fig('tripalmitin', 'Glyceryl tripalmitate (tripalmitin).'), fig('tripalmitin-hl', 'All three ester groups (shaded) react.') + '\n' + fig('glycerol + sodium-palmitate', 'The products: one glycerol and three sodium palmitate.'))
ex('597150', 'Example 2: Identify a fatty acid from its notation and classify it', fig('epa', 'The fatty acid on the label.'), fig('epa-num', 'EPA. Each C=C is shaded and labeled with the carbon where it starts, counting from the COOH carbon.'))
ex('597150', 'Example 3: Rank by melting point', fig('palmitic ala palmitoleic lauric', 'The four fatty acids to rank.'), fig('ala-hl palmitoleic-hl lauric-3 palmitic-4', 'Lowest (1) to highest (4) melting point. The cis C=C bonds are shaded.'))
ex('597150', 'Example 4: Classify the transport', fig('GLUCOSE cortisol', 'Glucose (case a) and cortisol (case b).'))
ex('597150', 'Example 5: Lipase on a mixed triacylglycerol', fig('tag-SOS', 'The triacylglycerol.'), fig('glycerol + stearic-acid-2 + oleic-acid-1', 'The products of complete hydrolysis.'))
ans('597151', '(a) Omega number = total carbons &minus; position of the last double bond', fig('palmitoleic-acid-c', '(d) Palmitoleic acid as a line structure.'), 2)
ans('597151', 'CH<sub>3</sub>(CH<sub>2</sub>)<sub>12</sub>COO(CH<sub>2</sub>)<sub>23</sub>CH<sub>3</sub> + H<sub>2</sub>O. A condensation', fig('wax-38 + water', 'The products. The ester group is shaded.'), 2)
ans('597151', "Glycerol's three carbons each carry an ester", fig('trilaurin', 'Glyceryl trilaurate. The three ester groups are shaded.'), 2)
# ============ 10.1
C3 = lambda: (fig('aa-a aa-b aa-c', 'The three amino acids, drawn as they exist at pH 7.4.'), fig('aa-a-hl aa-b-hl aa-c-hl', 'The same amino acids with the side chains shaded.'))
ex('597154', 'Example 1: Classify from the structure', *C3())
ex('597154', 'Example 2: Take an amino acid apart', None, fig('Thr-parts', '(a) The four parts of the amino acid, shaded and labeled.'), mid=[('<p>(d) Use the acid and base rules', fig('Thr-acid Thr-base', '(d) The main forms in strong acid and in strong base.'))])
# ============ 10.2: part (b) had spilled out below the box as a bulleted list
t = page('597155'); m = re.search(r'\n</ol>\n</div></div></section>\n\n<ul>\n(    <li>The acid adds H<sup>\+</sup> to the carboxylate group\..*?</li>\n)</ul>\n', t, re.S); assert m
P['597155'] = t[:m.start()] + '\n' + m.group(1) + '</ol>\n</div></div></section>\n' + t[m.end():]
sec('597155', 1, fig('Gly-zw', 'Glycine at neutral pH.'))
ex('597155', 'Example 1: Charge of alanine relative to its pI', None, fig('Ala-acid Ala-zw Ala-base', 'Alanine at the three pH values.'))
ex('597155', 'Example 2: Lysine at three pH values', fig('Lys-groups', 'Lysine, with its three groups named. Decide the charge on each one.'), fig('Lys-acid Lys-zw Lys-base', 'Lysine at the three pH values.'))
ans('597155', '(a) The acid adds H<sup>+</sup> to the carboxylate: ', fig('Val-cation Val-anion', 'Valine after it reacts with (a) acid and (b) base.'))
# ============ 10.4 to 10.9
ex('597157', 'Example 1: Draw a tripeptide at pH 7')
ex('597158', 'Example 1: Inside or outside?', fig('Ile-Phe-Leu', 'The segment, drawn here as a tripeptide.'), fig('Ile-Phe-Leu-hl', 'The three side chains (shaded) are all hydrocarbon.'))
ACG = lambda: (fig('Ala-Cys-Gly', 'The tripeptide at pH 7.4.'), fig('Ala-Cys-Gly-hl', 'The two peptide bonds are shaded. N-term. is the N-terminus and C-term. is the C-terminus.'), (), None, [('<p>(c) Complete hydrolysis', fig('alanine-zw + cysteine-zw + glycine-zw', '(c) The three hydrolysis products.'))])
ex('597159', 'Example 1: Name a tripeptide and find its hydrolysis products', *ACG())
ex('597159', 'Example 2: A pentapeptide in one-letter code', None, fig('KGDAF-1 KGDAF-2', 'Lys-Gly-Asp-Ala-Phe at pH 7.4, drawn in two parts. A peptide bond joins the C=O of Asp (end of part 1) to the NH of Ala (start of part 2). The four charged groups are shaded: two are positive and two are negative.'))
P3 = lambda: (fig('Glu-Arg Phe-Val Ser-Asn', 'The three pairs of side chains at pH 7.4. The gray bars are the protein chain.'), fig('Glu-Arg-hl Phe-Val-hl Ser-Asn-hl', 'The three interactions. The groups that attract each other are shaded.'))
ex('597161', 'Example 1: Identify the tertiary interaction', *P3())
ex('597161', 'Example 2: What holds this fold together?', None, fig('Cys-Cys-hl Asp-Lys-hl Thr-Gln-hl Leu-Val-hl', 'The four interactions. The gray bars are the protein chain. Leu and Val stand for the whole Leu/Ile/Val cluster.'))
ex('597163', 'Example 1: Predict the effect of a denaturing agent', fig('isopropyl-alcohol', 'Isopropyl alcohol.'), fig('isopropyl-alcohol-hl', 'The OH (polar) and the two CH<sub>3</sub> groups (nonpolar) are shaded.'))
ex('597164', 'Example 1: Alanine at three pH values', None, fig('Ala2-acid Ala2-zw Ala2-base', 'Alanine at the three pH values.'))
ex('597164', 'Example 2: Identify the tertiary interaction', *P3())
ex('597164', 'Example 3: Reading a peptide', fig('Ser-Gly-Val', 'The tripeptide at pH 7.4.'), fig('Ser-Gly-Val-hl', 'The two peptide bonds are shaded. N-term. is the N-terminus and C-term. is the C-terminus.'))
ex('597164', 'Example 4: Name a tripeptide and find its hydrolysis products', *ACG())
ex('597164', 'Example 5: Classify from the structure', *C3())
Q = '<sup>+</sup>H<sub>3</sub>N&ndash;CH'
for s, f, c in [(Q + '(CH<sub>3</sub>)&ndash;CO&ndash;NH&ndash;CH<sub>2</sub>&ndash;COO<sup>&minus;</sup>; the peptide bond', 'Ala-Gly', 'Ala-Gly at pH 7.4. Circle the shaded C(=O)&ndash;NH link: it is the peptide bond.'), (Q + '(CH<sub>2</sub>OH)&ndash;COOH (net +1)', 'Ser-pH1', 'Serine at pH 1.'), ('H<sub>2</sub>N&ndash;CH<sub>2</sub>&ndash;COO<sup>&minus;</sup> (net &minus;1)', 'Gly-pH12', 'Glycine at pH 12.'),
    ('Backbone first (N&ndash;C&ndash;CO three times', 'Ser-Gly-Lys', 'Ser-Gly-Lys at pH 7.4.'), ('Reactants: valine, ', 'valine-zw + serine-zw -> Val-Ser + water', 'The condensation of valine and serine. The new peptide bond is shaded.'), ('(a) The N-terminal residue carries &ndash;CH<sub>2</sub>SH', 'cysteine-zw + alanine-zw', '(b) The two products at pH 7.4.'),
    ('(a) Carboxyl group: the C(=O)O<sup>&minus;</sup> at the right', 'Asn-acid Asn-base', '(d) Asparagine well below and well above its pI.'), ('(a) A <strong>peptide bond</strong>, which is an <strong>amide</strong>', 'Gly-Ala', '(b) Gly-Ala. The peptide bond is shaded.')]: ans('597165', s, fig(f, c), 2)
# Problem 10.78: the two projections are shown in the question, and named in both copies of the answer
ans('597165', '(a) Drawing 1, amino group on the left, is <strong>L-valine</strong>', fig('val-fischer-L val-fischer-D', '(a) The NH<sub>3</sub><sup>+</sup> (shaded) is on the left in L-valine and on the right in D-valine.'), 2)
t = page('597165'); a = '(d) Why can glycine not be drawn this way?</p>'; assert t.count(a) == 1; P['597165'] = t.replace(a, a + '\n' + fig('val-fischer-1 val-fischer-2', 'Two Fischer projections of valine. The &alpha;-carbon is where the lines cross.'))
# Chapter 7 practice: questions that described a structure only in words now show it
def ques(p, end, f):
    t = page(p); assert t.count(end) == 1, (p, end, t.count(end)); P[p] = t.replace(end, end + '\n' + f)
ques('597133', '<p>Which name correctly describes a benzene ring carrying &ndash;NHCH<sub>2</sub>CH<sub>3</sub>?</p>', fig('ethylaniline-q', 'The compound to name.'))
ques('597133', '(c) Why is the hydrochloride salt used instead of the free amine?</p>', fig('dopamine', 'Dopamine, the free amine.'))
ques('597133', '(b) Which group is acidic and which is basic? (c) In what form is each group at pH 7.4?</p>', fig('paba', '<em>para</em>-Aminobenzoic acid (PABA), drawn without charges.'))
ques('597133', '(c) Which of the two drugs can be broken down by hydrolysis, and what bond is broken?</p>', fig('lidocaine acetaminophen', 'Lidocaine (the neutral amine form) and acetaminophen.'))
# ============ products for the "write the equation" and "give the products" answers
GAL = '<img alt="Haworth projection of beta-D-galactose: a six-membered ring with five OH groups in all. The OH on C4 is shaded." width="300" height="252" style="display:inline-block;max-width:100%;height:auto;margin:4px 8px;vertical-align:middle;" src="https://itsdrdan.github.io/textbook/figures/batchFH/beta-D-galactose.svg" />'
def prod(p, title, names, cap, inline=None, key=None, gal=False):
    """figure at the top of the answer in both copies (after any figure already there)"""
    f = fig(names, cap)
    if gal: f = f.replace('<figcaption>', '<span style="font-size:1.6em;font-weight:bold;vertical-align:middle;">+</span>' + GAL + '<figcaption>')
    for rx in ((inline or r'<p class="boxtitle">' + re.escape(title) + r'(?=</p>| <)') + r'(?:(?!<summary>).)*?<summary>Answer</summary><div>', r'<strong>' + re.escape(key or title) + r'(?=</strong>| \()(?:(?!</p>).)*</p><div>'):
        t = page(p); M = list(re.finditer(rx, t, re.S)); assert len(M) == 1, (p, title, rx, len(M)); i = M[0].end()
        if t.startswith('<figure', i): i = t.index('</figure>', i) + 9
        P[p] = t[:i] + f + t[i:]
    LOGX.append((p, 'answer: products, ' + title, 2))
IDX = r'<span id="Exercise_\.5C\(\.5CPageIndex\.7B1\.7D\.5C\)"></span>'
prod('597123', 'Exercise 1', 'tripropylamine', 'The base, tripropylamine.', IDX, 'Exercise 7.3.1')
prod('597123', 'Example 3, Your turn', 'lidocaine-plus', 'The N of the 3&deg; amine (shaded) carries the H<sup>+</sup>.', r'<strong>Your turn:</strong> Lidocaine', 'Example 3: Your turn')
prod('597127', 'Exercise 1', 'propanoic-acid + ammonia', '(a) The products from propanamide.', IDX, 'Exercise 7.7.1')
prod('597127', 'Exercise 1', 'hexanoic-acid + ammonia', '(b) The products from hexanamide.', IDX, 'Exercise 7.7.1'); LOGX.pop()
prod('597131', 'Exercise 3', 'acetic-acid + choline', 'The two products.')
prod('597132', 'Exercise 2', 'methylammonium-ion + hydroxide', 'The products.')
prod('597132', 'Exercise 4', 'benzoic-acid + methylammonium-chloride', 'The products.')
prod('597132', 'Exercise 7', 'lidocaine-plus lidocaine', 'The two forms of lidocaine: the ammonium ion (R<sub>3</sub>NH<sup>+</sup>) and the free amine (R<sub>3</sub>N).')
for n, f, c in [('7.11', 'N-ethylbutanamide-amide + water', 'The products. The new amide group is shaded.'), ('7.12', 'acetic-acid + dimethylammonium-chloride', ''), ('7.25', 'ethylammonium-chloride', 'The salt.'), ('7.26', 'dimethylammonium-chloride', 'The salt.'), ('7.27', 'trimethylammonium-bromide', 'The salt.'), ('7.28', 'anilinium-chloride', 'The salt.'),
    ('7.29', 'methylammonium-ion acetate', 'The two ions of the salt.'), ('7.30', 'propylammonium + hydroxide', ''), ('7.36', 'ethanoic-acid + ethylammonium-chloride', ''), ('7.37', 'butanoic-acid + ammonium-chloride', ''), ('7.38', 'benzoic-acid + dimethylammonium-chloride', ''), ('7.39', 'sodium-propanoate + dimethylamine', ''), ('7.40', 'sodium-benzoate + ammonia', ''), ('7.41', 'sodium-butanoate + ethylamine', ''),
    ('7.57', 'aminophenol + acetic-acid', '(c) The products.'), ('7.60', 'carbon-dioxide + ammonia-2', '(b) The products.'), ('7.71', 'butanoate trimethylammonium-ion', 'The two ions of the salt, trimethylammonium butanoate. No amide forms.')]: prod('597133', 'Problem ' + n, f, c or 'The products.')
def two(p, title, a, ca, b, cb): prod(p, title, a, ca); prod2(p, title, b, cb)
def prod2(p, title, b, cb): prod(p, title, b, cb); LOGX.pop()
two('597133', 'Problem 7.52', 'butanoic-acid + methylammonium-chloride', '(a) The products in acid.', 'sodium-butanoate + methylamine', '(b) The products in base.')
two('597133', 'Problem 7.58', 'disodium-salicylate + sodium-acetate', '(a) From aspirin in excess NaOH.', 'aminophenolate + sodium-acetate', '(a) From acetaminophen in excess NaOH.')
prod('597133', 'Problem 7.59', 'Gly-hcl + Ala-hcl', '(b) The two amino acids as they exist in acid.')
prod('597133', 'Cumulative Problem 7.2', 'methylammonium-chloride', '(a) The product.')
prod('597133', 'Cumulative Problem 7.3', 'acetic-acid + methylammonium-ion', '(c) The products of hydrolysis in acid.')
prod('597150', 'Exercise 2', 'tristearin', 'Tristearin. Every C=C is gone.')
prod('597151', 'Problem 9.11', 'glycerol + oleic-acid-3', 'The products.')
prod('597151', 'Problem 9.25', 'glycerol + lauric-acid-x3', 'The products.')
prod('597151', 'Problem 9.26', 'glycerol + myristic-acid-x3', 'The products.')
two('597151', 'Problem 9.59', 'palmitic-cond + cetyl-alcohol', '(b) The products in acid.', 'sodium-palmitate-cond + cetyl-alcohol', '(c) The products in base.')
prod('597151', 'Problem 9.60', 'sphingosine + acid-24', '(c) The three products. Galactose is drawn in its &beta; ring form; the shaded OH on C4 is what makes it different from glucose.', gal=True)
two('597151', 'Problem 9.65', 'glycerol + myristic-acid + palmitoleic-acid-p + palmitic-acid-p', '(a) The products in acid.', 'glycerol + sodium-myristate + sodium-palmitoleate + sodium-palmitate-1', '(b) The products in base.')
prod('597165', 'Problem 10.60', 'alanine-zw + cysteine-zw + glycine-zw', '(d) The three products of complete hydrolysis.')
prod('597165', 'Problem 10.66', 'aspartate-zw + phenylalanine-zw + methanol', '(c) The three products.')
# ============ write
R = {}; os.makedirs(H + '/preview', exist_ok=True)
for f in glob.glob(H + '/preview/*'): os.remove(f)
for p, t in sorted(P.items()):
    o = rd(p); add = 'details > summary' not in t
    if add: t = STY + t
    open(H + f'/preview/{p}.html', 'w', encoding='utf-8', newline='').write(t); R[p] = {'before': sha(o), 'after': sha(t)}
    print(p, 'style added' if add else '', 'buttons', t.count('<summary>Solution'), 'figs', t.count('batchFK/'), 'examples', o.count('class="box-example"'), t.count('class="box-example"'))
json.dump({'pages': R}, open(H + '/batchFK_2026-12-23.json', 'w'), indent=1)
un = set(FIG) - USED; print('unused', sorted(un))
for n in un: os.remove(f'{H}/figs/{n}.svg')
json.dump({'log': LOGX, 'edits': EDITS}, open(H + '/log.json', 'w'), indent=1); print(len(USED), 'figures', len([x for x in LOGX if not x[1].startswith('answer')]), 'examples', sum(1 for x in LOGX if x[2] is True), 'with structures', len([x for x in LOGX if x[1].startswith('answer')]), 'answers')
