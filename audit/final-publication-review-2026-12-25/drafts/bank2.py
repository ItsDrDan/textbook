import bank1
from bank_lib import *
def at(i, v): return lambda L: [v if k == i else x for k, x in enumerate(L)]
def cut(w, a, b):
    assert w.count(a) == 1, (a, w); return w.replace(a, b)
bk(2, 'fb-3B-0789', 'Enantiomers and diastereomers are taught in 5.5, so the question moves there.', sec='5.5')
bk(2, 'fb-3B-0159', 'Ketone body names are taught in 15.5.', sec='15.5')
bk(2, 'fb-3B-0179', 'Ketoacidosis is taught in 15.5.', sec='15.5')
bk(2, 'fb-3B-0456', 'The book does not teach "apoenzyme". The question now asks for "cofactor", as in 11.5.',
   q='Carbonic anhydrase is active only when a Zn<sup>2+</sup> ion is bound in its active site. What is the Zn<sup>2+</sup> ion called?', c=['a cofactor', 'a coenzyme', 'a substrate', 'a zymogen'],
   h='In this course, the name of a helper depends on whether it is a metal ion or an organic molecule.', w='In this course, an inorganic helper such as the metal ion Zn<sup>2+</sup> is a <b>cofactor</b>. A coenzyme is an organic helper, often made from a vitamin.',
   x=[None, 'A coenzyme is an organic helper molecule, often made from a vitamin. Zn<sup>2+</sup> is a metal ion.', 'The substrate is the molecule the enzyme acts on. Zn<sup>2+</sup> stays in the active site and helps.', 'A zymogen is an inactive form of an enzyme that is cut to make it active. It is a protein, not a metal ion.'])
bk(2, 'fb-3B-0872', 'The book does not teach the name "Bohr effect". The graph question stays.', w=lambda w: cut(w, ' (the Bohr effect)', ''))
bk(2, 'fb-3B-0433', 'Chylomicrons and VLDL are taught in 15.1. The new wrong choices come from Chapter 9.', q=lambda q: cut(q, 'Which lipoprotein carries', 'Which of these carries'), c=['LDL', 'HDL', 'bile salts', 'lecithin'],
   x=lambda x: [None, x[1], 'Bile salts are made from cholesterol, but they work in the small intestine, where they help digest fats.', 'Lecithin is a phospholipid found in cell membranes. It is one molecule, not a particle that carries cholesterol.'])
for q, u, old, new, cyc, clause in (('0177', '', '129', '96', 7, '129 uses the older values of 3 ATP per NADH and 2 per FADH<sub>2</sub>.'), ('0303', ' ATP', '140', '124', 9, None),
                                   ('0317', ' ATP', '197', '152', 11, '197 uses the older values of 3 ATP per NADH and 2 per FADH<sub>2</sub>.'), ('0465', '', '114', '54', 4, '114 uses 10 acetyl CoA (one per carbon instead of one per two carbons).')):
    nc = f'{new} counts one acetyl CoA per cycle ({cyc} instead of {cyc + 1}).'
    bk(2, 'fb-3B-' + q, 'The right answer was always the smallest number. One wrong choice is now smaller, from a real mistake.', c=at(3, new + u),
       w=(lambda w, a=clause, b=nc: cut(w, a, b)) if clause else (lambda w, b=nc: w[:-1] + '; ' + b), x=at(3, f'{new} counts one acetyl CoA per cycle. The last cycle gives two acetyl CoA, so there is one more acetyl CoA than cycles.'))
for q, old, new, n in (('0582', '80', '163.17', 9), ('0584', '88', '174.24', 11), ('0586', '48', '102.09', 4), ('0588', '128', '246.35', 15)):
    bk(2, 'fb-3B-' + q, 'The right answer was always the largest number. One wrong choice is now larger.', c=at(3, new + ' g mol⁻¹'),
       w=lambda w, o=old, v=new, k=n: cut(w, o + ' g mol⁻¹ adds atomic numbers instead of atomic masses.', f'{v} g mol⁻¹ counts one carbon too many ({k} instead of {k - 1}).'),
       x=at(3, 'That total has one carbon too many. Count each corner and each line end once, and do not count the O or N atoms as carbons.'))
if __name__ == '__main__': finish_bank(2)
