"""Batch FI: Chapters 1-3 examples show their structures; each solution opens with a Solution button."""
import re,json,hashlib,os,html,sys
R='/private/tmp/claude-501/s/182245962834/scratchpad/'; FIG=json.load(open(R+'fi/figs.json')); USED=set()
L=R+'pub/pages/live/%s.html'; U='https://itsdrdan.github.io/textbook/figures/batchFI/'
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
STY=re.match(r'<style type="text/css">.*?</style>\n?',open(L%'597169').read(),re.S).group(0); assert 'details > summary' in STY
def F(names,cap):
    im=''
    for n in names.split():
        w,h,a=FIG[n]; USED.add(n); assert a.isascii(),(n,a)
        im+='<img alt="%s" width="%d" height="%d" style="display:inline-block;max-width:100%%;height:auto;margin:4px 8px;" src="%s%s.svg" />'%(html.escape(a,quote=True),w,h,U,n)
    return '<figure class="figure" style="text-align:center;">%s<figcaption>%s (Structures: Daniel Kwasniewski, CC BY 4.0.)</figcaption></figure>'%(im,cap)
SUB=lambda s:re.sub(r'(?<=[A-Z)])(\d+)',r'<sub>\1</sub>',s)
# page -> example title -> (problem figure, solution figure, wording edits)
EX={
'597054':{'Example 1: Reading a charge from bonds and lone pairs':(F('hydronium-q amide-ion-q','Count the bonds and lone pairs on O and on N.'),F('hydronium amide-ion','The same two ions with the charge marked on the atom that carries it.'),
   [('Use the cheat sheet to confirm the sign of each charge.','The Lewis structures are shown without their charges. Use the cheat sheet to confirm the sign of each charge.')])},
'597056':{'Example 1: Finding the error in a Lewis structure':(F('err-a err-b err-c err-d','The four student drawings.'),'',
   [('Each description below is a Lewis structure a student drew for a neutral molecule. Decide whether each is correct, and if not, say what the error is. (a) Methanol: C with three H and one O; the O has one H and three lone pairs. (b) Formaldehyde, H<sub>2</sub>C=O: C with two H and a double bond to O; the O has two lone pairs. (c) Ethanethiol, CH<sub>3</sub>CH<sub>2</sub>SH: the S has two bonds and one lone pair. (d) Methylamine with the N bonded to the carbon and to <em>three</em> hydrogens, no lone pair.','A student drew these four Lewis structures of neutral molecules: (a) methanol, (b) formaldehyde, (c) ethanethiol and (d) methylamine. Decide whether each drawing is correct, and if not, say what the error is.')])},
'597073':{'Example 1: Naming a disubstituted cycloalkane':(F('ringC-q','The compound to name.'),'',[('A cyclopentane ring carries a bromine on one carbon and an ethyl group on the carbon next to it. Name it and give its molecular formula.','Name the compound shown below and give its molecular formula.')])},
'597057':{'Example 1: Ranking bond polarity':(F('ethanolamine','Ethanolamine with every bond drawn.'),F('ethanolamine-polar','The five polar bonds are shaded and their ends are marked. The unshaded C&ndash;C and C&ndash;H bonds are nonpolar.'),[])},
'597058':{'Example 1: Shape around each atom':(F('ethanal','Ethanal (acetaldehyde).'),F('ethanal-shapes','The two carbons of ethanal are shaded, each with its shape and angle.'),[]),
  'Example 2: Bond polarity versus molecular polarity':(F('formaldehyde carbon-dioxide','The molecules in parts (b) and (c).'),F('formaldehyde-dipole carbon-dioxide-dipole','Each arrow points toward the more electronegative atom. One pull stays uncancelled in methanal; two equal, opposite pulls cancel in carbon dioxide.'),[]),
  'Example 3: Three organic molecules, same two questions':(F('ethanol diethyl-ether hexane','The three molecules as line structures.'),F('ethanol-hl diethyl-ether-hl hexane','The oxygen atoms are shaded. Only ethanol has an H on its O.'),[])},
'597061':{'P2':(F('dimethyl-ether ethanol propane','The three molecules as line structures.'),F('propane dimethyl-ether-hl ethanol-hl','Lowest to highest boiling point. The oxygen atoms are shaded; only ethanol has an O&ndash;H.'),[]),
  'Example 1: Predicting water solubility':(F('ethylamine propane','The two molecules as line structures.'),F('ethylamine-hl propane','The NH<sub>2</sub> group (shaded) can hydrogen bond with water. Propane has no such group.'),[]),
  'Example 2: Ranking three molecules of the same size by boiling point':(F('butane propanal propan-1-ol','The three molecules as line structures.'),F('butane propanal-hl propan-1-ol-hl','Lowest to highest boiling point. The group that adds a stronger force is shaded.'),[])},
'597062':{'Example 1: Drawing a Lewis structure':('',F('methylamine-step methylamine','Methylamine after steps 1 and 2, then with the lone pair of step 3.'),[]),
  'Example 2: Spotting charges':(F('methoxide-q methylammonium-q','The two Lewis structures, drawn without the charge.'),F('methoxide methylammonium','The same structures with the charge on the atom that carries it.'),[]),
  'Example 3: Polar or nonpolar?':(F('chloroform carbon-tetrachloride','Both molecules are tetrahedral. The wedge points toward you and the dashed bond points away.'),F('chloroform-dipole carbon-tetrachloride-dipole','In chloroform the pulls add up toward the Cl side (arrow). In carbon tetrachloride the four equal pulls cancel.'),[]),
  'Example 4: Ranking boiling points with IMFs':(F('propane dimethyl-ether ethanol','The three molecules as line structures.'),F('propane dimethyl-ether-hl ethanol-hl','Lowest to highest boiling point. The oxygen atoms are shaded; only ethanol has an O&ndash;H.'),[])},
'597068':{'Example 1: Classifying carbons':(F('isooctane-numbered','2,2,4-Trimethylpentane with its main chain numbered.'),F('isooctane-classes','Count the lines that meet at each carbon: 1, 2, 3 or 4.'),[]),
  'Example 2: Classifying every carbon from a line structure':(F('ethyldimethylpentane','3-Ethyl-2,2-dimethylpentane.'),F('ethyldimethylpentane-numbered ethyldimethylpentane-classes','First number the chain, then classify each carbon.'),
   [('Using the labeled structure above, classify each carbon in 3-ethyl-2,2-dimethylpentane and give the molecular formula.','Classify each carbon in 3-ethyl-2,2-dimethylpentane, shown below, and give the molecular formula.')])},
'597069':{'Example 1: The longest chain goes around the bend':(F('ethylbutane-student','The student&rsquo;s drawing, with the student&rsquo;s numbering.'),F('ethylbutane-longest','The same drawing with the longest chain shaded. It turns the corner and has five carbons.'),[])},
'597070':{'Example 1: Ranking boiling points with IMFs':(F('hexane 2-2-dimethylbutane 1-chlorohexane','The three molecules as line structures.'),'',[])},
'597071':{'Example 2: Halogenation gives more than one product':(F('2-methylpropane','2-Methylpropane.'),F('1-chloro-2-methylpropane 2-chloro-2-methylpropane','The two products. The Cl (shaded) took the place of one H.'),[])},
'597072':{'P1':(F('haloA-q haloB-q','The same two compounds as line structures.'),F('1-bromopropane 2-chloropropane','The chains numbered so the halogen gets the lowest number.'),[]),
  'Example 1: Naming two haloalkanes':(F('haloC-q haloD-q','The same two compounds as line structures.'),F('2-chlorobutane 1-bromo-2-methylpropane','The chains numbered from the end nearer the halogen.'),[])},
'597074':{'Example 1: Naming a branched alkane':(F('nameA-q','The same compound as a line structure.'),F('4-ethyl-2-methylhexane','The six-carbon chain numbered from the left.'),[]),
  'Example 2: Breaking a tie with the alphabet':(F('nameB-q','The same compound as a line structure.'),F('2-bromo-4-methylpentane','The chain numbered from the end nearer the Br.'),[]),
  'Example 3: Drawing from a name':('',F('pentane-chain 3-ethyl-2-4-dimethylpentane','Building the structure from its name.'),[('Write the condensed formula and molecular formula for 3-ethyl-2,4-dimethylpentane.','Draw 3-ethyl-2,4-dimethylpentane, then write its condensed formula and molecular formula.')]),
  'Example 4: Isomers or the same molecule?':(F('same-1 same-2','The two formulas as line structures, drawn in the order they are written.'),F('same-1n same-2n','Numbered from the end nearer the branch, both are 2-methylbutane. Turn one over and it matches the other.'),[]),
  'Example 5: Dissecting a name and drawing the structure':('',F('heptane-chain 3-bromo-4-ethyl-2-methylheptane','Building the structure from its name.'),[('then write the condensed structural formula and the molecular formula.','then draw the structure and write its condensed structural formula and molecular formula.')])},
'597078':{'Example 1: Numbering for the double bond, not the branch':(F('alkeneA-q','The same compound as a line structure.'),F('4-methyl-1-pentene 4-methyl-1-pentene-wrong','The two ways to number the chain. The double bond (shaded) must get the lower number.'),[])},
'597079':{'Example 1: Which alkenes have cis/trans isomers?':('',F('chloropropene-trans chloropropene-cis methylbutene-groups pentene-groups','The groups to compare are shaded. Only (a) has two different groups on each double-bond carbon.'),[])},
'597080':{'Example 1: Ranking by boiling point and predicting solubility':(F('1-octene propene 1-hexene benzene','The four molecules as line structures.'),'',[])},
'597081':{'Example 1: When does Markovnikov&#39;s rule decide the product?':(F('2-butene 1-butene 2-pentene','The three alkenes as line structures.'),F('2-bromobutane-hl 2-bromopentane 3-bromopentane','The products. 2-Bromobutane is the product of (a) and the major product of (b). In (c), 2-bromopentane and 3-bromopentane both form.'),[]),
  'Example 2: Dehydration and Zaitsev&#39;s rule':(F('3-methyl-2-butanol','3-Methyl-2-butanol.'),F('2-methyl-2-butene 3-methyl-1-butene','The two possible alkenes. The new double bond is shaded.'),[])},
'597082':{'Example 1: Monomer from polymer, polymer from monomer':(F('pvc-unit propene-expanded','The repeating unit in (a) and the monomer in (b).'),F('vinyl-chloride polypropylene','The monomer for (a), with its double bond put back, and three repeating units for (b). The CH<sub>3</sub> groups are shaded.'),[])},
'597083':{'Example 1: Naming a cycloalkene and an alkyne':(F('ringA-q alkyneB-q','The two compounds as line structures.'),F('3-methylcyclohexene 2-methyl-3-hexyne','The numbering that gives the correct names.'),
   [('(a) A cyclohexene ring carries a CH<sub>3</sub> group on the carbon next to one of the double-bond carbons. Name it. (b) Name CH','(a) Name the ring compound shown below. (b) Name CH')])},
'597084':{'Example 1: Addition or substitution? Cyclohexene versus benzene':(F('cyclohexene benzene','The two starting rings.'),F('1-2-dibromocyclohexane bromobenzene','The products. Addition uses up the C=C and puts on two Br. Substitution keeps the aromatic ring and puts on one Br.'),[])},
'597085':{'Example 1: Naming polysubstituted benzenes':(F('arA-q arB-q arC-q arD-q','Four substituted benzenes to name.'),F('4-chlorotoluene 2-nitrophenol 1-bromo-3-ethylbenzene 2-4-dichlorotoluene','The numbering that gives each name.'),
   [('Name each compound. (a) A benzene ring with &ndash;CH<sub>3</sub> and, straight across the ring, &ndash;Cl. (b) A benzene ring with &ndash;OH and, on the next carbon, &ndash;NO<sub>2</sub>. (c) A benzene ring with &ndash;Br on C1 and &ndash;CH<sub>2</sub>CH<sub>3</sub> on C3. (d) A benzene ring with &ndash;CH<sub>3</sub> and two Cl atoms, one next to the methyl and one straight across from it.','Name each compound shown in (a) to (d).')])},
'597086':{'Example 1: Naming an alkene and checking for cis/trans':(F('alkeneE-q','The same compound as a line structure.'),F('5-methyl-2-hexene methylhexene-trans methylhexene-cis','The numbered chain, then the two isomers. R stands for CH(CH<sub>3</sub>)<sub>2</sub>.'),[]),
  'Example 2: Markovnikov addition of HBr':(F('propene','Propene.'),F('2-bromopropane','The major product. The Br is shaded.'),[]),
  'Example 3: Hydration':(F('2-methylpropene','2-Methylpropene.'),F('2-methyl-2-propanol','The product. The OH is shaded.'),[]),
  'Example 4: Elimination (Zaitsev)':(F('2-bromobutane','2-Bromobutane.'),F('2-butene-major 1-butene-minor','The two possible alkenes. The new double bond is shaded.'),[]),
  'Example 5: Naming a disubstituted benzene':(F('dichlorobenzene-q','The compound to name.'),F('1-3-dichlorobenzene','The ring numbered from one Cl to the other.'),[('A benzene ring has Cl atoms on carbons 1 and 3. Give the IUPAC and ortho/meta/para names.','Name the compound shown. Give both the IUPAC name and the ortho/meta/para name.')])},
}
# draw-it questions: page -> [(text that starts the insertion point, where 'before'/'after', figure, expected copies)]
QA={
'597060':[('Four segments make five carbons, and the first corner is carbon 2.','after',F('2-pentanol','Four segments, with OH on the first corner.')),
          ('A zigzag of three segments with one short line added at the second carbon: five carbons and four lines.','after',F('2-methylbutane','Five carbons and four lines.'))],
'597063':[('12 valence electrons (4 + 2 + 6). C is double-bonded to O and single-bonded to two H. Oxygen has 2 lone pairs.','after',F('formaldehyde','Formaldehyde (methanal).')),
          ('(a) CH<sub>3</sub>COCH<sub>3</sub>; a ketone (C=O with a carbon on each side).','before',F('acetone','Acetone as a line structure.')),
          ('(a) Draw two ethanol molecules so that the H of one O&ndash;H','before',F('imf-ethanol imf-chloromethane imf-pentane','Sample sketches. Each dashed line is an attraction between molecules, not a bond.'))],
'597068':[('A zigzag of four segments (five carbons) with one short line on the middle carbon. It is 3-methylpentane.','after',F('3-methylpentane','Five carbons in the chain and one branch.'))],
'597074':[('CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>CH<sub>3</sub> (pentane); CH','before',F('pentane 2-methylbutane 2-2-dimethylpropane','The three isomers of C<sub>5</sub>H<sub>12</sub>.'))],
'597075':[('Any two of: 1-bromobutane','before',F('1-bromobutane 2-bromobutane bromo-isobutyl 2-bromo-2-methylpropane','The four isomers of C<sub>4</sub>H<sub>9</sub>Br.')),
          ('Four. Put both chlorines on the same carbon','before',F('1-1-dichloropropane 2-2-dichloropropane 1-2-dichloropropane 1-3-dichloropropane','The four isomers of C<sub>3</sub>H<sub>6</sub>Cl<sub>2</sub>.'))],
'597086':[('1,4-dimethylbenzene (<em>p</em>-dimethylbenzene','before',F('p-xylene','<em>p</em>-Xylene.'))],
'597087':[('1,2-dichlorocyclohexane (one Cl on each former double-bond carbon).','after',F('1-2-dichlorocyclohexane','The product.')),
          ('(a) A five-carbon zigzag with the first bond drawn double','before',F('4-methyl-1-pentene-plain 4-methyl-2-pentanol','The alkene in (a) and the product in (c).'))]}
WORD={'597063':[('Sketch (or describe in words) each intermolecular attraction','Sketch each intermolecular attraction')],'597068':[('Describe the line-angle drawing of CH','Draw the line-angle structure of CH')]}
def close(t,i,tag='div'):
    n=0
    for g in re.finditer(r'<(/?)%s\b[^>]*>'%tag,t[i:]):
        n+=-1 if g.group(1) else 1
        if n==0: return i+g.end()
SOL=lambda b,s='Solution':'<details><summary>%s</summary><div>%s</div></details>'%(s,b.strip('\n'))
VOID=0
def author(t,title,v):
    pf,sf,ed=v; ks=['<p class="boxtitle">%s</p>'%x for x in {title,title.replace('&#39;',"'"),title.replace('&#39;','&rsquo;')}]; k=[x for x in ks if t.count(x)]; assert len(k)==1 and t.count(k[0])==1,(title,k)
    i=t.rindex('<div class="box-example"',0,t.index(k[0])); e=close(t,i); b=t[i:e]
    for a,c in ed: assert b.count(a)==1,(title,a); b=b.replace(a,c)
    m=re.search(r'<p(?: style="[^"]*")?><strong>Solution[.:]?</strong>(</p>)?',b); assert m,title
    head=b[:m.start()].rstrip('\n'); rest=b[m.end():]; assert rest.endswith('</div>'); rest=rest[:-6].strip('\n')
    if not m.group(1):
        rest=rest.lstrip(); rest=rest[4:] if rest.startswith('</p>') else '<p>'+rest
    return t[:i]+head+('\n'+pf if pf else '')+'\n'+SOL((sf+'\n' if sf else '')+rest)+'\n</div>'+t[e:]
H4=r'<h(?P<hh>[3-6])(?: class="editable")?[^>]*>(?:<span>)?Solution( [ab])?(?:</span>)?</h(?P=hh)>'
def source(p,t,v):
    for m in reversed(list(re.finditer(r'<section class="box-example">',t))):
        i=m.start(); e=close(t,i,'section'); b=t[i:e]; k=re.search(r'PageIndex\{(\d)\}',b); x=v.get('P'+k.group(1)) if k else None; o=b
        if p=='597058' and k.group(1)=='3': # the worked answer had spilled out below the box
            j=t.index('<p>Focus on the central atom, P that',e); j2=t.index('</ul>',j)+5; spill=t[j:j2].replace('<ul>','<ol start="2" style="list-style-type: lower-alpha;">').replace('</ul>','</ol>'); z=b.index('</ol>',b.index('Lewis diagram for PCl'))+5
            b=b[:z]+'\n'+spill+b[z:]; t=t[:e]+t[j2:].lstrip('\n')
        g=0
        if p=='597073' and k.group(1)=='1': # part b was nested inside part a
            a=b.index('<span id="Solution_b"></span>'); n0=b.index('<div class="mt-section">',a); n1=close(b,n0); b=b[:a]+'</div>'+b[a:n1]+b[n1:].replace('</div>','',1); 
        while True:
            q=re.search(r'(<span id="Solution[^"]*"></span>)?((?:</div>)?)<div class="mt-section">\s*'+H4,b)
            if not q: break
            s=b.index('<div class="mt-section">',q.start()); c=close(b,s); inner=b[q.end():c-6]
            fgt=(x[1]+'\n') if x and g==0 and x[1] else ''; pre=(x[0]+'\n') if x and g==0 and x[0] else ''
            tail=re.search(r'<span id="Solution_b"></span>\s*$',inner); tl=''
            if tail: inner=inner[:tail.start()]; tl=tail.group(0)
            lab='Solution'+(' (%s)'%q.group(4).strip() if q.group(4) else '')
            new=(q.group(1) or '')+pre+SOL(fgt+inner,lab)+tl
            b=b[:q.start()]+new+(q.group(2) or '')+b[c:] if q.group(2) else b[:q.start()]+new+b[c:]; g+=1
        if not g: # other forms
            q=re.search(H4,b) or re.search(r'<p[^>]*>(?:<span[^>]*>)+Solution(?:</span>)+</p>',b) or re.search(r'(?=<dl>\s*<dt><strong class="emphasis bold">Answer a)',b)
            assert q,(p,k.group(1),b[:300]); a=b.rindex('</dl>')+5 if b[q.start():q.start()+4]=='<dl>' else min(x for x in (b.rfind('</div></section>'),b.rfind('</section>')) if x>0)
            b=b[:q.start()]+SOL(b[q.end():a])+b[a:]
        t=t[:i]+b+t[i+len(o):]
    return t
P={}; T={}
for f in sorted(os.listdir(R+'pub/pages/live')):
    p=f[:6]
    if not '597053'<=p<='597089': continue
    o=t=open(L%p,encoding='utf-8').read(); v=EX.get(p,{})
    for ti,x in v.items():
        if not ti.startswith('P'): t=author(t,ti,x)
    # author examples that only need the button
    for ti in re.findall(r'<div class="box-example"[^>]*>\s*<p class="boxtitle">([^<]*(?:<[^>]*>[^<]*)*?)</p>',t):
        k='<p class="boxtitle">%s</p>'%ti; i=t.index(k); e=close(t,t.rindex('<div class="box-example"',0,i))
        if '<summary>Solution' not in t[i:e]: t=author(t,ti,('','',[]))
    t=source(p,t,v)
    for a,c in WORD.get(p,[]): n=t.count(a); assert n>=1,(p,a); t=t.replace(a,c)
    for a,w,fg in QA.get(p,[]):
        ix=[m.start() for m in re.finditer(re.escape(a),t)]; print(p,'copies',len(ix),a[:40]); assert len(ix)==2,(p,len(ix),a)
        for i in reversed(ix):
            if w=='after': j=i+len(a); t=t[:j]+fg+t[j:]
            else:
                j=i
                while t[j-1]!='>': j-=1
                op=t.rfind('<',0,j); j=op if re.match(r'<p\b',t[op:j]) else j; t=t[:j]+fg+t[j:]
    if t!=o:
        if 'details > summary' not in t: t=STY+t; T[p]=1
        P[p]=(o,t)
al=''.join(t for o,t in P.values()); mis=[n for n in FIG if 'batchFI/%s.svg'%n not in al]; assert not mis,mis
os.makedirs(R+'fi/preview',exist_ok=True); H={}
for x in os.listdir(R+'fi/preview'): os.remove(R+'fi/preview/'+x)
for p,(o,t) in P.items():
    open(R+'fi/preview/%s.html'%p,'w',encoding='utf-8').write(t); n=lambda x,g:(len(re.findall('<%s\\b'%g,x))-x.count('</%s>'%g))
    H[p]={'before':sha(o),'after':sha(t),'solutions':t.count('<summary>Solution'),'figures':t.count('batchFI/')}
    print(p,'sol',H[p]['solutions'],'of',len(re.findall('class="box-example"',t)),'figs',H[p]['figures'],'style+' if p in T else '',[(g,n(o,g),n(t,g)) for g in ('div','section','p','ol','ul','li','details','figure') if n(o,g)!=n(t,g)])
json.dump({'pages':H},open(R+'fi/batchFI_2026-12-23.json','w'),indent=1); print(len(P),'pages; solutions',sum(h['solutions'] for h in H.values()),'figures',sum(h['figures'] for h in H.values()),len(FIG),'files')
