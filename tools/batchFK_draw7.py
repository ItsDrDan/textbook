from molkit import *
def zig(m, i, n, d=-30):
    """add n carbons zigzag from atom i; returns ids"""
    r = []
    for _ in range(n): i = m.g(i, d); r.append(i); d = -d
    return r
AR = 'a benzene ring'
# ---------- 7.1
def amine(name, groups, hl, title, alt, f):
    """skeletal amine: N at the origin, groups = [(first angle, zigzag [angles])]"""
    m = Mol(); n = m.a('N')
    for angs in groups:
        i = n
        for a in angs: i = m.g(i, a)
    if hl: m.hi(n)
    m.save(name, title, alt, f)
for h in (0, 1):
    s = '-hl' if h else ''; k = ' The N is shaded.' if h else ''
    if h:
        amine('propylamine-hl', [[150, 210, 150]], 1, '(a) 1 carbon on N', 'Skeletal structure of propylamine: a three-carbon chain ending in NH2. One carbon is bonded to N.' + k, 'C3H9N')
        amine('ethyldimethylamine-hl', [[150, 210], [30], [-90]], 1, '(b) 3 carbons on N', 'Skeletal structure of ethyldimethylamine: N bonded to an ethyl group and two methyl groups. Three carbons are bonded to N.' + k, 'C4H11N')
        amine('diethylamine-hl', [[150, 210], [30, -30]], 1, '(c) 2 carbons on N', 'Skeletal structure of diethylamine: NH between two ethyl groups. Two carbons are bonded to N.' + k, 'C4H11N')
        amine('methylpropylamine-hl', [[150, 210, 150], [30]], 1, '(d) 2 carbons on N', 'Skeletal structure of methylpropylamine: NH between a propyl group and a methyl group. Two carbons are bonded to N.' + k, 'C4H11N')
    amine('ethylmethylamine' + s, [[150, 210], [30]], h, '2 carbons on N: 2°' if h else None, 'Skeletal structure: NH between a two-carbon group and a one-carbon group.' + k, 'C3H9N')
amine('dipropylamine', [[150, 210, 150], [30, -30, 30]], 0, 'dipropylamine', 'Skeletal structure of dipropylamine: NH between two three-carbon chains.', 'C6H15N')
m = Mol(); n = m.a('N'); m.g(m.g(n, 150), 210); c = m.g(n, 30); m.g(c, 90); m.g(c, -30)
m.save('ethylisopropylamine', '(a) ethylisopropylamine', 'Skeletal structure of ethylisopropylamine: NH between an ethyl group and an isopropyl group.', 'C5H13N')
amine('diethylpropylamine', [[150, 210], [-90, -150], [30, -30, 30]], 0, '(b) diethylpropylamine', 'Skeletal structure of diethylpropylamine: N bonded to two ethyl groups and one propyl group.', 'C7H17N')
def aryl(name, title, alt, f, subs, hl=(), nums=False, top='N'):
    """benzene with NH2 at the top; subs {position: function(m, atom, outward angle)}"""
    m = Mol(); R = m.ring(None, -90); n = m.g(R[0], 90, 'N'); ids = {'N': n}
    for p, fn in subs.items(): ids[p] = fn(m, R[p - 1], 90 + 60 * (p - 1))
    for h in hl: m.hi(*(ids[h] if isinstance(ids[h], tuple) else (ids[h],)))
    if nums:
        for k in range(6): m.num(R[k], k + 1, 90 + 60 * k + 180, 17)
    m.save(name, title, alt, f)
at = lambda el: (lambda m, i, a: m.g(i, a, el))
P3 = lambda el: {5: at(el)}   # drawn on the right-hand meta carbon
aryl('chloroaniline', None, 'A benzene ring with NH2 at the top and Cl on another ring carbon, with one ring carbon between them.', 'C6H6ClN', P3('Cl'))
def meta(name, el, title, alt, f):
    m = Mol(L=46); R = m.ring(None, -90); n = m.g(R[0], 90, 'N'); x = m.g(R[4], -30, el); m.hi(n); m.hi(x)
    for k, v in zip((0, 5, 4, 3, 2, 1), range(1, 7)): p = m.A[R[k]]; m.note(p['x'] * .58, p['y'] * .58, str(v), color=GRAY)
    m.save(name, title, alt, f)
meta('chloroaniline-num', 'Cl', '3-chloroaniline', '3-Chloroaniline: a benzene ring numbered 1 to 6. NH2 is on ring carbon 1 and Cl is on ring carbon 3. Both groups are shaded.', 'C6H6ClN')
meta('bromoaniline-num', 'Br', '3-bromoaniline', '3-Bromoaniline: a benzene ring numbered 1 to 6. NH2 is on ring carbon 1 and Br is on ring carbon 3. Both groups are shaded.', 'C6H6BrN')
def ipr(m, i, a): c = m.g(i, a); m.g(c, a + 60); m.g(c, a - 60); return c
aryl('isopropylaniline', 'p-isopropylaniline', 'p-Isopropylaniline: a benzene ring with NH2 at the top and an isopropyl group directly across the ring at the bottom.', 'C9H13N', {4: ipr})
m = Mol(); c1 = m.a('C'); m.g(c1, 150, 'Cl'); c2 = m.g(c1, 30); n = m.g(c2, 90, 'N'); c3 = m.g(c2, -30); e = m.g(c3, -90); m.g(e, -30); C = [c1, c2, c3] + zig(m, c3, 4, 30)
for k, (i, a) in enumerate(zip(C, (-90, -90, 90, -90, 90, -90, 90)), 1): m.num(i, k, a)
m.save('chloroethylheptanamine', '1-chloro-3-ethyl-2-heptanamine', '1-Chloro-3-ethyl-2-heptanamine: a seven-carbon chain numbered 1 to 7, with Cl on C1, NH2 on C2 and an ethyl group on C3.', 'C9H20ClN')
for k, nm in enumerate(('methyl', 'dimethyl', 'trimethyl', 'tetramethyl'), 1):
    m = Mol(L=38); n = m.a('N', ch=1)
    for j, a in enumerate((180, 0, 90, -90)):
        if j < k: m.g(n, a, 'C', show=True)
        else: m.g(n, a, 'H')
    m.save(nm + 'ammonium', '(%s)' % 'abcd'[k - 1], 'Ion (%s): a nitrogen with a positive charge, bonded to %d CH3 group%s and %d H atom%s.' % ('abcd'[k - 1], k, 's' * (k > 1), 4 - k, 's' * (4 - k != 1)), 'C%dH%dN' % (k, 4 + 2 * k), 1)
# ---------- shared pieces: acids, salts, amines, amides
def acyl(m, n, hl=False):
    """acyl chain of n carbons ending at the C=O; returns C=O carbon, O"""
    i = m.a('C'); d = -30 if n % 2 == 0 else 30   # last step always goes up to C=O
    d = 30 if (n - 1) % 2 else -30
    for _ in range(n - 1): i = m.g(i, d); d = -d
    return i, m.g(i, 90, 'O', 2)
def acid(name, n, title, alt, f, salt=False, metal=None, hl=False):
    m = Mol(); c, o = acyl(m, n); x = m.g(c, -30, 'O', ch=-1 if salt else 0)
    if metal: p = m.A[x]; m.a(metal, p['x'] + 40, p['y'], 1)
    if hl: m.hi(c, o, x)
    m.save(name, title, alt, f, -1 if salt and not metal else 0)
acid('acetic-acid', 2, 'acetic acid', 'Skeletal structure of acetic acid: CH3 bonded to a carbon with C=O and OH.', 'C2H4O2')
acid('acetate', 2, 'acetate ion', 'Skeletal structure of the acetate ion: CH3 bonded to a carbon with C=O and O minus.', 'C2H3O2', True)
acid('propanoic-acid', 3, 'propanoic acid', 'Skeletal structure of propanoic acid: a three-carbon chain ending in C=O with OH.', 'C3H6O2')
acid('propanoate', 3, 'propanoate ion', 'Skeletal structure of the propanoate ion: a three-carbon chain ending in C=O with O minus.', 'C3H5O2', True)
acid('sodium-propanoate', 3, 'sodium propanoate', 'Skeletal structure of sodium propanoate: a three-carbon chain ending in C=O with O minus, beside Na plus.', 'C3H5NaO2', True, 'Na')
def nsub(m, n, groups):
    for angs in groups:
        i = n
        for a in angs: i = m.g(i, a)
def amide(name, n, groups, title, alt, f, hl=None, cut=False):
    m = Mol(); c, o = acyl(m, n); N = m.g(c, -30, 'N'); nsub(m, N, groups)
    if hl == 'amide': m.hi(c, o, N)
    if hl == 'bond': m.hi(c, N)
    if hl == 'dbl': m.hi(o); m.hi(N)
    m.save(name, title, alt, f)
def bz(name, groups, title, alt, f, end='N', ch=0, metal=None, hl=None):
    m = Mol(); c = m.a('C'); m.ring(c, -150); o = m.g(c, 90, 'O', 2); N = m.g(c, -30, end, ch=ch)
    nb = nsub(m, N, groups)
    if metal: p = m.A[N]; m.a(metal, p['x'] + 40, p['y'], 1)
    if hl == 'amide': m.hi(c, o, N)
    if hl == 'bond': m.hi(c, N)
    if hl == 'N':
        ids = [j for i, j, _, _ in m.B if i == N]; m.hi(N, *[x for x in range(N, len(m.A))])
    m.save(name, title, alt, f)
S = ' The C=O and the N (the amide group) are shaded.'; SB = ' The bond between the C=O carbon and N is shaded: it is the one that breaks.'
amide('ethanamide', 2, [], 'ethanamide', 'Skeletal structure of ethanamide: CH3 bonded to C=O with NH2.', 'C2H5NO')
for h in ('', 'amide', 'dbl'):
    amide('N-methylethanamide' + ('-' + h if h else ''), 2, [[30]], 'N-methylethanamide', 'Skeletal structure of N-methylethanamide: CH3 bonded to C=O, then NH, then CH3.' + {'': '', 'amide': S, 'dbl': ' The O of C=O and the NH are shaded.'}[h], 'C3H7NO', h or None)
amide('N-methylpropanamide', 3, [[30]], 'N-methylpropanamide', 'Skeletal structure of N-methylpropanamide: a three-carbon chain ending in C=O, then NH, then CH3.', 'C4H9NO')
amide('NN-dimethylbutanamide', 4, [[30], [-90]], 'N,N-dimethylbutanamide', 'Skeletal structure of N,N-dimethylbutanamide: a four-carbon chain ending in C=O, then N with two CH3 groups.', 'C6H13NO')
amide('butanamide', 4, [], '(a) butyramide', 'Skeletal structure of butyramide: a four-carbon chain ending in C=O with NH2.', 'C4H9NO')
bz('benzamide', [], '(b) benzamide', 'Structure of benzamide: a benzene ring bonded to C=O with NH2.', 'C7H7NO')
bz('N-methylbenzamide', [[30]], 'N-methylbenzamide', 'Structure of N-methylbenzamide: a benzene ring bonded to C=O, then NH, then CH3.', 'C8H9NO')
amide('N-ethylpropanamide', 3, [[30, -30]], 'N-ethylpropanamide', 'Skeletal structure of N-ethylpropanamide: a three-carbon chain ending in C=O, then NH, then an ethyl group.', 'C5H11NO')
amide('N-ethylpropanamide-bond', 3, [[30, -30]], 'Cut the shaded bond', 'N-ethylpropanamide.' + SB, 'C5H11NO', 'bond')
amide('N-ethylpropanamide-amide', 3, [[30, -30]], '(a) N-ethylpropanamide', 'N-ethylpropanamide: a three-carbon chain ending in C=O, then NH, then an ethyl group.' + S, 'C5H11NO', 'amide')
amide('NN-diethylpropanamide-amide', 3, [[30, -30], [-90, -30]], '(b) N,N-diethylpropanamide', 'N,N-diethylpropanamide: a three-carbon chain ending in C=O, then N with two ethyl groups.' + S, 'C7H15NO', 'amide')
bz('N-ethylbenzamide', [[30, -30]], 'N-ethylbenzamide', 'Structure of N-ethylbenzamide: a benzene ring bonded to C=O, then NH, then an ethyl group.', 'C9H11NO')
bz('N-ethylbenzamide-bond', [[30, -30]], 'Cut the shaded bond', 'N-ethylbenzamide.' + SB, 'C9H11NO', hl='bond')
bz('benzoic-acid', [], 'benzoic acid', 'Structure of benzoic acid: a benzene ring bonded to C=O with OH.', 'C7H6O2', 'O')
bz('sodium-benzoate', [], 'sodium benzoate', 'Structure of sodium benzoate: a benzene ring bonded to C=O with O minus, beside Na plus.', 'C7H5NaO2', 'O', -1, 'Na')
bz('ethylmethylbenzamide', [[30, -30], [-90]], None, 'A benzene ring bonded to C=O, then N. The N carries a one-carbon group and a two-carbon group.', 'C10H13NO')
bz('ethylmethylbenzamide-hl', [[30, -30], [-90]], 'N-ethyl-N-methylbenzamide', 'N-ethyl-N-methylbenzamide. The N, its ethyl group and its methyl group are shaded: both groups are on nitrogen.', 'C10H13NO', hl='N')
m = Mol(); c = m.a('C'); m.g(c, 90); m.g(c, 210); k = m.g(c, -30); m.g(k, -90, 'O', 2); n = m.g(k, 30, 'N'); m.g(n, -30)
m.num(k, 1, 90); m.num(c, 2, -90)
m.save('N2-dimethylpropanamide', 'N,2-dimethylpropanamide', 'Skeletal structure of N,2-dimethylpropanamide: C1 is the C=O, C2 carries a methyl group, and the NH carries a methyl group.', 'C5H11NO')
def ammon(name, groups, title, alt, f, ch=1, metal=None, hl=False, sh=False):
    m = Mol(); n = m.a('N', ch=ch); nsub(m, n, groups)
    if metal: xs = max(a['x'] for a in m.A); m.a(metal, xs + 42, m.A[n]['y'], -1)
    if hl: m.hi(n)
    m.save(name, title, alt, f, ch + (-1 if metal else 0))
ammon('ethylmethylammonium', [[150, 210], [30]], 'cation', 'The cation: NH2 with a positive charge, between a two-carbon group and a one-carbon group.', 'C3H10N')
ammon('ethylmethylamine-name', [[150, 210], [30]], 'ethylmethylamine', 'Skeletal structure of ethylmethylamine: NH between an ethyl group and a methyl group.', 'C3H9N', 0)
def small(name, k, title, alt, f, ch=0, cl=False, hl=False):
    """N with k CH3 groups written out"""
    m = Mol(L=40); n = m.a('N', ch=ch)
    for a in ((180,), (180, 0), (180, 0, -90))[k - 1]: m.g(n, a, show=True)
    if ch: m.g(n, 90, 'H')
    if cl: m.a('Cl', 98, 0, -1)
    if hl: m.hi(n, len(m.A) - (2 if cl else 1))
    m.save(name, title, alt, f, 0 if cl else ch)
small('trimethylamine', 3, 'trimethylamine', 'Structure of trimethylamine: N bonded to three CH3 groups.', 'C3H9N')
small('trimethylammonium-chloride', 3, 'trimethylammonium chloride', 'Structure of trimethylammonium chloride: N with a positive charge, bonded to three CH3 groups and one H, beside Cl minus. The N and its new H are shaded.', 'C3H10ClN', 1, True, True)
m = Mol(L=40); c = m.a('C', show=True); m.g(c, 0, 'N'); m.save('methylamine', 'methylamine', 'Structure of methylamine: CH3 bonded to NH2.', 'CH5N')
ammon('ethylamine', [[150, 210]], 'ethylamine', 'Skeletal structure of ethylamine: a two-carbon chain ending in NH2.', 'C2H7N', 0)
ammon('ethylamine-a', [[150, 210]], '(a) ethylamine', 'Skeletal structure of ethylamine: a two-carbon chain ending in NH2.', 'C2H7N', 0)
ammon('diethylamine-b', [[150, 210], [30, -30]], '(b) diethylamine', 'Skeletal structure of diethylamine: NH between two ethyl groups.', 'C4H11N', 0)
ammon('triethylamine-c', [[150, 210], [30, -30], [-90, -150]], '(c) triethylamine', 'Skeletal structure of triethylamine: N bonded to three ethyl groups.', 'C6H15N', 0)
m = Mol(); n = m.a('N', ch=1); nsub(m, n, [[150, 210], [30, -30], [-90, -150]]); h = m.g(n, 90, 'H', L=36)
m.save('triethylammonium', 'triethylammonium ion', 'Structure of the triethylammonium ion: N with a positive charge, bonded to three ethyl groups and one H.', 'C6H16N', 1)
m = Mol(); n = m.a('N', ch=1); nsub(m, n, [[150, 210]]); m.a('Cl', 66, 0, -1); m.save('ethylammonium-chloride', 'ethylammonium chloride', 'Structure of ethylammonium chloride: a two-carbon chain ending in NH3 plus, beside Cl minus.', 'C2H8ClN')
# ---------- 7.3 drugs
def dph(name, plus, hl, title, alt, f):
    m = Mol(L=36, size=19); c = m.a('C'); m.ring(c, 150); m.ring(c, -90); o = m.g(c, 30, 'O'); a = m.g(o, -30); b = m.g(a, 30); n = m.g(b, -30, 'N', ch=1 if plus else 0); m.g(n, 30); m.g(n, -90 if not plus else -90)
    if plus: h = m.g(n, -30, 'H', L=32)
    if plus: p = m.A[n]; m.a('Cl', p['x'] + 50, p['y'] + 58, -1)
    if hl: m.hi(n, h)
    m.save(name, title, alt, f)
dph('diphenhydramine', 0, 0, 'diphenhydramine', 'Structure of diphenhydramine: two benzene rings on one carbon, then O, then two carbons, then N with two methyl groups.', 'C17H21NO')
dph('diphenhydramine-hcl', 1, 1, 'diphenhydramine hydrochloride', 'Structure of diphenhydramine hydrochloride: the N now has a fourth bond, to H, and a positive charge. Cl minus is beside it. The N and its new H are shaded.', 'C17H22ClNO')
def procaine(name, plus, title, alt, f):
    m = Mol(L=34, size=19); c = m.a('C'); R = m.ring(c, 210); a = m.g(R[3], 210, 'N'); m.g(c, 90, 'O', 2); o = m.g(c, -30, 'O'); x = m.g(o, 30); y = m.g(x, -30); n = m.g(y, 30, 'N', ch=1 if plus else 0)
    m.g(m.g(n, 90 if plus else 90), 30); m.g(m.g(n, -30), 30 if not plus else 30)
    if plus: h = m.g(n, 150, 'H', L=30); m.hi(n, h)
    m.save(name, title, alt, f, plus)
procaine('procaine', 0, 'procaine', 'Structure of procaine: H2N on a benzene ring; across the ring a C=O bonded to O, two carbons, then N with two ethyl groups.', 'C13H20N2O2')
procaine('procaine-plus', 1, 'procaine at pH 7.4', 'Procaine at pH 7.4. The N at the end of the chain, with two ethyl groups, has a new H and a positive charge; it is shaded. The NH2 on the ring is unchanged.', 'C13H21N2O2')
m = Mol(L=36, size=19); n = m.a('N'); R = m.ring(n, 210); m.g(R[1], 90); m.g(R[5], -30); c = m.g(n, -30); m.g(c, -90, 'O', 2); d = m.g(c, 30); q = m.g(d, -30, 'N'); m.g(m.g(q, 30), -30); m.g(m.g(q, -90), -30)
m.save('lidocaine', 'lidocaine', 'Structure of lidocaine: a benzene ring with two methyl groups, bonded to NH, then C=O, then one carbon, then N with two ethyl groups.', 'C14H22N2O')
# ---------- 7.5
def butan(name, hl):
    m = Mol(); n = m.a('N'); nsub(m, n, [[150, 210, 150, 210]])
    if hl: m.hi(n)
    m.save(name, '1-butanamine', 'Skeletal structure of 1-butanamine: a four-carbon chain ending in NH2.' + (' The NH2 is shaded.' if hl else ''), 'C4H11N')
butan('butanamine', 0); butan('butanamine-hl', 1)
amine('dimethylethanamine', [[150, 210], [30], [-90]], 0, 'N,N-dimethylethanamine', 'Skeletal structure of N,N-dimethylethanamine: N bonded to an ethyl group and two methyl groups. There is no H on the N.', 'C4H11N')
m = Mol(L=36); o = m.a('O', o='l'); m.save('water', 'water', 'Water, H2O.', 'H2O')
# ---------- 7.10 epinephrine, acetylcholine, dopamine, L-DOPA
def catechol(name, title, alt, f, side, hl=False, ch=0, L=42):
    m = Mol(L=L); c = m.a('C'); R = m.ring(c, 210); o1 = m.g(R[3], 210, 'O'); o2 = m.g(R[4], -90, 'O'); side(m, c)
    if hl: m.hi(o1); m.hi(o2)
    m.save(name, title, alt, f, ch); return m
def epi(hl):
    def s(m, c):
        o = m.g(c, 90, 'O'); d = m.g(c, -30); n = m.g(d, 30, 'N'); m.g(n, -30)
        if hl:
            m.hi(o); m.hi(n); p = m.A[o]; m.note(p['x'], p['y'] - 28, '2° alcohol'); p = m.A[n]; m.note(p['x'] + 2, p['y'] + 34, '2° amine'); p = m.A[7]; m.note(m.A[8]['x'] + 38, m.A[8]['y'], 'phenols', 'start')
    return s
catechol('epinephrine', 'epinephrine', 'Structure of epinephrine: a benzene ring with two OH groups on neighboring carbons and a side chain with OH, NH and a methyl group on the N.', 'C9H13NO3', epi(0), L=38)
catechol('epinephrine-hl', 'epinephrine', 'Epinephrine with its functional groups shaded and labeled: two phenol OH groups on the ring, one 2-degree alcohol OH on the side chain, and one 2-degree amine NH.', 'C9H13NO3', epi(1), True, L=38)
def dop(ch, hl=0):
    def s(m, c): d = m.g(c, -30); n = m.g(d, 30, 'N', ch=ch); hl and m.hi(n)
    return s
def ldopa(ch, hl=0):
    def s(m, c):
        d = m.g(c, -30); n = m.g(d, -90, 'N', ch=ch); k = m.g(d, 30); o = m.g(k, 90, 'O', 2); x = m.g(k, -30, 'O', ch=-ch)
        if hl: m.hi(n); m.hi(k, o, x)
    return s
catechol('dopamine', 'dopamine', 'Structure of dopamine: a benzene ring with two OH groups on neighboring carbons and a two-carbon chain ending in NH2.', 'C8H11NO2', dop(0), L=38)
catechol('dopammonium', 'dopamine at blood pH', 'Dopamine at blood pH: the chain ends in NH3 plus, which is shaded.', 'C8H12NO2', dop(1, 1), ch=1, L=38)
catechol('dopammonium-ion', 'ammonium ion of dopamine', 'The ammonium ion of dopamine: a benzene ring with two OH groups on neighboring carbons and a two-carbon chain ending in NH3 plus. The NH3 plus is shaded.', 'C8H12NO2', dop(1, 1), ch=1, L=38)
catechol('ldopa', 'L-DOPA', 'Structure of L-DOPA: a benzene ring with two OH groups on neighboring carbons and a chain that carries both NH2 and COOH on the same carbon.', 'C9H11NO4', ldopa(0), L=38)
catechol('ldopa-zw', 'L-DOPA at blood pH', 'L-DOPA at blood pH: the carbon at the end of the chain carries NH3 plus and COO minus, both shaded, as in every amino acid.', 'C9H11NO4', ldopa(1, 1), L=38)
def ach(name, hl, title, alt):
    m = Mol(L=40); c, o = acyl(m, 2); x = m.g(c, -30, 'O'); a = m.g(x, 30); b = m.g(a, -30); n = m.g(b, 0, 'N', ch=1)
    for g in (90, 0, -90): m.g(n, g, show=True)
    if hl: m.hi(c, o, x); m.hi(n); m.note(m.A[x]['x'] - 4, m.A[x]['y'] + 30, 'ester'); m.note(m.A[n]['x'] - 22, m.A[n]['y'] - 34, 'N: 4 C', 'end')
    m.save(name, title, alt, 'C7H16NO2', 1)
ach('acetylcholine', 0, 'acetylcholine', 'Structure of acetylcholine: CH3, C=O, O, two carbons, then N with a positive charge and three CH3 groups.')
ach('acetylcholine-hl', 1, 'acetylcholine', 'Acetylcholine with the ester group and the N shaded. The N is bonded to four carbons and has a positive charge.')
m = Mol(L=40); x = m.a('O'); a = m.g(x, 30); b = m.g(a, -30); n = m.g(b, 0, 'N', ch=1); [m.g(n, g, show=True) for g in (90, 0, -90)]
m.save('choline', 'choline', 'Structure of choline: HO, two carbons, then N with a positive charge and three CH3 groups.', 'C5H14NO', 1)
# ---------- 7.11 Example 4
def ex4a(num):
    m = Mol(); c5 = m.a('C'); c4 = m.g(c5, 30); n = m.g(c4, 90, 'N'); c3 = m.g(c4, -30); c2 = m.g(c3, 30); c1 = m.g(c2, -30); o = m.g(c1, 30, 'O', 2); h = m.g(c1, -90, 'H', L=34)
    if num:
        m.hi(c1, o, h)
        for i, k, a in ((c1, 1, 203), (c2, 2, 90), (c3, 3, -90), (c4, 4, -90), (c5, 5, -90)): m.num(i, k, a, 28 if k == 1 else 19)
    m.save('ex4a' + '-num' * num, '(a) 4-aminopentanal' if num else '(a)', 'Compound (a): a five-carbon chain ending in CHO, with NH2 on the fourth carbon from the CHO.' if num else 'Compound (a): a carbon chain with NH2 on one carbon and a CHO group at the right end.', 'C5H11NO')
def ex4b(num):
    m = Mol(); c1 = m.a('C'); c2 = m.g(c1, 30); o = m.g(c2, 90, 'O'); c3 = m.g(c2, -30); c4 = m.g(c3, 30); n = m.g(c4, 90, 'N'); c5 = m.g(c4, -30)
    if num:
        m.hi(o)
        for k, (i, a) in enumerate(((c1, -90), (c2, -90), (c3, -90), (c4, -90), (c5, -90)), 1): m.num(i, k, a)
    m.save('ex4b' + '-num' * num, '(b) 4-amino-2-pentanol' if num else '(b)', 'Compound (b): a five-carbon chain numbered 1 to 5, with OH on C2 (shaded) and NH2 on C4.' if num else 'Compound (b): a five-carbon chain with one OH and one NH2.', 'C5H13NO')
def ex4c(num):
    m = Mol(); c6 = m.a('C'); c5 = m.g(c6, 30); m.g(c5, 90, 'Cl'); c4 = m.g(c5, -30); c3 = m.g(c4, 30); n = m.g(c3, 90, 'N', o='l'); me = m.g(n, 30); c2 = m.g(c3, -30); c1 = m.g(c2, 30)
    if num:
        m.hi(n)
        for i, k, a in ((c1, 1, -90), (c2, 2, -90), (c3, 3, -90), (c4, 4, -90), (c5, 5, -90), (c6, 6, -90)): m.num(i, k, a)
    m.save('ex4c' + '-num' * num, '(c) 5-chloro-N-methyl-3-hexanamine' if num else '(c)', 'Compound (c): a six-carbon chain numbered 1 to 6 from the right, with NHCH3 on C3 (the NH is shaded) and Cl on C5.' if num else 'Compound (c): a six-carbon chain with one Cl and one NHCH3 group.', 'C7H16ClN')
for k in (0, 1): ex4a(k); ex4b(k); ex4c(k)
# ---------- Chapter 7 practice: pictures in the questions
m = Mol(); n = m.a('N'); m.ring(n, 210); m.g(m.g(n, -30), 30)
m.save('ethylaniline-q', None, 'A benzene ring bonded to an NH, which is bonded to a two-carbon chain.', 'C8H11N')
def cooh(m, i, a): c = m.g(i, a); m.g(c, a - 60, 'O', 2); m.g(c, a + 60, 'O'); return c
aryl('paba', 'PABA', 'Structure of PABA: a benzene ring with NH2 at the top and COOH directly across the ring at the bottom.', 'C7H7NO2', {4: cooh})
m = Mol(L=38); n = m.a('N'); R = m.ring(n, 210); m.g(R[3], 210, 'O'); c = m.g(n, -30); m.g(c, -90, 'O', 2); m.g(c, 30)
m.save('acetaminophen', 'acetaminophen', 'Structure of acetaminophen: a benzene ring with an OH group and, directly across the ring, an NH bonded to a C=O that carries a CH3.', 'C8H9NO2')
# ---------- products for the "write the equation" and "give the products" answers
AC7 = lambda who, n: 'Skeletal structure of %s: a %s-carbon chain ending in C=O with ' % (who, n)
acid('hexanoic-acid', 6, 'hexanoic acid', AC7('hexanoic acid', 'six') + 'OH.', 'C6H12O2')
acid('butanoic-acid', 4, 'butanoic acid', AC7('butanoic acid', 'four') + 'OH.', 'C4H8O2')
acid('butanoate', 4, 'butanoate ion', AC7('the butanoate ion', 'four') + 'O minus.', 'C4H7O2', True)
acid('sodium-butanoate', 4, 'sodium butanoate', AC7('sodium butanoate', 'four') + 'O minus, beside Na plus.', 'C4H7NaO2', True, 'Na')
acid('sodium-acetate', 2, 'sodium acetate', 'Skeletal structure of sodium acetate: CH3 bonded to a carbon with C=O and O minus, beside Na plus.', 'C2H3NaO2', True, 'Na')
amide('N-ethylbutanamide-amide', 4, [[30, -30]], 'N-ethylbutanamide', 'Skeletal structure of N-ethylbutanamide: a four-carbon chain ending in C=O, then NH, then an ethyl group.' + S, 'C6H13NO', 'amide')
def one(name, el, title, alt, f, ch=0, cl=None):
    m = Mol(L=40); m.a(el, ch=ch)
    if cl: m.a(cl, 72, 0, -1)
    m.save(name, title, alt, f, ch - bool(cl))
one('ammonia', 'N', 'ammonia', 'Ammonia, NH3.', 'NH3'); one('ammonia-2', 'N', 'ammonia (2 of these)', 'Ammonia, NH3. Two of these form.', 'NH3')
one('ammonium-chloride', 'N', 'ammonium chloride', 'Ammonium chloride: NH4 plus beside Cl minus.', 'H4ClN', 1, 'Cl'); one('hydroxide', 'O', 'hydroxide ion', 'Hydroxide ion, OH minus.', 'HO', -1)
def me(name, el, title, alt, f, ch=0, cl=None):
    m = Mol(L=40); c = m.a('C', show=True); m.g(c, 0, el, ch=ch)
    if cl: m.a(cl, 116, 0, -1)
    m.save(name, title, alt, f, ch - bool(cl))
me('methylammonium-ion', 'N', 'methylammonium ion', 'Structure of the methylammonium ion: CH3 bonded to NH3 plus.', 'CH6N', 1)
me('methylammonium-chloride', 'N', 'methylammonium chloride', 'Structure of methylammonium chloride: CH3 bonded to NH3 plus, beside Cl minus.', 'CH6ClN', 1, 'Cl')
me('methanol', 'O', 'methanol', 'Structure of methanol: CH3 bonded to OH.', 'CH4O')
def quat(name, k, X, title, alt, f):
    m = Mol(L=40); n = m.a('N', ch=1)
    for j, a in enumerate((180, 0, -90, 90)): m.g(n, a, 'C', show=True) if j < k else m.g(n, a, 'H')
    if X: m.a(X, 98, 0, -1)
    m.save(name, title, alt, f, 0 if X else 1)
quat('dimethylammonium-chloride', 2, 'Cl', 'dimethylammonium chloride', 'Structure of dimethylammonium chloride: N with a positive charge, bonded to two CH3 groups and two H atoms, beside Cl minus.', 'C2H8ClN')
quat('trimethylammonium-bromide', 3, 'Br', 'trimethylammonium bromide', 'Structure of trimethylammonium bromide: N with a positive charge, bonded to three CH3 groups and one H, beside Br minus.', 'C3H10BrN')
quat('trimethylammonium-ion', 3, None, 'trimethylammonium ion', 'Structure of the trimethylammonium ion: N with a positive charge, bonded to three CH3 groups and one H.', 'C3H10N')
small('dimethylamine', 2, 'dimethylamine', 'Structure of dimethylamine: NH between two CH3 groups.', 'C2H7N')
ammon('propylammonium', [[150, 210, 150]], 'propylammonium ion', 'Skeletal structure of the propylammonium ion: a three-carbon chain ending in NH3 plus.', 'C3H10N')
ammon('tripropylamine', [[150, 210, 150], [30, -30, 30], [-90, -150, -90]], 'tripropylamine', 'Skeletal structure of tripropylamine: N bonded to three three-carbon chains.', 'C9H21N', 0)
def arx(name, title, alt, f, top, tch, other, X=None):
    """benzene with group top (N) up; other = [(ring index, el, charge, metal)]"""
    m = Mol(); R = m.ring(None, -90); n = m.g(R[0], 90, top, ch=tch)
    if X: p = m.A[n]; m.a(X, p['x'] + 72, p['y'], -1)
    for k, el, ch, M in other:
        o = m.g(R[k], 90 + 60 * k, el, ch=ch)
        if M: p = m.A[o]; m.a(M, p['x'] + 44, p['y'], 1)
    m.save(name, title, alt, f)
arx('anilinium-chloride', 'anilinium chloride', 'Structure of anilinium chloride: a benzene ring bonded to NH3 plus, beside Cl minus.', 'C6H8ClN', 'N', 1, [], 'Cl')
arx('aminophenol', '4-aminophenol', 'Structure of 4-aminophenol: a benzene ring with NH2 at the top and OH directly across the ring.', 'C6H7NO', 'N', 0, [(3, 'O', 0, None)])
arx('aminophenolate', 'sodium 4-aminophenolate', 'Structure of sodium 4-aminophenolate: a benzene ring with NH2 at the top and O minus directly across the ring, beside Na plus.', 'C6H6NNaO', 'N', 0, [(3, 'O', -1, 'Na')])
m = Mol(); c = m.a('C'); R = m.ring(c, -90); m.g(c, 150, 'O', 2); x = m.g(c, 30, 'O', ch=-1); y = m.g(R[5], 30, 'O', ch=-1)
for i in (x, y): p = m.A[i]; m.a('Na', p['x'] + 44, p['y'], 1)
m.save('disodium-salicylate', 'disodium salicylate', 'Structure of disodium salicylate: a benzene ring with COO minus and O minus on neighboring carbons, each beside Na plus.', 'C7H4Na2O3')
m = Mol(L=40); c = m.a('C', show=True); m.g(c, 0, 'O', 2); m.g(c, 180, 'O', 2); m.save('carbon-dioxide', 'carbon dioxide', 'Structure of carbon dioxide: O=C=O.', 'CO2')
m = Mol(L=36, size=19); n = m.a('N'); R = m.ring(n, 210); m.g(R[1], 90); m.g(R[5], -30); c = m.g(n, -30); m.g(c, -90, 'O', 2); d = m.g(c, 30); q = m.g(d, -30, 'N', ch=1); m.g(m.g(q, 30), -30); m.g(m.g(q, -90), -30); h = m.g(q, 90, 'H', L=32); m.hi(q, h)
m.save('lidocaine-plus', 'lidocaine, protonated', 'Lidocaine with H plus added: the N with two ethyl groups has a new H and a positive charge, shaded. The amide NH is unchanged.', 'C14H23N2O', 1)
acid('ethanoic-acid', 2, 'ethanoic acid', 'Skeletal structure of ethanoic acid: CH3 bonded to a carbon with C=O and OH.', 'C2H4O2')
