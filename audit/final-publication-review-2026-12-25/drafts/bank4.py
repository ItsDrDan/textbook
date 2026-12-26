from b4 import *
from bank_lib import bk, finish_bank, WHERE, LOG
B = lambda s: ' '.join('bank-' + x for x in s.split()); q3 = lambda i: 'fb-3B-' + i
def b(i, ids, why, **ch):
    bk(4, q3(i), why, **ch); mark(ids and B(ids), 'drafted') if ids else None
def rp(*prs):
    """Replace in a string or, for a list, in the one entry that has the text."""
    def f(v):
        s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
        for a, c in prs: assert a in s, a; s = s.replace(a, c)
        return s if isinstance(v, str) else json.loads(s)
    return f
def at(i, new): return lambda v: v[:i] + [new] + v[i + 1:]
done(B('aromatic-1-F001 chirality-1-F001 chirality-1-F003 chirality-1-F004 chirality-1-F005 enzymes-1-F002 enzymes-1-F011 hydrocarbons-1-F001 hydrocarbons-1-F002 lipids-1-F014 metabolism-1-F003 metabolism-1-F010 proteins-1-F006 proteins-1-F019 proteins-1-F020 structure-1-F010 properties-1-F003'), 'Fixed in batch GV. The live question was checked again on December 25.')
hold(B('proteins-1-F023'), 'No change proposed. The marked answer is the best of the four at this level.')
# ---- structure, wording and hints
asp = json.loads(json.dumps(WHERE[q3('0581')][1]['s']))
b('0077', 'acids_esters-1-F006', 'The question now shows the structure, and two choices have an acid, so the name alone does not give the answer.', q='Aspirin (acetylsalicylic acid) is shown. Which two functional groups does it contain?', c=at(1, 'a carboxylic acid and a ketone'), s=asp, h='Find each C=O. What else is bonded to that carbon: an O–H, or an O bonded to carbon?', x=at(1, 'In a ketone the C=O carbon is bonded to two carbons. In aspirin the second C=O carbon is bonded to an O that leads to the ring.'))
b('0775', 'acids_esters-1-F001', 'Moves to 6.10, which now has one sentence on resonance.', sec='6.10')
b('0521', 'acids_esters-1-F009', 'The question no longer names one of the products.', q=rp(('One product, sodium benzoate, is used', 'One product is used')))
b('2006', 'acids_esters-1-F015', 'Moves to 6.10, where Chapter 6 compares acid strength.', sec='6.10')
b('2008', 'acids_esters-1-F020', 'The question no longer says that the product is an acid.', q=rp(('Which carboxylic acid forms?', 'What is the final organic product?')), c=rp(('butanal only', 'butanal')), x=rp(('it does not stop there. The question asks for a carboxylic acid.', 'it does not stop there. The aldehyde is oxidized further.')))
b('0534', 'acids_esters-1-F021', 'We could not confirm the nail polish use.', q=rp(('used in some nail-polish removers', 'used in printing inks and coatings')))
b('0041', 'alcohols-1-F006', 'Matches 4.7 and 4.10. The acidity is not what kills the bacteria.', w=rp(('This mild acidity is part of why phenols act as antiseptics.', 'Phenols are also antiseptics: they pass into bacterial cells and denature proteins.')))
b('0250', 'alcohols-1-F011', 'One name for this class in all the questions: thioether, as in 4.9.', w=rp(('(a sulfide)', '(a thioether)')), x=rp(('this is a sulfide,', 'this is a thioether,')))
for i, k, prs in (('0039', 'x', [('A sulfide has', 'A thioether has')]), ('0251', 'x', [('it is a sulfide.', 'it is a thioether.')]), ('0511', 'w', [('The sulfide has', 'The thioether has')]), ('0511', 'x', [('This sulfide has', 'This thioether has')]), ('0679', 'w', [('The sulfide has', 'The thioether has')]), ('0922', 'w', [('a sulfide (thioether)', 'a thioether')]), ('0922', 'x', [('this is a sulfide.', 'this is a thioether.')]), ('0924', 'w', [('A sulfide (C–S–C', 'A thioether (C–S–C')]), ('0924', 'x', [('This is a sulfide with', 'This is a thioether with')])): bk(4, q3(i), 'Thioether, as in 4.9.', **{k: rp(*prs)})
b('2079', 'amines-1-F024', 'The formula gave the answer away.', q=rp(('Which functional group do all four contain, which is protonated (–NH<sub>3</sub><sup>+</sup>) at body pH?', 'All four contain the same functional group, which carries a + charge at body pH. Which group is it?')))
b('0643', 'aromatic-1-F013', 'The unit was never explained. The numbers now appear only with the answer, where the unit is named.', w=rp(('(about 2.5 D)', '(about 2.5 D; D is the debye, the unit of dipole moment)')), x=rp((' (about 1.7 D). Is there', '. Is there'), ('cancel completely: 0 D, nonpolar.', 'cancel completely, so it is nonpolar.'), ("Chlorobenzene's single C–Cl dipole gives about 1.7 D.", 'Chlorobenzene has only one C–Cl dipole.')))
b('0644', 'aromatic-1-F014', 'Same change.', w=rp(('about 2.5 D)', 'about 2.5 D; D is the debye, the unit of dipole moment)')), x=rp(('cancel to 0 D.', 'cancel completely.'), ('cancel completely (0 D)', 'cancel completely')))
for i, f in (('0715', 'F025'), ('0716', 'F026'), ('0718', 'F027'), ('0719', 'F028')): b(i, 'aromatic-1-' + f, 'Moves to 3.7, where the reaction is taught.', sec='3.7')
b('0185', 'carbs-1-F015', 'Describes the glucose level, not the person.', q=rp(('In poorly controlled diabetes, excess glucose', 'When blood glucose stays high in diabetes, excess glucose')))
b('0880', 'enzymes-1-F013', 'Matches 11.4: the active site “no longer works well.”', w=rp(('substrate cannot bind to the warped site at any concentration, so', 'the warped site does not work well however much substrate is present, so')), x=rp(('Substrate cannot bind a warped active site, so it cannot force the site back into shape.', 'Extra substrate cannot force a warped active site back into shape.')))
bk(4, q3('0875'), 'Same wording.', w=rp(('has become warped so the substrate can no longer fit:', 'has become warped, so it no longer works well:')))
bk(4, q3('0884'), 'Same wording.', q=rp(("changes the enzyme's shape so that the substrate no longer fits, slowing", "changes the enzyme's shape so that the active site no longer works well, slowing")), w=rp(('warped so the substrate cannot bind:', 'warped so it no longer works well:')))
b('0189', 'lipids-1-F027', 'The book never uses “secondary active transport.”', c=at(3, 'osmosis'), x=at(3, 'Osmosis is the movement of water across a membrane. Here glucose is what moves.'))
b('0269', 'lipids-1-F029', 'The old hint gave the answer.', h='Prostaglandins are made from arachidonic acid. What kind of molecule is arachidonic acid?')
b('0309', 'metabolism-1-F004', 'Ketone bodies are taught in 15.5.', sec='15.5')
b('2047', 'metabolism-3-F009', 'Ketone bodies are taught in 15.5.', sec='15.5')
b('0480', 'metabolism-2-F011', 'More space between the steps. A box covered part of “H₂O.”', f=lambda f: [dict(f[0], step=50)] + f[1:])
for i in ('0312', '0481', '0482'): bk(4, q3(i), 'Same drawing.', f=lambda f: [dict(x, step=50) if x.get('step') == 44 else x for x in f])
b('1003', 'metabolism-2-F018', 'Isomerization in glycolysis is taught in 13.5.', sec='13.5')
b('2012', 'metabolism-2-F020', '“Transfers” pointed to the answer, “transferase.”', q=rp(('Hexokinase transfers a phosphate group from ATP to glucose.', 'Hexokinase uses ATP to put a phosphate group on glucose.')))
b('2102', 'metabolism-3-F006', 'The old question answered two others in the same set.', q='Which molecule carries a fatty acyl group across the inner mitochondrial membrane so that it can be oxidized?')
b('2054', 'metabolism-3-F008', 'The old question answered another one in the same set.', q=rp(('Urea is made in the liver and removed from the blood by the kidneys. ', '')))
b('0558', 'structure-1-F012', 'Matches 1.5, which says close to 109.5° for ethers.', w=rp(('(bent; the real value is a bit larger)', '(bent)')))
b('0232', 'properties-1-F004', 'Weak acids and bases get the two-way arrow, as in the book. HCl keeps the one-way arrow.', c=lambda c: [x if x.startswith('HCl') else x.replace(' → ', ' ⇌ ') for x in c])
b('0630', 'properties-1-F009', 'Plant and most bacterial membranes do not have cholesterol.', q=rp(('is found in every cell membrane', 'is found in the membranes of your cells')))
b('0411', 'properties-1-F010', 'The old hint gave the answer.', h='Dipole–dipole forces and hydrogen bonds both need polar bonds. Which molecule has none?')
b('0609', 'properties-1-F011', 'The old hint gave the answer.', h='Water can donate its H to a lone pair on O or N. What does a molecule need in order to accept it?')
b('0905', 'properties-1-F012', 'Uses HCl, the strong acid the book names. HF and HBr are not in the book.', c=['HCl', 'CH<sub>3</sub>CH<sub>2</sub>COOH', 'C<sub>6</sub>H<sub>5</sub>OH', 'C<sub>6</sub>H<sub>5</sub>COOH'], w='<b>HCl</b> ionizes essentially 100% in water, so it is a strong acid. Propanoic acid and benzoic acid are carboxylic acids, and phenol is even weaker. All three ionize only slightly, so they are weak acids.', h='Strong acids ionize completely. Carboxylic acids and phenols do not.', x=at(2, 'C<sub>6</sub>H<sub>5</sub>OH is phenol. Phenols are weak acids, even weaker than carboxylic acids.'))
b('0873', 'proteins-1-F007', 'A plain word for the shape.', w=rp(('the sigmoid shape means', 'the S shape of the curve means')))
for i in ('0745', '0746', '0747', '0748', '0749'): b(i, 'proteins-1-F010', 'The names used in 10.1.', c=lambda c: [dict([('Polar acidic', 'Acidic'), ('Polar basic', 'Basic')]).get(x, x) for x in c])
b('2111', 'proteins-1-F022', 'The marked answer was twice as long as the others.', c=at(0, 'Hot enzymes keep unfolding and clumping, and many cannot refold'))
# ---- one unit style in the whole bank
U = re.compile(r'(?:⁻¹)'); n = 0
def units(v):
    s = json.dumps(v, ensure_ascii=False); t = re.sub(r'(g|kcal|kJ|μmol|mol|M) (mol|g|L|min|s)⁻¹', r'\1/\2', s); return json.loads(t)
for k, (f, q) in list(WHERE.items()):
    if k.startswith('fb-3B') and '⁻¹' in json.dumps(q, ensure_ascii=False):
        ch = {a: units(v) for a, v in q.items() if units(v) != v}; assert ch, k
        bk(4, k, 'Units with a slash (g/mol, kcal/g), as in the book.', **ch); n += 1
        r = re.findall(r'.{12}⁻¹', json.dumps(WHERE[k][1], ensure_ascii=False)); print(k, 'still', r[:3]) if r else None
print('unit questions', n); mark(B('structure-1-F011 metabolism-3-F015'), 'drafted')
# ---- spoken label for rings drawn without numbers
j = open(ROOT + '/js/fbx.js', encoding='utf-8').read()
def js(a, c): global j; assert j.count(a) == 1, (j.count(a), a); j = j.replace(a, c)
js("const fbA11yRingSize = n =>", "const FB_A11Y_ORD = ['first', 'second', 'third', 'fourth', 'fifth', 'sixth'];\nconst fbA11yHides = r => !r.nums && Object.keys(r.tags || {}).length > 0; /* labeled carbons drawn without numbers: say the ring order, not C1, so the spoken label gives no more than the picture */\nconst fbA11yC = (r, R, i) => fbA11yHides(r) ? FB_A11Y_ORD[i] + ' carbon' : 'C' + R.nums[i];\nconst fbA11yRingSize = n =>")
js("return fbA11yRingSize(R.size) + ': ' +", "return fbA11yRingSize(R.size) + (fbA11yHides(r) ? ', going clockwise from the ring O: ' : ': ') +")
js("return 'C' + R.nums[i] + ' bond to the bridging O '", "return fbA11yC(r, R, i) + ' bond to the bridging O '")
js("return fbA11yPair('C' + R.nums[i], x[0], x[1]);", "return fbA11yPair(fbA11yC(r, R, i), x[0], x[1]);")
js("k === 'O' ? 'the ring O' : 'C' + R.nums[+k]}", "k === 'O' ? 'the ring O' : (fbA11yHides(r) ? 'the ' : '') + fbA11yC(r, R, +k)}")
js("nL = fbA11yRingSubs(L).nums, nR = fbA11yRingSubs(Rr).nums;", "nL = i => (fbA11yHides(L) ? 'the ' : '') + fbA11yC(L, fbA11yRingSubs(L), i), nR = i => (fbA11yHides(Rr) ? 'the ' : '') + fbA11yC(Rr, fbA11yRingSubs(Rr), i);")
js("joins C${nL[lk.from[0]]} of", "joins ${nL(lk.from[0])} of"); js("to C${nR[lk.to[0]]} of", "to ${nR(lk.to[0])} of")
FILES = {'js/fbx.js': j}; mark(B('carbs-1-F005'), 'drafted')
lib.EDITS.append(dict(batch=4, page='597137', id='bank-carbs-1-F005', title='Try It widget (js/fbx.js): rings with lettered carbons', old='<p>Spoken label: “label a is on C1; label b is on C2.”</p>', new='<p>Spoken label: “going clockwise from the ring O … label a is on the first carbon; label b is on the second carbon.”</p>', count=1, why='The picture hides the carbon numbers, but the screen reader read them out, which gave the answer. The two space games and the CHEM 3A book have copies of this file, and those are updated when you publish.', kind='row', teach=False))
# ---- page edits that go with the questions
o = 'the negative charge is shared by two oxygen atoms instead of sitting on one.'
lib.ed('597118', 'bank-acids_esters-1-F001', o, o + ' You can draw the C=O to either oxygen. The two drawings are called resonance structures, and the real ion is a blend of both.', 'New idea. Two Try It questions ask about resonance, and Chapter 6 never explained it.', teach=True)
lib.ed('597172', 'bank-carbs-1-F015', 'in patients with poorly controlled diabetes', 'in patients with diabetes whose blood glucose stays high', 'Same wording as the question.')
lib.ed('597211', 'bank-carbs-1-F015', 'In poorly controlled diabetes, too little insulin leaves', 'In diabetes, too little insulin can leave', 'Same reason.')
lib.ed('597150', 'bank-properties-1-F009', 'Cholesterol is part of every cell membrane and', 'Cholesterol is part of the membranes of your cells and', 'Matches the question.', n=2)
s = src('597209'); drop = lambda t: t.replace('fb-3B-0309,', '').replace('fb-3B-2047,', '')
old = sorted({m for m in re.findall(r'ids=[^&"]*', s) if '0309' in m}); assert len(old) == 1; left = [WHERE[i][1] for i in drop(old[0])[4:].split(',')]; print('ketone questions left in 15.4:', [q['id'] for q in left if 'etone bod' in q['q'] + str(q['c'][0])])
k = s.count(old[0]); lib.ed('597209', 'bank-metabolism-1-F004, bank-metabolism-3-F009', old[0], drop(old[0]), 'Takes the two ketone body questions out of the 15.4 practice. They stay in 15.5.', n=k, kind='link')
tf = open(ROOT + '/t/597209a.html', encoding='utf-8').read(); assert old[0] in tf; TF = {'597209a.html': tf.replace(old[0], drop(old[0]))}
if __name__ == '__main__': finish_bank(4); print(len([i for i in OUT if i.startswith('bank-')]), len(LOG))
