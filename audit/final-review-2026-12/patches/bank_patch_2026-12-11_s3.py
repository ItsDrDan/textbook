"""Bank fixes from the 2026-12 final publication review. Exact-string replacements; aborts if any 'old' text is missing.
Run from the repo root: python3 audit/final-review-2026-12/patches/bank_patch_2026-12-11_s3.py
Dependent copies NOT changed here: Final Boss (finalexam) 3B copies, ADAPT course 4605, questionbank exports."""
import json,glob,sys
E=[ # (id, field, index or None, old, new, finding)
('fb-3B-0659','w',None,'Vinylcyclohexane puts Cl on the side chain: 1-chloro-1-cyclohexylethane.','Vinylcyclohexane puts Cl on the side chain by Markovnikov\'s rule, giving (1-chloroethyl)cyclohexane.','BANK-A-001'),
('fb-3B-0960','w',None,'and DNA stays in the nucleus while mRNA travels','and DNA stays mainly in the nucleus while mRNA travels','BANK-D-007'),
('fb-3B-0960','x',3,'Row IV is correct: DNA stays in the nucleus,','Row IV is correct: DNA stays mainly in the nucleus,','BANK-D-007'),
('fb-3B-0227','w',None,'only moderately soluble (about 8 g per 100 mL)','only moderately soluble (about 7 to 8 g per 100 mL)','BANK-A-002'),
('fb-3B-0661','w',None,'<b>1-bromo-1-phenylethane</b>','<b>(1-bromoethyl)benzene</b>','BANK-A-006'),
('fb-3B-2003','w',None,'Small acids (up to about 4 carbons) mix with water;','Acids with up to four carbons mix completely with water, and the course treats acids with about five carbons or fewer as soluble;','BANK-B-003'),
('fb-3B-0855','w',None,'is the end of a long hydrocarbon tail','is the end of a hydrocarbon tail','BANK-C-006'),
('fb-3B-0354','h',None,'Hydrogen wants to make the most friends: H goes','The rich get richer: H goes','BANK-A-005'),
('fb-3B-0652','w',None,'Even one chiral carbon is enough to give two mirror-image forms.','Even one chiral carbon is enough to give two mirror-image forms. (In the body the two forms interconvert, so even the pure "safe" form is not safe.)','BANK-B-006'),
('fb-3B-2274','c',0,'so thiol molecules cannot hydrogen bond with each other.','so thiol molecules form almost no hydrogen bonds with each other.','BANK-B-007'),
('fb-3B-2274','w',None,'so <b>thiols cannot hydrogen bond</b>,','so <b>thiols form almost no hydrogen bonds</b>,','BANK-B-007'),
('fb-3B-2295','q',None,'A cow gets glucose from the cellulose in grass, but a person cannot.','A cow gets food energy from the cellulose in grass, but a person cannot.','BANK-C-004'),
('fb-3B-2295','w',None,'which hydrolyzes cellulose to glucose; humans have no such help,','which hydrolyzes cellulose to glucose that the microbes then use, and the cow lives on their products; humans have no such help,','BANK-C-004'),
('fb-3B-0445','c',2,'the folded three-dimensional shape','quaternary structure (if the subunits are joined by disulfides)','BANK-C-005'),
('fb-3B-0445','x',2,'The folded 3-D shape depends partly on disulfide bonds, so breaking them changes it.','Disulfides between separate chains help hold quaternary structure, so cutting them can change it. Look for the level held only by peptide bonds.','BANK-C-005'),
]
files={}
for f in glob.glob('bank/*.json'): files[f]=json.load(open(f))
idx={it['id']:(f,it) for f,L in files.items() for it in L}
changed=set(); ok=0
for iid,fld,i,old,new,fid in E:
    f,it=idx[iid]
    cur=it[fld] if i is None else it[fld][i]
    if old not in cur: sys.exit(f'ABORT {fid} {iid}.{fld}[{i}] old text not found')
    if cur.count(old)!=1: sys.exit(f'ABORT {fid} not unique')
    v=cur.replace(old,new)
    if i is None: it[fld]=v
    else: it[fld][i]=v
    changed.add(f); ok+=1
# Non-string fields: table cell (0960) and arrow labels (0681/0682/0692)
f,it=idx['fb-3B-0960']
row=it['f'][0]['rows'][3]
if row!=['IV. Location','nucleus','nucleus, cytoplasm']: sys.exit('ABORT 0960 row')
row[1]='mainly the nucleus'; changed.add(f); ok+=1
for iid in ('fb-3B-0681','fb-3B-0682','fb-3B-0692'):
    f,it=idx[iid]; arr=[c for c in it['s'] if isinstance(c,dict) and 'arrow' in c]
    if len(arr)!=1 or arr[0]['arrow']!='H<sub>2</sub>, Ni': sys.exit('ABORT arrow '+iid)
    arr[0]['arrow']='[H]'; changed.add(f); ok+=1
for f in changed:
    raw=open(f).read()
    s=json.dumps(files[f],ensure_ascii=False,separators=(',',':'))
    if json.loads(raw)!=json.loads(json.dumps(json.load(open(f)),ensure_ascii=False,separators=(',',':'))): sys.exit('roundtrip mismatch')
    open(f,'w').write(s+('\n' if raw.endswith('\n') else ''))
print(ok,'edits applied in',len(changed),'files')
