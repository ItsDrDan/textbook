"""Batch GB: older pictures replaced on 13.1, 13.4, 14.1, 14.2 and 14.4 (private copies only).
python3 tools/batchGB_build.py <outdir>  reads pages/live, writes <outdir>/preview/<id>.html and <outdir>/batchGB_2026-12-24.json"""
import re,json,hashlib,html,os,sys
O=sys.argv[1]; os.makedirs(O+'/preview',exist_ok=True); A=json.load(open('tools/batchGB_alts.json')); B='https://itsdrdan.github.io/textbook/figures/batchGB/'
CR=' (Diagram: Daniel Kwasniewski, CC BY 4.0.)'
def F(n,cap,w=680):
    a=html.escape(A[n]); lab=html.escape(' '.join(A[n].split()[:9]))+'&hellip;'
    return f'<figure class="figure"><span class="fig-scroll-hint" style="display:none">Swipe sideways to see the whole figure.</span><div class="fig-scroll" tabindex="0" role="region" aria-label="Scroll sideways: {lab}"><img class="fig-w780" alt="{a}" width="{w}" style="max-width:100%;height:auto;" src="{B}{n}.svg" /></div><figcaption>{cap}{CR}</figcaption></figure>'
IDS=['597188','597192','597200','597201','597203']; S={p:open(f'pages/live/{p}.html',newline='',encoding='utf-8').read() for p in IDS}; OLD=dict(S)
def rep(p,a,b): assert S[p].count(a)==1,(p,S[p].count(a),a[:70]); S[p]=S[p].replace(a,b)
def swap(p,key,new):  # the whole <figure> that holds key
    m=[x for x in re.finditer(r'<figure[^>]*>(?:(?!</figure>).)*?</figure>',S[p],re.S) if key in x.group(0)]; assert len(m)==1,(p,key,len(m)); S[p]=S[p][:m[0].start()]+new+S[p][m[0].end():]
def dropimg(p,key): m=[x for x in re.finditer(r'<img[^>]*>',S[p]) if key in x.group(0)]; assert len(m)==1; S[p]=S[p].replace(m[0].group(0),'')
N='\\(\\PageIndex{%d}\\)'; ce=lambda x:'\\(\\ce{%s}\\)'%x
def small(n,cap,w=460): return f'<figure class="figure"><img alt="{html.escape(A[n])}" width="{w}" style="max-width:100%;height:auto;" src="{B}{n}.svg" /><figcaption>{cap}{CR}</figcaption></figure>'
def after(p,key,new):  # put a figure after the paragraph that holds key, and take the old picture out of it
    m=[x for x in re.finditer(r'<p[^>]*>(?:(?!</p>).)*?</p>',S[p],re.S) if key in x.group(0)]; assert len(m)==1,(p,key,len(m)); S[p]=S[p][:m[0].end()]+'\n\n'+new+S[p][m[0].end():]; dropimg(p,key)
f1='Figure '+N%1
# 13.1
swap('597188','clipboard_e75db6b7c3c5b5',F('atp-cycle',f1+': '+ce('ATP &lt;=&gt; ADP')+' link the energy between energy-releasing reactions, such as the catabolism of food, to the energy-consuming process. The shaded phosphate is the one that moves.'))
m=re.search(r'<figcaption>(Figure \\\(\\PageIndex\{4\}\\\): Structure of coenzyme A.*?) \(NEUROtiker[^<]*?\)</figcaption>',S['597188'],re.S); swap('597188','clipboard_e93017bdfdb1',F('coenzyme-a',m.group(1)))
# 13.4: the structure version replaces both the old map and the box chart
swap('597192','clipboard_e7ff9ea8e0e3',F('pyruvate-fates',f1+': Metabolic fates of pyruvate, with structures. The two routes without O<sub>2</sub> stay in the cytosol. The liver can turn lactate back into pyruvate and then into glucose (gluconeogenesis).'))
swap('597192','batchFS/pyruvate-fates.svg','<p>All three fates are drawn with structures in '+f1+'. Only the aerobic route keeps the energy moving toward the citric acid cycle; the two anaerobic routes exist to regenerate NAD<sup>+</sup> so glycolysis can keep making ATP.</p>')
# 14.1
swap('597200','fig-p597200-acetyl-coa-v2',F('acetyl-coa',f1+': The structure of acetyl-coenzyme A (acetyl-CoA). Coenzyme A alone is drawn the same way in Section 13.1.'))
swap('597200','clipboard_e603a0fd',F('acetyl-coa-roles','Figure '+N%2+': Cell chemistry. Acetyl-CoA plays a variety of roles in cell chemistry. Shaded: the ester groups of fat.'))
# 14.2
swap('597201','fig-p597201-etc.jpg',F('electron-transport','Figure '+N%2+': The mitochondrial electron transport chain and ATP synthase. The red line shows the path of electrons.'))
# 14.4
q='597203'
swap(q,'clipboard_eaea1521',F('electron-transport',f1+': The mitochondrial electron transport chain, complexes I through IV, and production of '+ce('ATP')+' by '+ce('ATP')+'-synthase. The red line shows the path of electrons.'))
after(q,'clipboard_e0b07238',small('coenzyme-q','Coenzyme Q carries two electrons and two H<sup>+</sup>. Shaded: the two groups that change.',620))
after(q,'clipboard_e415dfa6',small('complex-1','Complex I. The red line shows the path of electrons.'))
after(q,'clipboard_e1bce789',small('complex-2','Complex II passes on electrons but does not pump H<sup>+</sup>.'))
after(q,'clipboard_e931bf55',small('complex-4','Complex IV. O<sub>2</sub> is used here.'))
m=re.search(r'<p[^>]*>Complex III, also known as(?:(?!</p>).)*</p>',S[q],re.S); S[q]=S[q][:m.end()]+'\n\n'+small('complex-3','Complex III passes electrons one at a time to cytochrome c.')+S[q][m.end():]
m=[x for x in re.finditer(r'<p[^>]*>(?:(?!</p>).)*?</p>',S[q],re.S) if 'clipboard_eb73030b' in x.group(0)]; assert len(m)==1; S[q]=S[q][:m[0].start()]+small('atp-synthase','The two parts of '+ce('ATP')+'-synthase.')+S[q][m[0].end():]
m=re.search(r' \(Diagrams of <a [^>]*Complex_I\.svg.*?via Wikimedia Commons\.\)',S[q],re.S); S[q]=S[q].replace(m.group(0),'')
rep(q,'Complex I is illustrated in the figure.','Complex I is illustrated in the figure below.')
swap(q,'etc_inner.svg','<p>Follow the whole route in '+f1+'. Electrons flow left to right from NADH or FADH<sub>2</sub> to O<sub>2</sub>; protons are pumped out by Complexes I, III and IV and return through ATP synthase.</p>')
# the swipe style (14.2 had none; on 13.4 it sat inside the chart that was removed) goes before the last closing tags, where LibreTexts keeps it
st=re.search(r'<style type="text/css">/\*<!\[CDATA\[\*/\.fig-scroll-hint.*?</style>',open('pages/live/597216.html',newline='',encoding='utf-8').read(),re.S).group(0)
for p in ('597192','597201'):
    if '.fig-scroll-hint {' in S[p]: continue
    m=re.search(r'(?:\s*</(?:div|section)>)+\s*$',S[p]); k=m.start() if m else len(S[p].rstrip('\n')); S[p]=S[p][:k]+'\n'+st+S[p][k:]
h=lambda x:hashlib.sha256(x.encode()).hexdigest(); J={'batch':'GB','pages':{}}
for p in IDS: open(f'{O}/preview/{p}.html','w',newline='',encoding='utf-8').write(S[p]); J['pages'][p]={'before':h(OLD[p]),'after':h(S[p])}
json.dump(J,open(f'{O}/batchGB_2026-12-24.json','w'),indent=1); print(len(IDS),'pages')
