"""Batch FH: Chapter 8 examples show their structures; each solution opens with a Solution button."""
import re,json,hashlib,sys,os,html
R='/private/tmp/claude-501/s/182245962834/scratchpad/'; sys.path.insert(0,R+'fh'); from draw import FIG
L=R+'pub/pages/live/%s.html'; U='https://itsdrdan.github.io/textbook/figures/batchFH/'
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
STY=re.match(r'<style type="text/css">.*?</style>\n?',open(L%'597169').read(),re.S).group(0); assert 'details > summary' in STY
def fig(names,cap):
    ent=lambda s:html.escape(s,quote=True).encode('ascii','xmlcharrefreplace').decode()
    im=''.join('<img alt="%s" width="%d" height="%d" style="display:inline-block;max-width:100%%;height:auto;margin:4px 8px;" src="%s%s.svg" />'%(ent(FIG[n][2].replace('α','alpha').replace('β','beta')),FIG[n][0],FIG[n][1],U,n) for n in names)
    return '<figure class="figure" style="text-align:center;">%s<figcaption>%s (Structures: Daniel Kwasniewski, CC BY 4.0.)</figcaption></figure>'%(im,cap)
# page -> example title -> (figure after the problem, figure at the top of the solution, [(old,new)])
D='&ndash;'; EX={'597134':{},
'597135':{'Example 1: Read a Fischer projection':(fig(['sugar-a'],'Sugar A.'),fig(['L-glucose','D-glucose'],'Sugar A is L-glucose. The OH on C5 (shaded) is on the left in L and on the right in D.'),
   [('A sugar is drawn as a Fischer projection: CHO at the top, then four chiral carbons with OH on the left (C2), right (C3), left (C4), and left (C5), and CH<sub>2</sub>OH at the bottom. Classify it, assign D or L, and decide how it is related to D-glucose.','Look at the Fischer projection of Sugar A. Classify it, assign D or L, and decide how it is related to D-glucose.')]),
  'Example 2: Draw the enantiomer':(fig(['D-mannose'],'D-Mannose.'),fig(['D-mannose','L-mannose'],'D-Mannose and its mirror image, L-mannose. Every OH changes sides.'),
   [('D-Mannose has the Fischer pattern left, left, right, right for the OH groups on C2&ndash;C5. Draw (describe) the Fischer projection of L-mannose','The Fischer projection of D-mannose is shown. Draw the Fischer projection of L-mannose')])},
'597137':{'Example 1: &alpha; or &beta;?':(fig(['sugar-b'],'Sugar B, a ring form of D-glucose.'),fig(['alpha-D-glucose-hl','beta-D-glucose-hl'],'Compare the two shaded groups: opposite sides is &alpha;, same side is &beta;. Sugar B is the &alpha; anomer.'),
   [('In a Haworth drawing of D-glucose, the CH<sub>2</sub>OH points up and the OH on C1 points down. Which anomer is it?','Sugar B is a Haworth drawing of D-glucose. Which anomer is it?')]),
  'Example 2: Haworth projection of a ketose':(fig(['D-fructose'],'D-Fructose, open chain.'),fig(['beta-D-fructose'],'&beta;-D-Fructose as a five-membered ring.'),
   [('The Fischer projection of D-fructose has CH<sub>2</sub>OH at C1, C=O at C2, and OH groups left (C3), right (C4), right (C5), with CH<sub>2</sub>OH at C6.','Start from the Fischer projection of D-fructose.')]),
  'Example 3: Haworth projection of an L sugar':(fig(['D-galactose'],'D-Galactose, open chain.'),fig(['L-galactose','alpha-L-galactose'],'Flip every center to get L-galactose, then draw the ring.'),
   [('Draw &alpha;-L-galactose.','Draw the Haworth projection of &alpha;-L-galactose. The Fischer projection of D-galactose is shown.')])},
'597138':{'Example 1: Reducing sugar?':(fig(['beta-D-glucose','beta-D-fructose','maltose','sucrose'],'Four sugars to test. In maltose and sucrose, the H atoms on the rings are left out.'),fig(['glucose-free','fructose-free','maltose-hl','sucrose-hl'],'Look for a free OH on the anomeric carbon. Glucose, fructose and maltose have one. Sucrose does not.'),[])},
'597139':{'Example 1: Read a disaccharide drawing':(None,'',[])},
'597141':{'Example 1: Classify and count chiral carbons':(fig(['D-ribose'],'D-Ribose, open chain.'),fig(['D-ribose-chiral'],'The three chiral carbons are shaded.'),
   [('D-ribose is an open-chain five-carbon sugar with a CHO at C1. Classify it and count its chiral carbons.','The Fischer projection of D-ribose is shown. Classify the sugar and count its chiral carbons.')]),
  'Example 2: Hydrolysis':(fig(['sucrose'],'Sucrose. The H atoms on the rings are left out.'),fig(['alpha-D-glucose','beta-D-fructose'],'The two products. In water, each one then forms a mixture of its &alpha; and &beta; forms.'),[]),
  'Example 3: Fischer to Haworth':(fig(['D-galactose'],'D-Galactose, open chain.'),fig(['beta-D-galactose','beta-D-glucose'],'&beta;-D-Galactose, with &beta;-D-glucose for comparison. Only the C4 OH (shaded) differs.'),
   [('starting from its Fischer projection (OH on C2 right, C3 left, C4 left, C5 right).','starting from its Fischer projection.')]),
  'Example 4: Condensation and hydrolysis of a glycosidic bond':(fig(['alpha-D-glucose'],'&alpha;-D-Glucose.'),fig(['maltose-hl'],'Maltose. The bridging O and the free OH on C1 of the right ring are shaded. The H atoms on the rings are left out.'),[]),
  'Example 5: Predict the oxidation or reduction product':(fig(['D-galactose'],'D-Galactose, open chain.'),fig(['galactonic','galacturonic','galactaric','galactitol'],'The four products. The ends that changed are shaded.'),[])}}
def close(t,i,tag='div'):
    n=0
    for g in re.finditer(r'<(/?)%s\b[^>]*>'%tag,t[i:]):
        n+=-1 if g.group(1) else 1
        if n==0: return i+g.end()
SOL=lambda b:'<details><summary>Solution</summary><div>'+b+'</div></details>'
def example(t,title,v):
    pf,sf,ed=v; k='<div class="box-example">\n<p class="boxtitle">%s</p>'%title; assert t.count(k)==1,title
    i=t.index(k); e=close(t,i); b=t[i:e]
    for a,c in ed: assert b.count(a)==1,(title,a); b=b.replace(a,c)
    m=re.search(r'<p(?: style="[^"]*")?><strong>Solution\.?</strong>(</p>)?',b); assert m,title
    head=b[:m.start()].rstrip('\n'); rest=b[m.end():]; assert rest.endswith('</div>'); rest=rest[:-6].strip('\n')
    if not m.group(1): rest='<p>'+rest.lstrip()
    if pf: head+='\n'+pf
    return t[:i]+head+'\n'+SOL((sf+'\n' if sf else '')+rest)+'\n</div>'+t[e:]
P={}
for p,v in EX.items():
    t=open(L%p,encoding='utf-8').read()
    for ti,x in v.items(): t=example(t,ti,x)
    # source-text examples: the h4 Solution block becomes the button
    while True:
        m=re.search(r'<span id="Solution(?:_\d+)?"></span><div class="mt-section"><h4 class="editable">Solution</h4>',t)
        if not m: break
        s=t.index('<div class="mt-section">',m.start()); e=close(t,s); inner=t[m.end():e-6]; t=t[:m.start()]+SOL(inner.strip('\n'))+t[e:]
    P[p]=t
# 8.69-8.72: draw, not describe
t=open(L%'597142',encoding='utf-8').read()
for a,c in [('Describe the Fischer projection of L-galactose','Draw the Fischer projection of L-galactose'),('Describe the Haworth projection of &alpha;-D-mannose','Draw the Haworth projection of &alpha;-D-mannose'),('Describe the Haworth projection of &beta;-L-glucose','Draw the Haworth projection of &beta;-L-glucose'),('Describe the five-membered Haworth ring of &alpha;-D-fructose','Draw the five-membered Haworth ring of &alpha;-D-fructose')]:
    print(t.count(a),a); assert t.count(a)>=1; t=t.replace(a,c)
for s,n,c in [('Flip every chiral center: CHO on top','L-galactose','L-Galactose.'),('Left &rarr; up, right &rarr; down: C2 OH up, C3 OH up','alpha-D-mannose','&alpha;-D-Mannose.'),('L-Glucose is the mirror image of D-glucose: left, right','beta-L-glucose','&beta;-L-Glucose.'),('The C5 OH adds to the C2 ketone, so the ring holds C2','alpha-D-fructose','&alpha;-D-Fructose.')]:
    ix=[m.start() for m in re.finditer(re.escape(s),t)]; print(len(ix),[t[i-45:i] for i in ix]); assert len(ix)==2
    for i in reversed(ix):
        j=i
        while t[j-1]!='>': j-=1
        o=t.rfind('<',0,j); tag=t[o:j]; at=o if tag.startswith('<p') else j; t=t[:at]+fig([n],c)+t[at:]
P['597142']=t
H={}; os.makedirs(R+'fh/preview',exist_ok=True)
for p,t in P.items():
    if 'details > summary' not in t: t=STY+t; print('button style added',p)
    o=open(L%p,encoding='utf-8').read(); open(R+'fh/preview/%s.html'%p,'w',encoding='utf-8').write(t); H[p]={'before':sha(o),'after':sha(t),'solutions':t.count('<summary>Solution'),'figures':t.count('batchFH/')}; print(p,H[p]['solutions'],H[p]['figures'],'div balance',len(re.findall('<div\\b',t))-t.count('</div>'),len(re.findall('<div\\b',o))-o.count('</div>'))
json.dump({'pages':H},open(R+'fh/batchFH_2026-12-23.json','w'),indent=1)
