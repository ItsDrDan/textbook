"""Small structure drawer for batch FK (Chapters 7, 9, 10). Same look as the textbook engine.
Every atom is explicit, so hydrogens come from valence and each drawing's formula and charge are checked."""
import math, re, os, html
OUT = os.environ.get('FK_OUT', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs')) + '/'
os.makedirs(OUT, exist_ok=True)
INK, RED, BLUE, HI, HIO, GRAY = '#2d3f4b', '#c0392b', '#2f5fc4', '#ffe08a', '#b7791f', '#4a5563'
COL = {'O': RED, 'N': BLUE, 'S': '#7a5c00', 'P': '#a04a00', 'Cl': '#1f7a3d', 'Br': '#8a3b12', 'Na': '#5b3f9e', 'K': '#5b3f9e'}
VAL = {'C': 4, 'N': 3, 'O': 2, 'S': 2, 'P': 5, 'H': 1, 'Cl': 1, 'Br': 1, 'Na': 0, 'K': 0}
FONT = 'Inter,Helvetica,Arial,sans-serif'
CW = {'C': .72, 'N': .72, 'H': .72, 'O': .78, 'S': .67, 'P': .67, 'B': .72, 'K': .72, '(': .33, ')': .33, '+': .58, '\u2212': .58, ' ': .28, 'l': .28, 'r': .39, 'a': .56}
FIG = {}; LOG = []
def tw(s, size): return sum(CW.get(c, .6) for c in s) * size
def pf(f):
    d = {}
    for e, n in re.findall(r'([A-Z][a-z]?)(\d*)', f): d[e] = d.get(e, 0) + int(n or 1)
    return d

def ttl(t):
    """title text; _2 becomes a subscript 2"""
    def sub(m): return '<tspan dy="4" font-size="13">' + m[1] + '</tspan>' + ('<tspan dy="-4">' + m[2] + '</tspan>' if m[2] else '')
    return re.sub('_(.)(.?)', sub, html.escape(t))

class Mol:
    def __init__(s, L=42, size=20): s.A = []; s.B = []; s.L = L; s.size = size; s.H = []; s.X = []; s.box = []; s.over = []
    # --- building
    def a(s, el, x=0, y=0, ch=0, show=None, o=None, color=None):
        s.A.append(dict(el=el, x=x, y=y, ch=ch, show=(el != 'C') if show is None else show, o=o, text=None, color=color)); return len(s.A) - 1
    def t(s, i, ang, text, formula='', side='start', L=None, order=1, color=None):
        """condensed text group such as (CH2)14CH3; the bond ends at its near edge"""
        p = s.A[i] if i is not None else dict(x=0, y=0); L = L if L is not None else s.L * .8; r = math.radians(ang)
        s.A.append(dict(el=None, x=p['x'] + (L * math.cos(r) if i is not None else 0), y=p['y'] - (L * math.sin(r) if i is not None else 0), ch=0, show=True, o=side, text=text, f=pf(formula), color=color)); j = len(s.A) - 1
        if i is not None: s.b(i, j, order)
        return j
    def b(s, i, j, order=1, side=None): s.B.append((i, j, order, side))
    def g(s, i, ang, el='C', order=1, ch=0, L=None, show=None, o=None, side=None):
        L = L or s.L; r = math.radians(ang); p = s.A[i]
        j = s.a(el, p['x'] + L * math.cos(r), p['y'] - L * math.sin(r), ch, show, o); s.b(i, j, order, side); return j
    def ring(s, i, ang, first=0):
        """benzene attached to atom i (or None, centred at 0,0). Returns 6 atoms, [0] is the attachment, going counterclockwise"""
        L = s.L
        if i is None: cx = cy = 0; back = ang + 180
        else:
            p = s.A[i]; r = math.radians(ang); cx, cy = p['x'] + 2 * L * math.cos(r), p['y'] - 2 * L * math.sin(r); back = ang + 180
        R = [s.a('C', cx + L * math.cos(math.radians(back + 60 * k)), cy - L * math.sin(math.radians(back + 60 * k))) for k in range(6)]
        for k in range(6): s.b(R[k], R[(k + 1) % 6], 2 if k % 2 == first else 1, (cx, cy))
        if i is not None: s.b(i, R[0])
        return R
    def hi(s, *ids): s.H.append(ids)
    def num(s, i, txt, ang, d=19, color=GRAY, size=17):
        p = s.A[i]; r = math.radians(ang); s.X.append((p['x'] + d * math.cos(r), p['y'] - d * math.sin(r), str(txt), color, size, 'middle'))
    def note(s, x, y, txt, anchor='middle', size=17, color=INK): s.X.append((x, y, txt, color, size, anchor))
    def dash(s, i, j, t1=.75, t2=.75, color='#6b3fa0'): s.over.append((i, j, color, t1, t2))
    # --- chemistry
    def deg(s, i): return s.A[i].get('ext', 0) + sum(o for a, b, o, _ in s.B if i in (a, b))
    def nh(s, i):
        a = s.A[i]
        if a['el'] in (None, 'H', 'Na', 'K'): return 0
        v = VAL[a['el']] + (a['ch'] if a['el'] in ('N', 'O', 'S') else 0)
        if a['el'] in ('Cl', 'Br') and a['ch'] == -1: v = 0
        n = v - s.deg(i); assert n >= 0, ('valence', a, s.deg(i)); return n
    def formula(s):
        d = {}; q = 0
        for i, a in enumerate(s.A):
            if a['text'] is not None:
                for k, v in a['f'].items(): d[k] = d.get(k, 0) + v
                q += a['ch']; continue
            d[a['el']] = d.get(a['el'], 0) + 1; d['H'] = d.get('H', 0) + s.nh(i); q += a['ch']
        d = {k: v for k, v in d.items() if v}; ks = [k for k in ('C', 'H') if k in d] + sorted(k for k in d if k not in 'CH')
        return ''.join(k + (str(d[k]) if d[k] > 1 else '') for k in ks), q
    # --- drawing
    def orient(s, i):
        a = s.A[i]
        if a['o']: return a['o']
        N = [s.A[b if x == i else x] for x, b, _, _ in s.B if i in (x, b)]
        dx = [n['x'] - a['x'] for n in N]; dy = [a['y'] - n['y'] for n in N]; e = 4
        R = any(v > e for v in dx); L = any(v < -e for v in dx); U = any(v > e for v in dy); D = any(v < -e for v in dy)
        return 'r' if not R else 'l' if not L else 'd' if not D else 'u' if not U else 'r'
    def span(s, x, y, runs, size, color, anchor='start'):
        """runs: (text, 'n'|'sub'|'sup')"""
        o = ''; cur = 0
        for t, k in runs:
            want = {'n': 0, 'sub': 5, 'sup': -8}[k]; dy = want - cur; cur = want
            at = (f' dy="{dy}"' if dy else '') + (f' font-size="{size*.74:.0f}"' if k != 'n' else '')
            o += f'<tspan{at}>{html.escape(t)}</tspan>'
        return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{color}" font-size="{size}" font-weight="700" font-family="{FONT}">{o}</text>'
    def label(s, i):
        """returns svg, list of extent boxes"""
        a = s.A[i]; z = s.size; x, y = a['x'], a['y']; by = y + z * .36; q = {1: '+', -1: '\u2212'}.get(a['ch'], '')
        w = lambda runs: sum(tw(t, z if k == 'n' else z * .74) for t, k in runs)
        if a['text'] is not None:
            runs = [(t, 'sub' if t.isdigit() else 'n') for t in re.findall(r'\d+|\D+', a['text'])] + ([(q, 'sup')] if q else []); W = w(runs)
            x0 = x - tw(a['text'][0], z) / 2 if a['o'] == 'under' else x + 2 if a['o'] == 'start' else x - W - 2 if a['o'] == 'end' else x - W / 2
            return s.span(x0, by, runs, z, a['color'] or INK), [(x0, y - z * .5, x0 + W, y + z * .5)]
        el = a['el']; col = a['color'] or COL.get(el, INK if el == 'C' else GRAY); n = s.nh(i); o = s.orient(i); we = tw(el, z)
        H = ([('H', 'n')] + ([(str(n), 'sub')] if n > 1 else [])) if n else []; Q = [(q, 'sup')] if q else []
        if q == '+' and s.deg(i) and (not n or o in 'dl'):   # charge above the N, clear of the bonds
            up = any(abs(s.A[b if x_ == i else x_]['x'] - x) < 4 and s.A[b if x_ == i else x_]['y'] < y for x_, b, _, _ in s.B if i in (x_, b)); px = x + (z * .52 if up else 0); py = y - z * (.84 if up else .8)
            e2 = [(px - 5, py - 6, px + 5, py + 6)]; pl = s.span(px, py + z * .27, [(q, 'n')], round(z * .8), col, 'middle')
            if not n: return s.span(x - we / 2, by, [(el, 'n')], z, col) + pl, [(x - we / 2, y - z * .5, x + we / 2, y + z * .5)] + e2
            W = w(H)
            if o == 'l': return s.span(x + we / 2 - W - we, by, H + [(el, 'n')], z, col) + pl, [(x + we / 2 - W - we, y - z * .5, x + we / 2, y + z * .5)] + e2
            return s.span(x - we / 2, by, [(el, 'n')], z, col) + pl + s.span(x - tw('H', z) / 2, by + z * .92, H, z, col), [(x - we / 2, y - z * .5, x + we / 2, y + z * .5), (x - tw('H', z) / 2, y + z * .42, x - tw('H', z) / 2 + W, y + z * 1.42)] + e2
        if o == 'r' or not n and o in 'ud':
            runs = [(el, 'n')] + H + Q; x0 = x - we / 2; W = w(runs); return s.span(x0, by, runs, z, col), [(x0, y - z * .5, x0 + W, y + z * .5)]
        if o == 'l':
            if q == '+': runs = H + [(el, 'n')] + Q; W = w(runs); x0 = x + we / 2 + w(Q) - W
            else: runs = Q + H + [(el, 'n')]; W = w(runs); x0 = x + we / 2 - W
            return s.span(x0, by, runs, z, col), [(x0, y - z * .5, x0 + W, y + z * .5)]
        d = 1 if o == 'd' else -1; yy = by + d * z * .92; W = w(H)
        return s.span(x - we / 2, by, [(el, 'n')] + Q, z, col) + s.span(x - tw('H', z) / 2, yy, H, z, col), [(x - we / 2, y - z * .5, x + we / 2 + w(Q), y + z * .5), (x - tw('H', z) / 2, y + d * z * .92 - z * .5, x - tw('H', z) / 2 + W, y + d * z * .92 + z * .5)]
    def save(s, name, title, alt, formula, charge=0, wmax=430):
        f, q = s.formula(); want = pf(formula); assert pf(f) == want and q == charge, (name, 'drawn', f, q, 'expected', formula, charge)
        LOG.append((name, f, q)); z = s.size; labs = {i: s.label(i) for i, a in enumerate(s.A) if a['show']}; bg = bo = ''; ex = []
        ln = lambda x1, y1, x2, y2, w=2.4, c=INK, e='': f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"{e}/>'
        for ids in s.H:   # shaded blob: outline pass, then fill pass
            seg = []
            for i in ids:
                p = s.A[i]; seg.append((p['x'], p['y'], p['x'] + .01, p['y']))
                if i in labs:
                    for x0, y0, x1, y1 in labs[i][1][:1] + (labs[i][1][1:2] if s.nh(i) and s.orient(i) in 'ud' else []): seg.append((min(x0 + z * .35, x1), (y0 + y1) / 2, max(x1 - z * .35, x0 + .01), (y0 + y1) / 2 + .01))
            for a, b, _, _ in s.B:
                if a in ids and b in ids: seg.append((s.A[a]['x'], s.A[a]['y'], s.A[b]['x'], s.A[b]['y']))
            cen = [t for a, b, _, t in s.B if t and a in ids and b in ids]
            for t in set(cen):
                if cen.count(t) >= 6: seg += [(t[0], t[1], s.A[a]['x'], s.A[a]['y']) for a, _, _, u in s.B if u == t]   # fill the middle of a shaded ring
            r = z * 1.4
            bg += ''.join(ln(*g, r + 3, HIO) for g in seg) + ''.join(ln(*g, r, HI) for g in seg)
            for g in seg: ex += [(min(g[0], g[2]) - r / 2 - 2, min(g[1], g[3]) - r / 2 - 2, max(g[0], g[2]) + r / 2 + 2, max(g[1], g[3]) + r / 2 + 2)]
        def trim(i, ux, uy):
            if i not in labs: return 0
            a = s.A[i]
            if a['text'] is not None: return z * .62 if a['o'] == 'under' else 0
            o = s.orient(i); n = s.nh(i)
            if n and (o == 'd' and uy > .5 or o == 'u' and uy < -.5): return z * 1.45
            return z * .56
        for i, j, o, side in s.B:
            p, r = s.A[i], s.A[j]; dx, dy = r['x'] - p['x'], r['y'] - p['y']; D = math.hypot(dx, dy); ux, uy = dx / D, dy / D; t1, t2 = trim(i, ux, uy), trim(j, -ux, -uy)
            x1, y1, x2, y2 = p['x'] + ux * t1, p['y'] + uy * t1, r['x'] - ux * t2, r['y'] - uy * t2; nx, ny = -uy, ux
            if o == 1: bo += ln(x1, y1, x2, y2)
            elif side is None: bo += ln(x1 + nx * 3, y1 + ny * 3, x2 + nx * 3, y2 + ny * 3) + ln(x1 - nx * 3, y1 - ny * 3, x2 - nx * 3, y2 - ny * 3)
            else:
                if (side[0] - (x1 + x2) / 2) * nx + (side[1] - (y1 + y2) / 2) * ny < 0: nx, ny = -nx, -ny
                off = min(5.5, D * .2); sh = .15 * D
                bo += ln(x1, y1, x2, y2) + ln(x1 + ux * sh + nx * off, y1 + uy * sh + ny * off, x2 - ux * sh + nx * off, y2 - uy * sh + ny * off)
        for i, j, c, t1, t2 in s.over:
            p, r = s.A[i], s.A[j]; dx, dy = r['x'] - p['x'], r['y'] - p['y']; D = math.hypot(dx, dy); ux, uy = dx / D, dy / D; k = z * t1; k2 = z * t2
            bo += ln(p['x'] + ux * k, p['y'] + uy * k, r['x'] - ux * k2, r['y'] - uy * k2, 3.4, c, ' stroke-dasharray="1 7"')
        for sv, bx in labs.values(): bo += sv; ex += bx
        for a in s.A: ex.append((a['x'] - 2, a['y'] - 2, a['x'] + 2, a['y'] + 2))
        for x, y, t, c, sz, an in s.X:
            W = tw(t, sz) if len(t) < 3 else len(t) * sz * .56; x0 = x - W / 2 if an == 'middle' else x if an == 'start' else x - W; ex.append((x0, y - sz * .5, x0 + W, y + sz * .5))
            bo += f'<text x="{x:.1f}" y="{y+sz*.36:.1f}" text-anchor="{an}" fill="{c}" font-size="{sz}" font-weight="700" font-family="{FONT}">{html.escape(t)}</text>'
        bo += ''.join(s.box); x0 = min(e[0] for e in ex) - 10; y0 = min(e[1] for e in ex) - 10; x1 = max(e[2] for e in ex) + 10; y1 = max(e[3] for e in ex) + 10
        T = title.split('\n') if title else []; W = max([x1 - x0] + [len(t) * 9.4 + 14 for t in T]); cx = (x0 + x1) / 2; x0 = cx - W / 2
        for k, t in enumerate(T): bo += f'<text x="{cx:.1f}" y="{y1+16+k*21:.1f}" text-anchor="middle" fill="{INK}" font-size="17" font-weight="700" font-family="{FONT}">{ttl(t)}</text>'
        h = y1 - y0 + (len(T) * 21 + 8 if T else 0); W, h = math.ceil(W), math.ceil(h)
        assert W <= wmax, (name, 'too wide', W); assert alt.isascii(), (name, alt)
        e = html.escape(alt, quote=True)
        open(OUT + name + '.svg', 'w', encoding='utf-8').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="{e}"><title>{e}</title><rect width="{W}" height="{h}" fill="#ffffff"/><g transform="translate({-x0:.1f} {-y0:.1f})">{bg}{bo}</g></svg>')
        FIG[name] = (W, h, alt)
