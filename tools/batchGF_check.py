"""Batch GF: check every drawn structure against PubChem (SMILES copied from PubChem 2026-12-24). Needs RDKit.
node tools/batchGF_draw.js --mols mols.json && python tools/batchGF_check.py mols.json
Line structures: rebuilt from the drawn coordinates, wedges and C=C geometry. Haworth rings: ring atoms at z = 0, groups drawn up at z = +1, down at z = -1."""
import json,sys,re
from rdkit import Chem
from rdkit.Chem import rdMolDescriptors as D
from rdkit.Geometry import Point3D
M=json.load(open(sys.argv[1])); bad=0
REF={'saccharin':'C1=CC=C2C(=C1)C(=O)[N-]S2(=O)=O','cyclamate':'C1CCC(CC1)NS(=O)(=O)[O-]','acesulfame':'CC1=CC(=O)[N-]S(=O)(=O)O1','aspartame':'COC(=O)C(CC1=CC=CC=C1)NC(=O)C(CC(=O)[O-])[NH3+]',
'arachidonic acid':r'CCCCC/C=C\C/C=C\C/C=C\C/C=C\CCCC(=O)O','PGH2':r'CCCCC[C@@H](/C=C/[C@H]1[C@H]2C[C@@H]([C@@H]1C/C=C\CCCC(=O)O)OO2)O','PGD2':r'CCCCC[C@@H](/C=C/[C@@H]1[C@H]([C@H](CC1=O)O)C/C=C\CCCC(=O)O)O','PGE2':r'CCCCC[C@@H](/C=C/[C@H]1[C@@H](CC(=O)[C@@H]1C/C=C\CCCC(=O)O)O)O','palmitate':'CCCCCCCCCCCCCCCC(=O)[O-]'}
can=lambda s:Chem.MolToSmiles(Chem.MolFromSmiles(s))
def say(n,got,want):
    global bad; ok=can(got)==can(want); bad+=not ok; m=Chem.MolFromSmiles(got); print('OK ' if ok else 'BAD',n,D.CalcMolFormula(m),'' if ok else got+' | '+can(want))
for n,m in M.items():
    L=['','','',f"{len(m['atoms']):3d}{len(m['bonds']):3d}  0  0  1  0            999 V2000"]
    for e,x,y,h,c in m['atoms']: L.append(f"{x:10.4f}{y:10.4f}{0:10.4f} {e:<3} 0{ {0:0,1:3,-1:5}[c]:3d}  0  0  0  0  0  0  0  0  0  0")
    for a,b,o,s in m['bonds']: L.append(f"{a+1:3d}{b+1:3d}{o:3d}{ {'':0,'w':1,'h':6}[s]:3d}")
    q=Chem.MolFromMolBlock('\n'.join(L+['M  END'])); say(n,Chem.MolToSmiles(q),REF[n])
# Haworth rings, from the same up/down data as the drawings
src=open('tools/batchGF_draw.js').read(); V6=dict(C5=(30,0),O=(92,0),C1=(120,24),C2=(92,48),C3=(30,48),C4=(2,24)); V5=dict(C2=(0,24),O=(58,-4),C5=(116,24),C4=(94,70),C3=(22,70))
assert "V6 = { C5: [30, 0], O: [92, 0], C1: [120, 24], C2: [92, 48], C3: [30, 48], C4: [2, 24] }" in src and "V5 = { C2: [0, 24], O: [58, -4], C5: [116, 24], C4: [94, 70], C3: [22, 70] }" in src
class B:
    def __init__(s): s.m=Chem.RWMol(); s.p=[]
    def a(s,e,x,y,z): i=s.m.AddAtom(Chem.Atom(e)); s.p.append((x,y,z)); return i
    def b(s,i,j): s.m.AddBond(i,j,Chem.BondType.SINGLE)
    def ring(s,V,x0,y0): # screen y grows toward the reader, so depth = -y
        k=list(V); d={q:s.a('O' if q=='O' else 'C',(V[q][0]+x0)/40,-(V[q][1]+y0)/40,0) for q in k}
        for i in range(len(k)): s.b(d[k[i]],d[k[(i+1)%len(k)]])
        return d
    def sub(s,i,dz,els): 
        x,y,z=s.p[i]
        for n,e in enumerate(els): j=s.a(e,x,y,dz*(1+n)); s.b(i,j); i=j
        return i
    def smi(s):
        m=s.m.GetMol(); c=Chem.Conformer(len(s.p)); c.Set3D(True)
        for i,p in enumerate(s.p): c.SetAtomPosition(i,Point3D(*p))
        m.AddConformer(c); Chem.SanitizeMol(m); Chem.AssignStereochemistryFrom3D(m); return Chem.MolToSmiles(m)
def ups(txt): return [(c,int(d)) for c,d in re.findall(r"(C\d): \[(-?1)",txt)]
sug=re.search(r"const sug = .*",src).group(0); assert "C4: cl ? [1, 'Cl', 'end'] : [-1, 'OH', 'end']" in sug
for cl in (0,1):
    s=B(); g=s.ring(V6,0,0); f=s.ring(V5,184,0)
    for c,d,e in [('C5',1,'CO'),('C2',-1,'O'),('C3',1,'O'),('C4',1 if cl else -1,['Cl'] if cl else 'O')]: s.sub(g[c],d,e)
    for c,d,e in [('C2',1,['C','Cl'] if cl else 'CO'),('C3',-1,'O'),('C4',1,'O'),('C5',-1,['C','Cl'] if cl else 'CO')]: s.sub(f[c],d,e)
    o=s.sub(g['C1'],-1,'O'); s.b(o,f['C2'])
    say(['sucrose','sucralose'][cl],s.smi(),['C([C@@H]1[C@H]([C@@H]([C@H]([C@H](O1)O[C@]2([C@H]([C@@H]([C@H](O2)CO)O)O)CO)O)O)O)O','C([C@@H]1[C@@H]([C@@H]([C@H]([C@H](O1)O[C@]2([C@H]([C@@H]([C@H](O2)CCl)O)O)CCl)O)O)Cl)O'][cl])
# branch point: each ring with all three links as drawn; compared ring by ring with alpha-D-glucose, and the 1,6 trisaccharide with panose
def glc(s,x,y,c6=True):
    g=s.ring(V6,x,y); s.sub(g['C2'],-1,'O'); s.sub(g['C3'],1,'O'); g['C6']=s.sub(g['C5'],1,'C')
    if c6: s.sub(g['C6'],1,'O')
    return g
s=B(); A=glc(s,0,0); s.sub(A['C4'],-1,'O'); s.sub(A['C1'],-1,'O'); say('one unit = alpha-D-glucose',s.smi(),'C([C@@H]1[C@H]([C@@H]([C@H]([C@H](O1)O)O)O)O)O')
s=B(); p=glc(s,0,0); q=glc(s,190,0,False); r=glc(s,100,-188); s.sub(p['C4'],-1,'O'); s.sub(r['C4'],-1,'O'); s.sub(q['C1'],-1,'O'); o=s.sub(p['C1'],-1,'O'); s.b(o,q['C4']); o=s.sub(r['C1'],-1,'O'); s.b(o,q['C6'])
print('branch piece',D.CalcMolFormula(Chem.MolFromSmiles(s.smi())),s.smi()); print('problems',bad); sys.exit(bool(bad))
