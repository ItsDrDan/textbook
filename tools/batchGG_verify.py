"""Batch GG: turn every drawing back into molecules from its own atoms and bonds (batchGG_graphs.json, written by batchGG_draw.js)
and compare them with batchGG_expected.txt, which was typed from the names and alt text in the book, not from the drawings.
python3 tools/batchGG_verify.py <folder with batchGG_graphs.json> [--print]    needs rdkit"""
import json, sys, os
from rdkit import Chem, RDLogger
RDLogger.DisableLog('rdApp.*')
D = sys.argv[1]
G = json.load(open(D + '/batchGG_graphs.json'))
HERE = os.path.dirname(os.path.abspath(__file__))
BT = Chem.BondType
ORD = {1: BT.SINGLE, 2: BT.DOUBLE, 3: BT.TRIPLE}


def X(e, h=0, q=0):
    return ([(e, h, q)], [], 0)


# label -> atoms (element, H, charge), inner bonds, the atom that bonds outward
S = {'CH3': X('C', 3), 'H3C': X('C', 3), 'CH2': X('C', 2), 'H2C': X('C', 2), 'CH': X('C', 1), 'HC': X('C', 1),
     'OH': X('O', 1), 'HO': X('O', 1), 'NH2': X('N', 2), 'H2N': X('N', 2), 'NH': X('N', 1), 'HN': X('N', 1),
     'O^-': X('O', 0, -1), '^-O': X('O', 0, -1), 'K^+': X('K', 0, 1), 'Na^+': X('Na', 0, 1), 'Li^+': X('Li', 0, 1),
     'Ca^2+': X('Ca', 0, 2), 'H2O': X('O', 2),
     'CO': ([('C', 0, 0), ('O', 0, 0)], [(0, 1, 2)], 0),
     'CHO': ([('C', 1, 0), ('O', 0, 0)], [(0, 1, 2)], 0),
     'COOH': ([('C', 0, 0), ('O', 0, 0), ('O', 1, 0)], [(0, 1, 2), (0, 2, 1)], 0),
     'COO^-': ([('C', 0, 0), ('O', 0, 0), ('O', 0, -1)], [(0, 1, 2), (0, 2, 1)], 0),
     'OCH3': ([('O', 0, 0), ('C', 3, 0)], [(0, 1, 1)], 0),
     'CHBr': ([('C', 1, 0), ('Br', 0, 0)], [(0, 1, 1)], 0),
     'CHI': ([('C', 1, 0), ('I', 0, 0)], [(0, 1, 1)], 0),
     'CHOH': ([('C', 1, 0), ('O', 1, 0)], [(0, 1, 1)], 0),
     'CH2OH': ([('C', 2, 0), ('O', 1, 0)], [(0, 1, 1)], 0),
     'OPO3^2-': ([('O', 0, 0), ('P', 0, 0), ('O', 0, 0), ('O', 0, -1), ('O', 0, -1)],
                 [(0, 1, 1), (1, 2, 2), (1, 3, 1), (1, 4, 1)], 0),
     'OK': ([('O', 0, -1), ('K', 0, 1)], [], 0),
     'C6H5': ([('C', 0, 0)] + [('C', 1, 0)] * 5, [(i, (i + 1) % 6, 2 - i % 2) for i in range(6)], 0)}


def nitrate(h):
    return ([('C', h, 0), ('O', 0, 0), ('N', 0, 1), ('O', 0, 0), ('O', 0, -1)], [(0, 1, 1), (1, 2, 1), (2, 3, 2), (2, 4, 1)], 0)


S['CHONO2'] = nitrate(1)
S['CH2ONO2'] = nitrate(2)
S['HOOC'] = S['COOH']
S['(CH2)13'] = ([('C', 2, 0)] * 13, [(i, i + 1, 1) for i in range(12)], 0)
S['(CH3CH2COO^-)2'] = ([('C', 3, 0), ('C', 2, 0), ('C', 0, 0), ('O', 0, 0), ('O', 0, -1)] * 2,
                       [(k + a, k + b, o) for k in (0, 5) for a, b, o in ((0, 1, 1), (1, 2, 1), (2, 3, 2), (2, 4, 1))], 0)


def build(g):
    m = Chem.RWMol()
    at = {}
    for a in g['atoms']:
        l = a['l']
        if l in ('R', 'R′', 'R″', '*', '~', 'Ar'):
            p = X('*')
        elif l == '':
            p = X('C', None)
        elif l in S:
            p = S[l]
        else:
            p = X(l, a['hs'])
        idx = []
        for e, h, q in p[0]:
            z = Chem.Atom(0 if e == '*' else e)
            z.SetFormalCharge(q)
            z.SetNoImplicit(h is not None)
            if h:
                z.SetNumExplicitHs(h)
            idx.append(m.AddAtom(z))
        for i, j, o in p[1]:
            m.AddBond(idx[i], idx[j], ORD[o])
        at[a['id']] = (idx[p[2]], idx[-1] if l == '(CH2)13' else idx[p[2]])
    for a, b, o in g['bonds']:
        m.AddBond(at[a][1], at[b][0], BT.AROMATIC if o not in ORD else ORD[o])
    if any(o not in ORD for a, b, o in g['bonds']):
        for b in m.GetBonds():
            if b.GetBondType() == BT.AROMATIC:
                b.SetIsAromatic(True)
                b.GetBeginAtom().SetIsAromatic(True)
                b.GetEndAtom().SetIsAromatic(True)
    return m.GetMol()


def canon(m, check=True):
    """check=False for an open shell or a skeleton: compare the atoms and bonds as drawn"""
    if check:
        Chem.SanitizeMol(m)
        m = Chem.RemoveHs(m)
        Chem.SanitizeMol(m)
        for a in m.GetAtoms():
            if a.GetNumRadicalElectrons():
                raise ValueError('open valence on ' + a.GetSymbol())
    return Chem.MolToSmiles(m, isomericSmiles=False)


def valence(g):
    """valence electrons drawn in a Lewis structure"""
    if not any(a['lp'] or a['one'] for a in g['atoms']):
        return None
    return sum(2 * a['lp'] + a['one'] for a in g['atoms']) + 2 * sum(b[2] for b in g['bonds'])


def read(L):
    out = []
    for g in L:
        if not g['atoms']:
            continue
        m = build(g)
        try:
            out += canon(m).split('.')
        except Exception as e:
            m = build(g)
            m.UpdatePropertyCache(strict=False)
            out += ['~' + q for q in canon(m, False).split('.')]
    return out, [v for v in map(valence, L) if v]


R = {n: read(L) for n, L in G.items()}
if '--print' in sys.argv:
    for n, (o, v) in R.items():
        print(n, ' + '.join(o), v or '')
    sys.exit()
# one line per drawing: molecules as SMILES (~ = an open shell or a bare skeleton, compared as drawn), then @ valence electrons shown as dots and dashes
C = 'C' * 15
Z = {'TRIPALM': 'C(OC(=O)%s)C(OC(=O)%s)COC(=O)%s' % (C, C, C), 'HEXADEC': C + 'C', 'PALM': C + 'C(=O)[O-]'}
E = {}
for l in open(HERE + '/batchGG_expected.txt'):
    a, _, d = l.strip().partition(' @')
    p = a.split()
    E[p[0] if p[0][0] == 'a' else 'p' + p[0]] = {'smiles': [Z.get(q, q) for q in p[1:]], 'dots': [int(x) for x in d.split()]}
bad = mols = 0
for n, (o, v) in R.items():
    e = E.get(n)
    if e is None:
        print('no entry for', n)
        bad += 1
        continue
    want = sorted(q if q[0] == '~' else canon(Chem.MolFromSmiles(q)) for q in e['smiles'])
    mols += len(o)
    if sorted(o) != want:
        print('MISMATCH', n, '\n  drawn', sorted(o), '\n  book ', want)
        bad += 1
    if e.get('dots', []) != v:
        print('ELECTRONS', n, 'drawn', v, 'book', e.get('dots', []))
        bad += 1
print(len(R), 'drawings,', mols, 'molecules read back;', bad, 'mismatches')
sys.exit(bad > 0)
