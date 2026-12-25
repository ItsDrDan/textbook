"""Batch GT: wording corrections found while the audio scripts were written."""
import json,hashlib,sys
SM=json.load(open('rest/secmap.json'));h=lambda s:hashlib.sha256(s.encode()).hexdigest()
E={
'1.2':[('dissolves only if it can hydrogen bond with water','small, polar molecules dissolve, best when they can hydrogen bond with water; nonpolar ones do not')],
'1.8':[('Two separate DNA molecules form a double-stranded helix in which the molecules are held together via hydrogen bonding.','Two DNA strands form a double helix in which the strands are held together by hydrogen bonding.')],
'2.2':[('and then the Greek numbers pent- through dec-','and then the number prefixes pent- through dec-')],
'2.4':[('For a hydrocarbon it also tells you','For an alkane it also tells you')],
'2.5':[('from 5 on the Greek-number prefixes take over','from 5 on the number prefixes take over')],
'2.6':[('The density of air is about 1.29 g/L.','The density of air is about 1.20 g/L.'),('propane (density 1.88 g/L)','propane (density 1.87 g/L)'),('heavier than air (density 1.29 g/L)','heavier than air (density 1.20 g/L)'),('Melting points follow the same size trend, and water solubility','Melting points also rise with size overall, but less regularly (see the table), and water solubility')],
'3.5':[('four-monomer-unit sections','three-monomer-unit sections')],
'3.8':[('It has an amino group (&ndash;NH<sub>2</sub>) on carbon 1 and an ester group straight across on carbon 4.','It has an ester group on carbon 1 and an amino group (&ndash;NH<sub>2</sub>) straight across on carbon 4.')],
'4.4':[('The toxicity the section describes for methanol and ethanol comes from the oxidation chemistry of Section 4.5, where the body\'s enzyme alcohol dehydrogenase treats every small 1&deg; alcohol the same way.','The toxicity the section describes for methanol comes from the oxidation chemistry of Section 4.5: the body\'s enzyme alcohol dehydrogenase oxidizes small 1&deg; alcohols the same way, and from methanol that makes formaldehyde and then formate. The immediate danger of too much ethanol is different: ethanol itself slows the brain and breathing.')],
'4.7':[('4-hexyl-1,3-dihydroxybenzene','4-hexyl-1,3-benzenediol'),('the common name for 1,3-dihydroxybenzene','the common name for 1,3-benzenediol')],
'4.10':[('and a bench test you will use in the lab.','and a bench test that tells the two apart.')],
'5.2':[('the carbonyl oxygen is a proton acceptor','the carbonyl oxygen is a hydrogen bond acceptor')],
'5.4':[('is also positive for reducing sugars (carbohydrates) that contain an aldehyde group, as shown','is also positive for reducing sugars: carbohydrates that contain an aldehyde group or, like fructose, change into one that does in the basic solution, as shown'),('test for aldehydes and reducing sugars that contain an aldehyde group.','test for aldehydes and reducing sugars.')],
'6.5':[('An acid and an ester with the same number of carbons are','An acid and an ester with the same molecular formula are')],
'6.8':[('Esterase enzymes splitting ester drugs in the body (aspirin, benzocaine); the &quot;vinegar smell&quot; of old aspirin','The &quot;vinegar smell&quot; of old aspirin; esterase enzymes split ester drugs in the body (aspirin, benzocaine) the same way, but at pH 7.4 without strong acid')],
'7.1':[('Quaternary means four bonds to N: that is','Quaternary means four carbon groups on N: that is')],
'7.3':[('<strong>Ammonium ions in oral care.</strong>','<strong>Positively charged nitrogen in oral care.</strong>')],
'8.6':[("about 5&ndash;8% of human milk, 4&ndash;6% of cow's milk","about 7% of human milk, 4.5&ndash;5% of cow's milk")],
'8.7':[('but will not be discussed further in this textbook','but this textbook returns to only one of them, heparin, in the nursing box below')],
'9.4':[('even though it contains no ester;','even though its fatty acid is held by an amide instead of an ester;')],
'9.5':[('Each micelle may contain thousands of lipid molecules.','A micelle may contain dozens to thousands of lipid molecules.')],
'9.6':[('does not occur in plants, but it is the most abundant','occurs in plants only in trace amounts, but it is the most abundant'),('(b) Sodium glycocholate is a bile salt synthesized from cholic acid and glycine.','(b) Sodium glycocholate is a bile salt synthesized from cholic acid and glycine. The amide in its side chain can be hydrolyzed, but the four-ring frame cannot, so it is still classed with the steroids as a non-hydrolyzable lipid.')],
'15.2':[('Name, in order, the five molecules or enzymes in','Name, in order, the six molecules or enzymes in')],
'15.4':[('begins in the digestive tract and completes in the cytosol of the cells.','takes place in the digestive tract. Stored fat is hydrolyzed later, inside the fat cells, when the body needs energy (Section 15.2).')],
'15.7':[('the aromatic amino acids (phenylalanine, tryptophan, and tyrosine). Trypsin','the aromatic amino acids (phenylalanine, tryptophan, and tyrosine) and leucine. Trypsin')],
'15.10':[('Only about 10% of our energy','Only about 10 to 15% of our energy')],
}
T={'2.6':('about 1.29 grams per liter','about 1.20 grams per liter'),'3.5':('four-monomer-unit sections','three-monomer-unit sections'),'5.4':('that contain an aldehyde group. Figure','that contain an aldehyde group or, like fructose, change into one that does. Figure'),'7.3':('Ammonium ions also work in oral care.','Positively charged nitrogen also works in oral care.'),'15.10':('Only about 10 percent of our energy','Only about 10 to 15 percent of our energy')}
O={};bad=0
for s,L in E.items():
    p=str(SM[s]);x=open(f'pub/pages/live/{p}.html',newline='',encoding='utf-8').read();n=x
    for a,b in L:
        if n.count(a)!=1: print('COUNT',s,n.count(a),a[:70]);bad=1
        n=n.replace(a,b)
    open(f'rest/BL/preview/{p}.html','w',newline='',encoding='utf-8').write(n);O[p]={'section':s,'before':h(x),'after':h(n)}
if not bad:
    json.dump({'batch':'GT','pages':O},open('rest/BL/batchGT.json','w'),indent=1)
    for s,(a,b) in T.items():
        f=f'voice/book/{s}.txt';t=open(f).read()
        if b in t: continue
        assert t.count(a)==1,s; open(f,'w').write(t.replace(a,b))
print(len(O),'pages',sum(map(len,E.values())),'edits')
