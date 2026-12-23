from molkit import *
def dirs(n, dbl, bent=False):
    """directions of bonds C1-C2 ... for an n-carbon chain with cis C=C starting at dbl"""
    if bent:   # one cis C=C as a boomerang
        d, = dbl; r = []
        for k in range(1, n):
            r.append(0 if k == d else (60 if (d - k) % 2 else 0) if k < d else (-60 if (k - d) % 2 else 0))
        return r
    r = []; prev = 30; k = 1
    first = -30 if not dbl else None
    r = [-30]
    while len(r) < n - 1:
        k = len(r) + 1
        if k in dbl:
            D = -r[-1] if abs(r[-1]) == 30 else r[-1] // -3; r += [D, 3 * D, D]
        else: r.append(-r[-1])
    return r[:n - 1]
def chain(m, i, ds, dbl, L):
    """add the chain; returns ids [C1, C2, ...]; i is C1"""
    ids = [i]
    for k, a in enumerate(ds, 1):
        s = None
        if k in dbl:
            # second line on the inside of the bend
            p = m.A[ids[-1]]; q = m.A[ids[-2]]; e = math.radians(a); mx, my = p['x'] + L / 2 * math.cos(e), p['y'] - L / 2 * math.sin(e)
            nx, ny = math.sin(e), math.cos(e); sg = 1 if (q['x'] - mx) * nx + (q['y'] - my) * ny > 0 else -1; s = (mx + sg * nx * 10, my + sg * ny * 10)
        ids.append(m.g(ids[-1], a, 'C', 2 if k in dbl else 1, L=L, side=s))
    return ids
def fatty(name, n, dbl, title, alt, f, bent=False, L=None, end='OH', shade=False, nums=None, hs=False, metal=None, z=19, onum=None):
    L = L or (21 if n < 19 else 20); m = Mol(L=L, size=z); c = m.a('C'); ds = dirs(n, dbl, bent); ids = chain(m, c, ds, dbl, L); a = ds[0]
    o2 = m.g(c, a + 120 if a >= 0 else 90, 'O', 2, L=26); o1 = m.g(c, a - 120 if a >= 0 else 210, 'O', L=26, ch=-1 if end == 'O-' else 0)
    if metal: p = m.A[o1]; m.a(metal, p['x'] + 2, p['y'] + 27, 1)
    C = lambda k: ids[k - 1]
    if hs:
        for k in (dbl[0], dbl[0] + 1): m.g(C(k), 120 if k == dbl[0] else 60, 'H', L=24)
    if shade:
        for d in dbl: m.hi(C(d), C(d + 1))
    for k, t, ang, dist in nums or []: m.num(C(k), t, ang, dist)
    m.save(name, title, alt, f); return m
AC = lambda who, n: f'Skeletal structure of {who}: a {n}-carbon chain that starts with COOH'
KINK = ' The cis double bond is shaded; the chain bends there.'
# ---------- 9.1
fatty('stearic-acid', 18, [], 'stearic acid (18:0)', AC('stearic acid', 18) + '. There are no C=C bonds and the zigzag chain is straight.', 'C18H36O2')
fatty('oleic-acid', 18, [9], 'oleic acid (18:1)', AC('oleic acid', 18) + '. One cis C=C joins C9 and C10.', 'C18H34O2', True)
fatty('oleic-acid-hl', 18, [9], 'oleic acid: bent at the cis C=C', AC('oleic acid', 18) + '.' + KINK, 'C18H34O2', True, shade=True)
fatty('stearic-acid-s', 18, [], 'stearic acid: straight', AC('stearic acid', 18) + '. There are no C=C bonds and the zigzag chain is straight.', 'C18H36O2')
fatty('linoleic-acid', 18, [9, 12], 'linoleic acid (18:2)', AC('linoleic acid', 18) + ', with two cis C=C bonds.', 'C18H32O2')
fatty('palmitoleic-acid', 16, [9], 'palmitoleic acid', AC('palmitoleic acid', 16) + '. It has one C=C, and the two H atoms on the C=C are drawn.', 'C16H30O2', True, hs=True, L=24)
fatty('palmitoleic-acid-num', 16, [9], 'palmitoleic acid (16:1), cis', 'Palmitoleic acid with carbons labeled: C1 is the COOH carbon, C2 is alpha, C3 is beta, the C=C (shaded) joins C9 and C10, and C16 is the omega carbon. Both H atoms on the C=C are above it, so it is cis.', 'C16H30O2', True, hs=True, L=24, shade=True,
      nums=[(1, '1', -60, 20), (2, '\u03b1', 120, 17), (3, '\u03b2', -60, 17), (9, '9', -92, 28), (10, '10', -80, 28), (16, '\u03c9', 60, 17)])
fatty('palmitoleic-acid-plain', 16, [9], 'palmitoleic acid (16:1)', AC('palmitoleic acid', 16) + '. One cis C=C joins C9 and C10.', 'C16H30O2', True)
fatty('palmitoleic-acid-c', 16, [9], '(d) palmitoleic acid', AC('palmitoleic acid', 16) + '. One cis C=C joins C9 and C10.', 'C16H30O2', True)
def cond(name, left, title, alt, f, right=None, end='OH', hl=False):
    """acid or ester with condensed chains: left-C(=O)-O-right"""
    m = Mol(L=36, size=18); c = m.a('C', show=True); m.t(c, 180, left[0], left[1], 'end', L=26); o = m.g(c, 90, 'O', 2, L=32); x = m.g(c, 0, 'O')
    if right: m.t(x, 0, right[0], right[1], 'start', L=30)
    if hl: m.hi(c, o, x)
    m.save(name, title, alt, f)
cond('palmitic-cond', ('CH3(CH2)14', 'C15H31'), 'palmitic acid', 'Structure of palmitic acid: CH3(CH2)14 bonded to a carbon with C=O and OH.', 'C16H32O2')
def alc(name, k, title, alt, f):
    m = Mol(L=30, size=18); o = m.a('O'); m.t(o, 0, f'CH2(CH2){k}CH3', f'C{k+2}H{2*k+5}', L=22); m.save(name, title, alt, f)
alc('alcohol-26', 24, '26-carbon alcohol', 'Structure of the 26-carbon alcohol: HO bonded to CH2(CH2)24CH3.', 'C26H54O')
cond('wax-42', ('CH3(CH2)14', 'C15H31'), 'the wax (an ester)', 'Structure of the wax: CH3(CH2)14 bonded to C=O, then O, then (CH2)25CH3. The ester group is shaded.', 'C42H84O2', ('(CH2)25CH3', 'C26H53'), hl=True)
cond('wax-38', ('CH3(CH2)12', 'C13H27'), 'the wax (an ester)', 'Structure of the wax: CH3(CH2)12 bonded to C=O, then O, then (CH2)23CH3. The ester group is shaded.', 'C38H76O2', ('(CH2)23CH3', 'C24H49'), hl=True)
m = Mol(L=40); o = m.a('O', o='l'); m.save('water', 'water', 'Water, H2O.', 'H2O')
# ---------- triacylglycerols
def tag(name, fas, title, alt, f, esters=False, cc=(), was=(), L=18, gap=80, cut=False, parts=False, head=None):
    """fas: [(n, [double bonds])] for C1, C2, C3 of glycerol. head: draws row 3 instead of a fatty acid."""
    m = Mol(L=L, size=18); G = []; bot = None
    for k in range(3):
        p = m.a('C', 0, k * gap, show=True, o='l')
        if G: m.b(G[-1], p)
        G.append(p)
    rows = []
    for k, (n, dbl) in enumerate(fas):
        o = m.g(G[k], 0, 'O', L=34); c = m.g(o, 30, 'C', L=25); q = m.g(c, 90, 'O', 2, L=25); ids = chain(m, c, dirs(n, dbl), dbl, L); rows.append((o, c, q, ids))
        if esters: m.hi(o, c, q)
        if cut: m.hi(o, c)
        if parts: m.hi(q, *ids)
        if k in cc:
            for d in dbl: m.hi(ids[d - 1], ids[d])
        for kk, d in was:
            if kk == k: m.hi(ids[d - 1], ids[d])
    if head: head(m, G)
    if parts:
        m.hi(*G); r = rows[0][3]; m.note(m.A[r[8]]['x'], m.A[r[8]]['y'] - 34, 'fatty acid'); r = rows[1][3]; m.note(m.A[r[8]]['x'], m.A[r[8]]['y'] - 34, 'fatty acid')
    m.save(name, title, alt, f, wmax=440); return m, rows
T = 'Structure of a triacylglycerol: a three-carbon glycerol backbone on the left, with an ester link from each carbon to a fatty acid chain on the right. '
EST = ' The three ester groups are shaded.'
POS = T + 'Top to bottom the chains have 16 carbons (no C=C), 18 carbons (one cis C=C) and 18 carbons (no C=C).'
tag('tag-POS', [(16, []), (18, [9]), (18, [])], 'the triacylglycerol', POS, 'C55H104O6')
tag('tag-POS-cut', [(16, []), (18, [9]), (18, [])], 'Cut the three shaded bonds', POS + ' The bond from each C=O carbon to the glycerol O is shaded: these three bonds break.', 'C55H104O6', cut=True)
POL = T + 'Top to bottom the chains have 16 carbons (no C=C), 18 carbons (one cis C=C) and 18 carbons (two cis C=C).'
tag('tag-POL', [(16, []), (18, [9]), (18, [9, 12])], 'the triacylglycerol', POL, 'C55H100O6')
tag('tag-POL-cc', [(16, []), (18, [9]), (18, [9, 12])], 'Three C=C bonds: 0 + 1 + 2', POL + ' The three C=C bonds are shaded.', 'C55H100O6', cc=(1, 2))
tag('tag-PSS', [(16, []), (18, []), (18, [])], '(a) after 3 mol H_2: no C=C', T + 'Top to bottom the chains have 16, 18 and 18 carbons, all straight, with no C=C.', 'C55H106O6')
tag('tag-PSO', [(16, []), (18, []), (18, [9])], '(b) after 2 mol H_2: one C=C left', T + 'Top to bottom the chains have 16 carbons (no C=C), 18 carbons (no C=C) and 18 carbons with one C=C left, which is shaded.', 'C55H104O6', cc=(2,))
tag('tripalmitin', [(16, [])] * 3, 'tripalmitin', T + 'All three chains have 16 carbons and no C=C.', 'C51H98O6')
tag('tripalmitin-hl', [(16, [])] * 3, 'Three ester groups (shaded)', T + 'All three chains have 16 carbons and no C=C.' + EST, 'C51H98O6', esters=True)
SOS = T + 'Top to bottom the chains have 18 carbons (no C=C), 18 carbons (one cis C=C) and 18 carbons (no C=C).'
tag('tag-SOS', [(18, []), (18, [9]), (18, [])], 'the triacylglycerol', SOS, 'C57H108O6')
tag('trilaurin', [(12, [])] * 3, 'glyceryl trilaurate (trilaurin)', T + 'All three chains have 12 carbons and no C=C.' + EST, 'C39H74O6', esters=True)
def glycerol(name, title):
    m = Mol(L=40, size=19); G = []
    for k in range(3):
        p = m.a('C', 0, k * 40, show=True, o='l'); m.g(p, 0, 'O')
        if G: m.b(G[-1], p)
        G.append(p)
    m.save(name, title, 'Structure of glycerol: three carbons in a vertical chain, each bonded to an OH group.', 'C3H8O3')
glycerol('glycerol', 'glycerol')
# ---------- products
def salt(name, n, dbl, M, title, alt, f): fatty(name, n, dbl, title, alt, f, end='O-', metal=M)
W = lambda who, n, M: f'Skeletal structure of {who}: a {n}-carbon chain that starts with COO minus, beside {M} plus'
salt('potassium-palmitate', 16, [], 'K', 'potassium palmitate', W('potassium palmitate', 16, 'K') + '.', 'C16H31KO2')
salt('potassium-oleate', 18, [9], 'K', 'potassium oleate', W('potassium oleate', 18, 'K') + '. The cis C=C is still there.', 'C18H33KO2')
salt('potassium-stearate', 18, [], 'K', 'potassium stearate', W('potassium stearate', 18, 'K') + '.', 'C18H35KO2')
salt('sodium-palmitate', 16, [], 'Na', 'sodium palmitate (3 of these)', W('sodium palmitate', 16, 'Na') + '. Three of these form.', 'C16H31NaO2')
fatty('stearic-acid-2', 18, [], 'stearic acid (2 of these)', AC('stearic acid', 18) + ', with no C=C. Two of these form.', 'C18H36O2')
fatty('oleic-acid-1', 18, [9], 'oleic acid (1 of these)', AC('oleic acid', 18) + '. One cis C=C joins C9 and C10. One of these forms.', 'C18H34O2')
# ---------- 9.7
fatty('epa', 20, [5, 8, 11, 14, 17], 'the 20:5 fatty acid', 'Skeletal structure of a fatty acid: a 20-carbon chain that starts with COOH and has five cis C=C bonds.', 'C20H30O2')
fatty('ala-hl', 18, [9, 12, 15], '1. \u03b1-linolenic acid (18:3)', AC('alpha-linolenic acid', 18) + ', with three cis C=C bonds, shaded.', 'C18H30O2', shade=True)
fatty('ala', 18, [9, 12, 15], '\u03b1-linolenic acid (18:3)', AC('alpha-linolenic acid', 18) + ', with three cis C=C bonds.', 'C18H30O2')
fatty('palmitoleic-hl', 16, [9], '2. palmitoleic acid (16:1)', AC('palmitoleic acid', 16) + ', with one cis C=C bond, shaded.', 'C16H30O2', shade=True)
fatty('palmitoleic', 16, [9], 'palmitoleic acid (16:1)', AC('palmitoleic acid', 16) + ', with one cis C=C bond.', 'C16H30O2')
fatty('lauric', 12, [], 'lauric acid (12:0)', AC('lauric acid', 12) + ', with no C=C.', 'C12H24O2')
fatty('lauric-3', 12, [], '3. lauric acid (12:0)', AC('lauric acid', 12) + ', with no C=C.', 'C12H24O2')
fatty('palmitic', 16, [], 'palmitic acid (16:0)', AC('palmitic acid', 16) + ', with no C=C.', 'C16H32O2')
fatty('palmitic-4', 16, [], '4. palmitic acid (16:0)', AC('palmitic acid', 16) + ', with no C=C.', 'C16H32O2')
def epanum():
    n = 20; dbl = [5, 8, 11, 14, 17]; L = 23; m = Mol(L=L, size=19); c = m.a('C'); ds = dirs(n, dbl); ids = chain(m, c, ds, dbl, L)
    m.g(c, 90, 'O', 2, L=26); m.g(c, 210, 'O', L=26)
    for d in dbl: m.hi(ids[d - 1], ids[d])
    return m, ids, dbl
m, ids, dbl = epanum()
import collections
for d in dbl:
    a = m.A[ids[d - 1]]; b = m.A[ids[d]]; up = (dbl.index(d) % 2 == 0)
    m.note((a['x'] + b['x']) / 2 + (5 if up else 5), (a['y'] + b['y']) / 2 + (-29 if up else 29), str(d))
p = m.A[ids[-1]]; m.note(p['x'] + 6, p['y'], 'C20', 'start'); 
m.save('epa-num', 'EPA (20:5, omega-3)', 'EPA with its five cis C=C bonds shaded and numbered from the COOH carbon: they start at C5, C8, C11, C14 and C17. The chain ends at C20.', 'C20H30O2')
# ---------- 9.4 phosphatidylcholine
def pc(name, lab, title, alt):
    def head(m, G):
        o = m.g(G[2], 0, 'O', L=34); p = m.g(o, 0, 'P', L=32); q = m.g(p, 90, 'O', 2, L=30); r = m.g(p, -90, 'O', L=30, ch=-1); s = m.g(p, 0, 'O', L=32)
        a = m.g(s, 30, L=30); b = m.g(a, -30, L=30); n = m.g(b, 0, 'N', ch=1, L=32); M = [m.g(n, g, show=True, L=34) for g in (90, 0, -90)]
        if lab:
            m.hi(p, q, r, s, o); m.hi(a, b, n, *M); x = m.A[p]['x']; y = m.A[p]['y']; m.note(x, y + 64, 'phosphate'); m.note(m.A[n]['x'] - 20, y + 64, 'choline')
            m.note(-14, y + 34, 'glycerol')
    m, rows = tag(name, [(16, []), (18, [9])], title, alt, 'C42H82NO8P', parts=lab, head=head, gap=84)
pc('lipid-X', False, 'the lipid', 'Structure of a lipid: a three-carbon backbone. The top two carbons each carry an ester link to a long chain. The bottom carbon carries O, then P with C=O style double-bonded O and O minus, then O, two carbons, and N plus with three CH3 groups.'.replace('C=O style ', 'a '))
pc('lipid-X-parts', True, 'a phosphatidylcholine (lecithin)', 'The same lipid with its parts shaded and labeled: the glycerol backbone, two fatty acids, the phosphate and the choline.')
# ---------- 9.7 Example 4: cortisol, fused rings by coordinates
def cortisol():
    L = 30; m = Mol(L=L, size=18); q3 = 3 ** .5; P = {}
    def at(cx, cy, ang): return (cx + L * math.cos(math.radians(ang)), -(cy + L * math.sin(math.radians(ang))))
    A, B, C = (0, 0), (q3 * L, 0), (1.5 * q3 * L, 1.5 * L)
    for k, (c, g) in {1: (A, 90), 2: (A, 150), 3: (A, 210), 4: (A, 270), 5: (A, 330), 10: (A, 30), 6: (B, 270), 7: (B, 330), 8: (B, 30), 9: (B, 90), 14: (C, 330), 13: (C, 30), 12: (C, 90), 11: (C, 150)}.items(): P[k] = at(*c, g)
    x, y = P[13]; x2, y2 = P[14]; P[17] = (x + L * math.cos(math.radians(18)), y - L * math.sin(math.radians(18))); P[15] = (x2 + L * math.cos(math.radians(18)), y2 + L * math.sin(math.radians(18))); P[16] = (x + 1.539 * L, (y + y2) / 2)
    I = {k: m.a('C', *P[k]) for k in sorted(P)}
    for a, b in ((1, 2), (2, 3), (3, 4), (5, 10), (10, 1), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (9, 11), (11, 12), (12, 13), (13, 14), (14, 8), (13, 17), (17, 16), (16, 15), (15, 14)): m.b(I[a], I[b])
    m.b(I[4], I[5], 2, (0, 0)); m.g(I[3], 210, 'O', 2); m.g(I[10], 90); m.g(I[11], 150, 'O'); m.g(I[13], 90, L=26); m.g(I[17], 0, 'O', L=32)
    c = m.g(I[17], 72, L=34); m.g(c, 132, 'O', 2, L=32); d = m.g(c, 12, L=32); m.g(d, -30, 'O')
    m.save('cortisol', 'cortisol', 'Structure of cortisol: the four fused rings of a steroid with a C=O on ring A, three OH groups and a second C=O on the side chain. Most of the molecule is hydrocarbon.', 'C21H30O5')
cortisol()
# ---------- products for the "write the products" answers
fatty('oleic-acid-3', 18, [9], 'oleic acid (3 of these)', AC('oleic acid', 18) + '. One cis C=C joins C9 and C10. Three of these form.', 'C18H34O2')
fatty('lauric-acid-x3', 12, [], 'lauric acid (3 of these)', AC('lauric acid', 12) + ', with no C=C. Three of these form.', 'C12H24O2')
fatty('myristic-acid-x3', 14, [], 'myristic acid (3 of these)', AC('myristic acid', 14) + ', with no C=C. Three of these form.', 'C14H28O2')
fatty('myristic-acid', 14, [], 'myristic acid', AC('myristic acid', 14) + ', with no C=C.', 'C14H28O2')
fatty('palmitoleic-acid-p', 16, [9], 'palmitoleic acid', AC('palmitoleic acid', 16) + ', with one cis C=C bond.', 'C16H30O2')
fatty('palmitic-acid-p', 16, [], 'palmitic acid', AC('palmitic acid', 16) + ', with no C=C.', 'C16H32O2')
salt('sodium-myristate', 14, [], 'Na', 'sodium myristate', W('sodium myristate', 14, 'Na') + '.', 'C14H27NaO2')
salt('sodium-palmitoleate', 16, [9], 'Na', 'sodium palmitoleate', W('sodium palmitoleate', 16, 'Na') + '. The cis C=C is still there.', 'C16H29NaO2')
salt('sodium-palmitate-1', 16, [], 'Na', 'sodium palmitate', W('sodium palmitate', 16, 'Na') + '.', 'C16H31NaO2')
tag('tristearin', [(18, [])] * 3, 'tristearin', T + 'All three chains have 18 carbons and no C=C.', 'C57H110O6')
alc('cetyl-alcohol', 14, 'cetyl alcohol', 'Structure of cetyl alcohol: HO bonded to CH2(CH2)14CH3.', 'C16H34O')
m = Mol(L=36, size=18); c = m.a('C', show=True); m.t(c, 180, 'CH3(CH2)14', 'C15H31', 'end', L=26); m.g(c, 90, 'O', 2, L=32); x = m.g(c, 0, 'O', ch=-1); m.a('Na', m.A[x]['x'] + 46, 0, 1)
m.save('sodium-palmitate-cond', 'sodium palmitate', 'Structure of sodium palmitate: CH3(CH2)14 bonded to a carbon with C=O and O minus, beside Na plus.', 'C16H31NaO2')
cond('acid-24', ('CH3(CH2)22', 'C23H47'), '24-carbon fatty acid', 'Structure of a 24-carbon fatty acid: CH3(CH2)22 bonded to a carbon with C=O and OH.', 'C24H48O2')
m = Mol(L=36, size=18); o = m.a('O'); a = m.g(o, 30); b = m.g(a, -30); m.g(b, -90, 'N'); c = m.g(b, 30); m.g(c, 90, 'O'); d = m.g(c, -30); e = m.g(d, 30, 'C', 2); m.t(e, -30, '(CH2)12CH3', 'C13H27')
m.save('sphingosine', 'sphingosine', 'Structure of sphingosine: HO and two carbons, the second with NH2, then a carbon with OH, then a trans C=C, then (CH2)12CH3.', 'C18H37NO2')
