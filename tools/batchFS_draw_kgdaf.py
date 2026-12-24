from molkit import *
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
        elif k == 'D': r = m.g(ca, s); r = m.g(r, 30 if s > 0 else -30); m.g(r, -30 if s > 0 else 30, 'O', 2); e = m.g(r, s, 'O', ch=-1); q.append(e)  # bent at the CH2
        elif k == 'A': m.g(ca, s, show=False)
        elif k == 'F': r = m.g(ca, s); m.ring(r, 30 if s > 0 else -30)  # bent at the CH2
        p = m.A[ca]; Rz.append((p['x'], p['y'], s, dict(K='Lys', G='Gly', D='Asp', A='Ala', F='Phe')[k]))
    if part == 1: e = m.t(cur, d, '', '', 'start', L=26); m.note(m.A[e]['x'] + 5, m.A[e]['y'] + 5, 'to Ala', 'start', size=19, color=GRAY); q.append(n)
    else: q.append(m.g(cur, d, 'O', ch=-1))
    for e in q: m.hi(e)
    for x0, y0, s, t in Rz: m.note(x0, y0 + (33 if s > 0 else -33), t)
    if part == 1: m.save('KGDAF-1', 'Part 1: Lys-Gly-Asp', 'Part 1 of the pentapeptide Lys-Gly-Asp-Ala-Phe at pH 7.4: Lys, Gly and Asp, each labeled. The C=O of Asp continues to Ala in part 2. Three charged groups are shaded: NH3 plus at the N-terminus, NH3 plus on the lysine side chain and COO minus on the aspartate side chain.', 'C12H22N4O5', 1)
    else: m.save('KGDAF-2', 'Part 2: Ala-Phe', 'Part 2 of the pentapeptide Lys-Gly-Asp-Ala-Phe at pH 7.4: Ala and Phe, each labeled. The NH of Ala continues to Asp in part 1. One charged group is shaded: COO minus at the C-terminus.', 'C12H14N2O3', -1)
penta(1); penta(2)
