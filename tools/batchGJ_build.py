"""Batch GJ: three word maps redrawn (11.7.2, 13.7.2, 15.9.1) and four page gaps closed in print (9.1, 13.5, 15.5, 15.9).
Print sizes: a drawing that no longer fits under the text before it prints smaller (dd-h..), or floats to the next page top so the text after it fills the space (dd-pfloat).
python3 tools/batchGJ_build.py <outdir>"""
import re,sys,json,html,os
A=json.load(open('tools/batchGJ_alts.json')); B='https://itsdrdan.github.io/textbook/figures/batchGJ/'; CR=' (Diagram: Daniel Kwasniewski, CC BY 4.0.)'
rd=lambda f:open(f,newline='',encoding='utf-8').read(); IDS=['597144','597172','597193','597196','597213','597216']; S={p:rd(f'pages/live/{p}.html') for p in IDS}; OLD=dict(S)
def rep(p,a,b): assert S[p].count(a)==1,(p,S[p].count(a),a[:70]); S[p]=S[p].replace(a,b)
FIG=re.compile(r'<figure[^>]*>(?:(?!</figure>).)*?</figure>',re.S)
def one(p,key): m=[x for x in FIG.finditer(S[p]) if key in x[0]]; assert len(m)==1,(p,key,len(m)); return m[0]
def redraw(p,key,n):  # new drawing, same caption; a style block inside the old figure stays
    m=one(p,key); old=m[0]; cap=re.search(r'<figcaption>.*?</figcaption>',old,re.S)[0]; assert CR.strip() in cap; st=''.join(re.findall(r'<style.*?</style>',old,re.S))
    a=html.escape(A[n]); lab=html.escape(' '.join(A[n].split()[:9]))+'&hellip;'
    new=f'<figure class="figure">{st}<span class="fig-scroll-hint" style="display:none">Swipe sideways to see the whole figure.</span><div class="fig-scroll" tabindex="0" role="region" aria-label="Scroll sideways: {lab}"><img class="fig-w780" alt="{a}" width="760" style="max-width:100%;height:auto;" src="{B}{n}.svg" /></div>{cap}</figure>'
    S[p]=S[p][:m.start()]+new+S[p][m.end():]; assert '.fig-scroll-hint {' in S[p]
def css(p,rule):  # into the last style block, after the dd-tall rule
    t='max-height: 8.2in !important; } }'; i=S[p].rindex(t)+len(t); assert '<style' not in S[p][i:]; S[p]=S[p][:i]+' @media print { '+rule+' }'+S[p][i:]
def smaller(p,key,inch):
    c='dd-h'+str(inch).replace('.',''); m=one(p,key); assert m[0].count('class="dd-tall ')==1; S[p]=S[p][:m.start()]+m[0].replace('class="dd-tall ',f'class="dd-tall {c} ')+S[p][m.end():]
    css(p,f'img.dd-tall.{c} {{ max-height: {inch}in !important; }}')
redraw('597172','glycogen-control.svg','glycogen-hormones'); redraw('597196','fig-p597196-1-1','glycogen-map'); redraw('597216','fig-p597216-2.svg','urea-cycle-map')
rep('597196','Glycogenesis (left, down) activates','Glycogenesis (top) activates'); rep('597196','glycogenolysis (right, up) uses','glycogenolysis (bottom) uses')
smaller('597144','arachidonic-prostaglandins',5.7); smaller('597193','glycolysis-control',6.65); smaller('597213','ketogenesis',6.4)
m=re.search(r'<p>In one sentence: when the cell has plenty of energy(?:(?!</p>).)*</p>\s*',S['597193'],re.S); S['597193']=S['597193'].replace(m[0],''); g=one('597193','glycolysis-control'); S['597193']=S['597193'][:g.end()]+'\n\n'+m[0].strip()+S['597193'][g.end():]  # the summary now follows the drawing
for p,key in (('597216','batchFZ/urea-cycle.svg'),('597193','glycolysis-control')):  # in 13.5 only a fallback, in case the drawing does not fit
    m=one(p,key); assert m[0].startswith('<figure class="figure">'); S[p]=S[p][:m.start()]+m[0].replace('<figure class="figure">','<figure class="figure dd-pfloat">',1)+S[p][m.end():]
    css(p,'figure.dd-pfloat { float: top unless-fit; }')
o=sys.argv[1]; os.makedirs(o,exist_ok=True)
for p in IDS: assert S[p]!=OLD[p]; open(f'{o}/{p}.html','w',newline='',encoding='utf-8').write(S[p]); print(p,len(OLD[p]),len(S[p]))
