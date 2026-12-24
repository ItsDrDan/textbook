"""Batch GE: eleven older pictures replaced on 10.5, 10.6, 10.8, 11.3, 11.4 and 11.6 (private copies only).
python3 tools/batchGE_build.py <outdir>  reads pages/live, writes <outdir>/preview/<id>.html and <outdir>/batchGE.json"""
import re,json,hashlib,html,os,sys
O=sys.argv[1]; os.makedirs(O+'/preview',exist_ok=True); A=json.load(open('tools/batchGE_alts.json')); B='https://itsdrdan.github.io/textbook/figures/batchGE/'
CR=' (Diagram: Daniel Kwasniewski, CC BY 4.0.)'
def F(n,cap,w=680,c='fig-w780'):
    a=html.escape(A[n])
    if c is None: return f'<figure class="figure"><img alt="{a}" width="{w}" style="max-width:100%;height:auto;" src="{B}{n}.svg" /><figcaption>{cap}{CR}</figcaption></figure>'
    lab=html.escape(' '.join(A[n].split()[:9]))+'&hellip;'
    return f'<figure class="figure"><span class="fig-scroll-hint" style="display:none">Swipe sideways to see the whole figure.</span><div class="fig-scroll" tabindex="0" role="region" aria-label="Scroll sideways: {lab}"><img class="{c}" alt="{a}" width="{w}" style="max-width:100%;height:auto;" src="{B}{n}.svg" /></div><figcaption>{cap}{CR}</figcaption></figure>'
IDS=['597158','597159','597161','597168','597169','597171']; S={p:open(f'pages/live/{p}.html',newline='',encoding='utf-8').read() for p in IDS}; OLD=dict(S)
def rep(p,a,b): assert S[p].count(a)==1,(p,S[p].count(a),a[:70]); S[p]=S[p].replace(a,b)
BALL=' (Figure from <em>The Basics of General, Organic, and Biological Chemistry</em> by Ball, Hill and Scott, CC BY-NC-SA 3.0.)'
def fig(p,key,n,old,*a):  # the whole <figure> that holds key: same caption, new picture and credit
    m=[x for x in re.finditer(r'<figure[^>]*>(?:(?!</figure>).)*?</figure>',S[p],re.S) if key in x.group(0)]; assert len(m)==1,(p,key,len(m)); g=m[0].group(0)
    cap=re.search(r'<figcaption>(.*?)</figcaption>',g,re.S).group(1); assert cap.endswith(old),cap[-160:]; S[p]=S[p][:m[0].start()]+F(n,cap[:-len(old)],*a)+S[p][m[0].end():]
def para(p,key,new):  # a centered paragraph that holds only the old picture
    m=[x for x in re.finditer(r'<p class="mt-align-center"><img[^>]*/></p>',S[p]) if key in x.group(0)]; assert len(m)==1,(p,key,len(m)); S[p]=S[p].replace(m[0].group(0),new)
# 10.5
fig('597158','476770','tertiary-interactions',BALL,600,'fig-w600')
para('597158','25925/disulfide.jpg',F('cystine','Two cysteines are oxidized to cystine. The new disulfide bond is shaded.',480,None))
# 10.6
para('597159','431793',F('peptide-bond-ala-gly','Alanine and glycine join, and water leaves. The heavy line is the new peptide bond.',480,None))
rep('597159','a peptide bond that links alanine and glycine is highlighted in a brown box in the above illustration.','a peptide bond that links alanine and glycine is shaded yellow in the above illustration.')
para('597159','512741',F('gly-his-lys','The tripeptide Gly-His-Lys. Its two peptide bonds are shaded.',600,'fig-w600'))
para('597159','431815',F('cystine','Two cysteines are oxidized to cystine. The new disulfide bond is shaded.',480,None))
para('597159','batchFB/aspartame.png',F('aspartame','Top: the dipeptide Asp-Phe. Bottom: aspartame, its methyl ester.',480,None))
# 10.8
fig('597161','432385','tertiary-interactions-full',' (Figure from <em>Introduction to Organic and Biochemistry</em> (Malik), public domain.)')
# 11.3
fig('597168','25932','rate-concentration',BALL,600,'fig-w600'); fig('597168','51947','rate-temperature-ph',BALL,600,'fig-w600')
# 11.4, 11.6
fig('597169','129753','competitive-malonate',BALL)
fig('597171','512745','feedback-isoleucine',' (Figure from <em>Fundamentals of General, Organic, and Biological Chemistry</em> (LibreTexts), CC BY-NC-SA 3.0.)')
# pages with no swipe-hint style yet (goes before the last style block, which must stay last: it holds the print rules)
st=re.search(r'<style type="text/css">/\*<!\[CDATA\[\*/\.fig-scroll-hint.*?</style>',open('pages/live/597216.html',newline='',encoding='utf-8').read(),re.S).group(0)
for p in IDS:
    if '.fig-scroll-hint {' not in S[p]: i=S[p].rindex('<style'); S[p]=S[p][:i]+st+'\n'+S[p][i:]; print('swipe style added',p)
h=lambda x:hashlib.sha256(x.encode()).hexdigest(); J={'batch':'GE','pages':{}}
for p in IDS: open(f'{O}/preview/{p}.html','w',newline='',encoding='utf-8').write(S[p]); J['pages'][p]={'before':h(OLD[p]),'after':h(S[p])}
json.dump(J,open(f'{O}/batchGE.json','w'),indent=1); print(len(IDS),'pages')
