"""Batch FH figures: Fischer and Haworth structures for the Chapter 8 examples.
Geometry adapted from the carbohydrates game (fischerSVG, haworthSVG, SUG table)."""
import re, os, html
OUT = os.environ.get('FH_OUT', '/private/tmp/claude-501/s/182245962834/scratchpad/fh/figs/')
os.makedirs(OUT, exist_ok=True)
INK, RED, GRAY, HI = '#2d3f4b', '#c0392b', '#5a6478', '#ffe08a'
SUG = {'glucose': 'RLRR', 'mannose': 'LLRR', 'galactose': 'RLLR', 'ribose': 'RRR', 'fructose': 'LRR'}
flip = lambda s: s.translate(str.maketrans('RL', 'LR'))
ORD = lambda a: a

def lab(x, y, s, anchor='middle', size=18, w=800, col=None):
    """formula label; O red; digits as subscripts"""
    out, down = '', False
    for ch in re.findall(r'\d|O|[^\dO]+', s):
        if ch.isdigit(): out += f'<tspan dy="5" font-size="{size-5}">{ch}</tspan>'; down = True; continue
        a = ' dy="-5"' if down else ''; down = False
        out += f'<tspan{a}{" fill=%r" % RED if ch == "O" and not col else ""}>{ch}</tspan>'.replace("'", '"')
    return (f'<text x="{x:.1f}" y="{y+6:.1f}" text-anchor="{anchor}" fill="{col or INK}" font-size="{size}" font-weight="{w}" '
            f'font-family="Inter,Helvetica,Arial,sans-serif" stroke="#fff" stroke-width="4" stroke-linejoin="round" paint-order="stroke">{out}</text>')
def ln(x1, y1, x2, y2, w=2.4): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round"/>'
def num(x, y, n): return f'<text x="{x:.1f}" y="{y+4.5:.1f}" text-anchor="middle" font-size="13" font-weight="700" fill="{GRAY}" font-family="Inter,Helvetica,Arial,sans-serif">{n}</text>'
def hi(x0, y, x1, h=26): return f'<rect x="{x0:.1f}" y="{y-h/2:.1f}" width="{x1-x0:.1f}" height="{h}" rx="7" fill="{HI}" stroke="#b7791f" stroke-width="1.5"/>'
def ttl(x, y, s, size=17):
    s = html.escape(s); return f'<text x="{x:.1f}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="800" fill="{INK}" font-family="Inter,Helvetica,Arial,sans-serif">{s}</text>'
def save(name, w, h, alt, body):
    a = html.escape(alt, quote=True)
    open(OUT + name + '.svg', 'w', encoding='utf-8').write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{a}"><title>{a}</title><rect width="{w}" height="{h}" fill="#ffffff"/>{body}</svg>')
    FIG[name] = (w, h, alt)
FIG = {}
side = {'R': 'right', 'L': 'left'}

def fischer(name, title, sides, keto=False, top='CHO', bottom='CH2OH', hl=(), extra=''):
    """hl: carbon numbers whose OH (or end group) is shaded"""
    cx, gap, y = 112, 42, 26; W = 224; o, bg = '', ''; n = 1
    def end(y, s, k):
        nonlocal o, bg
        if k in hl: bg += hi(cx - 13, y, cx + (62 if s == 'CH2OH' else 56 if s == 'COOH' else 44))
        o += lab(cx - 7, y, s, 'start') + num(24, y, k)
    end(y, 'CH2OH' if keto else top, 1); prev = y + 12
    if keto:
        y += gap; n = 2; o += ln(cx, prev, cx, y - 11) + ln(cx + 11, y - 3, cx + 29, y - 3) + ln(cx + 11, y + 3, cx + 29, y + 3) + lab(cx, y, 'C') + lab(cx + 41, y, 'O') + num(24, y, 2); prev = y + 11
        if 2 in hl: bg += hi(cx - 12, y, cx + 54)
    for s in sides:
        y += gap; n += 1; o += ln(cx, prev, cx, y) + ln(cx - 26, y, cx + 26, y) + num(24, y, n)
        o += lab(cx - 32, y, 'HO' if s == 'L' else 'H', 'end') + lab(cx + 32, y, 'OH' if s == 'R' else 'H', 'start'); prev = y
        if n in hl: bg += hi(cx + 28, y, cx + 64) if s == 'R' else hi(cx - 64, y, cx - 28)
        if ('*', n) in hl: bg += f'<circle cx="{cx}" cy="{y}" r="13" fill="{HI}" stroke="#b7791f" stroke-width="1.5"/>'
    y += gap; n += 1; o += ln(cx, prev, cx, y - 12); end(y, bottom, n)
    desc = f"Fischer projection of {title}: C1 at the top is {'CH2OH, C2 is C=O' if keto else top}, then the OH groups are " + \
        ', '.join(f"{side[s]} on C{i}" for i, s in enumerate(sides, 3 if keto else 2)) + f", and C{n} at the bottom is {bottom}." + (' ' + extra if extra else '')
    save(name, W, y + 46, desc, bg + o + ttl(cx, y + 38, title))

def ring6(sides, anomer, L=False):
    """groups (up, down) for C1..C5 of a D or L aldohexopyranose, from Fischer sides C2..C5"""
    g = {i: ('H', 'OH') if s == 'R' else ('OH', 'H') for i, s in zip((2, 3, 4), sides)}
    up5 = sides[3] == 'R'; g[5] = ('CH2OH', 'H') if up5 else ('H', 'CH2OH')
    ohup = up5 if anomer == 'b' else not up5; g[1] = ('OH', 'H') if ohup else ('H', 'OH'); return g
def ring5(sides, anomer):
    """D-ketohexofuranose C2..C5"""
    g = {i: ('H', 'OH') if s == 'R' else ('OH', 'H') for i, s in zip((3, 4), sides)}; assert sides[2] == 'R'
    g[5] = ('CH2OH', 'H'); g[2] = ('OH', 'CH2OH') if anomer == 'b' else ('CH2OH', 'OH'); return g
def group(x, y, s, side='c'):
    return lab(x - 7, y, s, 'start') if s in ('CH2OH', 'OH') else lab(x, y, s)
def hbox(x, y, s): return hi(x - 12, y, x + (62 if s == 'CH2OH' else 27 if s == 'OH' else 12))
def words(g): return '; '.join(f"C{c}: {'CH2OH up and OH down' if v == ('CH2OH','OH') else 'OH up and CH2OH down' if v == ('OH','CH2OH') else ('CH2OH' if 'CH2OH' in v else 'OH') + (' up' if v[0] != 'H' else ' down')}" for c, v in sorted(g.items()))

def haworth(name, title, g, hl=(), extra=''):
    five = 1 not in g
    if five: P = {'O': (156, 62), 2: (236, 106), 3: (204, 158), 4: (108, 158), 5: (76, 106)}; seq = ['O', 2, 3, 4, 5]; front = (3, 4); W, c = 320, (156, 112)
    else: P = {'O': (178, 66), 1: (252, 110), 2: (206, 156), 3: (90, 156), 4: (44, 110), 5: (118, 66)}; seq = ['O', 1, 2, 3, 4, 5]; front = (2, 3); W, c = 300, (148, 110)
    o, bg = '', ''
    for a, b in zip(seq, seq[1:] + seq[:1]): o += ln(*P[a], *P[b], 6 if (a, b) == front else 2.6)
    o += f'<circle cx="{P["O"][0]}" cy="{P["O"][1]}" r="11" fill="#fff"/>' + lab(*P['O'], 'O')
    for k, (u, d) in g.items():
        x, y = P[k]; o += ln(x, y, x, y - 25) + ln(x, y, x, y + 25) + (lab(x + 7, y - 36, 'HOCH2' if u == 'CH2OH' else 'HO', 'end') if five and (k == 5 and u == 'CH2OH' or k == 3 and u == 'OH') else group(x, y - 36, u)) + group(x, y + 36, d)
        if k in hl:
            t = [(y - 36, u), (y + 36, d)]
            for yy, s in t:
                if s == 'OH' or (s == 'CH2OH' and 'OH' not in (u, d)): bg += hbox(x, yy, s)
        if k in front: o += num(x + (13 if k == front[0] else -13), y + 13, k)
        elif k == 5 and not five: o += num(x + 14, y + 12, k)
        else: o += num(x + (-15 if x > c[0] else 15), y, k)
    save(name, W, 252, f"Haworth projection of {title}, a {'five' if five else 'six'}-membered ring with the ring O at the back. {words(g)}." + (' ' + extra if extra else ''), bg + o + ttl(W / 2, 240, title))

# compact disaccharides: ring H atoms left out
def mini6(ox, oy, g, skip=()):
    P = {'O': (ox + 100, oy), 1: (ox + 146, oy + 38), 2: (ox + 116, oy + 76), 3: (ox + 42, oy + 76), 4: (ox + 12, oy + 38), 5: (ox + 58, oy)}
    return rings(P, ['O', 1, 2, 3, 4, 5], (2, 3), g, skip), P
def mini5(ox, oy, g, skip=()):
    """fructofuranose turned over (180 degrees about the line of sight) so that C2 is on the left: up and down swap"""
    P = {'O': (ox + 74, oy), 2: (ox + 16, oy + 34), 3: (ox + 40, oy + 76), 4: (ox + 108, oy + 76), 5: (ox + 132, oy + 34)}
    return rings(P, ['O', 2, 3, 4, 5], (3, 4), {k: (d, u) for k, (u, d) in g.items()}, skip), P
def rings(P, seq, front, g, skip):
    o = ''
    for a, b in zip(seq, seq[1:] + seq[:1]): o += ln(*P[a], *P[b], 5.5 if (a, b) == front else 2.6)
    o += f'<circle cx="{P["O"][0]}" cy="{P["O"][1]}" r="11" fill="#fff"/>' + lab(*P['O'], 'O')
    for k, (u, d) in g.items():
        x, y = P[k]
        for s, dy in ((u, -1), (d, 1)):
            if s == 'H' or (k, dy) in skip: continue
            L = 20 if k in front else 24
            left = s == 'OH' and k == 4 and (x < P['O'][0] or dy < 0) or s == 'CH2OH' and k == 2
            o += ln(x, y, x, y + dy * L) + (lab(x + 7, y + dy * (L + 11), 'HOCH2' if s == 'CH2OH' else 'HO', 'end') if left else group(x, y + dy * (L + 11), s))
        if k in front: o += num(x + (13 if k == front[0] and x > P[front[1]][0] or k == front[1] and x > P[front[0]][0] else -13), y + 12, k)
        elif k == 5 and 1 in g: o += num(x + 12, y + 13, k)
        else: o += num(x + (-13 if x > P['O'][0] - 1 and k != 5 or k == 5 else 13), y + 1, k)
    return o
GL = lambda a: ring6(SUG['glucose'], a)
def maltose(name, title, hl=False, extra=''):
    a, A = mini6(20, 52, GL('a'), {(1, 1)}); b, B = mini6(232, 52, GL('a'), {(4, 1)}); ym = A[1][1] + 40; xm = (A[1][0] + B[4][0]) / 2
    br = ln(*A[1], A[1][0], ym) + ln(*B[4], B[4][0], ym) + ln(A[1][0], ym, xm - 10, ym) + ln(xm + 10, ym, B[4][0], ym) + lab(xm, ym, 'O')
    bg = ''
    if hl: x, y = B[1]; bg = hbox(x, y + 35, 'OH') + hi(xm - 13, ym, xm + 13)
    save(name, 424, 206, 'Haworth projection of maltose: two glucose rings side by side. C1 of the left ring points down to a bridging O, which joins C4 of the right ring: an alpha-1,4 link. The right ring keeps a free OH on its C1. Ring H atoms are not drawn.' + (' ' + extra if extra else ''), bg + br + a + b + ttl(212, 194, title))
def sucrose(name, title, hl=False, extra=''):
    a, A = mini6(20, 52, GL('a'), {(1, 1)}); b, B = mini5(222, 56, ring5(SUG['fructose'], 'b'), {(2, 1)}); ym = A[1][1] + 46; xm = (A[1][0] + B[2][0]) / 2
    br = ln(*A[1], A[1][0], ym) + ln(*B[2], B[2][0], ym) + ln(A[1][0], ym, xm - 10, ym) + ln(xm + 10, ym, B[2][0], ym) + lab(xm, ym, 'O')
    bg = hi(xm - 13, ym, xm + 13) if hl else ''
    save(name, 424, 206, 'Haworth projection of sucrose: a six-membered glucose ring on the left and a five-membered fructose ring on the right. A bridging O joins C1 of glucose to C2 of fructose. The fructose ring is turned over so that its C2 faces glucose. Ring H atoms are not drawn.' + (' ' + extra if extra else ''), bg + br + a + b + ttl(212, 194, title))

S = SUG; F = flip
fischer('sugar-a', 'Sugar A', F(S['glucose']))
fischer('L-glucose', 'L-glucose', F(S['glucose']), hl=(5,), extra='The OH on C5 is shaded.')
fischer('D-glucose', 'D-glucose', S['glucose'], hl=(5,), extra='The OH on C5 is shaded.')
fischer('D-mannose', 'D-mannose', S['mannose'])
fischer('L-mannose', 'L-mannose', F(S['mannose']))
fischer('D-fructose', 'D-fructose', S['fructose'], keto=True)
fischer('D-galactose', 'D-galactose', S['galactose'])
fischer('L-galactose', 'L-galactose', F(S['galactose']))
fischer('D-ribose', 'D-ribose', S['ribose'])
fischer('D-ribose-chiral', 'D-ribose: 3 chiral carbons', S['ribose'], hl=(('*', 2), ('*', 3), ('*', 4)), extra='C2, C3 and C4, the chiral carbons, are shaded.')
for n, t, a, b, h in (('galactonic', '(a) galactonic acid', 'COOH', 'CH2OH', (1,)), ('galacturonic', '(b) galacturonic acid', 'CHO', 'COOH', (6,)), ('galactaric', '(c) galactaric acid', 'COOH', 'COOH', (1, 6)), ('galactitol', '(d) galactitol', 'CH2OH', 'CH2OH', (1,))):
    fischer(n, t, S['galactose'], top=a, bottom=b, hl=h, extra='Shaded: the end that changed.' if len(h) == 1 else 'Shaded: both ends changed.')
haworth('sugar-b', 'Sugar B', GL('a'))
haworth('alpha-D-glucose-hl', 'α-D-glucose', GL('a'), hl=(1, 5), extra='The OH on C1 and the CH2OH on C5 are shaded: they are on opposite sides of the ring.')
haworth('beta-D-glucose-hl', 'β-D-glucose', GL('b'), hl=(1, 5), extra='The OH on C1 and the CH2OH on C5 are shaded: they are on the same side of the ring.')
haworth('alpha-D-glucose', 'α-D-glucose', GL('a'))
haworth('beta-D-glucose', 'β-D-glucose', GL('b'))
haworth('beta-D-fructose', 'β-D-fructose', ring5(S['fructose'], 'b'))
haworth('alpha-D-fructose', 'α-D-fructose', ring5(S['fructose'], 'a'))
haworth('alpha-L-galactose', 'α-L-galactose', ring6(F(S['galactose']), 'a'))
haworth('beta-D-galactose', 'β-D-galactose', ring6(S['galactose'], 'b'), hl=(4,), extra='The OH on C4 is shaded: it is the one position that differs from beta-D-glucose.')
haworth('alpha-D-mannose', 'α-D-mannose', ring6(S['mannose'], 'a'))
haworth('beta-L-glucose', 'β-L-glucose', ring6(F(S['glucose']), 'b'))
haworth('glucose-free', 'β-D-glucose: free OH on C1', GL('b'), hl=(1,), extra='The free OH on C1, the anomeric carbon, is shaded.')
haworth('fructose-free', 'β-D-fructose: free OH on C2', ring5(S['fructose'], 'b'), hl=(2,), extra='The free OH on C2, the anomeric carbon, is shaded.')
maltose('maltose', 'maltose')
maltose('maltose-hl', 'maltose: right ring has a free OH on C1', True, 'The bridging O and the free OH on C1 of the right ring are shaded.')
sucrose('sucrose', 'sucrose')
sucrose('sucrose-hl', 'sucrose: no free anomeric OH', True, 'The bridging O is shaded. It joins the two anomeric carbons, so neither has a free OH.')
