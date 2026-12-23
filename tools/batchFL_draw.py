"""Batch FL figures (Chapters 11-13): metabolites, nucleotide, peptides, coenzyme, graphs. One SVG per structure.
python3 draw.py <out folder>    Glucose, galactose, fructose and maltose are print-safe copies (ch8-*.svg) of figures/batchFH.
Last step: examples-kit/printsafe.js on the whole folder."""
import math, os, re, sys, html
OUT = (sys.argv[1] if len(sys.argv) > 1 and __name__ == '__main__' else os.environ.get('FL_OUT', 'figs')).rstrip('/') + '/'
os.makedirs(OUT, exist_ok=True)
INK, RED, GRAY, HI, EDGE = '#2d3f4b', '#c0392b', '#5a6478', '#ffe08a', '#b7791f'
FF = 'font-family="Helvetica,Arial,sans-serif"'; FIG = {}
W = dict(C=.722, H=.722, O=.778, P=.667, N=.722, S=.667, R=.722, U=.722, D=.722, A=.722, G=.778, T=.611, I=.278)
cw = lambda c: W.get(c, .556 if c.isdigit() else .584 if c in '+−' else .333 if c in '()-' else .278 if c in ' ilt.' else .58)
def toks(s):
    """'CH2OPO3^2-' -> [(text, 0 normal | 1 sub | -1 sup)]; digits are subscripts, ^... is a superscript, _x_ is plain"""
    out = []
    for m in re.finditer(r'\^(\d?[+-])|_([^_]+)_|(\d+)|([^\d^_]+)', s):
        if m[1]: out.append((m[1].replace('-', '−'), -1))
        elif m[2]: out.append((m[2], 0))
        elif m[3]: out.append((m[3], 1))
        else: out.append((m[4], 0))
    return out
def tw(s, z=18): return sum(sum(map(cw, t)) * (z if k == 0 else z - 4) for t, k in toks(s))
def extent(x, s, mode, z=18):
    w = tw(s, z); T = toks(s)
    if mode == 's': b = x - cw(T[0][0][0]) * z / 2 - sum(sum(map(cw, t)) * (z - 4) for t, k in T[:1] if k); return b, b + w
    if mode == 'e':
        last = [t for t, k in T if k == 0][-1][-1]; tail = sum(sum(map(cw, t)) * (z - 4) for t, k in T[len(T) - next(i for i, (t, k) in enumerate(reversed(T)) if k == 0):])
        e = x + cw(last) * z / 2 + tail; return e - w, e
    return x - w / 2, x + w / 2
def lab(x, y, s, mode='m', z=18, col=None):
    a, _ = extent(x, s, mode, z); o, d = '', 0
    for t, k in toks(s):
        want = {0: 0, 1: 5, -1: -7}[k]; o += f'<tspan dy="{want-d}"' + (f' font-size="{z-4}"' if k else '') + f'>{html.escape(t)}</tspan>'; d = want
    return f'<text x="{a:.1f}" y="{y+6.3:.1f}" font-size="{z}" font-weight="700" fill="{col or (RED if s=="O" else INK)}" {FF} xml:space="preserve">{o}</text>'
def ln(x1, y1, x2, y2, w=2.4, col=INK, dash=''): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"{dash and f" stroke-dasharray={chr(34)}{dash}{chr(34)}"}/>'
def box(x0, y0, x1, y1): return f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1-x0:.1f}" height="{y1-y0:.1f}" rx="7" fill="{HI}" stroke="{EDGE}" stroke-width="1.5"/>'
def txt(x, y, s, z=17, w=700, col=INK, a='middle'): return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{z}" font-weight="{w}" fill="{col}" {FF}>{html.escape(s)}</text>'
def num(x, y, n): return txt(x, y + 5, str(n), 14, 700, GRAY)
SKIP = set('f16bp-cut 3pg-hl 2pg-hl fumarate-hl malate-water glutamate-hl aspartate-hl acyl-coa-hl'.split())  # shaded set for 11.1, dropped: Dr. Dan wants those structures once
def save(name, w, h, alt, body, title=''):
    if name in SKIP: return
    for i, t in enumerate(title.split('|') if title else []): body += txt(w / 2, h + 18 + 21 * i, t); 
    if title: h += 28 + 21 * title.count('|')
    alt.encode('ascii'); a = html.escape(alt, quote=True); w, h = round(w), round(h)
    open(OUT + name + '.svg', 'w', encoding='utf-8').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{a}"><title>{a}</title><rect width="{w}" height="{h}" fill="#ffffff"/>{body}</svg>\n')
    FIG[name] = (w, h, alt)
say = lambda s: re.sub(r'\^(\d?)([+-])', lambda m: ' ' + (m[1] + ' ' if m[1] else '') + ('plus' if m[2] == '+' else 'minus'), s).replace('_', '').strip()
def dbl(x1, y1, x2, y2, o=3.2):
    L = math.hypot(x2 - x1, y2 - y1); nx, ny = -(y2 - y1) / L * o, (x2 - x1) / L * o
    return ln(x1 + nx, y1 + ny, x2 + nx, y2 + ny) + ln(x1 - nx, y1 - ny, x2 - nx, y2 - ny)

def chain(name, title, rows, hl=(), nums=False, vd=(), cut=None, extra='', first=1):
    """vertical (Fischer) chain. rows: (left, center, right), '=X' means a double bond. hl: (row, 'l'|'c'|'r'|'a'); vd: rows whose bond to the next is double"""
    G = 44; ext = [0, 0]; o = bg = ''; geo = []
    for l, c, r in rows:
        cx0, cx1 = extent(0, c, 's'); e = {'c': (cx0, cx1)}
        if l: e['l'] = extent(-46, l.lstrip('='), 'e')
        sh = max(0, cx1 - 8) if r else 0
        if r: e['r'] = extent(46 + sh, r.lstrip('='), 's')
        geo.append(e); ext = [min(ext[0], *(v[0] for v in e.values())), max(ext[1], *(v[1] for v in e.values()))]
    lw = max(len(t) for t in title.split('|')) * 9.3 / 2
    left, right = max(-ext[0] + (30 if nums else 10), lw), max(ext[1] + 10, lw); X = left; y = 22; words = []
    for i, ((l, c, r), e) in enumerate(zip(rows, geo)):
        for k, part in hl:
            if k == i:
                ks = [q for q in e if part == 'a' or q in part]; bg += box(X + min(e[q][0] for q in ks) - 5, y - 14, X + max(e[q][1] for q in ks) + 5, y + 15)
        o += lab(X, y, c, 's')
        for s, sg, m in ((l, -1, 'e'), (r, 1, 's')):
            d = max(0, e['c'][1] - 8) if sg > 0 else 0
            if s: o += (dbl if s[0] == '=' else ln)(X + sg * 10 + d, y, X + sg * 35 + d, y) + lab(X + sg * 46 + d, y, s.lstrip('='), m)
        if i < len(rows) - 1: o += (dbl if i in vd else ln)(X, y + 11, X, y + G - 11)
        if cut == i: bg += box(X - 9, y + 10, X + 9, y + G - 10); o += ln(X - 40, y + G / 2, X + 40, y + G / 2, 2.4, RED, '7 5')
        if nums: o += num(X + ext[0] - 16, y, i + first)
        side = [f"{'double-bonded ' if s[0]=='=' else ''}{say(s.lstrip('='))} on the {w}" for s, w in ((l, 'left'), (r, 'right')) if s]
        words.append(say(c) + (' with ' + ' and '.join(side) if side else '') + (', double bond down' if i in vd else '')); y += G
    save(name, left + right, y - G + 20, f"Structure of {title.replace('- |','-').replace('-|','-' if title[0] != '1' and 'enol' not in title else '').replace('|',' ').replace(chr(945),'alpha')}, a vertical chain. From the top: " + '; '.join(words) + '.' + (' ' + extra if extra else ''), bg + o, title)

def mol(name, title, atoms, bonds, alt, hl=(), pad=12, after='', minw=0):
    """atoms: (x, y, label, mode); bonds: (i, j, order[, 'in' point]); hl: lists of atom indices, one box each"""
    B = [(extent(a[0], a[2], a[3]) if a[2] else (a[0], a[0])) + ((a[1] - 13, a[1] + 14) if a[2] else (a[1], a[1])) for a in atoms]
    x0, x1, y0, y1 = min(b[0] for b in B) - pad, max(b[1] for b in B) + pad, min(b[2] for b in B) - pad, max(b[3] for b in B) + pad
    lw = max(max(len(t) for t in title.split('|')) * 9.3, minw) if title else 0
    if x1 - x0 < lw: d = (lw - x1 + x0) / 2; x0 -= d; x1 += d
    o = bg = ''
    for g in hl: bg += box(min(B[i][0] for i in g) - 5, min(B[i][2] for i in g) - 3, max(B[i][1] for i in g) + 5, max(B[i][3] for i in g) + 3)
    for b in bonds:
        i, j, n = b[:3]; (ax, ay), (bx, by) = atoms[i][:2], atoms[j][:2]; L = math.hypot(bx - ax, by - ay); u, v = (bx - ax) / L, (by - ay) / L
        def trim(k, s):
            if not atoms[k][2]: return 0
            # leave the label box along the bond direction
            px, py = atoms[k][:2]; t = 0
            while t < L / 2 and B[k][0] - 2 <= px + s * u * t <= B[k][1] + 2 and py - 10 <= py + s * v * t <= py + 10: t += .5
            return max(t, 9)
        s, e = trim(i, 1), trim(j, -1); p = (ax + u * s, ay + v * s, bx - u * e, by - v * e)
        if n == 0: o += ln(*p, 2.6, '#2f5fc4', '2 7')
        elif n == 1: o += ln(*p)
        elif len(b) == 3: o += dbl(*p)
        else:
            q = b[3]; nx, ny = -v, u
            if (q[0] - ax) * nx + (q[1] - ay) * ny < 0: nx, ny = -nx, -ny
            k1, k2 = (0 if s else L * .13), (0 if e else L * .13); o += ln(*p) + ln(p[0] + nx * 5.5 + u * k1, p[1] + ny * 5.5 + v * k1, p[2] + nx * 5.5 - u * k2, p[3] + ny * 5.5 - v * k2)
    o += ''.join(lab(a[0], a[1], a[2], a[3], col=a[4] if len(a) > 4 else None) for a in atoms if a[2]) + after
    save(name, x1 - x0, y1 - y0, alt, f'<g transform="translate({-x0:.1f} {-y0:.1f})">{bg}{o}</g>', title)

# ---------- three- to six-carbon acids, keto acids and sugar phosphates (open chain)
P2 = 'OPO3^2-'; CP = 'CH2OPO3^2-'; A, HX = ('', 'COO^-', ''), 'H'
OHr, OHl = ('H', 'C', 'OH'), ('HO', 'C', 'H'); KETO, CH2 = ('', 'C', '=O'), ('', 'CH2', '')
CO = lambda r: ('=O', 'C', r); C = lambda s: ('', s, '')
S = 'Shaded: '
g3p = [CO('H'), OHr, C(CP)]; bpg = [CO(P2), OHr, C(CP)]
chain('g3p', 'glyceraldehyde-|3-phosphate', g3p, nums=True); chain('g3p-hl', 'glyceraldehyde-|3-phosphate', g3p, [(0, 'a')], True, extra=S + 'C1, an aldehyde.')
chain('bpg', '1,3-bisphospho-|glycerate', bpg, nums=True); chain('bpg-hl', '1,3-bisphospho-|glycerate', bpg, [(0, 'a')], True, extra=S + 'C1, now bonded to two oxygens.')
f16 = [C(CP), KETO, OHl, OHr, OHr, C(CP)]; f1 = f16[:5] + [C('CH2OH')]
chain('f16bp-open', 'fructose-|1,6-bisphosphate', f16, nums=True); chain('f16bp-cut', 'fructose-|1,6-bisphosphate', f16, nums=True, cut=2, extra='Shaded and crossed by a dashed line: the C3-C4 bond, which breaks.')
chain('f1p-hl', 'fructose-1-phosphate', f1, [(0, 'c')], True, extra=S + 'the new phosphate on C1.'); chain('f1p-cut', 'fructose-1-phosphate', f1, nums=True, cut=2, extra='Shaded and crossed by a dashed line: the C3-C4 bond, which breaks.')
chain('dhap', 'dihydroxyacetone|phosphate (DHAP)', [C('CH2OH'), KETO, C(CP)]); chain('glyceraldehyde', 'glyceraldehyde', [CO('H'), OHr, C('CH2OH')])
p3, p2 = [CO('O^-'), OHr, C(CP)], [CO('O^-'), ('H', 'C', P2), C('CH2OH')]
chain('3pg', '3-phosphoglycerate', p3, nums=True); chain('3pg-hl', '3-phosphoglycerate', p3, [(2, 'c')], True, extra=S + 'the phosphate on C3.')
chain('2pg', '2-phosphoglycerate', p2, nums=True); chain('2pg-hl', '2-phosphoglycerate', p2, [(1, 'r')], True, extra=S + 'the phosphate, now on C2.')
mal, oaa = [A, OHl, CH2, A], [A, KETO, CH2, A]
chain('malate', 'malate', mal); chain('malate-hl', 'malate', mal, [(1, 'a')], extra=S + 'the alcohol carbon, with its H and OH.')
chain('malate-water', 'malate', mal, [(1, 'l'), (2, 'c')], extra=S + 'the OH and the CH2, where water added.')
chain('oxaloacetate', 'oxaloacetate', oaa); chain('oxaloacetate-hl', 'oxaloacetate', oaa, [(1, 'cr')], extra=S + 'the ketone C=O.'); chain('oxaloacetate-co2', 'oxaloacetate', oaa, [(3, 'c')], extra=S + 'the COO minus at the bottom, which came from CO2.')
glu, akg, asp = [A, ('^+H3N', 'C', 'H'), CH2, CH2, A], [A, KETO, CH2, CH2, A], [A, ('^+H3N', 'C', 'H'), CH2, A]
chain('glutamate', 'glutamate', glu); chain('glutamate-hl', 'glutamate', glu, [(1, 'l')], extra=S + 'the amino group.'); chain('akg', 'α-ketoglutarate', akg)
chain('aspartate', 'aspartate', asp); chain('aspartate-hl', 'aspartate', asp, [(1, 'l')], extra=S + 'the amino group.')
lac, pyr, pep = [A, OHl, C('CH3')], [A, KETO, C('CH3')], [A, ('', 'C', P2), CH2]
chain('lactate', 'lactate', lac); chain('lactate-hl', 'lactate', lac, [(1, 'a')], extra=S + 'the alcohol carbon, with its H and OH.')
chain('pyruvate', 'pyruvate', pyr); chain('pyruvate-hl', 'pyruvate', pyr, [(1, 'cr')], extra=S + 'the ketone C=O.')
chain('pep', 'phosphoenol-|pyruvate (PEP)', pep, vd=(1,)); chain('pep-hl', 'phosphoenol-|pyruvate (PEP)', pep, [(1, 'r')], vd=(1,), extra=S + 'the phosphate, which came from GTP.')
r5, ru5 = [CO('H'), OHr, OHr, OHr, C(CP)], [C('CH2OH'), KETO, OHr, OHr, C(CP)]
chain('ribulose-5p', 'ribulose-5-phosphate', ru5, nums=True); chain('ribulose-5p-hl', 'ribulose-5-phosphate', ru5, [(1, 'cr')], True, extra=S + 'the C=O on C2, a ketone.')
chain('ribose-5p', 'ribose-5-phosphate', r5, nums=True); chain('ribose-5p-hl', 'ribose-5-phosphate', r5, [(0, 'a')], True, extra=S + 'the CHO on C1, an aldehyde.')
chain('6pg-hl', '6-phosphogluconate', [CO('O^-'), OHr, OHl, OHr, OHr, C(CP)], [(0, 'a')], True, extra=S + 'C1, now a carboxylate.')
chain('galactitol', 'galactitol', [C('CH2OH'), OHr, OHl, OHl, OHr, C('CH2OH')], nums=True)
chain('glu-side', 'glutamate (Glu)', glu, [(2, 'c'), (3, 'c'), (4, 'c')], extra=S + 'the side chain, CH2-CH2-COO minus, which carries a negative charge.')
chain('val-side', 'valine (Val)', [A, ('^+H3N', 'C', 'H'), ('H3C', 'CH', 'CH3')], [(2, 'a')], extra=S + 'the side chain, CH(CH3)2, which is nonpolar.')

# ---------- fumarate and small molecules
fum = [(0, 0, 'C', 'm'), (48, 0, 'C', 'm'), (-26, -40, '^-OOC', 'e'), (-26, 40, 'H', 'm'), (74, -40, 'H', 'm'), (74, 40, 'COO^-', 's')]; fb = [(0, 1, 2), (0, 2, 1), (0, 3, 1), (1, 4, 1), (1, 5, 1)]
FA = 'Structure of fumarate: a C=C double bond. Each C carries one H and one COO minus. The two COO minus groups are on opposite sides (trans).'
mol('fumarate', 'fumarate', fum, fb, FA); mol('fumarate-hl', 'fumarate', fum, fb, FA + ' Shaded: the C=C, where water adds.', [(0, 1)])
H = 48
mol('ethanol', 'ethanol', [(0, 0, 'CH3', 'e'), (H, 0, 'CH2', 's'), (H + 66, 0, 'OH', 's')], [(0, 1, 1), (1, 2, 1)], 'Structure of ethanol: CH3-CH2-OH.')
mol('acetaldehyde', 'acetaldehyde', [(0, 0, 'CH3', 'e'), (H, 0, 'C', 'm'), (H, -44, 'O', 'm'), (2 * H, 0, 'H', 'm')], [(0, 1, 1), (1, 2, 2), (1, 3, 1)], 'Structure of acetaldehyde: CH3-C(=O)-H. Shaded: the aldehyde group.', [(1, 2, 3)])
mol('acetate', 'acetate', [(0, 0, 'CH3', 'e'), (H, 0, 'C', 'm'), (H, -44, 'O', 'm'), (2 * H, 0, 'O^-', 's')], [(0, 1, 1), (1, 2, 2), (1, 3, 1)], 'Structure of acetate: CH3-C(=O)-O minus. Shaded: the carboxylate group.', [(1, 2, 3)])
mol('fatty-acid', 'a fatty acid (palmitate)', [(0, 0, 'CH3(CH2)14', 'e'), (H, 0, 'C', 'm'), (H, -44, 'O', 'm'), (2 * H, 0, 'O^-', 's')], [(0, 1, 1), (1, 2, 2), (1, 3, 1)], 'Structure of palmitate, a fatty acid: a long hydrocarbon chain, CH3(CH2)14, on C(=O)-O minus.')
mol('coa', 'coenzyme A', [(0, 0, 'CoA', 'e'), (H, 0, 'SH', 's')], [(0, 1, 1)], 'Coenzyme A, written CoA-SH: the long molecule is shortened to CoA, and the SH group is drawn out.')
fa = ([(0, 0, 'CH3(CH2)14', 'e'), (H, 0, 'C', 'm'), (H, -44, 'O', 'm'), (2 * H, 0, 'S', 'm'), (3 * H, 0, 'CoA', 's')], [(0, 1, 1), (1, 2, 2), (1, 3, 1), (3, 4, 1)], 'Structure of palmitoyl-CoA, a fatty acyl-CoA: CH3(CH2)14 on C(=O)-S-CoA, a thioester.')
mol('acyl-coa', 'a fatty acyl-CoA', *fa); mol('acyl-coa-hl', 'a fatty acyl-CoA', *fa[:2], fa[2] + ' Shaded: the new C-S bond of the thioester.', [(1, 3)])
def creat(p):
    a = [(0, 0, '^2-O3P', 'e'), (H, 0, 'N', 'm'), (2 * H, 0, 'C', 'm'), (3 * H, 0, 'N', 'm'), (4 * H, 0, 'CH2', 's'), (5 * H + 18, 0, 'COO^-', 's'), (2 * H, -44, 'NH2^+', 's'), (3 * H, 44, 'CH3', 's'), (H, 44, 'H', 'm')]
    b = [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1), (2, 6, 2), (3, 7, 1), (1, 8, 1)]
    if not p: a[1] = (H, 0, 'H2N', 'e'); a = a[1:8]; b = [(i - 1, j - 1, n) for i, j, n in b if i and j < 8]
    return a, b
CR = 'an N attached to C(=NH2 plus), then N(CH3)-CH2-COO minus'
mol('creatine-p', 'creatine phosphate', *creat(1), f'Structure of creatine phosphate: a phosphate group, PO3 2 minus, on N-H, {CR}.'); mol('creatine-p-hl', 'creatine phosphate', *creat(1), f'Structure of creatine phosphate: a phosphate group, PO3 2 minus, on N-H, {CR}. Shaded: the phosphate that moves to ADP.', [(0,)])
mol('creatine', 'creatine', *creat(0), 'Structure of creatine: H2N on C(=NH2 plus), then N(CH3)-CH2-COO minus. There is no phosphate.')
mol('substrate-oh', 'substrate', [(0, 0, 'R', 'm'), (48, 0, 'O', 'm', INK), (96, 0, 'H', 'm')], [(0, 1, 1), (1, 2, 1)], 'A substrate with an OH group: R-O-H, where R is the rest of the molecule.')
wave = '<path d="M{0} -34 q8 8.5 0 17 t0 17 t0 17 t0 17" fill="none" stroke="%s" stroke-width="2.4"/>' % INK
mol('oh-asparagine', '', [(0, 0, 'R', 'm'), (42, 0, 'O', 'm', INK), (84, 0, 'H', 'm'), (150, 0, 'O', 'm'), (198, 0, 'C', 'm'), (198, 44, 'NH2', 's'), (246, 0, 'CH2', 's'), (300, 0, '', 'm'), (0, -56, '', 'm'), (338, 58, '', 'm')],
    [(0, 1, 1), (1, 2, 1), (2, 3, 0), (3, 4, 2), (4, 5, 1), (4, 6, 1), (6, 7, 1)], 'A substrate, R-O-H, beside the side chain of asparagine in the active site, CH2-C(=O)-NH2. A dotted line from the H of the OH group to the O of the C=O shows the hydrogen bond. The CH2 is attached to the enzyme.',
    after=wave.format(300) + txt(30, -48, 'substrate') + txt(222, -48, 'asparagine side chain') + txt(117, 40, 'hydrogen', 17, 700, '#2f5fc4') + txt(117, 60, 'bond', 17, 700, '#2f5fc4'), pad=22)

# ---------- ring forms (Haworth)
def hring(name, title, g, hl=(), five=False, extra='', oxo=False):
    if five: Q = {'O': (194, 60), 2: (274, 104), 3: (242, 156), 4: (146, 156), 5: (114, 104)}; seq = ['O', 2, 3, 4, 5]; fr = (3, 4); w = 388
    else: Q = {'O': (178, 66), 1: (252, 110), 2: (206, 156), 3: (90, 156), 4: (44, 110), 5: (118, 66)}; seq = ['O', 1, 2, 3, 4, 5]; fr = (2, 3); w = 336
    o = bg = ''
    for a, b in zip(seq, seq[1:] + seq[:1]):
        (x1, y1), (x2, y2) = Q[a], Q[b]; L = math.hypot(x2 - x1, y2 - y1); s, e = (13 if a == 'O' else 0), (13 if b == 'O' else 0)
        o += ln(x1 + (x2 - x1) * s / L, y1 + (y2 - y1) * s / L, x2 - (x2 - x1) * e / L, y2 - (y2 - y1) * e / L, 6 if (a, b) == fr else 2.6)
    o += lab(*Q['O'], 'O'); words = []
    for k, (u, d) in sorted(g.items()):
        x, y = Q[k]
        if oxo and k == 1: o += dbl(x + 4, y, x + 28, y) + lab(x + 39, y, 'O'); words.append('C1: double-bonded O'); bg += box(x - 10, y - 14, x + 53, y + 14) if 1 in hl else ''; o += num(x - 15, y, 1); continue
        for s, sg in ((u, -1), (d, 1)):
            yy = y + sg * 36; o += ln(x, y, x, y + sg * 24); m = 's'
            t = s
            if five and k == 5 and s != 'H': t = {'CH2OH': 'HOCH2', CP: '^2-O3POCH2'}[s]; m = 'e'
            if five and k == 3 and s == 'OH' and sg < 0: t = 'HO'; m = 'e'
            o += lab(x, yy, t, m)
            if (k, s) in hl: a, b = extent(x, t, m); bg += box(a - 5, yy - 14, b + 5, yy + 15)
        words.append(f'C{k}: ' + ' and '.join(f'{say(s)} {w}' for s, w in ((u, 'up'), (d, 'down')) if s != 'H'))
        o += num(x + (13 if k == fr[0] else -13), y + 14, k) if k in fr else num(x + 14, y + 13, k) if k == 5 and not five else num(x + (-15 if k in (1, 2) else 15), y, k)
    save(name, w, 210, f"Haworth projection of {title.replace('-|','')if 'lactone' not in title else '6-phosphogluconolactone'}, a {'five' if five else 'six'}-membered ring with the ring O at the back. " + '; '.join(words) + '.' + (' ' + extra if extra else ''), bg + o, title)
def glc(c1='OH', c6='CH2OH', gal=False): return {1: ('H', c1), 2: ('H', 'OH'), 3: ('OH', 'H'), 4: ('OH', 'H') if gal else ('H', 'OH'), 5: (c6, 'H')}
hring('g6p', 'glucose-6-phosphate', glc(c6=CP)); hring('g6p-hl', 'glucose-6-phosphate', glc(c6=CP), [(5, CP)], extra=S + 'the phosphate on C6.')
hring('g6p-c1', 'glucose-6-phosphate', glc(c6=CP), [(1, 'OH')], extra=S + 'the OH on C1, the hemiacetal carbon.')
hring('g1p', 'glucose-1-phosphate', glc(P2)); hring('g1p-hl', 'glucose-1-phosphate', glc(P2), [(1, P2)], extra=S + 'the phosphate on C1.')
hring('gal1p-hl', 'galactose-1-phosphate', glc(P2, gal=True), [(1, P2)], extra=S + 'the phosphate on C1.')
for n, t, gal in (('udp-galactose-hl', 'UDP-galactose', True), ('udp-glucose-hl', 'UDP-glucose', False), ('udp-glucose', 'UDP-glucose', False)):
    hring(n, t, glc('O-UDP', gal=gal), [(4, 'OH')] if n.endswith('hl') else (), extra=(S + f"the OH on C4, which points {'up' if gal else 'down'}.") if n.endswith('hl') else 'UDP is attached through the O on C1.')
hring('lactone-hl', '6-phosphoglucono-|lactone', glc(c6=CP), (1,), oxo=True, extra=S + 'C1, now a C=O.')
fr6 = lambda c1: {2: ('OH', c1), 3: ('OH', 'H'), 4: ('H', 'OH'), 5: (CP, 'H')}
hring('f6p', 'fructose-6-phosphate', fr6('CH2OH'), five=True); hring('f16bp', 'fructose-1,6-bisphosphate', fr6(CP), five=True)
hring('f16bp-hl', 'fructose-1,6-bisphosphate', fr6(CP), [(2, CP)], True, S + 'the phosphate on C1.'); hring('f6p-hl', 'fructose-6-phosphate', fr6('CH2OH'), [(2, 'CH2OH')], True, S + 'C1, CH2OH, with no phosphate.')

# glycogen, non-reducing end: two glucose units
def unit(ox, oy, link4):
    Q = {'O': (ox + 98, oy), 1: (ox + 144, oy + 38), 2: (ox + 114, oy + 78), 3: (ox + 42, oy + 78), 4: (ox + 12, oy + 38), 5: (ox + 58, oy)}; o = ''; seq = ['O', 1, 2, 3, 4, 5]
    for a, b in zip(seq, seq[1:] + seq[:1]):
        (x1, y1), (x2, y2) = Q[a], Q[b]; L = math.hypot(x2 - x1, y2 - y1); s, e = (12 if a == 'O' else 0), (12 if b == 'O' else 0)
        o += ln(x1 + (x2 - x1) * s / L, y1 + (y2 - y1) * s / L, x2 - (x2 - x1) * e / L, y2 - (y2 - y1) * e / L, 5.5 if (a, b) == (2, 3) else 2.6)
    o += lab(*Q['O'], 'O')
    for k, s, sg in ((5, 'CH2OH', -1), (3, 'OH', -1), (2, 'OH', 1)) + (() if link4 else ((4, 'HO', 1),)):
        x, y = Q[k]; o += ln(x, y, x, y + sg * 20) + lab(x, y + sg * 32, s, 'e' if s == 'HO' else 's')
    for k, dx, dy in ((1, -15, 0), (4, 15, 0)): o += num(Q[k][0] + dx, Q[k][1] + dy, k)
    return o, Q
a, QA = unit(24, 52, 0); b, QB = unit(222, 52, 1); y4 = QA[1][1] + 34; o = a + b
xm = (QA[1][0] + QB[4][0]) / 2
o += ln(*QA[1], QA[1][0], y4) + ln(*QB[4], QB[4][0], y4) + ln(QA[1][0], y4, xm - 11, y4) + ln(xm + 11, y4, QB[4][0], y4) + lab(xm, y4, 'O') + ln(*QB[1], QB[1][0], y4) + lab(QB[1][0], y4 + 12, 'O') + ln(QB[1][0] + 11, y4 + 12, QB[1][0] + 26, y4 + 12, 2.6, INK, '3 5')
save('glycogen-end', 418, 176, 'The end of a glycogen chain: two glucose rings side by side. C1 of the left ring is joined through O to C4 of the right ring, an alpha-1,4 link. The O on C1 of the right ring leads to the rest of the glycogen chain. Ring H atoms are not drawn.', o, 'end of a glycogen chain')

# ---------- dGTP
def dgtp(name, title, hl, alt):
    cx, cy = 256, 156; hx = [(cx, cy - 36), (cx + 31.2, cy - 18), (cx + 31.2, cy + 18), (cx, cy + 36), (cx - 31.2, cy + 18), (cx - 31.2, cy - 18)]; N = '#2f5fc4'
    Y = cy + 132; X1 = cx + 65.5; pa = Y - 42; PX = 88
    a = [(*hx[0], '', 'm'), (*hx[1], '', 'm'), (*hx[2], '', 'm'), (*hx[3], 'N', 'm', N), (*hx[4], '', 'm'), (*hx[5], 'HN', 'e', N), (cx + 65.5, cy - 29.1, 'N', 'm', N), (cx + 86.6, cy, '', 'm'), (cx + 65.5, cy + 29.1, 'N', 'm', N), (cx, cy - 72, 'O', 'm'), (cx - 62, cy + 36, 'H2N', 'e', N),  # 0-10 base
         (X1, Y, '', 'm'), (X1 - 26, Y + 46, '', 'm'), (X1 - 80, Y + 46, '', 'm'), (X1 - 106, Y, '', 'm'), (X1 - 53, Y - 36, 'O', 'm'), (X1 - 80, Y + 84, 'OH', 's'), (X1 - 26, Y + 84, 'H', 'm'), (X1 - 106, Y - 42, 'CH2', 's'), (X1 - 26, Y + 8, 'H', 'm'),  # 11-19 sugar
         (156, pa, 'O', 'm', INK), (PX, pa, 'P', 'm'), (PX - 44, pa, '^-O', 'e'), (PX, pa + 40, 'O', 'm'), (PX, pa - 36, 'O', 'm', INK), (PX, pa - 72, 'P', 'm'), (PX - 44, pa - 72, 'O', 'm'), (PX + 44, pa - 72, 'O^-', 's'), (PX, pa - 108, 'O', 'm', INK), (PX, pa - 144, 'P', 'm'), (PX - 44, pa - 144, 'O', 'm'), (PX + 44, pa - 144, 'O^-', 's'), (PX, pa - 180, 'O^-', 's')]
    c, p = (cx, cy), (cx + 56, cy)
    b = [(5, 0, 1), (0, 1, 1), (1, 2, 2, c), (2, 3, 1), (3, 4, 2, c), (4, 5, 1), (1, 6, 1), (6, 7, 2, p), (7, 8, 1), (8, 2, 1), (0, 9, 2), (4, 10, 1), (8, 11, 1), (11, 12, 1), (12, 13, 1), (13, 14, 1), (14, 15, 1), (15, 11, 1), (13, 16, 1), (12, 17, 1), (12, 19, 1), (14, 18, 1),
         (18, 20, 1), (20, 21, 1), (21, 22, 1), (21, 23, 2), (21, 24, 1), (24, 25, 1), (25, 26, 2), (25, 27, 1), (24 + 4, 25, 1), (28, 29, 1), (29, 30, 2), (29, 31, 1), (29, 32, 1)]
    n = ''.join(num(x, y, t) for x, y, t in ((X1 + 16, Y + 2, "1'"), (X1 - 8, Y + 54, "2'"), (X1 - 94, Y + 54, "3'"), (X1 - 122, Y + 4, "4'"), (X1 - 60, Y - 58, "5'")))
    n += ln(X1 - 26, Y + 46, X1 - 80, Y + 46, 5.5)
    mol(name, title, a, b, alt, hl, after=n)
D1 = 'a two-ring base with a C=O and an NH2 group; a five-membered sugar with OH on C3 prime and only H atoms on C2 prime; and a chain of three phosphate groups on the C5 prime oxygen. The base is bonded to C1 prime of the sugar.'
dgtp('nucleotide-x', 'Nucleotide X', (), 'Structure of Nucleotide X: ' + D1)
dgtp('dgtp-hl', 'deoxyguanosine triphosphate (dGTP)', ((17, 19), (21, 25, 29)), 'Structure of dGTP: ' + D1 + ' Shaded: the two H atoms on C2 prime, and the chain of three phosphorus atoms.')

# ---------- one-phosphate nucleotides and uridine (Practice 12.1)
def nuc(name, title, base, oh2, phos, alt, hl=()):
    """hl: any of 'oh2', 'p'"""
    N = '#2f5fc4'; X, Y = 300, 260
    if base == 'U':
        cx, cy = X, Y - 116; h = [(cx, cy - 36), (cx + 31.2, cy - 18), (cx + 31.2, cy + 18), (cx, cy + 36), (cx - 31.2, cy + 18), (cx - 31.2, cy - 18)]; c = (cx, cy)
        a = [(*h[0], '', 'm'), (*h[1], '', 'm'), (*h[2], '', 'm'), (*h[3], 'N', 'm', N), (*h[4], '', 'm'), (*h[5], 'HN', 'e', N), (cx, cy - 72, 'O', 'm'), (cx - 62, cy + 36, 'O', 'm')]
        b = [(0, 1, 1), (1, 2, 2, c), (2, 3, 1), (3, 4, 1), (4, 5, 1), (5, 0, 1), (0, 6, 2), (4, 7, 2)]; n9 = 3
    else:
        cx, cy = X - 65.5, Y - 132; h = [(cx, cy - 36), (cx + 31.2, cy - 18), (cx + 31.2, cy + 18), (cx, cy + 36), (cx - 31.2, cy + 18), (cx - 31.2, cy - 18)]; c, p = (cx, cy), (cx + 56, cy)
        a = [(*h[0], '', 'm'), (*h[1], '', 'm'), (*h[2], '', 'm'), (*h[3], 'N', 'm', N), (*h[4], '', 'm'), (*h[5], 'N', 'm', N), (cx + 65.5, cy - 29.1, 'N', 'm', N), (cx + 86.6, cy, '', 'm'), (cx + 65.5, cy + 29.1, 'N', 'm', N), (cx, cy - 72, 'NH2', 's', N)]
        b = [(5, 0, 2, c), (0, 1, 1), (1, 2, 2, c), (2, 3, 1), (3, 4, 2, c), (4, 5, 1), (1, 6, 1), (6, 7, 2, p), (7, 8, 1), (8, 2, 1), (0, 9, 1)]; n9 = 8
    k = len(a); a += [(X, Y, '', 'm'), (X - 26, Y + 46, '', 'm'), (X - 80, Y + 46, '', 'm'), (X - 106, Y, '', 'm'), (X - 53, Y - 36, 'O', 'm'), (X - 80, Y + 84, 'OH', 's'), (X - 26, Y + 84, 'OH' if oh2 else 'H', 's' if oh2 else 'm'), (X - 106, Y - 42, 'CH2' if phos else 'HOCH2', 's' if phos else 'e')]
    b += [(n9, k, 1), (k, k + 1, 1), (k + 1, k + 2, 1), (k + 2, k + 3, 1), (k + 3, k + 4, 1), (k + 4, k, 1), (k + 2, k + 5, 1), (k + 1, k + 6, 1), (k + 3, k + 7, 1)]; q = k + 8; pa = Y - 42; g = []
    if phos: a += [(X - 154, pa, 'O', 'm', INK), (X - 202, pa, 'P', 'm'), (X - 246, pa, '^-O', 'e'), (X - 202, pa + 40, 'O', 'm'), (X - 202, pa - 40, 'O^-', 's')]; b += [(k + 7, q, 1), (q, q + 1, 1), (q + 1, q + 2, 1), (q + 1, q + 3, 2), (q + 1, q + 4, 1)]; q += 5
    if not oh2: a.append((X - 26, Y + 8, 'H', 'm')); b.append((k + 1, q, 1)); g += [(k + 6, q)] if 'oh2' in hl else []
    elif 'oh2' in hl: g.append((k + 6,))
    if 'p' in hl: g.append(tuple(range(k + 9, k + 13)))
    n = ''.join(num(x, y, t) for x, y, t in ((X + 16, Y + 2, "1'"), (X - 6, Y + 54, "2'"), (X - 94, Y + 54, "3'"), (X - 122, Y + 4, "4'"), (X - 100, Y - 64, "5'"))) + ln(X - 26, Y + 46, X - 80, Y + 46, 5.5)
    mol(name, title, a, b, alt, g, after=n)
U1 = 'a one-ring base with two C=O groups and a ring NH; a five-membered sugar with OH on C2 prime and OH on C3 prime; and one phosphate group on the C5 prime oxygen. The base is bonded to C1 prime of the sugar.'
nuc('nucleotide-y', 'Nucleotide Y', 'U', 1, 1, 'Structure of Nucleotide Y: ' + U1)
nuc('ump-hl', "uridine 5'-monophosphate (UMP)", 'U', 1, 1, 'Structure of UMP: ' + U1 + ' Shaded: the OH on C2 prime, and the phosphate group.', ('oh2', 'p'))
nuc('damp-hl', "deoxyadenosine 5'-monophosphate (dAMP)", 'A', 0, 1, 'Structure of dAMP: adenine, a two-ring base with an NH2 group; a five-membered sugar with OH on C3 prime and only H atoms on C2 prime; and one phosphate group on the C5 prime oxygen. Shaded: the two H atoms on C2 prime, and the phosphate group.', ('oh2', 'p'))
nuc('uridine', 'uridine', 'U', 1, 0, 'Structure of uridine: uracil, a one-ring base, on a five-membered sugar with OH groups on C2 prime, C3 prime and C5 prime. There is no phosphate.')

# ---------- vitamin K1, C31H46O2 (Practice 11.5)
def vitk(name, hl, extra=''):
    q = 62.4; a = [(0, -36), (31.2, -18), (31.2, 18), (0, 36), (-31.2, 18), (-31.2, -18), (q, -36), (q + 31.2, -18), (q + 31.2, 18), (q, 36)]; a = [(x, y, '', 'm') for x, y in a]
    a += [(q, -74, 'O', 'm'), (q, 74, 'O', 'm'), (q + 58, -33, '', 'm')]; c, d = (0, 0), (q, 0)
    b = [(0, 1, 1), (1, 2, 2, c), (2, 3, 1), (3, 4, 2, c), (4, 5, 1), (5, 0, 2, c), (1, 6, 1), (6, 7, 1), (7, 8, 2, d), (8, 9, 1), (9, 2, 1), (6, 10, 2), (9, 11, 2), (7, 12, 1)]
    ch = [(120 + 26 * i, 33 if i % 2 == 0 else 18) for i in range(9)] + [(340, 72), (328, 106), (302, 121), (276, 106), (250, 121), (224, 106), (198, 121)]; k = len(a); a += [(x, y, '', 'm') for x, y in ch]
    b += [(8, k, 1)] + [(k + i, k + i + 1, 1) if i != 1 else (k + 1, k + 2, 2, (159, 60)) for i in range(15)]
    for i, (x, y) in ((2, (172, 63)), (6, (276, 63)), (10, (354, 121)), (14, (224, 76))): a.append((x, y, '', 'm')); b.append((k + i, len(a) - 1, 1))
    mol(name, 'vitamin K1', a, b, 'Skeletal structure of vitamin K1: two fused six-membered rings, one with two C=O groups and a CH3, joined to a long branched hydrocarbon chain of 20 carbons with one C=C. The chain is drawn folded back to save space.' + extra, hl)
vitk('vitamin-k1', ()); vitk('vitamin-k1-hl', ((10,), (11,)), ' Shaded: the two O atoms of the C=O groups, the only polar parts.')

# ---------- peptides at pH 7.4 (zigzag backbone)
def peptide(name, title, sides, alt, hl):
    dx, up, dn = 36, 0, 22; at, bo, HL = [], [], []; x = 0; n = 0; lo = True
    for r, sd in enumerate(sides):
        last = r == len(sides) - 1
        y = [dn, up][r % 2]; sg = 1 if y == dn else -1; k = len(at)   # N, Ca, C alternate
        at.append((x, y, '^+H3N' if r == 0 else 'N', 'e' if r == 0 else 'm', '#2f5fc4'))
        if r: bo.append((k - prevoff, k, 1)); at.append((x, y + sg * 24, 'H', 'm', '#2f5fc4'))
        h = len(at); at.append((x + dx, [up, dn][r % 2], '', 'm')); bo.append((k, h, 1)); s2 = -sg
        for (sx, sy, l, m, fr, od) in sd: at.append((x + dx + sx, at[h][1] + s2 * sy, l, m)); bo.append((h + fr, len(at) - 1, od))
        c = len(at); at.append((x + 2 * dx, y, '', 'm')); bo.append((h, c, 1)); at.append((x + 2 * dx, y + sg * 36, 'O', 'm')); bo.append((c, c + 1, 2))
        if last: at.append((x + 3 * dx, [up, dn][r % 2], 'O^-', 's')); bo.append((c, c + 2, 1)); HL.append((c + 2,))
        prevoff = 2; x += 3 * dx
    ch = [i for i, a in enumerate(at) if '^' in a[2]]; mol(name, title, at, bo, alt, [(i,) for i in ch])
Z = 30
sG = []
sE = [(0, 34, '', 'm', 0, 1), (Z, 52, '', 'm', 1, 1), (Z, 88, '', 'm', 2, 1), (0, 108, 'O', 'm', 3, 2), (Z + 32, 108, 'O^-', 's', 3, 1)]
sK = [(0, 34, '', 'm', 0, 1), (Z, 52, '', 'm', 1, 1), (Z, 88, '', 'm', 2, 1), (0, 106, '', 'm', 3, 1), (0, 142, 'NH3^+', 's', 4, 1)]
peptide('gly-glu-lys', 'Gly-Glu-Lys', [sG, sE, sK], 'Skeletal structure of the tripeptide Gly-Glu-Lys at pH 7.4, N-terminus on the left. The backbone runs H3N plus, CH2, C=O, NH, CH, C=O, NH, CH, COO minus. The Glu side chain ends in COO minus. The Lys side chain is four carbons ending in NH3 plus. Shaded: the four charges, two positive and two negative.', 0)
sM = [(0, 34, '', 'm', 0, 1), (Z, 52, '', 'm', 1, 1), (Z, 88, 'S', 'm', 2, 1), (0, 106, 'CH3', 'e', 3, 1)]
sS = [(0, 38, 'CH2OH', 's', 0, 1)]
sD = [(0, 34, '', 'm', 0, 1), (-Z, 54, 'O', 'm', 1, 2), (Z, 54, 'O^-', 's', 1, 1)]
sD = [(0, 34, '', 'm', 0, 1), (0, 70, '', 'm', 1, 1), (-Z, 90, 'O', 'm', 2, 2), (Z, 90, 'O^-', 's', 2, 1)]
peptide('met-ser-asp', 'Met-Ser-Asp', [sM, sS, sD], 'Skeletal structure of the tripeptide Met-Ser-Asp at pH 7.4, N-terminus on the left. The backbone runs H3N plus, CH, C=O, NH, CH, C=O, NH, CH, COO minus. Side chains: CH2CH2SCH3 on Met, CH2OH on Ser, CH2COO minus on Asp. Shaded: the three charges, one positive and two negative.', 0)

# ---------- thiamine and TPP
def thia(name, title, tpp, alt):
    N = '#2f5fc4'; r = [(0, -36), (31, -18), (31, 18), (0, 36), (-31, 18), (-31, -18)]; q = [(128 + 31 * math.cos(math.radians(t)), 4 + 31 * math.sin(math.radians(t))) for t in (216, 288, 0, 72, 144)]
    a = [(*r[0], '', 'm'), (*r[1], '', 'm'), (*r[2], '', 'm'), (*r[3], 'N', 'm', N), (*r[4], '', 'm'), (*r[5], 'N', 'm', N), (0, -72, 'NH2', 's', N), (-62, 36, 'H3C', 'e'), (66, -36, '', 'm'),
         (*q[0], 'N^+', 's', N), (*q[1], '', 'm'), (*q[2], '', 'm'), (*q[3], 'S', 'm'), (*q[4], '', 'm'), (q[1][0] + 9, q[1][1] - 36, 'CH3', 's'), (190, -14, '', 'm'), (220, 8, '', 'm'), (256, -10, 'O' if tpp else 'OH', 's', INK)]
    c, p = (0, 0), (128, 4)
    b = [(0, 1, 1), (1, 2, 2, c), (2, 3, 1), (3, 4, 2, c), (4, 5, 1), (5, 0, 2, c), (0, 6, 1), (4, 7, 1), (1, 8, 1), (8, 9, 1), (9, 10, 1), (10, 11, 2, p), (11, 12, 1), (12, 13, 1), (13, 9, 2, p), (10, 14, 1), (11, 15, 1), (15, 16, 1), (16, 17, 1)]
    hl = ()
    if tpp:
        X = 256; a += [(X, 28, 'P', 'm'), (X + 40, 28, 'O', 'm'), (X - 40, 28, '^-O', 'e'), (X, 64, 'O', 'm', INK), (X, 100, 'P', 'm'), (X + 40, 100, 'O', 'm'), (X - 40, 100, '^-O', 'e'), (X, 138, 'O^-', 's')]
        b += [(17, 18, 1), (18, 19, 2), (18, 20, 1), (18, 21, 1), (21, 22, 1), (22, 23, 2), (22, 24, 1), (22, 25, 1)]; hl = (tuple(range(18, 26)),)
    mol(name, title, a, b, alt, hl)
T = 'a six-membered ring with two N atoms, an NH2 and a CH3; a CH2 bridge; a five-membered ring with N plus and S, carrying a CH3 and a CH2CH2 chain'
thia('thiamine', 'thiamine (vitamin B1)', 0, f'Structure of thiamine: {T} that ends in OH.')
thia('tpp', 'thiamine pyrophosphate (TPP)', 1, f'Structure of thiamine pyrophosphate: {T} that ends in O. Shaded: the two linked phosphate groups on that O.')

# ---------- hairpin
o = ''; L5, R3 = 'GGCAUC', 'CCGUAG'
for i, (l, r) in enumerate(zip(L5, R3)):
    y = 254 - i * 30; n = 3 if {l, r} == {'G', 'C'} else 2
    o += txt(70, y + 6, l, 19) + txt(170, y + 6, r, 19) + ''.join(ln(86, y + d, 154, y + d, 2.2, '#2f5fc4', '5 6') for d in ((-6, 0, 6) if n == 3 else (-3, 3)))
o = box(58, 24, 182, 86) + o
for x, y, c in ((74, 72, 'U'), (92, 42, 'U'), (148, 42, 'C'), (166, 72, 'G')): o += txt(x, y + 6, c, 19)
o += txt(36, 261, "5'", 17) + txt(204, 261, "3'", 17) + txt(196, 60, 'loop: UUCG', 17, 700, INK, 'start') + txt(196, 170, 'stem: 6', 17, 700, INK, 'start') + txt(196, 191, 'base pairs', 17, 700, INK, 'start')
save('hairpin', 304, 276, "An RNA hairpin. The strand starts at the 5 prime end at the bottom left, runs up as G G C A U C, turns through the unpaired loop U U C G (shaded), and runs down the right side as G A U G C C to the 3 prime end. From the bottom, the pairs are G-C, G-C, C-G, A-U, U-A and C-G. G-C pairs have three dashed lines and A-U pairs have two.", o)

# ---------- graphs
def axes(w, h, xl, yl): return ln(48, 20, 48, h - 48) + ln(48, h - 48, w - 14, h - 48) + txt((48 + w - 14) / 2, h - 16, xl) + f'<text transform="translate(24 {(h-28)/2:.0f}) rotate(-90)" text-anchor="middle" font-size="17" font-weight="700" fill="{INK}" {FF}>{yl}</text>'
BL = '#2f5fc4'; w, h = 330, 250; b = h - 48
pts = ' '.join(f'{48+x:.1f},{b-150*x/(x+28)*1.12:.1f}' for x in range(0, 262, 3)); ym = b - 168
save('rate-substrate', w, h, 'Graph of rate against substrate concentration at constant enzyme concentration. The curve rises steeply at first, then bends and levels off just below a dashed line marked maximum rate.', ln(48, ym, w - 14, ym, 2, GRAY, '7 6') + f'<polyline points="{pts}" fill="none" stroke="{BL}" stroke-width="3.5"/>' + axes(w, h, 'substrate concentration [S]', 'rate') + txt(190, ym - 9, 'maximum rate') + txt(190, 116, 'active sites full'))
save('rate-enzyme', w, h, 'Graph of rate against enzyme concentration with excess substrate. The graph is a straight line that starts at the origin and keeps rising.', ln(48, b, 296, 34, 3.5, BL) + axes(w, h, 'enzyme concentration', 'rate') + txt(214, 158, 'straight line:', 17) + txt(214, 179, 'no plateau', 17))
w, h = 400, 270; b = h - 48; yc = 112; xs = [48 + 320 * i / 480 for i in range(481)]; y = []
val = 52.0
for i in range(481): val += ((170 if i % 40 < 11 else 96) - val) * (.13 if i % 40 < 11 else .017); y.append(val)
zone = f'<rect x="48" y="{yc}" width="{w-62}" height="{b-yc}" fill="#fdeaea"/>'
save('plaque-ph', w, h, 'Sketch of plaque pH over three hours of sipping soda. The pH starts above the dashed line at the critical pH of 5.5, falls below it within minutes of the first sip, and climbs a little between sips, but each new sip pushes it down again, so it stays below 5.5 for most of the three hours. The region below 5.5 is labeled enamel dissolves.',
     zone + ln(48, yc, w - 14, yc, 2.2, RED, '7 6') + '<polyline points="' + ' '.join(f'{a:.1f},{c:.1f}' for a, c in zip(xs[:476], y)) + f'" fill="none" stroke="{BL}" stroke-width="3.2"/>' + axes(w, h, 'time (3 hours of sipping)', 'plaque pH') + txt(w - 18, yc - 9, 'critical pH 5.5', 17, 700, RED, 'end') + txt(220, b - 12, 'enamel dissolves'))
print(len(FIG), 'figures', max(v[0] for v in FIG.values()), 'widest')
