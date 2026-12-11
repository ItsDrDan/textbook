"""Bank fixes from the 2026-12 final publication review. Exact-string replacements; aborts if any 'old' text is missing.
Run from the repo root: python3 audit/final-review-2026-12/patches/bank_patch_2026-12-10.py
Dependent copies NOT changed here: Final Boss (finalexam) 3B copies, ADAPT course 4605, questionbank exports."""
import json,glob,sys
E=[ # (id, field, index or None, old, new, finding)
('fb-3B-0969','q',None,'Fat cells attach a phosphate group to glycerol, as drawn, before building triacylglycerols.','Liver cells attach a phosphate group to glycerol, as drawn, so the glycerol released from fat can feed gluconeogenesis.','BANK-E-001 S1'),
('fb-3B-0969','w',None,'No hydrogen is removed, so NAD<sup>+</sup> and FAD are not involved.','No hydrogen is removed, so NAD<sup>+</sup> and FAD are not involved. (Fat cells lack this enzyme, glycerol kinase, so they make glycerol 3-phosphate from DHAP instead; see Section 15.2.)','BANK-E-001'),
('fb-3B-2020','c',0,'stimulating glycogen breakdown in liver and muscle','stimulating glycogen breakdown in the liver','BANK-E-002 S2'),
('fb-3B-2020','w',None,'Epinephrine triggers <b>glycogenolysis</b> (glycogen → glucose 1-phosphate) in liver and muscle.','Epinephrine triggers <b>glycogenolysis</b> (glycogen → glucose 1-phosphate). In the <b>liver</b>, glucose-6-phosphatase frees the glucose to enter the blood. Muscle also breaks down glycogen when epinephrine rises, but it has no glucose-6-phosphatase, so it burns that glucose itself and does not raise blood glucose.','BANK-E-002'),
('fb-3B-0835','h',None,'Cofactors can be metal ions or small organic molecules. Only the organic ones (coenzymes) come from vitamins.','In this course a cofactor is an inorganic metal ion and a coenzyme is a small organic molecule. Only coenzymes are made from vitamins.','BANK-D-001 S2'),
('fb-3B-0902','w',None,'numbering from the right puts the OH on C3 and the methyl on C2','numbering from the end nearer the branch puts the OH on C3 and the methyl on C2','BANK-B-001 S2'),
('fb-3B-0307','c',2,'Triacylglycerols','Sucrose','BANK-E-003 S2'),
('fb-3B-0307','x',2,'Triacylglycerols are digested mainly in the small intestine with bile salts and pancreatic lipase.','Sucrose is split by sucrase on the lining of the small intestine; the stomach plays no part.','BANK-E-003'),
('fb-3B-0307','w',None,'and fats and lactose are digested mainly in the small intestine','and sucrose and lactose are digested in the small intestine','BANK-E-003'),
('fb-3B-0161','q',None,'Glycogen breakdown releases glucose-6-phosphate, which cannot leave','Glycogen breakdown gives glucose 1-phosphate, which is converted to glucose 6-phosphate. Glucose 6-phosphate cannot leave','BANK-E-004'),
('fb-3B-0161','w',None,'Glycogenolysis gives glucose-6-phosphate, which is trapped inside the cell.','Glycogenolysis gives glucose 1-phosphate, which becomes glucose 6-phosphate, trapped inside the cell.','BANK-E-004'),
('fb-3B-0320','h',None,'Fatty acids are activated in the cytosol, but','Fatty acids are activated at the outer mitochondrial membrane, but','BANK-E-005'),
('fb-3B-0320','c',2,'Activating fatty acids by attaching them to CoA in the cytosol','Activating fatty acids by attaching them to CoA at the outer mitochondrial membrane','BANK-E-005'),
('fb-3B-0320','x',2,'Activation to fatty acyl CoA happens in the cytosol before carnitine is needed','Activation to fatty acyl CoA happens at the outer mitochondrial membrane before carnitine is needed','BANK-E-005'),
('fb-3B-2101','q',None,'are both oxidized completely. Compared','are both oxidized completely. In this course, each C=C that is already present skips one FAD step of β-oxidation. Compared','BANK-E-006'),
('fb-3B-0827','w',None,'trypsin is destroyed, not activated, by stomach acid.','trypsin works in the slightly basic small intestine and is nearly inactive at stomach pH.','BANK-D-002'),
('fb-3B-0462','w',None,'Human cells have no reverse transcriptase to copy it into DNA (retroviruses carry that), and DNA polymerase','The vaccine mRNA never enters the nucleus and is broken down within days, and DNA polymerase','BANK-D-003'),
('fb-3B-0462','x',3,'Human cells lack the enzyme that would turn RNA into DNA.','It is translated in the cytoplasm and then broken down.','BANK-D-003'),
('fb-3B-0891','w',None,'The steep fall above about 45 °C is','The steep fall just above the optimum (about 40 °C) is','BANK-D-004'),
('fb-3B-0826','w',None,'Adding substrate would only help at point a, where the curve is still rising steeply.','Adding substrate would help only where the curve is still rising (points a and b).','BANK-D-005'),
('fb-3B-0329','x',1,'This sequence pairs base-by-base with the coding strand, so it matches the template strand. The mRNA has the coding strand','These are the letters complementary to the coding strand, but that makes them template-like, not mRNA. The mRNA has the coding strand','BANK-D-006'),
('fb-3B-2109','c',1,'His body has made extra cholinesterase to protect itself','The worker\'s body has made extra cholinesterase to protect itself','BANK-D-008'),
('fb-3B-2109','c',2,'His blood is low in acetylcholine','The worker\'s blood is low in acetylcholine','BANK-D-008'),
('fb-3B-0228','w',None,'<b>bent, about 109°</b>, like water (about 109° here; about 105° in water).','<b>bent, about 109°</b> (the same four-group pattern as water, whose angle is squeezed to about 105°).','BANK-A-003'),
('fb-3B-0897','x',3,'The drawing has neither; Cl and O are the only non-carbon atoms besides N.','The drawing has neither: besides C, H and N, its only atoms are the O of the C=O and one Cl.','BANK-A-004'),
('fb-3B-0591','w',None,'which makes it an amide (much less basic).','which makes it an amide (amides are not basic).','BANK-B-005'),
('fb-3B-2278','w',None,'Acetic acid (ethanoic acid) has two: <b>HCOOH and CH<sub>3</sub>COOH</b>.','Acetic acid (ethanoic acid) has two: CH<sub>3</sub>COOH. In order: <b>HCOOH and CH<sub>3</sub>COOH</b>.','BANK-B-004'),
('fb-3B-2091','h',None,'M = methionine, A = alanine, C = cysteine.','Only some one-letter codes are the first letter of the name. Which amino acids do M, A and C stand for? Keep the same N→C order.','BANK-C-003'),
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
for f in changed:
    raw=open(f).read()
    s=json.dumps(files[f],ensure_ascii=False,separators=(',',':'))
    if json.loads(raw)!=json.loads(json.dumps(json.load(open(f)),ensure_ascii=False,separators=(',',':'))): sys.exit('roundtrip mismatch')
    open(f,'w').write(s+('\n' if raw.endswith('\n') else ''))
print(ok,'edits applied in',len(changed),'files')
