"""Draft fixes for the question copies (Final Boss, four games). Writes JSON fix files here; changes no other repo.
Run: python3 build.py   (needs match.json, made by the similarity match on 2026-12-25)"""
import json, re, copy
from compare import *
M = json.load(open('match.json')); mm = {int(n): b for n, b in M['exact'].items()}
mm.update({int(n): b for n, (b, r) in M['fuzzy'].items() if r > .75}); inv = {b: n for n, b in mm.items()}
B = lambda i: 'fb-3B-' + i
get = lambda q, f: q.get(f) if '[' not in f else (q.get(f[0]) or [None] * 4)[int(f[2])]
def put(q, f, v):
    if '[' in f: q[f[0]][int(f[2])] = v
    else: q[f] = v
# ---- 1. small fixes to the book's own bank (wording taken from Final Boss where it was better) ----
TARGET = copy.deepcopy(NEW); book = []
def bfix(i, f, new, why):
    b = B(i); old = get(TARGET[b], f); assert old and old != new, (i, f); put(TARGET[b], f, new); book.append(dict(id=b, field=f, old=old, new=new, why=why))
fb = lambda i, f: get(FB[inv[B(i)]], f)
SH = 'The choices are shuffled, so "first", "second" or "last" can point at the wrong one.'
bfix('0269', 'w', fb('0269', 'w'), SH); bfix('0551', 'w', fb('0551', 'w'), SH); bfix('0858', 'w', fb('0858', 'w'), SH)
bfix('0898', 'w', fb('0898', 'w'), SH); bfix('0917', 'w', fb('0917', 'w'), SH)
bfix('0922', 'w', NEW[B('0922')]['w'].replace('Only the first structure has', 'Only one structure has'), SH)
bfix('1004', 'w', NEW[B('1004')]['w'].replace('The two later steps listed in the second choice make ATP.', 'The steps 1,3-bisphosphoglycerate &rarr; 3-phosphoglycerate and phosphoenolpyruvate &rarr; pyruvate come later, and they make ATP.'), SH)
bfix('0570', 'x[1]', NEW[B('0570')]['x'][1].replace('from the right end', 'from the left end'), 'In the drawing, the branch is on the left. The main explanation already says left.')
bfix('0107', 'x[2]', fb('0107', 'x[2]'), 'Takes out "or vice versa". Leaving out the linoleic acids does not give 4.')
bfix('0329', 'x[1]', fb('0329', 'x[1]'), 'Says what is wrong: the ends are not reversed. "Template-like" was not a clear reason.')
bfix('0467', 'w', fb('0467', 'w'), 'Only 38 comes from the older values alone. 36 also counts each glycolysis NADH as 2 ATP.')
bfix('0467', 'x[2]', fb('0467', 'x[2]'), 'Same point as the explanation.')
bfix('0821', 'x[1]', fb('0821', 'x[1]'), 'Cis and trans isomers are diastereomers with no chiral carbon, so the rule needs "for a molecule like this".')
def walk(o): return re.sub(r'\b(g|kJ) mol<sup>−1</sup>', r'\1/mol', o) if isinstance(o, str) else [walk(x) for x in o] if isinstance(o, list) else {k: walk(v) for k, v in o.items()} if isinstance(o, dict) else o
for b, q in TARGET.items():
    for f in ['q', 'c[0]', 'c[1]', 'c[2]', 'c[3]', 'h', 'w', 'x[1]', 'x[2]', 'x[3]', 'f']:
        if get(q, f) is not None and walk(get(q, f)) != get(q, f): bfix(b[-4:], f, walk(get(q, f)), 'The rest of the book writes g/mol and kJ/mol.')
json.dump(book, open('book_bank_fixes.json', 'w'), indent=1, ensure_ascii=False)
# ---- 2. Final Boss ----
KEEP = '''0024h 0041w 0058x[3] 0059h 0114x[1] 0155x[3] 0232h 0286h 0324w 0368w 0375x[2] 0383w 0383x[1] 0411h 0468h 0478h 0478x[1] 0478x[2] 0479w 0479x[2]
0488w 0488x[3] 0745x[1] 0746x[1] 0747x[1] 0749x[1] 0869h 0900x[3] 0980x[1] 2125w 2241x[1] 0495q 0516w 0517w 0521w 0687w 0708h 0709h 0710h 0710q 0714h 0750h 0853q
0853x[3] 0881q 2123c[0] 2111c[0]'''.split()
DRIFT = {'0147q', '0151w', '0227w', '0227x[2]', '0599q', '0629h'}
WHY2 = {'0629h': 'The book does not use "ion–dipole".', '0147q': 'In this course a polypeptide has 21 to 40 amino acids; 50 is a protein.', '0151w': 'The book does not use "hydride ion".',
        '0227w': 'Matches the book: moderately soluble.', '0227x[2]': 'Matches the book: moderately soluble.', '0599q': 'Matches the book: moderately soluble.'}
fl = lambda o: (int(o) if isinstance(o, float) and o == int(o) else [fl(x) for x in o] if isinstance(o, list) else {k: fl(v) for k, v in o.items()} if isinstance(o, dict) else o)
nz = lambda o: json.dumps(fl(json.loads(json.dumps(o))), sort_keys=True).replace('-0.0', '0')
def same(f, a, b):
    if f in ('s', 'cs', 'f'): return nz(a) == nz(b)
    g = lambda s: re.sub(r"§[A-D]'?s?|Structure [A-D]", '§', norm(s)) if s else ''
    return g(a) == g(b)
F = ['q', 'c[0]', 'c[1]', 'c[2]', 'c[3]', 'h', 'w', 'x[1]', 'x[2]', 'x[3]', 's', 'cs', 'f']
fixes, kept = [], []
def boss(n, f, new, why): fixes.append(dict(id=f'3B-{n}', book=mm.get(n), field=f, old=get(FB[n], f), new=new, why=why))
for n, b in sorted(mm.items()):
    q, o, t = FB[n], OLD[b], TARGET[b]; k = b[-4:]
    for f in F:
        a, z, y = get(o, f), get(t, f), get(q, f)
        if same(f, y, z): continue
        if k + f in DRIFT: boss(n, f, z, WHY2[k + f]); continue
        if same(f, a, z): continue                      # older difference, written for the game on purpose
        if k + f in KEEP: kept.append(k + f); continue
        boss(n, f, z, 'book')
assert set(kept) == set(KEEP), set(KEEP) ^ set(kept)
fixes = [x for x in fixes if not (x['book'][-4:] in ('0871', '0873', '0922') and x['field'] in 'qw')]
def sub(i, f, a, c, why): 
    n = inv[B(i)]; s = get(FB[n], f); assert s.count(a) == 1, (i, f, s); boss(n, f, s.replace(a, c), why)
sub('0871', 'q', '2.8', '3.0', 'Aspartic acid pI is 3.0 everywhere in the book.')
sub('0873', 'w', 'the sigmoid shape means', 'the S shape of the curve means', 'The book says "S shape".')
sub('0922', 'w', 'a sulfide (thioether)', 'a thioether', 'The book uses one word, thioether.')
SHORT = 'Matches the book, shortened to the game\'s 30-word limit for hints.'
for x in fixes:
    if (x['id'], x['field']) == ('3B-884', 'h'): x.update(new='What is the C=O carbon bonded to? Is each other O bonded to an H or to two carbons, and is it on the ring? Look for multiple bonds too.', why=SHORT)
    if (x['id'], x['field']) == ('3B-890', 'h'): x.update(new='Number the longest chain with the OH carbon from the end nearer the OH. If the OH gets the same number from both ends, give the branch the lower number.', why=SHORT)
s = FB[1122]; w = "pH 7.4 is far less acidic than acetic acid's pK<sub>a</sub> (about 4.8), so nearly all of it is present"; assert w in s['w']
NOPKA = 'CHEM 3B does not use pKa.'
boss(1122, 'w', s['w'].replace(w, "at the body's pH of 7.4 a carboxylic acid loses its H<sup>+</sup>, so nearly all of it is present"), NOPKA)
boss(1122, 'x[2]', "Statement II is false. At the body's pH of 7.4, a carboxylic acid loses its H<sup>+</sup>, so nearly all of it is ionized as acetate.", NOPKA)
def own(n, f, new, why): assert get(FB[n], f) and n not in mm, (n, f); boss(n, f, new, why)
own(1141, 'h', 'Which class of compound reacts with NaHCO<sub>3</sub>? Which class reacts with NaOH but not with NaHCO<sub>3</sub>? Which reacts with neither?', NOPKA)
own(1141, 'w', 'Carboxylic acids are the strongest acids of the three: they react even with the weak base NaHCO<sub>3</sub>. Phenols are weaker and need NaOH. Alcohols are barely acidic and react with neither: <b>acetic acid > phenol > ethanol</b>.', NOPKA)
own(1141, 'x[3]', 'This order is upside down. Alcohols are the weakest acids of the three, and carboxylic acids are the strongest.', NOPKA)
own(1142, 'w', FB[1142]['w'].replace(' (pK<sub>a</sub> about 10)', '').replace(' (pK<sub>a</sub> about 16–18)', ''), NOPKA)
SP = 'CHEM 3B counts electron groups and does not use sp², sp³ or sp.'
own(1143, 'x[1]', 'An alcohol has its –OH on a carbon with four single bonds. Here the –OH carbon is part of the aromatic ring.', SP)
own(1157, 'q', FB[1157]['q'].replace('All six carbons are sp<sup>2</sup> and the ring is flat', 'Each carbon is bonded to three atoms, and the ring is flat'), SP)
own(1157, 'x[1]', FB[1157]['x'][1].replace('yet every ring carbon is sp<sup>2</sup>', 'yet every ring carbon is bonded to three atoms and the ring is flat'), SP)
own(1157, 'x[3]', 'Statement I is also true: each ring carbon is bonded to two carbons and one H, and the ring is flat.', SP)
own(1162, 'h', 'Benzene is a flat regular hexagon, and each carbon has three groups around it.', SP)
own(1162, 'w', 'A flat regular hexagon has interior angles of <b>120°</b>, the angle for a carbon with three groups around it.', SP)
own(1162, 'x[1]', '109.5° is the tetrahedral angle for a carbon with four groups, as in cyclohexane, which is not flat.', SP)
own(1162, 'x[2]', '180° is the angle of a straight line, as at the triple bond of an alkyne.', SP)
own(1216, 'x[1]', 'Tetrahedral needs four electron groups, as in a carbon with four single bonds.', SP)
if __name__ == '__main__': print('book', len(book), 'boss', len(fixes), 'fields on', len({x['id'] for x in fixes}), 'kept', len(kept))
