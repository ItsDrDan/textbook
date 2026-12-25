from bank_lib import *
from rdkit import Chem
from rdkit.Chem import AllChem
def skel(smi):
    m = Chem.MolFromSmiles(smi); Chem.Kekulize(m, True); AllChem.Compute2DCoords(m); c = m.GetConformer()
    return {"skel": True, "a": [[a.GetSymbol(), round(c.GetAtomPosition(a.GetIdx()).x, 3), round(-c.GetAtomPosition(a.GetIdx()).y, 3), 0, 0] for a in m.GetAtoms()], "b": [[b.GetBeginAtomIdx(), b.GetEndAtomIdx(), int(b.GetBondTypeAsDouble())] for b in m.GetBonds()]}
def at(i, v): return lambda L: [v if k == i else x for k, x in enumerate(L)]
bk(1, 'fb-3B-0195', 'Aspartic acid pI is 3.0 everywhere in the book.', f=lambda f: [dict(f[0], rows=[r if r[0] != 'aspartic acid' else ['aspartic acid', '3.0'] for r in f[0]['rows']])])
bk(1, 'fb-3B-0871', 'Aspartic acid pI is 3.0 everywhere in the book.', q=lambda q: q.replace('about 2.8', 'about 3.0'))
bk(1, 'fb-3B-0719', 'Choice B now shows a true addition of Cl2 across one ring C=C, as its feedback says.', cs=at(1, skel('ClC1C(C)(Cl)C(C)=CC(C)=C1C')))
bk(1, 'fb-3B-0780', 'With two Br the drawings also fit a meso compound. One Br is now Cl, so only one answer fits.', s=lambda s: [dict(m, a=[[('Cl' if i == 4 else a[0])] + a[1:] for i, a in enumerate(m['a'])]) for m in s])
bk(1, 'fb-3B-0893', 'The uncatalyzed line crossed near the enzyme curve. It now stays far below it.', f=lambda f: [dict(f[0], series=[f[0]['series'][0], dict(f[0]['series'][1], pts=[[x, round(1.5 * x, 2)] for x, _ in f[0]['series'][1]['pts']])])])
bk(1, 'fb-3B-0659', 'Vinylcyclohexane can also give the product shown (the cation rearranges). The new wrong choice cannot.', cs=at(2, skel('CC1=C(C)CCCC1')),
   w=lambda w: w.replace("Vinylcyclohexane puts Cl on the side chain by Markovnikov's rule, giving (1-chloroethyl)cyclohexane.", "1,2-Dimethylcyclohexene has two methyl groups in place of the ethyl group, so its product is 1-chloro-1,2-dimethylcyclohexane."),
   x=at(2, 'This is 1,2-dimethylcyclohexene. It has two methyl groups and no ethyl group, so HCl gives 1-chloro-1,2-dimethylcyclohexane. Count the carbons on each branch of the product shown.'))
finish_bank(1)
