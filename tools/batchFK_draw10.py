from molkit import *
# side chains hang straight down from the alpha carbon. each returns the list of its atoms.
def R(m, ca, k, ch=None):
    ci = 0; g = lambda i, a, el='C', o=1, c=0, **kw: m.g(i, a, el, o, c, show=True, **kw); L = m.L
    if k == 'G': return [g(ca, -90, 'H')]
    if k == 'A': return [g(ca, -90)]
    b = g(ca, -90); r = [b]
    if k == 'S': r += [g(b, -90, 'O')]
    elif k == 'C': r += [g(b, -90, 'S')]
    elif k == 'T': r += [g(b, 0, 'O'), g(b, -90)]
    elif k == 'V': r += [g(b, 0), g(b, -90)]
    elif k == 'L': c = g(b, -90); r += [c, g(c, 0), g(c, -90)]
    elif k == 'I': c = g(b, -90); r += [g(b, 0), c, g(c, -90)]
    elif k == 'D': c = g(b, -90); r += [c, g(c, 0, 'O', 2), g(c, -90, 'O', c=-1)]
    elif k == 'N': c = g(b, -90); r += [c, g(c, 0, 'O', 2), g(c, -90, 'N')]
    elif k == 'E': c = g(b, -90); d = g(c, -90); r += [c, d, g(d, 0, 'O', 2), g(d, -90, 'O', c=-1)]
    elif k == 'K':
        for _ in range(3): b = g(b, -90); r.append(b)
        r.append(g(b, -90, 'N', c=1 if ch is None else ch))
    elif k == 'F': r += m.ring(b, -90)
    return r
NM = dict(G='glycine', A='alanine', S='serine', C='cysteine', T='threonine', V='valine', L='leucine', I='isoleucine', D='aspartate', N='asparagine', E='glutamate', K='lysine', F='phenylalanine')
RT = dict(G='H', A='CH3', S='CH2OH', C='CH2SH', T='CH(OH)CH3', V='CH(CH3)2', L='CH2CH(CH3)2', I='CH(CH3)CH2CH3', D='CH2COO minus', N='CH2CONH2', E='CH2CH2COO minus', K='(CH2)4NH3 plus', F='CH2 and a benzene ring')
FM = dict(G='C2H5NO2', A='C3H7NO2', S='C3H7NO3', C='C3H7NO2S', T='C4H9NO3', V='C5H11NO2', L='C6H13NO2', I='C6H13NO2', D='C4H6NO4', N='C4H8N2O3', E='C5H8NO4', K='C6H15N2O2', F='C9H11NO2')
Q0 = dict(D=-1, E=-1, K=1)
def addH(f, d): x = pf(f); x['H'] += d; return ''.join(k + str(v) for k, v in x.items())
def aa(name, k, title, form='zw', shade=False, side=None, parts=False, who=None, ends=False):
    """amino acid: N on the left, carboxyl on the right, R below. form: zw, acid (both H+), base (both lost)"""
    m = Mol(L=42 if k != 'F' else 36, size=19); L = m.L; ca = m.a('C', 0, 0, show=True); n = m.g(ca, 180, 'N', ch=0 if form == 'base' else 1); c = m.g(ca, 0, show=True); o = m.g(c, 90, 'O', 2, L=38); x = m.g(c, 0, 'O', ch=0 if form == 'acid' else -1); h = m.g(ca, 90, 'H', L=36)
    r = R(m, ca, k, side)
    if shade: m.hi(*r)
    if ends: m.hi(n); m.hi(c, o, x)
    if parts:
        m.hi(n); m.hi(c, o, x); m.hi(*r); m.hi(ca); p = m.A[n]; m.note(p['x'] - 16, p['y'] + 30, 'amine'); m.note(m.A[c]['x'] + 20, m.A[c]['y'] - 38, 'carboxyl', 'start'); q = m.A[r[0]]; m.note(q['x'] - 22, q['y'] + 24, 'R group', 'end'); m.note(-24, -34, '\u03b1-carbon', 'end')
    dq = {'zw': 0, 'acid': 1, 'base': -1}[form]; f = addH(FM[k], dq); q = Q0.get(k, 0) + dq
    if side == 0: f = addH(f, -1); q -= 1
    if form == 'acid' and k in 'DE': raise ValueError
    en = {'zw': 'NH3 plus on the left and COO minus on the right', 'acid': 'NH3 plus on the left and COOH on the right', 'base': 'NH2 on the left and COO minus on the right'}[form]
    rt = RT[k].replace('NH3 plus', 'NH2') if side == 0 else RT[k]
    m.save(name, title, f'{who or NM[k][0].upper() + NM[k][1:]}: a central carbon with {en}, an H above, and the side chain {rt} below.' + (' The side chain is shaded.' if shade else '') + (' The amine group, carboxyl group, alpha carbon and R group are shaded and labeled.' if parts else '') + (' The two groups that changed or can change are shaded.' if ends else ''), f, q)
# 10.1
for k, l in zip('ESL', 'abc'):
    aa(f'aa-{l}', k, f'({l})', who=f'Amino acid ({l})'); aa(f'aa-{l}-hl', k, f'({l}) {NM[k]}', shade=True)
def thr():   # same layout as the figure in the problem: amine above, R group to the left, carboxyl to the right
    m = Mol(L=46, size=19); ca = m.a('C', show=True); n = m.g(ca, 90, 'N', ch=1); m.g(ca, -90, 'H', L=36); c = m.g(ca, 0, show=True, L=72); o = m.g(c, 90, 'O', 2, L=38); x = m.g(c, 0, 'O', ch=-1)
    b = m.g(ca, 180, show=True, L=54, o='d'); h = m.g(b, 90, 'O', L=40); e = m.g(b, 180, show=True)
    m.hi(n); m.hi(ca); m.hi(c, o, x); m.hi(b, h, e); m.note(6, -80, 'amine'); m.note(94, 32, 'carboxyl'); m.note(-76, 44, 'R group'); m.note(0, 60, '\u03b1-carbon')
    m.save('Thr-parts', 'threonine', 'Threonine with its parts shaded and labeled: the alpha carbon in the center, the amine group NH3 plus above it, the carboxyl group COO minus on the right, and the R group CH(OH)CH3 on the left.', 'C4H9NO3')
thr()
aa('Thr-acid', 'T', 'pH 1: net +1', 'acid', who='Threonine at pH 1'); aa('Thr-base', 'T', 'pH 11: net \u22121', 'base', who='Threonine at pH 11')
# 10.2
aa('Gly-zw', 'G', 'glycine at neutral pH', who='Glycine at neutral pH')
for k, p1, p2 in (('V', None, None),):
    aa('Val-cation', k, '(a) cation: net +1', 'acid', who='The valine cation'); aa('Val-anion', k, '(b) anion: net \u22121', 'base', who='The valine anion')
for nm, a, b, c in (('Ala', 'pH 2: net +1', 'pH 6: net 0', 'pH 10: net \u22121'), ('Ala2', 'pH 1: net +1', 'pH 7.4: net 0', 'pH 12: net \u22121')):
    for t, f in zip((a, b, c), ('acid', 'zw', 'base')): aa(f'{nm}-{f}', 'A', t, f, who='Alanine at ' + t.split(':')[0])
aa('Lys-acid', 'K', 'pH 1: net +2', 'acid', who='Lysine at pH 1'); aa('Lys-zw', 'K', 'pH 7.4: net +1', who='Lysine at pH 7.4'); aa('Lys-base', 'K', 'pH 12: net \u22121', 'base', side=0, who='Lysine at pH 12')
m = Mol(L=42, size=18); ca = m.a('C', show=True); m.g(ca, 90, 'H', L=36); n = m.t(ca, 180, '\u03b1-amino', 'NH2', 'end', L=26, color=BLUE); c = m.t(ca, 0, '\u03b1-carboxyl', 'CO2H', 'start', L=26, color=RED); b = ca
for _ in range(4): b = m.g(b, -90, show=True, L=38)
m.t(b, 0, 'side-chain amino', 'NH2', 'start', L=52, color=BLUE)
m.save('Lys-groups', 'the three groups of lysine', 'Lysine drawn without charges: a central carbon with an H, the alpha-amino group on the left, the alpha-carboxyl group on the right, and four CH2 groups below that end in the side-chain amino group.', 'C6H14N2O2')
# 10.9 practice
aa('Ser-pH1', 'S', 'serine at pH 1', 'acid', who='Serine at pH 1'); aa('Gly-pH12', 'G', 'glycine at pH 12', 'base', who='Glycine at pH 12')
for k in 'ACGVS': aa(NM[k] + '-zw', k, NM[k])
aa('Asn-acid', 'N', 'below the pI: net +1', 'acid', who='Asparagine below its pI'); aa('Asn-base', 'N', 'above the pI: net \u22121', 'base', who='Asparagine above its pI')
# ---------- peptides at pH 7.4
def pep(name, seq, title, bonds=False, ends=False, rs=False, circle=False, L=37, who=None, seg=False, extra=''):
    L = 35 if ends else L; m = Mol(L=L, size=18); prev = None; N = None; Rs = []; PB = []
    for i, k in enumerate(seq):
        n = m.a('N', 0, 0, 1) if prev is None else m.g(prev, 0, 'N')
        if prev is not None: PB.append((prev, po, n))
        N = N if N is not None else n
        ca = m.g(n, 0, show=True); m.g(ca, 90, 'H', L=34); Rs.append(R(m, ca, k)); c = m.g(ca, 0, show=True); po = m.g(c, 90, 'O', 2, L=36); prev = c
    x = m.g(prev, 0, 'O', ch=-1)
    if bonds: [m.hi(*p) for p in PB]
    if rs: [m.hi(*r) for r in Rs]
    if ends: m.note(m.A[N]['x'] - 32, -62, 'N-term.', 'start'); m.note(m.A[x]['x'] + 20, -62, 'C-term.', 'end')
    f = {}; q = 0
    for k in seq:
        for e, v in pf(FM[k]).items(): f[e] = f.get(e, 0) + v
        q += Q0.get(k, 0)
    f['H'] -= 2 * (len(seq) - 1); f['O'] -= len(seq) - 1
    m.save(name, title, f"{who or 'Structure of the peptide'}: from left to right, NH3 plus, then {len(seq)} amino acid units joined by C(=O)-NH links, then COO minus. The side chains in order are {', '.join(RT[k] for k in seq)}." + (f" The {len(PB)} C(=O)-NH link{'s are' if len(PB) > 1 else ' is'} shaded." if bonds else '') + (' The side chains are shaded.' if rs else '') + (' The N-terminus is labeled at the left end and the C-terminus at the right end.' if ends else '') + extra, ''.join(e + str(v) for e, v in f.items()), q, wmax=440)
pep('Ile-Phe-Leu', 'IFL', 'Ile-Phe-Leu', L=38); pep('Ile-Phe-Leu-hl', 'IFL', 'All three side chains are nonpolar', rs=True, L=38)
pep('Ala-Cys-Gly', 'ACG', 'Ala-Cys-Gly'); pep('Ala-Cys-Gly-hl', 'ACG', 'Ala-Cys-Gly: 2 peptide bonds', True, True)
pep('Ser-Gly-Val', 'SGV', 'Ser-Gly-Val'); pep('Ser-Gly-Val-hl', 'SGV', 'Ser-Gly-Val: 2 peptide bonds', True, True)
pep('Ala-Gly', 'AG', 'Ala-Gly at pH 7.4', True); pep('Gly-Ala', 'GA', 'Gly-Ala', True); pep('Val-Ser', 'VS', 'Val-Ser', True); pep('Cys-Ala', 'CA', 'the dipeptide')
pep('Ser-Gly-Lys', 'SGK', 'Ser-Gly-Lys at pH 7.4: net +1')
# Lys-Gly-Asp-Ala-Phe as a zigzag backbone, in two parts so the labels stay full size on a phone; the cut is the Asp-Ala peptide bond
def penta(part):
    L = 29; m = Mol(L=L, size=19); d = 30; q = []; Rz = []; n = m.a('N', ch=2 - part); PB = []; seq = ('KGD', 'AF')[part - 1]; cur = n
    if part == 2: m.t(n, 150, 'to Asp', '', 'end', L=24, color=GRAY)
    def step(el='C', o=None):
        nonlocal cur, d
        cur = m.g(cur, d, el, o=o); up = d > 0; d = -d; return cur, (90 if up else -90)
    for i, k in enumerate(seq):
        if i: nn, s = step('N'); PB.append((c, ox, nn))
        ca, s = step(); c, s2 = step(); r = ca
        ox = m.g(c, s2, 'O', 2)
        if k == 'K':
            r = m.g(ca, 90); r = m.g(r, 30); r = m.g(r, 90); r = m.g(r, 150); e = m.g(r, 90, 'N', ch=1); q.append(e)
        elif k == 'D': r = m.g(ca, s); r = m.g(r, s); m.g(r, 30 if s > 0 else -30, 'O', 2); e = m.g(r, 150 if s > 0 else -150, 'O', ch=-1); q.append(e)
        elif k == 'A': m.g(ca, s, show=False)
        elif k == 'F': r = m.g(ca, s); m.ring(r, s)
        p = m.A[ca]; Rz.append((p['x'], p['y'], s, dict(K='Lys', G='Gly', D='Asp', A='Ala', F='Phe')[k]))
    if part == 1: e = m.t(cur, d, '', '', 'start', L=26); m.note(m.A[e]['x'] + 5, m.A[e]['y'] - 13, 'to Ala', size=19, color=GRAY); q.append(n)
    else: q.append(m.g(cur, d, 'O', ch=-1))
    for e in q: m.hi(e)
    for x0, y0, s, t in Rz: m.note(x0, y0 + (33 if s > 0 else -33), t)
    if part == 1: m.save('KGDAF-1', 'Part 1: Lys-Gly-Asp', 'Part 1 of the pentapeptide Lys-Gly-Asp-Ala-Phe at pH 7.4: Lys, Gly and Asp, each labeled. The C=O of Asp continues to Ala in part 2. Three charged groups are shaded: NH3 plus at the N-terminus, NH3 plus on the lysine side chain and COO minus on the aspartate side chain.', 'C12H22N4O5', 1)
    else: m.save('KGDAF-2', 'Part 2: Ala-Phe', 'Part 2 of the pentapeptide Lys-Gly-Asp-Ala-Phe at pH 7.4: Ala and Phe, each labeled. The NH of Ala continues to Asp in part 1. One charged group is shaded: COO minus at the C-terminus.', 'C12H14N2O3', -1)
penta(1); penta(2)
# ---------- side-chain pairs
PAIR = {}
def pair(name, l, r, title, alt, kind=None, f=None, q=0):
    """two side chains facing each other; gray bars are the protein backbone"""
    m = Mol(L=30, size=18); bars = []
    def bar(x, dr=1): m.box.append(f'<line x1="{x}" y1="-46" x2="{x}" y2="46" stroke="#8a94a6" stroke-width="7" stroke-linecap="round"/>'); m.X.append((x + (-4 if dr > 0 else 4), 62, 'chain', GRAY, 17, 'start' if dr > 0 else 'end')); m.X.append((x, -50, ' ', GRAY, 17, 'middle'))
    def left(k):
        """chain grows to the right from x=0"""
        s = m.a('C', 40, 0, show=True, o='r'); bar(0); m.box.append(f'<line x1="4" y1="0" x2="29" y2="0" stroke="{INK}" stroke-width="2.4"/>'); g = lambda i, a, el='C', o=1, c=0, **kw: m.g(i, a, el, o, c, show=True, **kw)
        return s, g
    G = lambda i, a, el='C', o=1, c=0, L=None, oo=None: m.g(i, a, el, o, c, show=True, L=L, o=oo)
    free = []   # atoms bonded to the backbone lose one H (the bar bond)
    def side(k, x, dr):
        """dr=+1: backbone on the left, chain grows right. returns (contact atom, all atoms)"""
        E = 0 if dr > 0 else 180; bar(x, dr); s = m.a('C', x + dr * 30, 0, show=True, o='u' if k != 'V' else 'u'); m.A[s]['ext'] = 1
        m.box.append(f'<line x1="{x+dr*4}" y1="0" x2="{x+dr*20}" y2="0" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>'); r = [s]
        up = lambda a: a if dr > 0 else 180 - a
        if k == 'E': c = G(s, E, oo='u'); d = G(c, E); r += [c, d, G(d, 90, 'O', 2)]; e = G(d, up(-40), 'O', c=-1); r.append(e); return e, r
        if k == 'D': d = G(s, E); r += [d, G(d, 90, 'O', 2)]; e = G(d, up(-40), 'O', c=-1); r.append(e); return e, r
        if k == 'R': a = G(s, E, oo='u'); b = G(a, E, oo='u'); n = G(b, E, 'N', oo='u'); c = G(n, E); n1 = G(c, 90, 'N', oo='r' if dr > 0 else 'l'); n2 = G(c, up(-40), 'N', 2, 1); r += [a, b, n, c, n1, n2]; return n2, r
        if k == 'K':
            c = s
            for _ in range(3): c = G(c, E, oo='u'); r.append(c)
            n = G(c, E, 'N', c=1); r.append(n); return n, r
        if k == 'F': rr = m.ring(s, E); r += rr; return rr[3], r
        if k == 'V': r += [G(s, 90, oo='r' if dr > 0 else 'l'), G(s, -90, oo='r' if dr > 0 else 'l')]; m.A[s]['o'] = 'r' if dr > 0 else 'l'; return s, r
        if k == 'L': c = G(s, E); m.A[c]['o'] = 'r' if dr > 0 else 'l'; r += [c, G(c, 90), G(c, -90)]; return c, r
        if k == 'S': o = G(s, E, 'O'); r.append(o); h = G(o, E, 'H', L=32); r.append(h); return h, r
        if k == 'T': m.A[s]['o'] = 'd'; r.append(G(s, 90)); o = G(s, E, 'O'); h = G(o, E, 'H', L=32); r += [o, h]; return h, r
        if k in 'NQ':
            c = s
            if k == 'Q': c = G(c, E, oo='u'); r.append(c)
            c = G(c, E); n = G(c, 90, 'N', oo='r' if dr > 0 else 'l'); o = G(c, E, 'O', 2); r += [c, n, o]; return o, r
        if k == 'C': x_ = G(s, E, 'S'); r.append(x_); return x_, r
    a, ra = side(l, 0, 1); xa = max(m.A[i]['x'] for i in ra); PAIRGAP = {'salt': 84, 'hb': 54, 'hyd': 84 if l == 'L' else 56, 'ss': 42, None: 80}[kind]
    k0 = len(m.A); b, rb = side(r, 400, -1); xb = min(m.A[i]['x'] for i in rb); sh = xa + PAIRGAP - xb
    for i in range(k0, len(m.A)): m.A[i]['x'] += sh
    m.B = [(i, j, o, (z[0] + sh, z[1]) if z and i >= k0 else z) for i, j, o, z in m.B]
    fix = lambda s: re.sub(r'(x1|x2)="([\d.]+)"', lambda g: f'{g[1]}="{float(g[2])+sh:.1f}"', s)
    m.box = [b_ if ix < 2 else fix(b_) for ix, b_ in enumerate(m.box)]; m.X = [t if ix < 2 else (t[0] + sh, *t[1:]) for ix, t in enumerate(m.X)]
    if kind == 'hb': m.dash(a, b)
    if kind == 'salt': m.dash(a, b, 1.25, 2.1)
    if kind == 'ss': m.b(a, b); m.hi(a, b)
    if kind == 'salt': m.hi(a); m.hi(b)
    if kind == 'hyd': m.hi(*ra); m.hi(*rb)
    if kind == 'hb': m.hi(a, a - 1); m.hi(b)
    ff, qq = m.formula(); SC = dict(E=('C3H4O2', -1), R=('C4H11N3', 1), F=('C7H7', 0), V=('C3H7', 0), S=('CH3O', 0), N=('C2H4NO', 0), C=('CH2S', 0), D=('C2H2O2', -1), K=('C4H11N', 1), T=('C2H5O', 0), Q=('C3H6NO', 0), L=('C4H9', 0))
    want = {}
    for z_ in (l, r):
        for e_, n_ in pf(SC[z_][0]).items(): want[e_] = want.get(e_, 0) + n_
    assert pf(ff) == want and qq == SC[l][1] + SC[r][1], (name, ff, want); PAIR[name] = (ff, qq); m.save(name, title, alt, ff, qq, wmax=440)
BB = ' The gray bars are the protein chain.'
def pp(n, l, r, L, RR, kind, t0, t1, d0, d1):
    if t0: pair(n, l, r, t0, d0 + BB)
    pair(n + '-hl', l, r, t1, d1 + BB, kind)
GLU = 'glutamate side chain, CH2CH2COO minus'; ARG = 'arginine side chain, three CH2 groups and a C bonded to three N atoms with a plus charge'
pp('Glu-Arg', 'E', 'R', 0, 0, 'salt', '(a) Glu and Arg', '(a) salt bridge', f'Two side chains facing each other: {GLU}, and {ARG}.', 'Glutamate O minus and arginine N plus, both shaded, face each other with a dotted line between them: a salt bridge.')
pp('Phe-Val', 'F', 'V', 0, 0, 'hyd', '(b) Phe and Val', '(b) hydrophobic interaction', 'Two side chains facing each other: phenylalanine, CH2 and a benzene ring, and valine, CH(CH3)2.', 'The phenylalanine ring and the valine CH(CH3)2 group, both shaded, are packed against each other: a hydrophobic interaction.')
pp('Ser-Asn', 'S', 'N', 0, 0, 'hb', '(c) Ser and Asn', '(c) hydrogen bond', 'Two side chains facing each other: serine, CH2OH, and asparagine, CH2CONH2.', 'The serine O-H and the C=O of asparagine, both shaded, with a dotted line from H to O: a hydrogen bond.')
pp('Cys-Cys', 'C', 'C', 0, 0, 'ss', None, 'Cys 14 and Cys 72: disulfide bond', '', 'Two cysteine side chains joined by a covalent S-S bond, shaded: a disulfide bond.')
pp('Asp-Lys', 'D', 'K', 0, 0, 'salt', None, 'Asp 30 and Lys 95: salt bridge', '', 'Aspartate O minus and lysine NH3 plus, both shaded, with a dotted line between them: a salt bridge.')
pp('Thr-Gln', 'T', 'Q', 0, 0, 'hb', None, 'Thr 41 and Gln 58: hydrogen bond', '', 'The threonine O-H and the C=O of glutamine, both shaded, with a dotted line from H to O: a hydrogen bond.')
pp('Leu-Val', 'L', 'V', 0, 0, 'hyd', None, 'Leu and Val: hydrophobic interaction', '', 'The leucine and valine side chains, both hydrocarbon and both shaded, packed against each other: a hydrophobic interaction.')
print(PAIR)
# 10.8 isopropyl alcohol
def ipa(hl):
    m = Mol(L=42); c = m.a('C', show=True, o='d'); o = m.g(c, 90, 'O'); a = m.g(c, 180, show=True); b = m.g(c, 0, show=True)
    if hl: m.hi(o); p = m.A[o]; m.note(p['x'] + 36, p['y'], 'polar', 'start'); m.note(0, 50, 'nonpolar CH_ groups'.replace('_', '3') if 0 else 'nonpolar ends'); m.hi(a); m.hi(b)
    m.save('isopropyl-alcohol' + '-hl' * hl, 'isopropyl alcohol', 'Structure of isopropyl alcohol: a CH bonded to OH and to two CH3 groups.' + (' The OH, labeled polar, and the CH3 groups, labeled nonpolar, are shaded.' if hl else ''), 'C3H8O')
ipa(0); ipa(1)

def fischer(name, title, left, hl=0):   # valine as a Fischer projection: the alpha carbon is where the lines cross; side 'under' = the bond meets the first letter
    m = Mol(L=54, size=20); c = m.a('C'); t = m.t(c, 90, 'COO', 'CO2', 'under', L=48); m.A[t]['ch'] = -1; m.t(c, -90, 'CH(CH3)2', 'C3H7', 'under', L=48)
    n = m.g(c, 180 if left else 0, 'N', ch=1); m.g(c, 0 if left else 180, 'H')
    if hl: m.hi(n)
    m.save(name, title, 'Fischer projection of valine%s: COO minus at the top, CH(CH3)2 at the bottom, NH3 plus on the %s and H on the %s.%s' % ((' labeled ' + title if hl else ', ' + title), *(('left', 'right') if left else ('right', 'left')), ' The NH3 plus is shaded.' if hl else ''), 'C5H11NO2')
fischer('val-fischer-1', 'drawing 1', 1); fischer('val-fischer-2', 'drawing 2', 0); fischer('val-fischer-L', '1: L-valine', 1, 1); fischer('val-fischer-D', '2: D-valine', 0, 1)
aa('Gly-hcl', 'G', 'glycine in acid', 'acid', who='Glycine in acid'); aa('Ala-hcl', 'A', 'alanine in acid', 'acid', who='Alanine in acid')
aa('aspartate-zw', 'D', 'aspartate', who='Aspartate'); aa('phenylalanine-zw', 'F', 'phenylalanine', who='Phenylalanine')
