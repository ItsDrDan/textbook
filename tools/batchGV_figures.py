#!/usr/bin/env python3
"""Batch GV figures (draft 2026-12-25): redraws decided in audit/.../DECISIONS_MADE.md. Writes figures/batchGV/*.svg and alts.json.
Run in the RDKit venv from the repo root:  python tools/batchGV_figures.py"""
import json, math, os, re, sys, html
sys.path.insert(0, 'tools')
from PIL import ImageFont
from rdkit import Chem
import rdsvg
from rdsvg import Mol, Polymer, line
OUT = 'figures/batchGV/'; ALT = {}
INK, BLUE, RED, GREEN, PURPLE, GREY = '#2d3f4b', '#2c5f9c', '#b3261e', '#23704f', '#6a3d9a', '#5a6478'
FF = 'Helvetica,Arial,sans-serif'
_f = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 100)
_r = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf', 100)

def toks(s):
    """'CH_3' subscript, 'H^+' superscript; one character after _ or ^, or {...}."""
    return [(m[0][0] if m[0][0] in '_^' else '', m[0][1:].strip('{}') if m[0][0] in '_^' else m[0]) for m in re.finditer(r'[_^]\{[^}]*\}|[_^].|[^_^]+', s)]
def width(s, z, bold=True):
    f = _f if bold else _r
    return sum(f.getlength(t) / 100 * z * (.7 if k else 1) for k, t in toks(s))
def T(x, y, s, z=16, col=INK, anchor='start', bold=True, ital=False):
    w = width(s, z, bold); x -= w / 2 if anchor == 'middle' else w if anchor == 'end' else 0
    o = ''
    for k, t in toks(s):
        dy = {'': 0, '_': z * .2, '^': -z * .38}[k]
        o += (f'<text x="{x:.1f}" y="{y + dy:.1f}" font-family="{FF}" font-size="{z * (.7 if k else 1):.1f}" font-weight="{700 if bold else 400}"'
              f'{" font-style=%sitalic%s" % (chr(34), chr(34)) if ital else ""} fill="{col}" xml:space="preserve">{html.escape(t)}</text>')
        x += (_f if bold else _r).getlength(t) / 100 * z * (.7 if k else 1)
    return o
def A(x, y, s, col=INK, z=17, at=0):
    """Atom label with the centre of its character number `at` (counting plain characters) on (x, y)."""
    plain = [(k, c) for k, t in toks(s) for c in t]
    pre = sum(_f.getlength(c) / 100 * z * (.7 if k else 1) for k, c in plain[:at]); me = _f.getlength(plain[at][1]) / 100 * z
    return T(x - pre - me / 2, y + z * .36, s, z, col)
def B(x1, y1, x2, y2, n=1, col=INK, w=2.1):
    L = math.hypot(x2 - x1, y2 - y1); nx, ny = -(y2 - y1) / L, (x2 - x1) / L
    return ''.join(line(x1 + nx * d, y1 + ny * d, x2 + nx * d, y2 + ny * d, w, col) for d in ({1: [0], 2: [-2.7, 2.7]}[n]))
def dots(x1, y1, x2, y2, col=PURPLE, step=6.2):
    L = math.hypot(x2 - x1, y2 - y1); n = round(L / step)
    return ''.join(f'<circle cx="{x1 + (x2 - x1) * i / n:.1f}" cy="{y1 + (y2 - y1) * i / n:.1f}" r="1.7" fill="{col}"/>' for i in range(n + 1))
def arrow(x1, y1, x2, y2, col=INK, w=2.2, head=9, cross=False):
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; nx, ny = -uy, ux; h = head
    bx, by = x2 - ux * h, y2 - uy * h
    o = line(x1, y1, bx, by, w, col) + f'<polygon points="{x2:.1f},{y2:.1f} {bx + nx * h * .48:.1f},{by + ny * h * .48:.1f} {bx - nx * h * .48:.1f},{by - ny * h * .48:.1f}" fill="{col}"/>'
    if cross: cx, cy = x1 + ux * 6, y1 + uy * 6; o += line(cx + nx * 5, cy + ny * 5, cx - nx * 5, cy - ny * 5, w, col)
    return o
def save(name, els, w, h, alt, scale=1, x0=0, y0=0):
    a = html.escape(alt, quote=True); ALT[name] = alt
    open(OUT + name + '.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {w} {h}" width="{round(w * scale)}" height="{round(h * scale)}" role="img" aria-label="{a}"><title>{a}</title>'
        f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#fff"/>' + ''.join(els) + '</svg>\n')

def chain(x, y, parts, z=17, gap=20):
    """Flat structural formula. parts: [label, up, down]; up/down = (label, bond order). Bonds join neighbours. Returns els, x end."""
    o = []; prev = None
    for p in parts:
        if isinstance(p, tuple) and len(p) == 2 and isinstance(p[1], str): p = (p, None, None)   # ('NH_2', colour)
        lab, up, dn = (list(p) + [None, None])[:3] if isinstance(p, (list, tuple)) else (p, None, None)
        col = INK
        if isinstance(lab, tuple): lab, col = lab
        if prev is not None: g = gap + (12 if up and up[0] == 'CH_3' or prev == 'CH_3' else 0); o.append(B(x + 2, y, x + g - 2, y)); x += g
        first = _f.getlength(lab[0]) / 100 * z if lab else 0; cx = x + first / 2
        o.append(T(x, y + z * .36, lab, z, col))
        for side, q in ((-1, up), (1, dn)):
            if q:
                o.append(B(cx, y + side * 12, cx, y + side * 28, q[1])); o.append(A(cx, y + side * 39, q[0], q[2] if len(q) > 2 else INK, z))
        x += width(lab, z); prev = up[0] if up else 1
    return ''.join(o), x

# ---------------------------------------------------------------- 7.5.1 hydrogen bonds of an amide
def amide_hbonds():
    e = [T(8, 26, '(a)', 16), T(330, 26, '(b)', 16)]
    ox, cy = 130, 176; hb = PURPLE
    # upper water: H points down at the carbonyl O
    e += [B(ox, 47, ox, 66), B(ox - 11, 35, ox - 27, 30), A(ox, 38, 'O', RED), A(ox, 77, 'H'), A(ox - 38, 28, 'H'), dots(ox, 90, ox, 117)]
    e += [A(ox, 130, 'O', RED), B(ox, 142, ox, cy - 12, 2), A(ox, cy, 'C'), B(ox - 11, cy, ox - 31, cy), T(ox - 66, cy + 6, 'CH_3', 17)]
    e += [B(ox + 11, cy, ox + 33, cy), A(ox + 45, cy, 'N', BLUE), B(ox + 45, cy + 12, ox + 45, cy + 30), A(ox + 45, cy + 41, 'H'), B(ox + 56, cy, ox + 76, cy), A(ox + 87, cy, 'H')]
    wx = ox + 142
    e += [dots(ox + 100, cy, wx - 13, cy), A(wx, cy, 'O', RED), B(wx + 8, cy - 9, wx + 20, cy - 23), A(wx + 27, cy - 32, 'H'), B(wx + 8, cy + 9, wx + 20, cy + 23), A(wx + 27, cy + 32, 'H')]
    x = 410; y = 128
    e += [T(x - 66, y + 6, 'CH_3', 17), B(x - 31, y, x - 11, y), A(x, y, 'C'), B(x, y - 12, x, y - 34, 2), A(x, y - 46, 'O', RED), B(x + 11, y, x + 33, y), A(x + 45, y, 'N', BLUE),
          B(x + 45, y + 12, x + 45, y + 30), A(x + 45, y + 41, 'H'), B(x + 56, y, x + 76, y), A(x + 87, y, 'H')]
    o2 = x + 142
    e += [dots(x + 100, y, o2 - 13, y), A(o2, y, 'O', RED), B(o2 + 12, y, o2 + 34, y, 2), A(o2 + 46, y, 'C'), B(o2 + 46, y + 12, o2 + 46, y + 30), A(o2 + 46, y + 41, 'CH_3'),
          B(o2 + 57, y, o2 + 79, y), A(o2 + 91, y, 'N', BLUE), B(o2 + 91, y - 12, o2 + 91, y - 30), A(o2 + 91, y - 41, 'H'), B(o2 + 102, y, o2 + 122, y), A(o2 + 133, y, 'H')]
    e += [dots(330, 236, 362, 236), T(372, 241, 'hydrogen bond', 14, PURPLE)]
    save('amide-hbonds', e, 704, 256, 'Hydrogen bonding in amides, shown with dotted lines. (a) Acetamide with two water molecules: an H of the upper water points at the lone pairs of the C=O oxygen, O-H...O=C, and an N-H of the amide points at the oxygen of the second water, N-H...O. (b) Two acetamide molecules: an N-H of one points at the C=O oxygen of the other, N-H...O=C.')

# ---------------------------------------------------------------- 7.6.1 amides and amidation (was Slide23.png)
def amidation():
    e = []; O2 = ('O', 2, RED)
    def put(x, y, parts, name, ital=None):
        c, x2 = chain(x, y, parts); e.append(c); mid = (x + x2) / 2
        e.append(T(mid, y + 48, name, 14, GREY, 'middle', False)); return x2
    put(14, 62, ['', ('C', O2), (('N', BLUE), None, None), ''], 'amide group')
    # open bond above N
    put(182, 62, ['CH_3', ('C', O2), ('NH_2', BLUE)], 'acetamide')
    cx, cy, r = 372, 62, 25
    P = [(cx + r * math.cos(math.radians(60 * i)), cy + r * math.sin(math.radians(60 * i))) for i in range(6)]
    for i in range(6):
        a, b = P[i], P[(i + 1) % 6]; e.append(line(*a, *b, 2.1))
        if i % 2 == 0:
            q = lambda p: (cx + (p[0] - cx) * .76, cy + (p[1] - cy) * .76); m = lambda p, s: (p[0] + (s[0] - p[0]) * .1, p[1] + (s[1] - p[1]) * .1)
            a2, b2 = q(a), q(b); e.append(line(*m(a2, b2), *m(b2, a2), 2.1))
    c, x2 = chain(cx + r + 20, cy, [('C', O2), ('NH_2', BLUE)]); e.append(B(cx + r, cy, cx + r + 18, cy) + c); e.append(T((cx - r + x2) / 2, cy + 48, 'benzamide', 14, GREY, 'middle', False))
    tw = put(500, 62, ['CH_3', ('C', O2), ('NH', BLUE), 'CH_3'], 'N-methylacetamide')
    e.append(line(14, 128, 660, 128, 1, '#c9d1dc'))
    y = 192
    x2 = put(14, y, ['CH_3', ('C', O2), ('OH', RED)], 'acetic acid'); e.append(T(x2 + 14, y + 7, '+', 20))
    x3 = put(x2 + 42, y, ['CH_3', ('NH_2', BLUE)], 'methylamine')
    e += [arrow(x3 + 18, y, x3 + 92, y), T(x3 + 52, y - 10, 'heat', 14, INK, 'middle')]
    x4 = put(x3 + 110, y, ['CH_3', ('C', O2), ('NH', BLUE), 'CH_3'], 'N-methylacetamide')
    e += [T(x4 + 14, y + 7, '+', 20), T(x4 + 42, y + 6, 'H_2O', 17, RED)]
    x4 += 42 + width('H_2O', 17)
    # the generic amide keeps an open bond up from N
    nx = 14 + 20 + _f.getlength('C') / 100 * 17 + 20 + _f.getlength('N') / 200 * 17; e.append(B(nx, 50, nx, 34))
    save('amides-amidation', e, max(round(tw + 14), round(x4 + 14)), 256, 'Top row, left to right: the general amide group, a carbon double-bonded to O and single-bonded to N; acetamide, CH3-C(=O)-NH2; benzamide, a benzene ring bonded to C(=O)-NH2; and N-methylacetamide, CH3-C(=O)-NH-CH3. Bottom row: the amidation reaction. Acetic acid, CH3-C(=O)-OH, plus methylamine, CH3-NH2, with heat over the arrow, gives N-methylacetamide, CH3-C(=O)-NH-CH3, plus H2O.')

# ---------------------------------------------------------------- 3.4 and 6.8: edits to the existing drawings
def patched():
    s = open('figures/batchGG/p597081-290.svg').read(); t = open('figures/batchGG/p597081-292.svg').read()
    def lab(s, label, alt, name):
        m = re.search(r'<g transform="translate\((20[0-9.]+|2[0-9.]+) 0\)"><line x1="1" y1="0" x2="(\d+)" y2="0"', s); assert m, name
        i = m.start(2) if False else s.index('<line', m.start()); s = s[:i] + T(int(m[2]) / 2 + 3, -7, label, 13, INK, 'middle') + s[i:]
        s = s.replace('viewBox="-4 -4 ', 'viewBox="-4 -16 ', 1); vb = re.search(r'viewBox="-4 -16 ([\d.]+) ([\d.]+)" width="(\d+)" height="(\d+)"', s)
        H = float(vb[2]) + 12; s = s.replace(vb[0], f'viewBox="-4 -16 {vb[1]} {H:.1f}" width="{vb[3]}" height="{round(int(vb[3]) * H / float(vb[1]))}"', 1)
        s = s.replace(' role="img">', f' role="img" aria-label="{alt}">', 1); ALT[name] = alt; open(OUT + name + '.svg', 'w').write(s)
    lab(s, 'Ni', "CH3CH=CHCH3 plus H2 (red), with Ni over the arrow, gives CH3CH-CHCH3 with a red H added to each of the middle carbons, 'or' CH3CH2CH2CH3 (butane).", 'butene-h2')
    lab(t, 'H^+', "CH3CH=CHCH3 plus H2O (blue), with H+ over the arrow, gives CH3CH-CHCH3 with H on one middle carbon and OH (blue) on the other, 'or' CH3CH2CHOHCH3 (2-butanol).", 'butene-h2o')
    s = open('figures/batchGG/p597116-564.svg').read()
    a = s.index('translate(60 116.2)'); h, q = s[:a], s[a:]
    o1 = '<text x="144" y="5.8" font-family="Helvetica,Arial,sans-serif" font-size="16" font-weight="700" fill="#2d3f4b">O</text>'
    o2 = '<text x="56.5" y="5.8" font-family="Helvetica,Arial,sans-serif" font-size="16" font-weight="700" fill="#2d3f4b">O</text>'
    assert q.count(o1) == 1 and q.count(o2) == 1
    q = q.replace(o1, o1.replace('#2d3f4b', '#2c5f9c')).replace(o2, o2.replace('#2d3f4b', '#23704f'))
    alt = 'CH3CH2CH2COOCH2CH3, with OCH2CH3 in green, plus H2O in blue, with H plus over a double arrow, gives CH3CH2CH2-C(=O)-OH, with the OH in blue from water, plus CH3CH2OH, with CH3CH2O in green and the H in blue from water.'
    ALT['ethyl-butanoate-hydrolysis'] = alt; open(OUT + 'ethyl-butanoate-hydrolysis.svg', 'w').write((h + q).replace(' role="img">', f' role="img" aria-label="{alt}">', 1))

# ---------------------------------------------------------------- 7.1 amines whose methyl looked bonded to H
def amines():
    P = [(14, 34), (45, 16), (76, 34), (107, 16)]; e = [line(*P[0], *P[1], 2.4), line(*P[1], P[2][0] - 10, P[2][1] - 6, 2.4), line(P[2][0] + 10, P[2][1] - 6, *P[3], 2.4), A(76, 34, 'N', BLUE, 18), B(76, 46, 76, 59, 1, INK, 2.4), A(76, 71, 'H', BLUE, 18)]
    save('ethylmethylamine', e, 122, 84, 'Skeletal structure of N-methylethanamine, a secondary amine: the nitrogen is bonded to an ethyl group, a methyl group and one H.', 1.15)
    cx, cy, r = 60, 96, 34; V = [(cx + r * math.cos(math.radians(90 + 60 * i)), cy - r * math.sin(math.radians(90 + 60 * i))) for i in range(6)]; e = []
    for i in range(6):
        a, b = V[i], V[(i + 1) % 6]; e.append(line(*a, *b, 2.4))
        if i % 2 == 0:
            q = lambda p: (cx + (p[0] - cx) * .8, cy + (p[1] - cy) * .8); m = lambda p, s: (p[0] + (s[0] - p[0]) * .1, p[1] + (s[1] - p[1]) * .1)
            a2, b2 = q(a), q(b); e.append(line(*m(a2, b2), *m(b2, a2), 2.4))
    e += [line(60, 62, 60, 41, 2.4), A(60, 28, 'HN', BLUE, 18, 1), line(70, 22, 91, 10, 2.4)]
    save('n-methylaniline', e, 122, 140, 'Skeletal structure of N-methylaniline: a benzene ring bonded to N, which also carries one H and a methyl group.', 1)

# ---------------------------------------------------------------- 9.6 steroids
S3 = math.sqrt(3) / 2
def _d(p, deg, L=1): return (p[0] + L * math.cos(math.radians(deg)), p[1] + L * math.sin(math.radians(deg)))
CORE = {1: (0, 1), 2: (-S3, .5), 3: (-S3, -.5), 4: (0, -1), 5: (S3, -.5), 10: (S3, .5), 6: (2 * S3, -1), 7: (3 * S3, -.5), 8: (3 * S3, .5), 9: (2 * S3, 1),
        14: (4 * S3, 1), 13: (4 * S3, 2), 12: (3 * S3, 2.5), 11: (2 * S3, 2)}
CORE[17] = _d(CORE[13], 18); CORE[15] = _d(CORE[14], -18); CORE[16] = _d(CORE[17], -54)
CORE[19] = _d(CORE[10], 90); CORE[18] = _d(CORE[13], 84)
CB = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 10), (10, 1), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (9, 11), (11, 12), (12, 13), (13, 14), (14, 8), (14, 15), (15, 16), (16, 17), (17, 13), (10, 19), (13, 18)]
class RawMol(Mol):
    """rdsvg.Mol from an explicit atom/bond list, so the four rings keep the standard steroid layout."""
def steroid(extra, dbl=(), labels=None):
    pos = dict(CORE); el = {k: 'C' for k in pos}; ch = {}; bonds = [(a, b, 2 if (a, b) in dbl or (b, a) in dbl else 1) for a, b in CB]
    for name, elem, to, order, deg, *c in extra:
        pos[name] = _d(pos[to], deg); el[name] = elem; bonds.append((to, name, order))
        if c: ch[name] = c[0]
    keys = list(pos); rw = Chem.RWMol(); ix = {}
    for k in keys:
        a = Chem.Atom(el[k]); a.SetFormalCharge(ch.get(k, 0)); ix[k] = rw.AddAtom(a)
    for a, b, o in bonds: rw.AddBond(ix[a], ix[b], Chem.BondType.DOUBLE if o == 2 else Chem.BondType.SINGLE)
    m = rw.GetMol(); Chem.SanitizeMol(m); smi = Chem.MolToSmiles(m, kekuleSmiles=False); order = list(m.GetPropsAsDict(True, True)['_smilesAtomOutputOrder'])
    coords = [pos[keys[i]] for i in order]; inv = {keys[i]: n for n, i in enumerate(order)}
    lab = {inv[k]: v for k, v in (labels or {}).items()}
    return Mol(smi, coords=coords, labels=lab), smi, inv
ENONE = [('O3', 'O', 3, 2, 210)]
def steroids():
    from rdkit.Chem.rdMolDescriptors import CalcMolFormula
    spec = {
     'aldosterone': (ENONE + [('O11', 'O', 11, 1, 150), ('O18', 'O', 18, 2, 140), ('C20', 'C', 17, 1, 72), ('O20', 'O', 'C20', 2, 132), ('C21', 'C', 'C20', 1, 12), ('O21', 'O', 'C21', 1, 60)], [(4, 5)], 'C21H28O5',
        'Structure of aldosterone: four fused rings, all closed. Ring A has a ketone and a double bond, ring C has an OH, a CHO (aldehyde) sits where rings C and D join, and ring D carries a C(=O)CH2OH side chain.'),
     'cortisol': (ENONE + [('O11', 'O', 11, 1, 150), ('O17', 'O', 17, 1, 5), ('C20', 'C', 17, 1, 80), ('O20', 'O', 'C20', 2, 140), ('C21', 'C', 'C20', 1, 20), ('O21', 'O', 'C21', 1, -40)], [(4, 5)], 'C21H30O5',
        'Structure of cortisol (hydrocortisone): four fused rings, all closed. Ring A has a ketone and a double bond, ring C has an OH, there are two methyl groups, and ring D carries an OH and a C(=O)CH2OH side chain on the same carbon.'),
     'progesterone': (ENONE + [('C20', 'C', 17, 1, 72), ('O20', 'O', 'C20', 2, 132), ('C21', 'C', 'C20', 1, 12)], [(4, 5)], 'C21H30O2',
        'Structure of progesterone: four fused rings, all closed. Ring A has a ketone and a double bond, there are two methyl groups, and ring D carries a C(=O)CH3 group.')}
    for n, (ex, db, form, alt) in spec.items():
        m, smi, inv = steroid(ex, db); assert CalcMolFormula(Chem.MolFromSmiles(smi)) == form, (n, smi, CalcMolFormula(Chem.MolFromSmiles(smi)))
        b = m.box; name = {'cortisol': 'Cortisol (hydrocortisone)'}.get(n, n.capitalize()); w = b[2] - b[0] + 16; h = b[3] - b[1] + 34
        e = m.shifted(8 - b[0], 6 - b[1]) + [T(w / 2, h - 8, name, 15, INK, 'middle', False)]
        save(n, e, round(w), round(h), alt, .92)
    oh = [('O3', 'O', 3, 1, 210), ('O7', 'O', 7, 1, -30), ('O12', 'O', 12, 1, 90), ('C20', 'C', 17, 1, 72), ('C21', 'C', 'C20', 1, 132), ('C22', 'C', 'C20', 1, 12), ('C23', 'C', 'C22', 1, -40), ('C24', 'C', 'C23', 1, 20), ('O24', 'O', 'C24', 2, 80)]
    a, s1, _ = steroid(oh + [('Oa', 'O', 'C24', 1, -40)]); b, s2, iv = steroid(oh + [('N', 'N', 'C24', 1, -40), ('Cg', 'C', 'N', 1, 20), ('Cx', 'C', 'Cg', 1, -40), ('Ox', 'O', 'Cx', 2, -100), ('Oy', 'O', 'Cx', 1, 20, -1)])
    assert CalcMolFormula(Chem.MolFromSmiles(s1)) == 'C24H40O5' and CalcMolFormula(Chem.MolFromSmiles(s2)) == 'C26H42NO6-', (s1, s2, CalcMolFormula(Chem.MolFromSmiles(s2)))
    top = min(a.box[1], b.box[1]); W1 = a.box[2] - a.box[0]; H = max(a.box[3], b.box[3]) - top; dx2 = W1 + 46 - b.box[0]
    e = a.shifted(8 - a.box[0], 8 - top) + b.shifted(dx2, 8 - top); g = lambda k: (b.p[iv[k]][0] + dx2, b.p[iv[k]][1] + 8 - top)
    ny = max(g('Ox')[1], g('N')[1]) + 26; x1, x2 = g('N')[0] - 12, g('Oy')[0] + 14
    e += [T(g('Oy')[0] + 26, g('Oy')[1] + 6, 'Na^+', 18, INK), line(x1, ny - 6, x1, ny, 1.8, PURPLE), line(x1, ny, x2, ny, 1.8, PURPLE), line(x2, ny - 6, x2, ny, 1.8, PURPLE), T((x1 + x2) / 2, ny + 18, 'from glycine', 15, PURPLE, 'middle')]
    w = dx2 + b.box[2] + 44
    e += [T(8 + W1 / 2, H + 34, '(a) Cholic acid, a bile acid', 16, INK, 'middle', False), T(dx2 + b.box[0] + 150, H + 34, '(b) Sodium glycocholate, a bile salt', 16, INK, 'middle', False)]
    save('bile-acids', e, round(w), round(H + 46), '(a) Cholic acid, a bile acid: four fused rings, all closed, with three OH groups and a side chain ending in COOH. (b) Sodium glycocholate, a bile salt: the same molecule with the side-chain acid joined through an amide to glycine (bracketed), ending in COO minus with Na plus.')

# ---------------------------------------------------------------- 10.4 peptide slide
def peptide():
    e = []; O2 = ('O', 2, RED); y = 72
    aa = lambda r: [(('H_2N', BLUE), None, None), ('C', (r, 1, PURPLE), ('H', 1)), ('C', O2), ('OH', RED)]
    def ch(x, y, parts):   # H2N needs its bond on the N side only, which the plain chain already gives
        c, x2 = chain(x, y, parts, 16, 18); e.append(c); return x2
    a = ch(10, y, aa('R_1')); e.append(T((10 + a) / 2, y + 66, 'amino acid 1', 14, GREY, 'middle', False)); e.append(T(a + 9, y + 7, '+', 19))
    b0 = a + 31; b = ch(b0, y, aa('R_2')); e.append(T((b0 + b) / 2, y + 66, 'amino acid 2', 14, GREY, 'middle', False))
    x1, x2 = b + 12, b + 128; m = (x1 + x2) / 2
    e += [arrow(x1, y - 5, x2, y - 5), arrow(x2, y + 5, x1, y + 5), T(m, y - 33, 'peptide forms', 13, INK, 'middle', False), T(m, y - 16, 'condensation', 13, GREEN, 'middle'), T(m, y + 26, 'peptide breaks', 13, INK, 'middle', False), T(m, y + 43, 'hydrolysis', 13, GREEN, 'middle')]
    d0 = x2 + 14
    d = ch(d0, y, [(('H_2N', BLUE), None, None), ('C', ('R_1', 1, PURPLE), ('H', 1)), ('C', O2), (('N', BLUE), None, ('H', 1)), ('C', ('R_2', 1, PURPLE), ('H', 1)), ('C', O2), ('OH', RED)])
    e += [T((d0 + d) / 2, y + 66, 'dipeptide', 14, GREY, 'middle', False), T(d + 9, y + 7, '+', 19), T(d + 31, y + 6, 'H_2O', 16, RED)]; W = d + 31 + width('H_2O', 16) + 12
    e.append(line(10, 156, W - 10, 156, 1, '#c9d1dc')); y = 222
    g = ch(10, y, [(('H_2N', BLUE), None, None), ('C', ('H', 1), ('H', 1)), ('C', O2), (('N', BLUE), None, ('H', 1)), ('C', ('CH_3', 1), ('H', 1)), ('C', O2), ('OH', RED)])
    e += [T((10 + g) / 2, y + 66, 'glycylalanine (Gly-Ala), a dipeptide', 14, GREY, 'middle', False), T(g + 10, y + 7, '+', 19), T(g + 34, y + 6, 'H_2O', 16, RED)]
    x1 = g + 34 + width('H_2O', 16) + 14; x2 = x1 + 96; e += [arrow(x1, y, x2, y), T((x1 + x2) / 2, y - 25, 'H^+ or', 13, INK, 'middle'), T((x1 + x2) / 2, y - 9, 'enzyme', 13, INK, 'middle')]
    p = x2 + 14; q = ch(p, y, [(('H_2N', BLUE), None, None), ('C', ('H', 1), ('H', 1)), ('C', O2), ('OH', RED)]); e += [T((p + q) / 2, y + 66, 'glycine', 14, GREY, 'middle', False), T(q + 9, y + 7, '+', 19)]
    r0 = q + 31; r = ch(r0, y, [(('H_2N', BLUE), None, None), ('C', ('CH_3', 1), ('H', 1)), ('C', O2), ('OH', RED)]); e.append(T((r0 + r) / 2, y + 66, 'alanine', 14, GREY, 'middle', False))
    save('peptide-forms-breaks', e, round(max(W, r + 12)), 304, 'Top row: two generic amino acids, amino acid 1 with side chain R1 plus amino acid 2 with side chain R2, each drawn as H2N-CH(R)-COOH, in balance with a dipeptide plus H2O. The forward arrow reads peptide forms, condensation; the reverse arrow reads peptide breaks, hydrolysis. Bottom row: glycylalanine (Gly-Ala), a dipeptide, plus H2O, with H+ or an enzyme over the arrow, gives glycine plus alanine.')

# ---------------------------------------------------------------- 12.3 label, 14.4 label
def relabel():
    s = open(CDOG).read(); old = 'reverse transcription (retroviruses only)'; assert s.count('>' + old + '<') == 1
    s = s.replace('>' + old + '<', '>reverse transcription (retroviruses such as HIV)<').replace('<rect x="111.0" y="262.3" width="304.0"', '<rect x="75.0" y="262.3" width="376.0"'); assert 'x="75.0"' in s
    al = html.unescape(re.search(r'aria-label="([^"]*)"', s)[1]) if 'aria-label' in s else ''
    open(OUT + 'central-dogma.svg', 'w').write(re.sub(r'only by retroviruses|retroviruses only', 'by retroviruses such as HIV', s))
    s = open('figures/batchGB/atp-synthase.svg').read(); assert s.count('about 4 H') == 1 and len(re.findall(r'>4 H<', s)) == 1
    s = s.replace('>about 4 H<', '>about 3 H<').replace('>4 H<', '>3 H<'); s = s.replace('About 4 H+', 'About 3 H+'); open(OUT + 'atp-synthase.svg', 'w').write(s)
CDOG = '/private/tmp/claude-501/s/408440171239/scratchpad/imgsrc/b582055d8e21.svg'

# ---------------------------------------------------------------- maps
KINDS = dict(mol=('#ffffff', '#8fa6b8', INK), note=('#f3effd', '#c9b8ea', '#4a3a73'), start=('#f2e8f7', '#b48cc8', '#5b3a72'), energy=('#fff6e2', '#e2c77a', '#80601a'))
CAP = '#3b5f7a'
class Box:
    def __init__(b, cx, cy, text, kind='mol', z=17, left=False, w=None):
        b.L = text.split('\n'); b.cx, b.cy, b.z, b.k, b.left = cx, cy, z, KINDS[kind], left; b.w = w or max(width(t, z) for t in b.L) + 26; b.h = len(b.L) * (z + 4) + 16
    def svg(b):
        o = f'<rect x="{b.cx - b.w / 2:.1f}" y="{b.cy - b.h / 2:.1f}" width="{b.w:.1f}" height="{b.h:.1f}" rx="10" fill="{b.k[0]}" stroke="{b.k[1]}" stroke-width="2"/>'
        for i, t in enumerate(b.L):
            y = b.cy + (i - (len(b.L) - 1) / 2) * (b.z + 4) + b.z * .36
            o += T(b.cx - b.w / 2 + 13, y, t, b.z, b.k[2]) if b.left else T(b.cx, y, t, b.z, b.k[2], 'middle')
        return o
    T_ = property(lambda b: b.cy - b.h / 2); B_ = property(lambda b: b.cy + b.h / 2); L_ = property(lambda b: b.cx - b.w / 2); R_ = property(lambda b: b.cx + b.w / 2)
def lab(x, y, text, z=15, anc='middle', bg=False):
    L = text.split('\n'); w = max(width(t, z) for t in L) + 10; h = len(L) * (z + 3); o = f'<rect x="{x - w / 2:.1f}" y="{y - h / 2 - 2:.1f}" width="{w:.1f}" height="{h + 4}" fill="#fff"/>' if bg else ''
    return o + ''.join(T(x, y + (i - (len(L) - 1) / 2) * (z + 3) + z * .36, t, z, CAP, anc, True, True) for i, t in enumerate(L))
def dash(s): return s.replace('<line ', '<line stroke-dasharray="7 5" ', 1)
def frame(w, h): return f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="#fff" stroke="#e2dccd" stroke-width="2" stroke-dasharray="6 4"/>'
def maps():
    # Chapter 6
    X = [104, 296, 488, 680, 936]; W, H = 1040, 392; e = [frame(W, H), T(20, 32, 'Chapter 6 concept map: Carboxylic acids and esters', 19)]
    r = Box(392, 68, 'Acyl group C(=O)–', 'start'); e += [r.svg(), line(392, r.B_, 392, 108, 2.4), line(X[0], 108, X[3], 108, 2.4)]
    N = ['Carboxylic acids', 'Esterification', 'Hydrolysis', 'Esters', 'Phosphate esters']; K = ['–COOH', 'acid + alcohol', 'split by water', '–COO–']
    F = ['• weak acids: RCOO^−\n   in the body\n• with base:\n   carboxylate salts', '• condensation:\n   loses H_2O', '• acid: gives acid\n   + alcohol\n• base: gives salt +\n   alcohol\n   (saponification)', '• many smell fruity\n• no O–H: lower\n   bp than acids', '• C–O–P link, no\n   acyl group\n• in ATP, DNA']
    B5 = [Box(x, 196, n) for x, n in zip(X, N)]
    for i, (x, b, f) in enumerate(zip(X, B5, F)):
        if i < 4: e += [arrow(x, 108, x, b.T_ - 2), lab(x, 137, K[i], bg=True)]
        g = Box(x, 0, f, 'note', 16, True, 182); g.cy = 246 + g.h / 2; e += [arrow(x, b.B_, x, 244, '#8a97a6', 1.8), b.svg(), g.svg()]
    e += [dash(arrow(B5[3].R_ + 3, 196, B5[4].L_ - 3, 196)), lab((B5[3].R_ + B5[4].L_) / 2, 166, 'same pattern,\nphosphoric acid')]
    save('concept-map-ch06', e, W, H, 'Concept map for Chapter 6, Carboxylic acids and esters. Center: Acyl group C(=O)–. Branches: Carboxylic acids (–COOH; weak acids, RCOO− in the body; with base, carboxylate salts); Esterification (acid + alcohol; a condensation that loses H2O); Hydrolysis (split by water; acid gives the acid + alcohol; base gives the carboxylate salt + alcohol, saponification); Esters (–COO–; many smell fruity; no O–H, so lower boiling points than acids). A dashed arrow, same pattern with phosphoric acid, leads from Esters to Phosphate esters (C–O–P link, no acyl group; in ATP and DNA).')
    # Chapter 14: a chain, read top to bottom
    W, H = 600, 566; e = [frame(W, H), T(20, 32, 'Chapter 14 concept map: Metabolism and energy', 19)]; Y = [76, 184, 292, 400, 508]
    N = [('Acetyl CoA', 'start'), ('Citric acid cycle', 'mol'), ('Electron transport', 'mol'), ('ATP synthase', 'mol'), ('ATP', 'energy')]; K = ['enters', 'NADH, FADH_2 go to', 'H^+ flows back through', 'makes']
    F = [None, '• per turn: 3 NADH, 1 FADH_2,\n   1 GTP, 2 CO_2', '• ends at: O_2 → H_2O\n• pumps H^+ out of the matrix', '• process: oxidative\n   phosphorylation', '• per glucose: 32 in liver,\n   30 in muscle and brain']
    bx = [Box(110, y, n, k) for y, (n, k) in zip(Y, N)]
    for i, b in enumerate(bx):
        e.append(b.svg())
        if i < 4: e += [arrow(110, b.B_ + 2, 110, bx[i + 1].T_ - 3), lab(124, (b.B_ + bx[i + 1].T_) / 2, K[i], anc='start')]
        if F[i]: g = Box(445, Y[i], F[i], 'note', 16, True, 272); e += [arrow(b.R_ + 2, Y[i], g.L_ - 3, Y[i], '#8a97a6', 1.8), g.svg()]
    save('concept-map-ch14', e, W, H, 'Concept map for Chapter 14, Metabolism and energy, drawn as a chain. Acetyl CoA enters the citric acid cycle (per turn 3 NADH, 1 FADH2, 1 GTP, 2 CO2). NADH and FADH2 go to electron transport (ends at O2, which becomes H2O; pumps H+ out of the matrix). H+ flows back through ATP synthase (process: oxidative phosphorylation), which makes ATP (per glucose, 32 in liver, 30 in muscle and brain).')
    # Reaction roadmap, 7.12
    W, H = 1240, 580; z = 16; P = dict(halo=(92, 160, 'Alkyl halide\nR–X'), alkane=(92, 320, 'Alkane'), co2=(92, 460, 'CO_2 + H_2O', 'energy'), alkene=(292, 320, 'Alkene\nC=C'), alc=(486, 320, 'Alcohol\n1° or 2°'), ald=(690, 210, 'Aldehyde'),
        ket=(690, 450, 'Ketone'), hemi=(690, 70, 'Hemiacetal →\nacetal', 'note'), acid=(890, 210, 'Carboxylic\nacid'), ester=(1120, 60, 'Ester'), salt=(1120, 210, 'Carboxylate\nion (salt)'), amide=(1120, 402, 'Amide'), amine=(890, 530, 'Amine'), amm=(1120, 530, 'Ammonium\nion (salt)'))
    b = {k: Box(v[0], v[1], v[2], v[3] if len(v) > 3 else 'mol', z) for k, v in P.items()}; e = [frame(W, H)]
    def edge_pt(q, tx, ty, off=(0, 0)):
        dx, dy = tx - q.cx, ty - q.cy; s = min((q.w / 2 + 4) / abs(dx) if dx else 9e9, (q.h / 2 + 4) / abs(dy) if dy else 9e9); return q.cx + dx * s + off[0], q.cy + dy * s + off[1]
    def go(i, j, d=0, dashed=False):
        p, q = b[i], b[j]; L = math.hypot(q.cx - p.cx, q.cy - p.cy); o = (-(q.cy - p.cy) / L * d, (q.cx - p.cx) / L * d)
        s = arrow(*edge_pt(p, q.cx, q.cy, o), *edge_pt(q, p.cx, p.cy, o)); e.append(dash(s) if dashed else s)
    for i, j in (('alkane', 'halo'), ('alkene', 'halo'), ('alkene', 'alkane'), ('alkane', 'co2'), ('alc', 'ald'), ('ald', 'hemi'), ('ald', 'acid'), ('ester', 'salt'), ('acid', 'salt'), ('amide', 'salt'), ('amine', 'amide'), ('amine', 'amm')): go(i, j)
    for i, j, d in (('alkene', 'alc', -6), ('alc', 'ket', -6), ('acid', 'ester', -6), ('acid', 'amide', 6)): go(i, j, d); go(j, i, d, True)
    LB = [(102, 245, 'X_2, light', 'start'), (222, 226, 'HX', 'start'), (194, 304, 'H_2, Pt/Ni', 'middle'), (102, 390, 'O_2 (burn)', 'start'), (388, 296, 'H_2O, H^+', 'middle'), (388, 344, 'H_2SO_4,\nheat', 'middle'), (576, 252, '1°: [O]', 'end'),
          (612, 374, '2°: [O]', 'start'), (564, 402, '[H]', 'end'), (700, 144, '+ ROH, H^+', 'start'), (786, 194, '[O]', 'middle'), (988, 122, '+ alcohol, H^+', 'end'), (1036, 142, 'H_2O, H^+', 'start'), (1130, 134, 'NaOH\n(saponify)', 'start'), (1004, 194, 'NaOH', 'middle'),
          (970, 318, '+ amine, heat', 'end'), (1018, 276, 'H_2O, H^+\n(amine leaves\nas its salt)', 'start'), (1130, 300, 'NaOH', 'start'), (984, 440, '+ carboxylic\nacid, heat', 'end'), (1000, 514, '+ HCl', 'middle')]
    e += [lab(x, y, t, 14, a) for x, y, t, a in LB] + [q.svg() for q in b.values()]
    save('reaction-roadmap', e, W, H, 'Reaction Roadmap. Alkane to alkyl halide with X2 and light; alkane burns in O2 to CO2 and water; alkene to alkane with H2 and Pt or Ni; alkene to alkyl halide with HX; alkene to alcohol with water and acid, and alcohol back to alkene with H2SO4 and heat; 1 degree alcohol oxidized to aldehyde, 2 degree alcohol oxidized to ketone, ketone reduced back to alcohol with [H]; aldehyde plus alcohol gives hemiacetal then acetal; aldehyde oxidized to carboxylic acid; carboxylic acid plus alcohol gives ester, ester hydrolyzed back to acid; ester with NaOH and carboxylic acid with NaOH give carboxylate ion; carboxylic acid plus amine with heat gives amide; amide with water and acid goes back to the carboxylic acid, and the amine leaves as its salt; amide with NaOH gives carboxylate ion; amine plus HCl gives ammonium ion.')

# ---------------------------------------------------------------- borrowed art, redrawn
def formula():
    e = [T(180, 44, 'NH_3', 34, INK, 'middle')]; x = 180 - width('NH_3', 34) / 2
    e += [arrow(96, 88, x + 8, 54, BLUE), arrow(286, 88, x + width('NH_3', 34) - 2, 60, GREEN)]
    for x, col, L in ((92, BLUE, ['no subscript:', '1 nitrogen atom']), (286, GREEN, ['subscript 3:', '3 hydrogen atoms'])): e += [T(x, 108 + 19 * i, t, 15, col, 'middle', i == 0) for i, t in enumerate(L)]
    save('reading-a-formula', e, 380, 140, 'The molecular formula NH3 with two arrows. One points to the N: no subscript means 1 nitrogen atom. The other points to the subscript 3: 3 hydrogen atoms.')
def ov(cx, cy, deg, a=22, b=11.5, z=15):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return (f'<g transform="translate({cx} {cy})"><ellipse rx="{a}" ry="{b}" transform="rotate({deg})" fill="#eef3fb" stroke="{INK}" stroke-width="1.6"/></g>' + T(cx + c * a * .56, cy + s * a * .56 + 6, '+', z, BLUE, 'middle') + T(cx - c * a * .56, cy - s * a * .56 + 6, '−', z, RED, 'middle'))
def dipoles():
    e = ['<defs><linearGradient id="gvd"><stop offset="0" stop-color="#cfe0f7"/><stop offset=".5" stop-color="#ffffff"/><stop offset="1" stop-color="#f8d2ce"/></linearGradient></defs>',
         f'<ellipse cx="160" cy="58" rx="146" ry="44" fill="url(#gvd)" stroke="{INK}" stroke-width="2"/>', T(48, 68, 'δ^+', 28, BLUE, 'middle'), T(272, 68, 'δ^−', 28, RED, 'middle'), arrow(96, 58, 226, 58, INK, 2.4, 11, True)]
    save('molecular-dipole', e, 320, 116, 'An oval that stands for a polar molecule, with a partial positive charge (delta plus) at the left end and a partial negative charge (delta minus) at the right end. A crossed arrow points from the positive end to the negative end.')
    e = [T(14, 24, 'No electric field: the molecules point every way', 15)]
    ang = [20, 140, -60, 95, 200, -25, 60, 170, -110, 30, 250, -10]
    P = [(64 + 74 * i, 66 + (0 if i % 2 else 8)) for i in range(6)] + [(100 + 74 * i, 112 + (6 if i % 2 else 0)) for i in range(6)]
    plate = lambda y: f'<rect x="14" y="{y}" width="492" height="8" rx="2" fill="#8a93a5"/>'
    e += [plate(34), plate(140)] + [ov(x - 14, y, a) for (x, y), a in zip(P, ang)]
    e += [T(14, 190, 'Field on: each − end turns toward the + plate', 15), plate(222), plate(328)] + [ov(x - 14, y + 188, 90 + d) for (x, y), d in zip(P, [8, -12, 14, -6, 10, -15, -9, 12, 5, -14, 9, -7])]
    e += [T(30 + 35.5 * i, 217, '+', 18, BLUE, 'middle') for i in range(14)] + [T(30 + 35.5 * i, 354, '−', 18, RED, 'middle') for i in range(14)]
    save('dipoles-in-a-field', e, 520, 362, 'Two panels of oval molecules between two plates, each marked with a plus end and a minus end. Top, no electric field: the molecules point in every direction. Bottom, field on, with the upper plate positive and the lower plate negative: the molecules line up with their negative ends toward the positive plate and their positive ends toward the negative plate.')
def wedge(x1, y1, x2, y2, w=5.5):
    L = math.hypot(x2 - x1, y2 - y1); nx, ny = -(y2 - y1) / L * w, (x2 - x1) / L * w
    return f'<polygon points="{x1:.1f},{y1:.1f} {x2 + nx:.1f},{y2 + ny:.1f} {x2 - nx:.1f},{y2 - ny:.1f}" fill="{INK}"/>'
def hashb(x1, y1, x2, y2, w=5.5, n=6):
    L = math.hypot(x2 - x1, y2 - y1); nx, ny = -(y2 - y1) / L, (x2 - x1) / L; o = ''
    for i in range(1, n + 1):
        t = i / n; q = w * t; x, y = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t; o += line(x + nx * q, y + ny * q, x - nx * q, y - ny * q, 1.7)
    return o
def pol(cx, cy, r, deg): return cx + r * math.cos(math.radians(deg)), cy - r * math.sin(math.radians(deg))
def center(cx, cy, atom, subs, dip=(), net=None, L=50, col=INK, off=11):
    """subs: (angle, label, colour, style); dip: angles whose bond dipole points outward (+) or inward (negative index)."""
    o = ''
    for deg, lab, c, st in subs:
        a, b = pol(cx, cy, 11, deg), pol(cx, cy, L - 12, deg)
        o += {'-': lambda: line(*a, *b, 2.2), '=': lambda: B(*a, *b, 2), 'w': lambda: wedge(*a, *b), 'h': lambda: hashb(*a, *b)}[st]()
        p = pol(cx, cy, L, deg); o += A(*p, lab, c, 17)
    o += A(cx, cy, atom, col, 17)
    for deg, side, out in dip:
        p, q = pol(cx, cy, 13, deg), pol(cx, cy, L - 9, deg); n = math.radians(deg + 90 * side); dx, dy = off * math.cos(n), -off * math.sin(n)
        p, q = (p[0] + dx, p[1] + dy), (q[0] + dx, q[1] + dy); o += arrow(*(p + q if out else q + p), RED, 1.9, 7, True)
    if net: x1, y1, x2, y2 = net; o += arrow(cx + x1, cy + y1, cx + x2, cy + y2, BLUE, 2.8, 10, True)
    return o
def polarity():
    G = GREEN; T4 = lambda tl, tc, l, lc, ri: [(90, tl, tc, '-'), (205, l, lc, '-'), (310, l, lc, 'w'), (320, l, lc, 'h')]
    e = [center(120, 104, 'C', [(90, 'Cl', G, '-'), (205, 'Cl', G, '-'), (305, 'Cl', G, 'w'), (348, 'Cl', G, 'h')], [(90, 1, 1), (205, -1, 1), (305, -1, 1), (348, 1, 1)], L=62),
         T(120, 22, 'CCl_4', 18, INK, 'middle'), T(120, 200, 'nonpolar', 16, INK, 'middle'), T(120, 220, 'four equal pulls cancel', 14, GREY, 'middle', False),
         center(320, 104, 'C', [(90, 'Cl', G, '-'), (205, 'H', INK, '-'), (305, 'H', INK, 'w'), (348, 'H', INK, 'h')], [(90, 1, 1)], (82, 40, 82, -44), L=62),
         T(320, 22, 'CH_3Cl', 18, INK, 'middle'), T(320, 200, 'polar', 16, INK, 'middle'), T(320, 220, 'one strong pull is left over', 14, GREY, 'middle', False), T(412, 98, 'net', 14, BLUE), T(412, 115, 'dipole', 14, BLUE)]
    save('ccl4-ch3cl', e, 460, 232, 'Two tetrahedral molecules drawn with wedge and dash bonds. CCl4, nonpolar: four equal bond dipoles point out toward the four Cl atoms and cancel. CH3Cl, polar: one bond dipole points toward the single Cl and is not canceled, so a net dipole arrow points toward the Cl end.')
    X = [70, 200, 330]; e = []
    def cap(x, y, f, t, c): e.extend([T(x, y, f, 16, INK, 'middle'), T(x, y + 19, t, 14, c, 'middle')])
    y = 78
    e += [T(44, y + 6, 'H', 17), line(60, y, 84, y, 2.2), T(88, y + 6, 'Cl', 17, G), arrow(56, y - 16, 92, y - 16, RED, 1.9, 7, True), arrow(48, y + 22, 98, y + 22, BLUE, 2.8, 10, True)]; cap(70, 152, 'HCl', 'polar', BLUE)
    e.append(center(200, 84, 'B', [(90, 'Cl', G, '-'), (210, 'Cl', G, '-'), (330, 'Cl', G, '-')], [(90, 1, 1), (210, 1, 1), (330, 1, 1)])); cap(200, 152, 'BCl_3', 'nonpolar', INK)
    e.append(center(330, 78, 'C', [(90, 'O', RED, '='), (210, 'H', INK, '-'), (330, 'H', INK, '-')], [(90, 1, 1)], (66, 30, 66, -44))); cap(330, 152, 'CH_2O', 'polar', BLUE)
    y = 268
    e.append(center(70, y - 10, 'N', [(210, 'H', INK, '-'), (280, 'H', INK, 'w'), (335, 'H', INK, 'h')], [(210, -1, 0), (280, -1, 0), (335, 1, 0)], col=BLUE, off=12)); e += [f'<circle cx="{70 + d}" cy="{y - 24}" r="2" fill="{INK}"/>' for d in (-4, 4)]; e.append(arrow(136, y + 28, 136, y - 40, BLUE, 2.8, 10, True)); cap(70, 344, 'NH_3', 'polar', BLUE)
    e.append(center(210, y, 'C', [(90, 'H', INK, '-'), (205, 'Cl', G, '-'), (300, 'Cl', G, 'w'), (345, 'Cl', G, 'h')], [(205, -1, 1), (300, -1, 1), (345, 1, 1)])); e.append(arrow(276, y - 46, 276, y + 34, BLUE, 2.8, 10, True)); cap(210, 344, 'CHCl_3', 'polar', BLUE)
    e.append(center(345, y, 'C', [(90, 'Cl', G, '-'), (205, 'Cl', G, '-'), (300, 'Cl', G, 'w'), (345, 'Cl', G, 'h')], [(90, 1, 1), (205, -1, 1), (300, -1, 1), (345, 1, 1)])); cap(345, 344, 'CCl_4', 'nonpolar', INK)
    e += [arrow(24, 392, 62, 392, RED, 1.9, 7, True), T(70, 397, 'bond dipole', 14, RED, bold=False), arrow(190, 392, 236, 392, BLUE, 2.8, 10, True), T(246, 397, 'net dipole of the molecule', 14, BLUE, bold=False)]
    save('polar-molecules', e, 430, 410, 'Six molecules with small red arrows for bond dipoles, which point to the more electronegative atom, and a large blue arrow for the net dipole. HCl, CH2O, NH3 and CHCl3 have a net dipole and are labeled polar. BCl3 and CCl4 have bond dipoles that cancel and are labeled nonpolar.')
def lipoprotein():
    import random; rnd = random.Random(7); cx, cy, R = 250, 190, 138; e = [f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#fffaf0"/>', f'<circle cx="{cx}" cy="{cy}" r="{R - 42}" fill="#fff1dc"/>']
    n = 60; chol = {6, 21, 35, 50}; prot = [(28, 34), (150, 40), (262, 34)]
    for i in range(n):
        d = 360 / n * i; 
        if any(min(abs(d - p), 360 - abs(d - p)) < w / 2 for p, w in prot): continue
        hx, hy = pol(cx, cy, R, d)
        if i in chol: a, b = pol(cx, cy, R - 6, d), pol(cx, cy, R - 32, d); e.append(line(*a, *b, 8, '#4c9a5b')); continue
        for s in (-1.3, 1.3): a, b = pol(cx, cy, R - 6, d + s * .6), pol(cx, cy, R - 32, d + s); e.append(line(*a, *b, 1.7, '#c98a1b'))
        e.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="6.6" fill="#5b93cf" stroke="#2c5f9c" stroke-width="1"/>')
    for p, w in prot:
        pts = [pol(cx, cy, R + 13, p + w * t / 2) for t in (-.9, -.45, 0, .45, .9)] + [pol(cx, cy, R - 15, p + w * t / 2) for t in (.8, .4, 0, -.4, -.8)]
        m = [((pts[k][0] + pts[(k + 1) % 10][0]) / 2, (pts[k][1] + pts[(k + 1) % 10][1]) / 2) for k in range(10)]
        e.append(f'<path d="M{m[9][0]:.1f} {m[9][1]:.1f}' + ''.join(f' Q{pts[k][0]:.1f} {pts[k][1]:.1f} {m[k][0]:.1f} {m[k][1]:.1f}' for k in range(10)) + f'Z" fill="#cdb7e6" stroke="{PURPLE}" stroke-width="1.6"/>')
    spots = []
    while len(spots) < 17:
        r, d = 80 * math.sqrt(rnd.random()), rnd.random() * 360; p = pol(cx, cy, r, d)
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > 29 for q in spots): spots.append(p)
    for k, (x, y) in enumerate(spots):
        t = rnd.random() * 360; g = lambda a, b: (x + a * math.cos(math.radians(t)) - b * math.sin(math.radians(t)), y + a * math.sin(math.radians(t)) + b * math.cos(math.radians(t)))
        if k % 3: e += [line(*g(-8, -7), *g(-8, 7), 3.4, '#b5542a')] + [line(*g(-8, b), *g(11, b), 1.9, '#d98a5a') for b in (-6, 0, 6)]
        else: e += [line(*g(-9, 0), *g(1, 0), 7.5, '#4c9a5b'), line(*g(2, 0), *g(12, 0), 1.9, '#d98a5a')]
    def lab(x, y, L, tx, ty, anc, col): e.extend([T(x, y + 18 * i, s, 15, col, anc, i == 0) for i, s in enumerate(L)]); xx = x - 5 if anc == 'start' else x + 5; e.append(line(xx, y - 5, tx, ty, 1.5, GREY))
    lab(424, 86, ['apolipoprotein'], *pol(cx, cy, R + 8, 28), 'start', PURPLE); lab(424, 214, ['phospholipid', 'head (polar) out,', 'tails (nonpolar) in'], *pol(cx, cy, R + 7, -6), 'start', BLUE)
    lab(424, 320, ['cholesterol'], *pol(cx, cy, R - 10, -60), 'start', GREEN); lab(92, 176, ['core:', 'triacylglycerols', 'and cholesteryl', 'esters'], cx - 62, cy - 8, 'end', '#96431e')
    x0 = -46; save('lipoprotein', e, 610, 350, 'Cutaway drawing of a lipoprotein particle. The core holds triacylglycerols and cholesteryl esters. Around it is a single layer of phospholipids, with polar heads facing out and nonpolar tails facing in, and some cholesterol. Apolipoproteins sit in the surface.', 1, x0)
def pet():
    y = 66; O2 = ('O', 2, RED); e = []; x0 = 24
    c, x = chain(x0, y, ['', ('O', RED), 'CH_2', 'CH_2', ('O', RED), ('C', O2), ''], gap=22); e.append(c); r = 25; cx = x + r
    P = [(cx + r * math.cos(math.radians(60 * i)), y + r * math.sin(math.radians(60 * i))) for i in range(6)]
    for i in range(6):
        a, b = P[i], P[(i + 1) % 6]; e.append(line(*a, *b, 2.1))
        if i % 2 == 0:
            q = lambda p: (cx + (p[0] - cx) * .76, y + (p[1] - y) * .76); m = lambda p, s: (p[0] + (s[0] - p[0]) * .1, p[1] + (s[1] - p[1]) * .1); a2, b2 = q(a), q(b); e.append(line(*m(a2, b2), *m(b2, a2), 2.1))
    x1 = cx + r; e.append(B(x1, y, x1 + 20, y)); c, x2 = chain(x1 + 22, y, [('C', O2), ''], gap=30); e.append(c)
    for bx, d in ((x0 + 9, 1), (x2 - 12, -1)): e.append(f'<path d="M{bx + 8 * d} 12 H{bx} V100 H{bx + 8 * d}" fill="none" stroke="{PURPLE}" stroke-width="2.2"/>')
    e += [T(x2 - 6, 110, 'n', 16, PURPLE, ital=True)]; o2 = x0 + 22 + _f.getlength('O') / 100 * 17 + 22 + 2 * width('CH_2', 17) + 44
    def br(a, b, t): e.extend([line(a, 118, a, 124, 1.6, GREY), line(a, 124, b, 124, 1.6, GREY), line(b, 118, b, 124, 1.6, GREY), T((a + b) / 2, 143, t, 14, GREY, 'middle', False)])
    br(x0 + 20, o2 + 12, 'from ethylene glycol'); br(o2 + 32, x2 - 24, 'from terephthalic acid')
    save('pet-repeat-unit', e, round(x2 + 14), 154, 'One repeat unit of polyethylene terephthalate (PET), in brackets with subscript n: O-CH2-CH2-O, from ethylene glycol, joined through an ester link to C(=O)-benzene ring-C(=O), from terephthalic acid.')

if __name__ == '__main__':
    for f in (amide_hbonds, amidation, patched, amines, steroids, peptide, relabel, maps, formula, dipoles, polarity, lipoprotein, pet):
        f(); print('ok', f.__name__)
    json.dump(ALT, open(OUT + 'alts.json', 'w'), indent=1, ensure_ascii=False)
