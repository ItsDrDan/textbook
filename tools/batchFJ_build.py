"""Batch FJ: Chapters 4-6 examples show their structures; each solution opens with a Solution button.
python3 build.py <textbook clone> <work folder with figs.json>   writes preview/ and batchFJ_2026-12-23.json beside this script"""
import re,json,hashlib,sys,os,html
R,W=sys.argv[1:3]; HERE=os.path.dirname(os.path.abspath(__file__)); FIG=json.load(open(W+'/figs.json')); USED={}
L=R+'/pages/live/%s.html'; U='https://itsdrdan.github.io/textbook/figures/batchFJ/'
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
STY=re.match(r'<style type="text/css">.*?</style>\n?',open(L%'597169').read(),re.S).group(0); assert 'details > summary' in STY
A={'>O':'arrow-O','>H':'arrow-H','>B':'arrow-NaOH','>W':'arrow-water','>D':'arrow-dehyd','>':'arrow-plain','>P':'arrow-H3PO4','>K':'arrow-KOH','<>':'arrow-equil','<>A':'arrow-equil-acid'}; PAGE=[None]
def fig(names,cap):
    im=''
    for n in names.split():
        n=A.get(n,n); w,h,a=FIG[n]; USED.setdefault(n,set()).add(PAGE[0])
        im+='<img alt="%s" width="%d" height="%d" style="display:inline-block;vertical-align:middle;max-width:100%%;height:auto;margin:4px 8px;" src="%s%s.svg" />'%(html.escape(a,quote=True),w,h,U,n)
    return '<figure class="figure" style="text-align:center;">%s<figcaption>%s (Structures: Daniel Kwasniewski, CC BY 4.0.)</figcaption></figure>'%(im,cap)
def close(t,i,tag='div'):
    n=0
    for g in re.finditer(r'<(/?)%s\b[^>]*>'%tag,t[i:]):
        n+=-1 if g.group(1) else 1
        if n==0: return i+g.end()
SOL=lambda b:'<details><summary>Solution</summary><div>'+b.strip('\n')+'</div></details>'
def one(t,a,c): assert t.count(a)==1,(PAGE[0],t.count(a),a[:90]); return t.replace(a,c)
def example(t,title,pf,sf,ed=(),stop=None):
    """a boxtitle example: figure pf after the problem, figure sf at the top of the solution, the solution behind the button"""
    k='<div class="box-example">\n<p class="boxtitle">%s</p>'%title; assert t.count(k)==1,(PAGE[0],title)
    i=t.index(k); e=close(t,i); b=t[i:e]
    for a,c in ed: b=one(b,a,c)
    m=re.search(r'<p(?: style="[^"]*")?><strong>Solution\.?</strong>(</p>)?',b); assert m,title
    head=b[:m.start()].rstrip('\n'); rest=b[m.end():]; assert rest.endswith('</div>'); rest=rest[:-6].strip('\n'); tail=''
    if stop: j=rest.index(stop); rest,tail=rest[:j],rest[j:]
    if not m.group(1): rest='<p>'+rest.lstrip()
    return t[:i]+head+'\n'+(pf+'\n' if pf else '')+SOL((sf+'\n' if sf else '')+rest)+'\n'+tail+'\n</div>'+t[e:]
HEAD=re.compile(r'<span id="Solution(?:_\d+)?"></span><div class="mt-section"(?: id="[^"]*")?><h[456](?: [^>]*)?>\s*Solution\s*</h[456]>')
def source(t,figs={}):
    """source-text examples: the Solution heading block becomes the button. figs: n-th solution on the page -> figure"""
    n=0
    while True:
        m=HEAD.search(t)
        if not m: return t
        n+=1; s=t.index('<div class="mt-section"',m.start()); e=close(t,s); f=figs.get(n)
        t=t[:m.start()]+re.match(r'<span[^>]*></span>',m.group(0)).group(0)+SOL((f+'\n' if f else '')+t[m.end():e-6].strip('\n'))+t[e:]
def answer(t,start,f,at='start'):
    """picture in every copy of a practice answer (tap-to-open and the printed key)"""
    TG='(?:</?(?:strong|em)>)*'; rx=TG.join(re.escape(c) for c in re.findall(r'<[^>]+>|&[^;]+;|.',re.sub(r'</?(?:strong|em)>','',start)))
    ix=[m.start() for m in re.finditer(rx,t)]; assert len(ix)==2,(PAGE[0],len(ix),start)
    for i in reversed(ix):
        o=t.rfind('<div>',0,i); assert i-o<160,(start,i-o)
        if at=='start': j=o+5
        else: j=close(t,o)-6
        t=t[:j]+f+t[j:]
    return t
P={}
def page(p):
    PAGE[0]=p; return open(L%p,encoding='utf-8').read()

# ---------------------------------------------------------------- Chapter 4
t=page('597090')
a='the OH in an alcohol is a covalently bonded hydroxyl group.</p>'; i=t.index('Practice (lecture style)'); j=t.index('</p>',i)+4; t=t[:j]+'\n'+fig('benzyl-alcohol-p','The molecule in the question. The CH<sub>2</sub>OH group is shaded.')+t[j:]
P['597090']=t

t=page('597091')
i=t.index('Practice (lecture style)'); j=t.index('</p>',i)+4; t=t[:j]+'\n'+fig('4-methyl-2-pentanol-n','4-Methyl-2-pentanol, numbered from the end nearer the OH (shaded).')+t[j:]
# Example 1: item (b) and the whole solution had spilled out below the box
a='''    </li>
</ol>
</div></section>

<ul>
    <li>HOCH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>OH</li>
</ul>

'''
i=t.index(a); s=i+len(a); assert t[s:].startswith('<span id="Solution"></span><div class="mt-section">'); e=close(t,t.index('<div',s))
t=t[:i]+'    </li>\n    <li>HOCH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>OH</li>\n</ol>\n\n'+fig('15-pentanediol','Compound (b) as a skeletal structure.')+'\n\n'+t[s:e]+'\n</div></section>'+t[e:]
# Example 2: the end of answer (a) and all of (b) had spilled out below the box
i=t.index('<span id="Solution_2"></span>'); j=t.index('    </li>\n</ol>\n</div></div></section>',i); k=t.index('<p>Finally, we add enough hydrogen atoms',j); e=t.index('</ul>',k)+5; spill=t[k:e]
one(spill,'\n\n<ul>\n    <li>The numbers indicate','x')
spill=spill.replace('\n\n<ul>\n    <li>The numbers indicate','\n    </li>\n    <li>The numbers indicate').replace('</ul>','</ol>')
t=t[:j]+'\n    '+spill+'\n</div></div></section>'+t[e:]
t=source(t)
t=example(t,'Example: Name from structure, structure from name',fig('ethylcyclopentanol','The compound in (a).'),fig('ethylcyclopentanol-n neopentyl-alcohol-n','(a) The ring numbered from the OH carbon, with the OH and the ethyl group shaded. (b) The same molecule as the condensed formula below, with the OH shaded.'),
  [('(a) Name a cyclopentane ring with','(a) Name the compound shown, a cyclopentane ring with')])
t=answer(t,'CH<sub>3</sub>CH<sub>2</sub>CH(OH)CH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>CH<sub>3</sub>: seven carbons',fig('3-heptanol 2-methyl-3-hexanol','The two alcohols, with the main chain numbered.'))
P['597091']=t

t=source(page('597093'))
t=example(t,'Example: Predict the alcohol',fig('1-butene','The starting alkene.'),fig('1-butene-n >W 2-butanol-n','The C=C (shaded) gains an H on C1 and an OH on C2 (shaded).'))
t=example(t,'Example: Read the alcohol label',fig('ethanol isopropyl-alcohol','The alcohols on the labels. Ethanol is also the alcohol in vodka.'),None)
P['597093']=t

t=page('597094'); i=t.index('<span id="Solution"></span>'); t=t[:i]+fig('oxid-a','Alcohol (a) as a skeletal structure.')+'\n\n'+t[i:]; t=source(t)
t=example(t,'Example: Combustion of an alcohol',fig('2-propanol','The alcohol that burns.'),None)
t=example(t,"Example: Zaitsev's rule with two possible alkenes",fig('2-butanol','The starting alcohol.'),fig('2-butanol-n >D 2-butene-major 1-butene-minor','2-Butanol, numbered, and the two alkenes it can form. Each C=C is shaded. (2-Butene is drawn in its trans form.)'))
t=example(t,'Example: Zaitsev&rsquo;s rule in a ring',fig('2-methylcyclohexanol','The starting alcohol.'),fig('2-methylcyclohexanol-n >D 1-methylcyclohexene 3-methylcyclohexene','The alcohol, numbered, and the two alkenes it can form. Each C=C is shaded. The alkenes are renumbered from the C=C.'))
P['597094']=t

t=page('597095')
t=example(t,'Example 1: Follow ethylene glycol one step at a time',fig('ethylene-glycol','The starting alcohol.'),fig('ethylene-glycol >O glycolaldehyde >O glycolic-acid >O glyoxylic-acid >O oxalic-acid','The four steps. The group that just changed is shaded each time.')+'\n'+fig('oxalate','At body pH, oxalic acid is in this form.'))
P['597095']=t

t=page('597096')
i=t.index('Practice (lecture style)'); j=t.index('</p>',i)+4; t=t[:j]+'\n'+fig('2-ethyl-4-methylphenol-n','2-Ethyl-4-methylphenol, numbered from the OH carbon.')+t[j:]
t=example(t,'Example: Naming a disubstituted phenol',fig('chloromethylphenol','The compound to name.'),fig('chloromethylphenol-n','The ring numbered from the OH carbon. The OH (shaded) makes it a phenol.'),[('Name a benzene ring that carries','Name the compound shown, a benzene ring that carries')])
P['597096']=t

t=page('597097')
a='" width="115px" height="75px" /></li>\n</ol>\n'; i=t.index(a,t.index('What is the common name for each ether?'))+len(a)
t=t[:i]+'\n'+fig('ether-a','Ether (a) as a skeletal structure.')+'\n'+t[i:]
t=source(t,{1:fig('dipropyl-ether-hl isopropyl-methyl-ether-hl','The propyl groups in (a) and the isopropyl group in (b) are shaded.')})
t=example(t,'Example: Naming an ether both ways',fig('ether-q','The ether to name.'),fig('1-methoxypropane-n','The longer chain is numbered. The methoxy group is shaded.'))
t=example(t,'Example: Comparing boiling points and solubility',fig('1-butanol diethyl-ether pentane','The three compounds to compare.'),fig('pentane-bp diethyl-ether-hl 1-butanol-hl','Look at the shaded groups: no oxygen in pentane, an O with no H in the ether, an O&ndash;H in the alcohol.'))
a='<strong>1-methoxypentane</strong> (common name: methyl pentyl ether).</p>'
t=one(t,a,a+'\n'+fig('2-methoxybutane 1-methoxypentane','The two ethers, with the longer chain numbered and the methoxy group shaded.'))
P['597097']=t

t=page('597098')
t=example(t,'Example: Naming a thiol',fig('thiol-q','The thiol to name.'),fig('2-butanethiol-n 2-methyl-1-propanethiol-n','The two thiols, numbered so the SH (shaded) gets the lowest number.'))
P['597098']=t

t=page('597099')
t=example(t,'Example 1: Will it react with NaOH?',fig('a-2-propanol b-4-methylphenol c-benzyl-alcohol d-1-butanethiol','The four compounds.'),fig('a-2-propanol-hl b-4-methylphenol-hl c-benzyl-alcohol-hl d-1-butanethiol-hl','The group to look at is shaded. In (b) the OH is on the ring. In (c) a CH<sub>2</sub> sits between the ring and the OH.')+'\n'+fig('sodium-4-methylphenoxide sodium-1-butanethiolate','The salts that form in (b) and (d).'))
t=example(t,'Example 2: Rank by acidity',fig('ethanol-plain acetic-acid phenol 2-methyl-2-propanol','The four compounds.'),fig('rank1 rank2 rank3 rank4','Least acidic (1) to most acidic (4). The group that decides the rank is shaded.'))
t=example(t,'Example 3: Write the neutralization equation',fig('3-chlorophenol','The phenol.'),fig('3-chlorophenol >B sodium-3-chlorophenoxide','The OH becomes O<sup>&minus;</sup> (shaded), paired with Na<sup>+</sup>. Water also forms.'))
P['597099']=t

t=page('597100')
t=example(t,'Example 1: Name and classify',fig('2-pentanol-q','The compound to name.'),fig('2-pentanol-n','Numbered from the end nearer the OH (shaded).'))
t=example(t,'Example 2: Oxidation',fig('a-1-propanol b-cyclohexanol c-2-methyl-2-butanol','The three alcohols.'),fig('a-1-propanol >O propanal-hl >O propanoic-acid-hl','(a) Two steps. The group that forms is shaded.')+'\n'+fig('b-cyclohexanol >O cyclohexanone-hl','(b) One step, to the ketone (shaded).'))
t=example(t,'Example 3: Dehydration',fig('3-methyl-2-butanol','The starting alcohol.'),fig('3-methyl-2-butanol-n >D 2-methyl-2-butene 3-methyl-1-butene','The alcohol, numbered, and the two alkenes it can form. Each C=C is shaded.'))
t=example(t,'Example 4: Ranking by boiling point and solubility',fig('1-propanol ethyl-methyl-ether 12-propanediol butane','The four compounds.'),fig('bp1 bp2 bp3 bp4','Lowest (1) to highest (4) boiling point. The oxygen groups are shaded: count the O&ndash;H groups.'))
t=example(t,'Example 5: Which reagent makes which product?',fig('cyclohexanol a-cyclohexanone b-cyclohexene','The starting alcohol and the products in (a) and (b).'),fig('cyclohexanol >O cyclohexanone-hl','(a) Oxidation makes a C=O (shaded).')+'\n'+fig('cyclohexanol >D cyclohexene-hl','(b) Dehydration makes a C=C (shaded). Water also forms.'))
P['597100']=t

t=page('597101')
t=answer(t,'CH<sub>3</sub>(CH<sub>2</sub>)<sub>3</sub>CH<sub>2</sub>OH &rarr; pentanal',fig('1-pentanol >O pentanal >O pentanoic-acid-hl','The two steps. The group that forms is shaded.'))
t=answer(t,'CH<sub>3</sub>CH<sub>2</sub>OH and CH<sub>3</sub>OCH<sub>3</sub>; functional group isomers',fig('ethanol-plain dimethyl-ether','Same formula, different functional groups.'))
t=answer(t,'(a) Markovnikov addition (Chapter 3)',fig('2-propanol','The major product in (a).'),'end')
t=answer(t,'(a) Step 1 is dehydration',fig('2-butene','The major alkene in (b), drawn in its trans form.'),'end')
t=answer(t,'The longest chain containing the C&ndash;OH carbon has four carbons',fig('3-methyl-2-butanol 2-methyl-2-butanol ethyl-propyl-ether','The 2&deg; alcohol and the two isomers.'),'end')
P['597101']=t

# ---------------------------------------------------------------- Chapter 5
t=source(page('597102'))
t=example(t,'Example: Aldehyde, ketone, alcohol or ether?',None,fig('a-pentanal b-2-pentanone c-diethyl-ether d-2-butanol','What each condensed formula means. The functional group is shaded.'))
t=answer(t,'CH<sub>3</sub>CH<sub>2</sub>CHBrCH<sub>2</sub>CHICH<sub>2</sub>CHO',fig('bromoiodoheptanal bromoethylheptanone','The two compounds, with the main chain numbered.'))
P['597102']=t

t=page('597103')
t=example(t,'Example: Ranking by boiling point and solubility',fig('pentane butanal 1-butanol 2-butanone','The four compounds.'),fig('pentane-bp butanal-bp 2-butanone-bp 1-butanol-hl','Lowest to highest boiling point. The polar groups are shaded: a C=O in two compounds, an O&ndash;H in the last.'))
P['597103']=t

t=page('597104')
t=example(t,'Example: Hydrolysis of an acetal',fig('acetal-q','The starting compound.'),fig('acetal-n >W butanone-hl two-ethanol','C2 and its two oxygens are shaded in the acetal. C2 becomes the C=O (shaded) of butanone.'))
a='you have the hemiacetal, CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>CH(OH)OCH<sub>3</sub>.</p>'
t=one(t,a,a+'\n'+fig('butanal >  butanal-hemiacetal > butanal-acetal','Butanal, then the hemiacetal, then the acetal. The old C=O carbon and its two oxygens are shaded.'))
P['597104']=t

t=page('597105')
t=example(t,'Example 1: Count the bonds',fig('ethanol-x ethanal-x acetic-x','The three compounds, with every bond drawn.'),fig('ethanol-xh >O ethanal-xh >O acetic-xh','The carbon that changes is shaded. Count its bonds to O and to H.'))
P['597105']=t

t=page('597106')
t=example(t,'Example: Counting chiral carbons in a drug',fig('ibuprofen citric-acid','The two molecules.'),fig('ibuprofen-c citric-acid-c','Ibuprofen: the one chiral carbon is shaded. Citric acid: the two identical CH<sub>2</sub>COOH arms are shaded, so the carbon between them is not chiral.'))
t=example(t,'Example: Enantiomers, diastereomers or identical?',fig('fischer-W fischer-X fischer-Y fischer-Z fischer-V','W, X, Y and Z again, and the projection for (c).'),fig('fischer-Yh fischer-Zh','(a) Both shaded OH groups change sides: enantiomers.')+'\n'+fig('fischer-Xh fischer-Yh','(b) Only the OH on C3 changes sides: diastereomers.')+'\n'+fig('fischer-Wh fischer-V','(c) No OH changes sides: identical.'),
  [('(a) W and X; (b)','(a) Y and Z; (b)'),('At C2, W has OH right and X has OH left; at C3, W has OH right and X has OH left.','At C2, Y has OH left and Z has OH right; at C3, Y has OH right and Z has OH left.'),('so X is the mirror image of W: <strong>enantiomers</strong>. (b)','so Z is the mirror image of Y: <strong>enantiomers</strong>. (b)'),
   ('(c) W and a projection that has OH','(c) W and the last projection shown, which has OH')])
# captions that gave the answers away (Dr. Dan, 2026-12-23)
t=one(t,' as Fischer projections. W and X are mirror images (enantiomers), as are Y and Z. W and Y differ at only one chiral carbon, so they are diastereomers; so are W and Z, X and Y, and X and Z. (Diagram',' as Fischer projections, labeled W to Z. (Diagram')
t=one(t,'X: OH on the left at both carbons; X is the mirror image of W, so W and X are enantiomers. Y:','X: OH on the left at both carbons. Y:')
t=one(t,'Z: OH on the right at C2 and on the left at C3; Y and Z are enantiomers. W and Y differ at only one carbon and are not mirror images, so they are diastereomers, as are W and Z, X and Y, and X and Z.','Z: OH on the right at C2 and on the left at C3.')
# the bullets and the figure answered the example too (Dr. Dan, 2026-12-23)
t=one(t,'<strong>enantiomers</strong>. The same is true of Y and Z.</li>','<strong>enantiomers</strong>.</li>')
t=one(t,'Any pair that is not a mirror-image pair (W/Y, W/Z, X/Y, X/Z) is a diastereomer pair.','Any pair that is not a mirror-image pair is a diastereomer pair.')
t=one(t,'figures/batchFB/four-stereoisomers.svg','figures/batchFJ/four-stereoisomers.svg')
P['597106']=t

t=page('597107')
t=example(t,'Example 1: Naming',fig('ald-q ket-q','The two compounds to name.'),fig('2-methylbutanal-n 3-hexanone-n','The chains numbered. The C=O group is shaded.'))
t=example(t,"Example 2: Tollens' test and reduction",fig('propanal propanone','The two isomers.'),fig('propanal >O propanoic-acid-hl','(a) Tollens&rsquo; reagent oxidizes propanal. The COOH that forms is shaded.')+'\n'+fig('propanal >H 1-propanol-hl','(b) Reduction of the aldehyde gives a 1&deg; alcohol.')+'\n'+fig('propanone >H 2-propanol-hl','(b) Reduction of the ketone gives a 2&deg; alcohol.'))
t=example(t,'Example 3: Hemiacetal and acetal',fig('ethanal methanol','The starting compounds.'),fig('ethanal > me-hemiacetal > me-acetal','One methanol adds, then a second one replaces the OH. The old C=O carbon and its two oxygens are shaded.'))
t=example(t,'Example 4: Finding chiral carbons',fig('2-propanol 2-butanol 3-pentanol','The three alcohols.'),fig('x-2-propanol x-2-butanol x-3-pentanol','The OH carbon of each alcohol with its four groups. Identical groups are shaded. In 2-butanol all four are different, so the chiral carbon is shaded instead.'))
t=example(t,'Example 5: D or L?',fig('glyceraldehyde-q','The Fischer projection to classify.'),fig('L-glyceraldehyde D-glyceraldehyde','The two enantiomers. The OH (shaded) is on the left in L and on the right in D.'),[('In a Fischer projection of glyceraldehyde (CHO','In the Fischer projection of glyceraldehyde shown (CHO')])
t=example(t,'Example 6: Naming a molecule with two functional groups',None,fig('4-hydroxy-2-pentanone-n 3-oxobutanal-n','Both chains numbered. The group that gives the suffix is shaded.'))
t=one(t,'Figure 5.6.2: A five-carbon chain with a ketone and an alcohol.','Figure 5.6.2: Compound (a), with a five-carbon chain.')
t=one(t,'Figure 5.6.3: A four-carbon chain with a ketone and an aldehyde.','Figure 5.6.3: Compound (b), with a four-carbon chain.')
P['597107']=t

t=page('597108')
t=answer(t,'CH<sub>3</sub>CH<sub>2</sub>CH(OCH<sub>2</sub>CH<sub>3</sub>)<sub>2</sub> + H<sub>2</sub>O',fig('propanal-diethyl-acetal','The acetal. The old C=O carbon and its two oxygens are shaded.'))
t=answer(t,'D-glyceraldehyde. Its enantiomer has',fig('D-glyceraldehyde L-glyceraldehyde','The compound in the question and its enantiomer. The OH is shaded.'))
t=answer(t,'Hemiacetal: CH<sub>3</sub>C(OH)(OCH<sub>3</sub>)CH<sub>2</sub>CH<sub>3</sub>',fig('butanone-hemiacetal butanone-acetal','The old C=O carbon and its two oxygens are shaded.'))
t=one(t,'(d) Describe the Fischer projection of its enantiomer.','(d) Draw the Fischer projection of its enantiomer.')
t=answer(t,'(a) <strong>Two</strong>: C2 (H, OH, CHO',fig('fischer-enantiomer','The enantiomer in (d).'),'end')
t=one(t,'draw (write) the product','draw the product')
t=answer(t,'(a) Compound A is <strong>ethanal',fig('me-hemiacetal','The hemiacetal in (d). The old C=O carbon and its two oxygens are shaded.'),'end')
t=answer(t,'(a) The alcohol oxygen adds to the carbonyl carbon',fig('et-hemiacetal','The hemiacetal in (a). The old C=O carbon and its two oxygens are shaded.'),'end')
t=answer(t,'3-Methylbutanal is (CH<sub>3</sub>)<sub>2</sub>CHCH<sub>2</sub>CHO',fig('3-methylbutanal-n','3-Methylbutanal, with the chain numbered.'),'end')
t=answer(t,'(a) <strong>Propanone</strong>',fig('propanone','The structure in (a).'),'end')
P['597108']=t

# ---------------------------------------------------------------- Chapter 6
t=page('597109')
a='width="500px" height="64px" /></li>\n</ol>\n</div></section>\n\n'; i=t.index(a,t.index('Give the common and IUPAC names for each compound.')); s=i+len(a); assert t[s:].startswith('<span id="Solution"></span><div class="mt-section" id="section_1">')
d=t.index('<div',s); e=close(t,d); k=t.index('<section class="box-exercise">',s); print('597109 solution block ends at',e-s,'next exercise at',k-s)
P109=(i,a,s,e,k)
if e<k: t=t[:i]+a[:-len('</div></section>\n\n')]+'\n'+fig('4-chlorobutanoic-q','Compound 1 as a skeletal structure.')+'\n\n'+t[s:e]+'\n</div></section>'+t[e:]
else:
    # the solution heading wraps the rest of the subsection: take only the text before the exercise
    h=t.index('</h4>',s)+5; inner=t[h:k].strip('\n'); anchor='<span id="Solution"></span>'; wrap=t[d:t.index('<h4',d)]
    t=t[:i]+a[:-len('</div></section>\n\n')]+'\n'+fig('4-chlorobutanoic-q','Compound 1 as a skeletal structure.')+'\n\n'+anchor+SOL(inner)+'\n</div></section>\n\n'+wrap+t[k:]
t=source(t,{1:fig('3-chloropropanoic-n','The finished structure. The Cl (shaded) is on the &beta; carbon.')} if e>=k else {2:fig('3-chloropropanoic-n','The finished structure. The Cl (shaded) is on the &beta; carbon.')})
P['597109']=t

t=page('597110')
t=example(t,'Example: The oxidation ladder',fig('3-methyl-1-butanol','The alcohol in (a).'),fig('3-methyl-1-butanol >O 3-methylbutanal-hl >O 3-methylbutanoic-hl','The ladder. The group that forms on each rung is shaded.'))
P['597110']=t

t=page('597111')
t=example(t,'Example: Boiling point ranking',fig('acetic-acid 1-propanol methyl-formate','The three compounds.'),fig('bpa1 bpa2 bpa3','Lowest (1) to highest (3) boiling point. The oxygen groups are shaded.'))
P['597111']=t

t=page('597112')
t=one(t,'<li>the neutralization of propionic acid with aqueous sodium hydroxide (NaOH)</li>\n</ol>\n','<li>the neutralization of propionic acid with aqueous sodium hydroxide (NaOH)</li>\n</ol>\n\n'+fig('propionic-acid','The acid in both reactions.')+'\n')
a='<li>aqueous sodium bicarbonate (NaHCO<sub>3</sub>)</li>\n</ol>\n'; i=t.index(a,t.index('reaction of decanoic acid with each compound'))+len(a); t=t[:i]+'\n'+fig('decanoic-acid','The acid in both reactions.')+'\n'+t[i:]
t=source(t,{1:fig('propionic-acid propionate sodium-propionate','The acid, the ion in answer 1 and the salt in answer 2. The COO<sup>&minus;</sup> group is shaded.'),2:fig('sodium-decanoate','The salt that forms in both reactions. The COO<sup>&minus;</sup> group is shaded.')})
P['597112']=t

t=page('597113')
# the first answer had no number and the second one was numbered 1
t=one(t,'<p>The alkyl group attached directly to the oxygen atom is a butyl group','<ol>\n    <li>\n<p>The alkyl group attached directly to the oxygen atom is a butyl group')
i=t.index('The ester is therefore butyl propionate or butyl propanoate.</p>'); j=t.index('<ol>',i); t=t[:j].rstrip('\n')+'\n    </li>'+t[j+4:]
t=source(t)
t=example(t,'Example: Naming esters from their structures',fig('ester-a ester-b','The two esters to name.'),fig('ethyl-butanoate-n methyl-salicylate-n','The group on the single-bonded O is shaded: it is the first word of the name.'),[('the wintergreen ester whose structure is a benzene ring','the wintergreen ester shown, whose structure is a benzene ring')])
t=example(t,'Example: Ester names with substituents on both halves',fig('chloroester-q','The ester to name in (a).'),fig('chloroester-n oxoester-n','Each half has its own numbers. The group on the single-bonded O is shaded.'))
t=example(t,'Example: Classifying isomers of acids and esters',fig('pentanoic-acid 3-methylbutanoic-acid methyl-butanoate ethyl-propanoate','The compounds in (a), (b) and (c).')+'\n'+fig('mp-1 mp-2','The two formulas in (d), each drawn in the order it is written.'),
  fig('iso-a1 iso-a2','(a) Same COOH group, different carbon skeletons (shaded).')+'\n'+fig('iso-b1 iso-b2','(b) The ester group (shaded) sits at a different place in the chain.')+'\n'+fig('iso-b2 iso-c','(c) An ester group and a COOH group (both shaded).')+'\n'+fig('mp-1 mp-2','(d) Turn one drawing over left to right and you have the other.'))
t=answer(t,'CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>COO&ndash;C<sub>6</sub>H<sub>5</sub>',fig('phenyl-pentanoate','The acid part is numbered from the C=O.'))
P['597113']=t

t=page('597116')
a='and name the products.</p>\n'; i=t.index(a,t.index('acidic hydrolysis of ethyl butyrate'))+len(a); t=t[:i]+'\n'+fig('ethyl-butyrate','The starting ester.')+'\n'+t[i:]
t=one(t,'<p>Write an equation for the hydrolysis of methyl benzoate in a potassium hydroxide solution.</p>\n','<p>Write an equation for the hydrolysis of methyl benzoate in a potassium hydroxide solution.</p>\n\n'+fig('methyl-benzoate','The starting ester.')+'\n')
t=source(t)
t=example(t,'Worked Example: Hydrolyzing a triester',fig('triacetin','The triester.'),fig('triacetin-cut','The three bonds that break. The shaded part becomes glycerol.')+'\n'+fig('glycerol acetic-3 acetate-3na acetate-3','The products: glycerol (shaded) every time, plus three acetic acid, sodium acetate or acetate ions.'),stop='<p><strong>Your turn:')
i=t.index('</strong> Tributyrin, found in butter'); j=t.index('</p>',i)+4; t=t[:j]+'\n'+fig('tributyrin','Tributyrin.')+t[j:]
P['597116']=t

t=page('597119')
t=example(t,'Example 1: Naming an acid and its salt',fig('acid-q','The acid to name.'),fig('3-methylbutanoic-n >B sodium-3-methylbutanoate','The acid, numbered from the COOH carbon (shaded), and its sodium salt.'))
t=example(t,'Example 2: Making and naming an ester',fig('acetic-acid 1-pentanol','The acid and the alcohol.'),fig('pentyl-ethanoate-hl','The ester. The pentyl group (shaded) came from the alcohol.'))
t=example(t,'Example 3: Saponification',fig('ethyl-butanoate','The starting ester.'),fig('ethyl-butanoate-cut >B sodium-butanoate ethanol-hl','The dashed line shows the bond that breaks. The shaded side becomes ethanol.'))
t=example(t,'Example 4: Naming an acid with several substituents',fig('subacid-q','The acid to name.'),fig('5-chloro-3-oxohexanoic-n 3-hydroxy-4-methoxybutanoic-n','Both acids numbered from the COOH carbon (shaded).'))
t=example(t,'Example 5: Neutralization with two different bases',fig('ibuprofen-acid','Ibuprofen. The COOH group is shaded; the rest of the molecule is R.'),fig('ibuprofen-salt','The salt that forms with either base. The COO<sup>&minus;</sup> group is shaded.'))
P['597119']=t

t=page('597120')
for s,n,c in [('CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>COOCH<sub>3</sub>, methyl butanoate','methyl-butanoate-a','Methyl butanoate.'),('CH<sub>3</sub>CH<sub>2</sub>COOCH<sub>2</sub>CH<sub>2</sub>CH<sub>3</sub>, propyl propanoate','propyl-propanoate','Propyl propanoate.'),('HCOOCH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>CH<sub>3</sub>, pentyl methanoate','pentyl-methanoate','Pentyl methanoate.'),('C<sub>6</sub>H<sub>5</sub>COOCH<sub>2</sub>CH<sub>2</sub>CH<sub>3</sub>, propyl benzoate','propyl-benzoate','Propyl benzoate.')]:
    t=answer(t,s,fig(n,c[:-1]+', with the ester group shaded.'))
t=answer(t,'(a) CH<sub>3</sub>CH(OH)COOH, 2-hydroxypropanoic acid',fig('lactic-acid','The acid in (a), numbered from the COOH carbon.'),'end')
t=answer(t,'(a) 1-Butanol is a 1&deg; alcohol',fig('ethyl-butanoate-hl','The ester in (b), with the ester group shaded.'),'end')
t=answer(t,'(a) A benzene ring with &ndash;NH<sub>2</sub> on C4',fig('benzocaine','The structure in (a), with the ester group shaded.'),'end')
t=one(t,'Draw the condensed structure of (a) 3-bromobenzoic acid (describe the ring positions),','Draw the structure of (a) 3-bromobenzoic acid,')
t=answer(t,'(a) A benzene ring with COOH on C1 and Br on C3',fig('3-bromobenzoic-acid ethyl-4-hydroxybutanoate 2-methylpropyl-methanoate','The three structures. In (a) the ring is numbered; in (b) the acid part is numbered from the C=O.'),'end')
t=answer(t,'(a) CH<sub>3</sub>CH<sub>2</sub>COOCH<sub>3</sub>, <strong>methyl propanoate',fig('methyl-propanoate','The ester in (a), with the ester group shaded.'),'end')
P['597120']=t

# "Practice (lecture style)" paragraphs: question and its picture first, answer and its picture behind an Answer button
def lecture(p,edits,qf=''):
    t=P[p] if p in P else page(p); i=t.index('<p><strong>Practice (lecture style)'); j=t.index('</p>',i)+4; b=t[i:j]; f=''
    if t.startswith('\n<figure',j): k=t.index('</figure>',j)+9; f=t[j+1:k]+'\n'; j=k
    for a,c in edits: assert b.count(a)==1,(p,a); b=b.replace(a,c)
    q,a=b[:-4].split('@@'); PAGE[0]=p
    if qf: q0=fig(*qf)+'\n'
    else: q0=''
    P[p]=t[:i]+q.rstrip()+'</p>\n'+q0+'<details><summary>Answer</summary><div>'+f+'<p>'+a.strip()+'</p></div></details>'+t[j:]
lecture('597090',[('or a phenol? It is','or a phenol?@@It is')],('benzyl-alcohol-q','The molecule in the question.'))
lecture('597091',[('</strong> CH<sub>3</sub>CH(OH)','</strong> Name CH<sub>3</sub>CH(OH)'),('. Longest chain','.@@Longest chain')],('4-methyl-2-pentanol-q','The compound to name.'))
lecture('597096',[('Of the names','Which name is correct:'),('cyclohexenol&quot; and','cyclohexenol&quot; or'),('2-ethyl-4-methylphenol,&quot; only the last is correct','2-ethyl-4-methylphenol&quot;?@@Only the last is correct')],('ethylmethylphenol-q','The compound to name.'))
lecture('597097',[('Draw 2-methoxybutane: a four-carbon chain with CH<sub>3</sub>O&ndash; on C2, CH<sub>3</sub>CH(OCH<sub>3</sub>)CH<sub>2</sub>CH<sub>3</sub>. Name CH<sub>3</sub>&ndash;O&ndash;CH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>CH<sub>3</sub>: the longer','(a) Draw 2-methoxybutane. (b) Name CH<sub>3</sub>&ndash;O&ndash;CH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>CH<sub>3</sub>.@@(a) A four-carbon chain with CH<sub>3</sub>O&ndash; on C2, CH<sub>3</sub>CH(OCH<sub>3</sub>)CH<sub>2</sub>CH<sub>3</sub>. (b) The longer')],('methoxypentane-q','The ether to name in (b).'))
lecture('597104',[('reacts with methanol. Two','reacts with methanol.@@Two')],('butanal methanol','The starting compounds.'))
lecture('597105',[('ketone with [O]. Products:','ketone with [O]. What is the product of each reaction?@@Products:')])

# answers to the "Write ..." questions and 6.70 (Dr. Dan, 2026-12-23)
def write(p,L):
    PAGE[0]=p; t=P[p]
    for s,n,c,*e in L: t=answer(t,s,fig(n,c),e[0] if e else 'start')
    P[p]=t
C='CH<sub>3</sub>'; E='CH<sub>2</sub>'; EQ=r' \(\rightleftharpoons\) '; HA='The COO<sup>&minus;</sup> group is shaded. Water also forms.'
write('597093',[('cyclopentene + H<sub>2</sub>O &rarr; cyclopentanol','cyclopentene >P cyclopentanol','The C=C (shaded) gains H and OH (shaded) from water.')])
write('597098',[('2 CH<sub>3</sub>SH + [O]','methanethiol-2 >O dimethyl-disulfide','Two thiols join. The new S&ndash;S bond is shaded.')])
write('597099',[(C+'C<sub>6</sub>H<sub>4</sub>OH + H<sub>2</sub>O','4-methylphenol <> 4-methylphenoxide','The phenol and its anion. The O that lost its H is shaded. H<sub>3</sub>O<sup>+</sup> also forms.'),('(a) No reaction (alcohol). (b) Reacts: sodium 2-chloro','sodium-2-chlorophenoxide sodium-ethanethiolate','The two salts that form.','end')])
write('597100',[(C+E+'&ndash;S&ndash;S&ndash;'+E+C+' (diethyl disulfide)','ethanethiol-2 >O diethyl-disulfide','Two thiols join. The new S&ndash;S bond is shaded.'),('Phenol: C<sub>6</sub>H<sub>5</sub>OH + NaOH','phenol >B sodium-phenoxide','The OH of phenol becomes O<sup>&minus;</sup> (shaded), paired with Na<sup>+</sup>. Water also forms.')])
write('597101',[('2 '+C+E+E+'SH &rarr;','1-propanethiol-2 >O dipropyl-disulfide','Two thiols join. The new S&ndash;S bond is shaded.'),('(a) '+C+'OH &rarr; HCHO','methanol >O methanal >O methanoic-acid','The two steps in (a).','end'),('Step 1, hydration','1-butene >W 2-butanol >O butanone-hl','The two steps. The ketone C=O is shaded.','end'),
 ('(a) '+C+'CH(OH)CH('+C+')'+E+C+'. (b)','3-methyl-2-pentanol 2-ethoxypropane 3-chloro-1-butanethiol 3-methyl-1-pentanol','The four compounds, with the main chains numbered. In (b) the ethoxy group is shaded.','end'),('C<sub>4</sub>H<sub>9</sub>OH + 6 O<sub>2</sub>','1-butanol','The alcohol that burns.')])
write('597108',[('(a) Hexanoic acid','hexanoic-acid 2-methylbutanoic-acid','The two acids that form, with the COOH group shaded.','end')])
write('597109',[(C+'CH('+C+')CHBr'+E+E+'COOH (six','bromomethylhexanoic','The acid, numbered from the COOH carbon.')])
write('597116',[(C+E+E+'COO'+C+' + H<sub>2</sub>O','methyl-butanoate-cut <>A butanoic-acid methanol-hl','The dashed line shows the bond that breaks. The shaded side becomes methanol.'),(C+E+'COO'+E+C+' + NaOH','ethyl-propanoate-cut >B sodium-propanoate ethanol-hl','The dashed line shows the bond that breaks. The shaded side becomes ethanol.'),
 ('Aspirin has a ','aspirin-g > salicylic-acid acetic-acid','In aspirin the COOH and the ester are shaded. In salicylic acid the new OH is shaded.','end'),('Glycerol + 3 sodium butanoate','glycerol-plain sodium-butanoate-3','The products.','end')])
write('597119',[('C<sub>6</sub>H<sub>5</sub>COOH + KOH','benzoic-acid >K potassium-benzoate',HA)])
write('597120',[(C+E+'COOH + HO'+E,'propanoic-acid 1-butanol <>A butyl-propanoate','The acid, the alcohol and the ester (group shaded). Water also forms.'),(C+E+'COOH + NaOH','propanoic-acid >B sodium-propanoate-hl',HA),('HCOOH + KOH','formic-acid >K potassium-formate',HA),('C<sub>6</sub>H<sub>5</sub>COOH + NaOH','benzoic-acid >B sodium-benzoate',HA),
 (C+E+E+'COOH + H<sub>2</sub>O','butanoic-acid <> butanoate-ion','The acid and its ion. The COO<sup>&minus;</sup> group is shaded. H<sub>3</sub>O<sup>+</sup> also forms.'),
 ('(a) A carboxylic acid (&ndash;COOH on the ring)','aspirin-g > salicylic-acid acetic-acid','In aspirin the COOH and the ester are shaded. In salicylic acid the new OH is shaded.','end'),
 ('(a) Patient A: citric acid','lactic-acid-p > lactate-ion','The reaction in (c). The COO<sup>&minus;</sup> group is shaded. H<sub>2</sub>O and CO<sub>2</sub> also form.','end'),
 ('(a) A <strong>2&deg; alcohol</strong> (the CH(OH))','flavor-g 3-hydroxybutanoic-acid allyl-alcohol sodium-3-hydroxybutanoate','(a) The shaded groups, left to right: the alcohol OH, the ester and the alkene C=C. (b) and (c) The products.','end'),
 ('(a) '+C+'COOH + H<sub>2</sub>O','acetic-acid <> acetate-ion','The acid and its ion in (a). The COO<sup>&minus;</sup> group is shaded.','end'),
 ('(a) An <strong>aromatic ring</strong>','aspirin-g > salicylic-acid acetic-acid','In aspirin the COOH and the ester are shaded. In salicylic acid the new OH is shaded.','end')])

H={}; os.makedirs(HERE+'/preview',exist_ok=True)
for p,t in P.items():
    if 'details > summary' not in t: t=STY+t; print('button style added',p)
    o=open(L%p,encoding='utf-8').read(); open(HERE+'/preview/%s.html'%p,'w',encoding='utf-8').write(t)
    H[p]={'before':sha(o),'after':sha(t),'solutions':t.count('<summary>Solution'),'figures':t.count('batchFJ/')}
json.dump({'pages':H},open(HERE+'/batchFJ_2026-12-23.json','w'),indent=1)
json.dump({k:sorted(v) for k,v in USED.items()},open(W+'/used.json','w'))
print(len(H),'pages',sum(h['solutions'] for h in H.values()),'solutions',sum(h['figures'] for h in H.values()),'images; not used:',sorted(set(FIG)-set(USED)))
