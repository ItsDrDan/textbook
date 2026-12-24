"""Batch GH: activation and inhibition drawn on the pathways (11.6, 13.5, 13.7, 13.8, 14.3, 14.4, 15.6). Private copies only.
python3 tools/batchGH_build.py <outdir> <GE copy of 597171> <GB copy of 597203>   "before" in the JSON is the live page."""
import re,json,hashlib,html,os,sys
O=sys.argv[1]; os.makedirs(O+'/preview',exist_ok=True); A=json.load(open('tools/batchGH_alts.json')); B='https://itsdrdan.github.io/textbook/figures/batchGH/'
CR=' (Diagram: Daniel Kwasniewski, CC BY 4.0.)'
def F(n,cap,w=680):
    a=html.escape(A[n]); lab=html.escape(' '.join(A[n].split()[:9]))+'&hellip;'
    return f'<figure class="figure"><span class="fig-scroll-hint" style="display:none">Swipe sideways to see the whole figure.</span><div class="fig-scroll" tabindex="0" role="region" aria-label="Scroll sideways: {lab}"><img class="fig-w780" alt="{a}" width="{w}" style="max-width:100%;height:auto;" src="{B}{n}.svg" /></div><figcaption>{cap}{CR}</figcaption></figure>'
IDS=['597171','597193','597196','597197','597202','597203','597214']; rd=lambda f:open(f,newline='',encoding='utf-8').read(); OLD={p:rd(f'pages/live/{p}.html') for p in IDS}
BASE={'597171':sys.argv[2],'597203':sys.argv[3]}; S={p:rd(BASE[p]) if p in BASE else OLD[p] for p in IDS}  # these two build on the drafts of batches GE and GB
def rep(p,a,b): assert S[p].count(a)==1,(p,S[p].count(a),a[:70]); S[p]=S[p].replace(a,b)
def swap(p,key,new):  # the whole <figure> that holds key
    m=[x for x in re.finditer(r'<figure[^>]*>(?:(?!</figure>).)*?</figure>',S[p],re.S) if key in x.group(0)]; assert len(m)==1,(p,key,len(m)); S[p]=S[p][:m[0].start()]+new+S[p][m[0].end():]
def dropimg(p,key): m=[x for x in re.finditer(r'<img[^>]*>',S[p]) if key in x.group(0)]; assert len(m)==1; S[p]=S[p].replace(m[0].group(0),'')
N='\\(\\PageIndex{%d}\\)'; ce=lambda x:'\\(\\ce{%s}\\)'%x

def after(p,key,new):  # after the paragraph that holds key
    m=[x for x in re.finditer(r'<p[^>]*>(?:(?!</p>).)*?</p>',S[p],re.S) if key in x.group(0)]; assert len(m)==1,(p,key,len(m)); S[p]=S[p][:m[0].end()]+'\n\n'+new+S[p][m[0].end():]
KEY=' Green + with an arrow turns an enzyme on; red &minus; with a flat bar turns it off.'
m=re.search(r'<figcaption>(Figure \\\(\\PageIndex\{1\}\\\): <strong>Allosteric inhibitors and activators.*?) \(Figure 6\.18 from .*?</figcaption>',S['597171'],re.S); swap('597171','fig-p597171-allosteric',F('allosteric-control',m.group(1)))
after('597193','Hormonal control of the same enzymes',F('glycolysis-control','Where glycolysis is switched on and off.'+KEY))
m=re.search(r'<figcaption>(Figure 13\.7\.3: .*?) \(Diagram: Daniel Kwasniewski, CC BY 4\.0\.\)</figcaption>',S['597196'],re.S); swap('597196','fig-p597196-2-1',F('glycogen-switch',m.group(1)))
rep('597197','<p>The pattern mirrors Section 13.7 exactly.',F('glycolysis-gluconeogenesis-control','Two of the switch points from Table 13.8.2, with structures.'+KEY+' The hormones change PEP carboxykinase slowly, by changing how much of it the cell makes.')+'\n<p>The pattern mirrors Section 13.7 exactly.')
rep('597202','<p>So the cycle is slowed by high ATP and NADH','<p>The step that feeds the cycle is controlled too: when acetyl CoA and NADH pile up, they inhibit pyruvate dehydrogenase (Section 14.1).</p>\n<p>So the cycle is slowed by high ATP and NADH')
after('597202','So the cycle is slowed by high ATP and NADH',F('citric-acid-cycle-control','Where the citric acid cycle is switched on and off.'+KEY))
m=re.search(r'<p[^>]*>Because the chain is one line, blocking any station(?:(?!</p>).)*</p>',S['597203'],re.S); S['597203']=S['597203'][:m.end()]+'\n\n'+F('electron-transport-control','What speeds electron transport (ADP), what blocks it, and what uncouples it from making ATP.')+S['597203'][m.end():]
after('597214','(feedback inhibition)',F('fat-build-or-burn','The same signals switch the body between building fat and burning it.'+KEY))
h=lambda x:hashlib.sha256(x.encode()).hexdigest(); J={'batch':'GH','pages':{}}
for p in IDS: assert '.fig-scroll-hint {' in S[p],p; open(f'{O}/preview/{p}.html','w',newline='',encoding='utf-8').write(S[p]); J['pages'][p]={'before':h(OLD[p]),'after':h(S[p])}
json.dump(J,open(f'{O}/batchGH_2026-12-24.json','w'),indent=1); print(len(IDS),'pages')
