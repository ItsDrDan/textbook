"""Three small ring drawings for the Section 5.3 exercise, in the style of figures/batchFJ."""
import os, math, json
O = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../../figures/batchGW')
FT = 'font-weight="800" font-family="Inter,Helvetica,Arial,sans-serif"'
P = [(32.0, -18.5), (64.1, 0.0), (64.1, 37.0), (32.0, 55.5), (0.0, 37.0), (0.0, 0.0)]   # P[1] = ring O
ALT = {'ring-a': 'Six-membered ring with one oxygen in the ring. A carbon next to the ring oxygen carries an OH.', 'ring-b': 'Six-membered ring with one oxygen in the ring. A carbon next to the ring oxygen carries an OCH3.', 'ring-c': 'Six-membered ring with one oxygen in the ring. The OH is on a carbon that is two bonds away from the ring oxygen.'}
def line(a, b, ca=0, cb=0):
    d = math.dist(a, b); f = lambda s, e, c: (s[0] + (e[0] - s[0]) * c / d, s[1] + (e[1] - s[1]) * c / d); p, q = f(a, b, ca), f(b, a, cb)
    return f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="#2d3f4b" stroke-width="2.4" stroke-linecap="round"/>'
def txt(x, y, t, c, s=19): return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{s}" {FT} fill="{c}">{t}</text>'
R, G = '#c0392b', '#55687a'
for n in ALT:
    b = ''.join(line(P[i], P[(i + 1) % 6], 11 if i == 1 else 0, 11 if i == 0 else 0) for i in range(6)) + txt(64.1, 6.8, 'O', R)
    if n == 'ring-c': b += line(P[3], (32.0, 81.0)) + txt(32, 98.5, 'O', R) + txt(47, 98.5, 'H', G)
    else:
        b += line(P[2], (86.1, 49.7)) + txt(95.5, 61.8, 'O', R)
        b += txt(110.5, 61.8, 'H', G) if n == 'ring-a' else txt(117, 61.8, 'CH', G) + txt(134, 66.5, '3', G, 13)
    w = 170; vb = f'-14 -32 {w} 142'
    open(f'{O}/{n}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="142" role="img" aria-label="{ALT[n]}"><title>{ALT[n]}</title><rect x="-14" y="-32" width="{w}" height="142" fill="#ffffff"/>{b}</svg>')
json.dump(ALT, open(O + '/alts.json', 'w'), indent=1)
