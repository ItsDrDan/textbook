"""Batch FM: Chapters 14 and 15 examples show their structures; each solution opens with a Solution button.
python3 build.py <textbook clone>"""
import re,json,hashlib,sys,os,html,shutil
C=sys.argv[1].rstrip('/')+'/'; HERE=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(HERE,'..',''); sys.path.insert(0,HERE)
from draw import FIG
L=C+'pages/live/%s.html'; B='https://itsdrdan.github.io/textbook/figures/'; sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
FH={'D-glucose':(224,282,'Fischer projection of D-glucose, 6 carbons: C1 at the top is CHO, then the OH groups are right on C2, left on C3, right on C4, right on C5, and C6 at the bottom is CH2OH.')}
s=open(C+'figures/batchFH/D-glucose.svg').read(); m=re.search(r'width="(\d+)" height="(\d+)"',s); FH['D-glucose']=(int(m[1]),int(m[2]),FH['D-glucose'][2]); s,k=re.subn(r'<rect [^>]*fill="#ffe08a"[^>]*/>','',s); assert k==1   # the Chapter 8 drawing shades the C5 OH; no meaning here
open(D+'figs/D-glucose.svg','w').write(s); FIG['D-glucose']=FH['D-glucose']
used=set()
def fig(names,cap):
    im=''
    for n in names.split():
        w,h,a=FIG.get(n) or FH[n]; used.add(n); a.encode('ascii'); im+='<img alt="%s" width="%d" height="%d" style="display:inline-block;max-width:100%%;height:auto;margin:4px 8px;" src="%s%s/%s.svg" />'%(html.escape(a,quote=True),w,h,B,'batchFM' if n in FIG else 'batchFH',n)
    return '<figure class="figure" style="text-align:center;">%s<figcaption>%s (Structures: Daniel Kwasniewski, CC BY 4.0.)</figcaption></figure>'%(im,cap)
RR=' Only the part of the molecule that reacts is drawn; R is the rest.'
SPL=lambda f:'</p>\n'+f+'\n<p>'
# page -> title -> (figure after the problem, figure at the top of the solution, [(old,new)] in the whole example)
N=(None,None,[]); fad=lambda x:('fadh2%s fad%s'%(x,x))
EX={
'597200':{'Example 1: Carbon balance of one glucose':(fig('D-glucose','D-Glucose, open chain, with its six carbons numbered.'),fig('pyruvate-coo acetyl-coa-hl','Left: the shaded COO<sup>&minus;</sup> carbon of pyruvate leaves as CO<sub>2</sub>. Right: acetyl CoA brings two carbons (shaded) into the cycle, and each turn releases two CO<sub>2</sub>.'),[])},
'597201':{'Example 1: Oxidized or reduced?':(fig('fadh2 fad','(a) FADH<sub>2</sub> &rarr; FAD.'+RR)+'\n'+fig('nad nadh','(b) NAD<sup>+</sup> &rarr; NADH.'+RR),None,[
  ('(a) Loses H and electrons: <strong>oxidized</strong>. ','(a) Loses H and electrons: <strong>oxidized</strong>.'+SPL(fig('fadh2-hl fad-hl','FADH<sub>2</sub> carries two H atoms (shaded). In FAD both are gone, and the two N atoms (shaded) have double bonds instead.'))),
  ('(b) Gains H and electrons: <strong>reduced</strong>.</p>','(b) Gains H and electrons: <strong>reduced</strong>.</p>\n'+fig('nad-hl nadh-hl','The top carbon of the ring has one H (shaded) in NAD<sup>+</sup> and two in NADH.'))])},
'597204':{'Example 1: Muscle versus liver':N,
 'Example 2: Starting partway through':(fig('acetyl-coa pyruvate','(a) Acetyl CoA. (b) Pyruvate; one glucose gives two of these.'),None,[]),
 'Example 3: One mole of glucose with and without oxygen':(fig('D-glucose','D-Glucose, open chain.'),fig('pyruvate-hl lactate-hl','Pyruvate &rarr; lactate. The shaded C=O gains hydrogen from NADH and becomes CH(OH).'),[]),
 'Example 4: Reading the burrito&rsquo;s label':N},
'597205':{'Example 1: ATP per acetyl CoA':(fig('acetyl-coa','Acetyl CoA.'),None,[]),'Example 2: Food energy':N,
 'Example 3: Classify a cycle step':(fig('succinate fumarate malate alpha-ketoglutarate succinyl-coa','The five molecules in these steps.'),None,[
  ('using','using')]),
 'Example 4: Predict the effect of cyanide':N,
 'Example 5: Follow the electrons':(fig('fadh2 fad','FADH<sub>2</sub> &rarr; FAD.'+RR),fig('fadh2-hl fad-hl','FADH<sub>2</sub> gives up two H atoms (shaded). In FAD the two shaded N atoms have double bonds instead.'),[]),
 'Example 6: Read the energy state':N},
'597208':{'Example 1: Transamination':(fig('alanine akg','Alanine and &alpha;-ketoglutarate.'),fig('pyruvate-hl glutamate-hl','The products. Pyruvate has the C=O (shaded) where alanine had its amino group. Glutamate has the amino group (shaded carbon) where &alpha;-ketoglutarate had its C=O.'),[])},
'597209':{'Example 1: The full ATP tally for palmitic acid (16 C)':(fig('palmitic-acid','Palmitic acid.'),fig('palmitic-acid-cut','Slice the chain every two carbons from the COOH end. Each cut is one repetition of &beta;-oxidation, and each piece becomes one acetyl CoA.'),[]),
 'Example 2: Carbs versus fat, carbon for carbon':(fig('stearic-acid D-glucose','Stearic acid and D-glucose.'),fig('stearic-acid-cut','Eight cuts are 8 repetitions of &beta;-oxidation; nine pieces are 9 acetyl CoA.'),[])},
'597212':{'Example 1: Predict the state of adipose tissue':N,'Example 2: How much energy is in 1 kg of body fat?':N,'Example 3: Why does an insulin-deficient patient lose weight and make ketones?':N},
'597213':{'Example: Reading the anion gap in DKA':(None,fig('acetoacetate-coo beta-hydroxybutyrate-coo acetone','The three ketone bodies. Acetoacetate and &beta;-hydroxybutyrate each have a carboxylate ion, COO<sup>&minus;</sup> (shaded). Acetone has none.'),[])},
'597215':{'Example 1: Predict the nitrogen balance':N},
'597216':{'Example 1: Classify the reactions of the urea cycle':(fig('urea','Urea. The structures for steps 1 to 4 are drawn above, under &ldquo;The four steps up close.&rdquo;'),fig('urea-hl','Where the two nitrogen atoms (shaded groups) come from.'),[])},
'597218':{'Example 1: &beta;-Oxidation of lauric acid (12 C)':(fig('lauric-acid','Lauric acid.'),fig('lauric-acid-cut','Each cut is one cycle of &beta;-oxidation, and each piece becomes one acetyl CoA.'),[]),
 'Example 2: Comparing fuels':(fig('hexanoic-acid D-glucose','Hexanoic acid and D-glucose.'),fig('hexanoic-acid-cut','Two cuts are 2 cycles; three pieces are 3 acetyl CoA.'),[]),
 'Example 3: Set up the table for ketogenesis':(fig('acetyl-coa acetoacetyl-coa','(a) Acetyl CoA and acetoacetyl CoA.')+'\n'+fig('acetoacetate beta-hydroxybutyrate','(b) Acetoacetate and &beta;-hydroxybutyrate.'),None,[
  ('Two steps are described in words.','Two steps are described in words, and the molecules are shown below.'),
  ('no coenzyme is consumed. (b)','no coenzyme is consumed.'+SPL(fig('acetyl-coa-ch3 acetoacetyl-coa-hl','The CH<sub>3</sub> of one acetyl CoA (shaded) becomes the shaded CH<sub>2</sub>. It is now bonded to the C=O (shaded) of the other acetyl group.'))+'(b)'),
  ('NADH &rarr; NAD<sup>+</sup>. The pathway','NADH &rarr; NAD<sup>+</sup>.'+SPL(fig('acetoacetate-hl beta-hydroxybutyrate-hl','The shaded ketone C=O becomes the shaded 2&deg; alcohol, CH(OH).'))+'The pathway'),
  ('decarboxylation to acetone.</p>','decarboxylation to acetone.</p>\n'+fig('acetone','Acetone, 3 carbons.'))]),
 'Example 4: Lipogenesis is not &beta;-oxidation in reverse':(fig('acetoacetyl-acp','Acetoacetyl ACP.'),fig('acetoacetyl-acp-hl beta-hydroxybutyryl-acp-hl','The shaded C=O on the &beta; carbon becomes the shaded 2&deg; alcohol, CH(OH).'),[
  ('Only the first step of each, condensation versus thiolysis, is not a mirror image','Only the remaining step of each, condensation (lipogenesis step 1) versus thiolysis (&beta;-oxidation step 4), is not a mirror image')])}}
EX['597205']['Example 3: Classify a cycle step'][2][:]=[
  ('FADH<sub>2</sub>. (b) H and OH','FADH<sub>2</sub>.'+SPL(fig('succinate-hl fumarate-hl','(a) Succinate &rarr; fumarate. The two shaded CH<sub>2</sub> carbons each lose an H and form C=C.'))+'(b) H and OH'),
  ('with no coenzyme. (c)','with no coenzyme.'+SPL(fig('fumarate-hl malate-hl','(b) Fumarate &rarr; malate. The shaded C=C gains H on one carbon and OH on the other.'))+'(c)'),
  ('CoA&ndash;SH. (d)','CoA&ndash;SH.'+SPL(fig('alpha-ketoglutarate-hl succinyl-coa-hl','(c) &alpha;-Ketoglutarate &rarr; succinyl CoA. The shaded COO<sup>&minus;</sup> leaves as CO<sub>2</sub>, and the shaded C=O is now bonded to S&ndash;CoA.'))+'(d)'),
  ('substrate-level phosphorylation.</p>','substrate-level phosphorylation.</p>\n'+fig('succinyl-coa-hl succinate-coo','(d) Succinyl CoA &rarr; succinate. The shaded thioester becomes the shaded COO<sup>&minus;</sup>.'))]
# practice answers: page -> [(first words of the answer, figure)]; every answer is on the page twice (button and printed key)
PR={'597206':[('Isomerization (the OH moves from one carbon to the next',fig('citrate-hl isocitrate-hl','Citrate &rarr; isocitrate. The shaded OH moves to the next carbon.')),
  ('F<sub>0</sub> is the channel through which',fig('atp-synthase','ATP synthase, simplified.'))],
'597219':[('Oxaloacetate and glutamate.',fig('oxaloacetate-hl glutamate-hl','Oxaloacetate has the new C=O (shaded). Glutamate has the amino group (shaded carbon).')),
  ('pyruvate + glutamate<',fig('pyruvate-hl glutamate-hl','Pyruvate has the new C=O (shaded). Glutamate has the amino group (shaded carbon).')),
  ('oxaloacetate + glutamate<',fig('oxaloacetate-hl glutamate-hl','Oxaloacetate has the new C=O (shaded). Glutamate has the amino group (shaded carbon).')),
  ('B. Step 2 is hydration: water adds',fig('beta-hydroxyacyl-coa-hl','The product. The 2&deg; alcohol, CH(OH), is on the &beta; carbon (shaded).')),
  ('(a) Urea is a <strong>diamide',fig('urea','Urea.')),
  ('(a) Condensation, then cleavage.',fig('hmg-coa-hl acetoacetate','Cleavage: the shaded part of HMG-CoA leaves as acetyl CoA, and the rest becomes acetoacetate.')+'\n'+fig('acetoacetate-hl beta-hydroxybutyrate-hl acetone','What happens next: the shaded C=O of acetoacetate is reduced to CH(OH) in &beta;-hydroxybutyrate, or acetoacetate loses its COO<sup>&minus;</sup> as CO<sub>2</sub> to give acetone.')),
  ('(a) Acetoacetate: a <strong>ketone and',fig('acetoacetate-two beta-hydroxybutyrate-two acetone-hl','Functional groups shaded. Acetoacetate: carboxylate and ketone. &beta;-Hydroxybutyrate: carboxylate and 2&deg; alcohol. Acetone: ketone.')),
  ('(a) A <strong>transamination</strong>: the <strong>amino',fig('alanine-hl akg-hl','Before: alanine has the amino group (shaded carbon), and &alpha;-ketoglutarate has the C=O (shaded).')+'\n'+fig('pyruvate-hl glutamate-hl','After: pyruvate has the C=O (shaded), and glutamate has the amino group (shaded carbon).'))]}
# figures added to practice PROBLEMS: page -> [(last words of the problem paragraph, figure)]
PQ={'597206':[('what does that predict about its ATP value relative to NADH?</p>',fig('electron-transport','The electron transport chain. Black arrows: electrons. Red arrows: H<sup>+</sup> leaving the matrix.'))],
'597219':[('undergoes step 2 of &beta;-oxidation. Which product forms?</p>',fig('trans-enoyl-coa','The <em>trans</em>-enoyl CoA. The &alpha; carbon is next to the C=O, and the &beta; carbon is next to R.')),
  ('under two different circumstances, and what type of reaction is each?</p>',fig('acetoacetyl-coa acetyl-coa hmg-coa acetoacetate','The molecules in this step.')),
  ('lower blood pH, and which one is exhaled?</p>',fig('acetoacetate beta-hydroxybutyrate acetone','The three ketone bodies.')),
  ('which vitamin supplies the coenzyme, and what is the class of the enzyme?</p>'.replace('which','Which'),fig('alanine akg','The reactants, alanine and &alpha;-ketoglutarate.')+'\n'+fig('pyruvate glutamate','The products, pyruvate and glutamate.'))]}
def close(t,i,tag='div'):
    n=0
    for g in re.finditer(r'<(/?)%s\b[^>]*>'%tag,t[i:]):
        n+=-1 if g.group(1) else 1
        if n==0: return i+g.end()
def example(t,title,v):
    pf,sf,ed=v; k='<div class="box-example">\n<p class="boxtitle">%s</p>'%title; assert t.count(k)==1,(title,t.count(k))
    i=t.index(k); e=close(t,i); b=t[i:e]
    for a,c in ed: assert b.count(a)==1,(title,a,b.count(a)); b=b.replace(a,c)
    m=re.findall(r'<p(?: style="[^"]*")?><strong>Solution\.</strong>(?:</p>)?',b); assert len(m)==1,(title,m); j=b.index(m[0])
    head=b[:j].rstrip('\n'); rest=b[j+len(m[0]):]; assert rest.endswith('</div>'); rest=rest[:-6].strip('\n')
    if not m[0].endswith('</p>'): rest='<p>'+rest.lstrip()
    return t[:i]+head+('\n'+pf if pf else '')+'\n<details><summary>Solution</summary><div>'+(sf+'\n' if sf else '')+rest+'</div></details>\n</div>'+t[e:]
P={}; H={}; BX=[]
for p in sorted(set(EX)|set(PR)):
    o=t=open(L%p,encoding='utf-8').read(); assert 'details > summary' in t
    n=t.count('<div class="box-example">'); assert n==len(EX.get(p,{})),(p,n)
    for ti,x in EX.get(p,{}).items(): t=example(t,ti,x); i=t.index('<p class="boxtitle">%s</p>'%ti)-len('<div class="box-example">\n'); BX.append((p,t[i:close(t,i)]))
    keys=[]
    for a,f in PR.get(p,[]):
        ix=[m.start() for m in re.finditer(re.escape('<div>'+a),t)]; assert len(ix)==2,(a,len(ix))
        for i in reversed(ix): t=t[:i+5]+f+'\n'+t[i+5:]
        keys.append(f+'\n'+a)
    for a,f in PQ.get(p,[]): assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,a+'\n'+f); keys.append(a)
    for i in sorted({t.rfind('<div class="box-exercise">',0,t.index(k)) for k in keys}): BX.append((p,t[i:close(t,i)]))
    P[p]=t; open(D+'preview/%s.html'%p,'w',encoding='utf-8').write(t); H[p]={'before':sha(o),'after':sha(t),'solutions':t.count('<summary>Solution<'),'figures':t.count('batchFM/')+t.count('batchFH/')-o.count('batchFH/')}; print(p,H[p]['solutions'],H[p]['figures'])
json.dump({'pages':H},open(D+'batchFM_2026-12-23.json','w'),indent=1)
for f in os.listdir(D+'figs'):
    if f[:-4] not in used: os.remove(D+'figs/'+f); print('unused, removed',f)
CSS='body{font:17px/1.5 Arial,sans-serif;max-width:860px;margin:auto;padding:16px;color:#222}.box-example,.box-exercise{background:#eff7fd;border-left:5px solid #1c75bc;padding:10px 16px;margin:18px 0;border-radius:6px}.boxtitle{font-size:1.25em;margin:.2em 0;color:#1b4a4a;font-weight:700}summary{display:inline-block;padding:10px 16px;border:1.5px solid #2f6f9f;border-radius:8px;background:#fff;color:#1d4f7a;font-weight:600;cursor:pointer}figcaption{font-size:.85em}img{max-width:100%;height:auto}figure{margin:10px 0}table{border-collapse:collapse}td,th{border:1px solid #9bb;padding:4px 8px}'
r='<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Chapters 14 and 15 examples: draft</title><style>'+CSS+'</style></head><body><h1>Chapters 14 and 15 examples: draft for review</h1><p>Not published. Tap Solution or Answer to open each one.</p>'
last=''
for p,b in BX:
    if p!=last: ch='14' if p<'597207' else '15'; r+='<h2>Chapter %s, <a href="https://chem.libretexts.org/@go/page/%s">page %s</a></h2>'%(ch,p,p); last=p
    r+=re.sub(re.escape(B)+r'batchF[MH]/','figs/',b).replace('href="/@go','href="https://chem.libretexts.org/@go')
open(D+'REVIEW.html','w',encoding='utf-8').write(r+'</body></html>'); print(len(BX),'boxes',len(used),'pictures')
# last drawing step: no paint-order (the PDF maker erases those letters)
import subprocess
subprocess.run([os.path.expanduser('~/.local/node/bin/node'),D+'../examples-kit/printsafe.js',D+'figs',D+'figs',C],check=True)
assert not [f for f in os.listdir(D+'figs') if 'paint-order' in open(D+'figs/'+f).read()]
