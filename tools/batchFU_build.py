"""Batch FU: version 1.4, December 2026 (title page, About This Book)."""
import json,hashlib
L='pub/pages/live/'; h=lambda s:hashlib.sha256(s.encode()).hexdigest(); T={}; B={}
def rep(p,a,b):
    if p not in T: T[p]=B[p]=open(L+p+'.html',newline='',encoding='utf-8').read()
    assert T[p].count(a)==1,(p,a,T[p].count(a)); T[p]=T[p].replace(a,b)
rep('488226','Version 1.3, November 2026','Version 1.4, December 2026')
p='597270'
rep(p,'<strong>Version 1.3, November 2026</strong> (last updated November 30, 2026).','<strong>Version 1.4, December 2026</strong> (last updated December 23, 2026).')
rep(p,'This is version 1.3.','This is version 1.4.')
rep(p,'<li><strong>Update (November 30, 2026).</strong>','''<li><strong>1.4 (December 23, 2026).</strong> A full review of every chapter. <em>Examples:</em> the worked examples now show their structures instead of only describing them, and each solution opens with a Solution button. <em>Practice:</em> 28 new written practice boxes, 24 new Try It sets and 61 new practice questions. <em>Corrections:</em> science and wording errors found in the review were fixed, including lactose (5.3), hexanamide (7.4), nicotine (7.8) and galactosemia (8.6); ten drawings of aromatic rings and the drawing of AMP (12.1) were corrected; and omega-3 and omega-6 are now defined (Chapter 9 key terms and the Glossary). <em>Labs:</em> new Hands-on Lab boxes in 3.2, 5.5 and 8.2 let students turn molecules in 3-D. <em>Reading:</em> long or dense paragraphs in many sections were rewritten in plainer words. <em>PDF and print:</em> answers print once, &ldquo;Solution&rdquo; and &ldquo;Answer&rdquo; labels stay with their text, and large gaps were closed. Section numbers did not change.</li>
<li><strong>Update (November 30, 2026).</strong>''')

# ---- polish ----
import re,html
G='https://itsdrdan.github.io/textbook/figures/batchFU/'
def src(p):
    if p not in T: T[p]=B[p]=open(L+p+'.html',newline='',encoding='utf-8').read()
    return T[p]
def sub(p,a,b,n):
    s=src(p); s,k=re.subn(a,b,s,flags=re.S); assert k==n,(p,a,k,n); T[p]=s
def img(p,key,name,style=None):
    """swap one picture for the redrawn SVG; alt text comes from the SVG"""
    s=src(p); m=[x for x in re.finditer(r'<img[^>]*>',s) if key in x[0]]; assert len(m)==1,(p,key,len(m))
    v=open('rest/FU/figures/batchFU/%s.svg'%name).read() if name[:5]!='batch' else open('pub/figures/%s.svg'%name).read()
    t=re.search(r'<title>(.*?)</title>',v); alt=t[1] if t else re.search(r'alt="([^"]*)"',m[0][0])[1]; w=round(float(re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+)',v)[1]))
    u=G+name if name[:5]!='batch' else 'https://itsdrdan.github.io/textbook/figures/'+name
    T[p]=s[:m[0].start()]+f'<img alt="{alt}" class="internal" width="{w}" style="{style or "max-width:100%;height:auto;"}" src="{u}.svg" />'+s[m[0].end():]
# answers already in the printed key: hide the on-page copy in print
for p,n in (('597058',1),('597061',1),('597069',2),('597072',2),('597078',1),('597091',1),('597096',1),('597112',1),('597117',1),('597121',3),('597203',1)):
    sub(p,r'<div class="hideprint answer-inline">','<div class="hideprint answer-inline dd-noprint">',n)
sub('597061',r'<dl>\s*</dl>\s*','',1)
# 3.8 example 2
p='597085'; s=src(p); a=s.index('<div class="mt-align-center">\n<section class="box-example">'); e=s.index('</section>',a)+10; f=re.match(r'\s*</div>',s[e:]); assert f
T[p]=s[:a]+s[a+len('<div class="mt-align-center">\n'):e]+s[e+f.end():]
rep(p,'    <li>Note: The nitro (NO<sub>2</sub>) group','</ol>\n\n<p>Note: The nitro (NO<sub>2</sub>) group'); rep(p,'2,4,6-trinitrotoluene (TNT).</li>\n</ol>','2,4,6-trinitrotoluene (TNT).</p>')
# 4.5 example: pictures on their own line
for k in('Ex_4_Sol_2','Ex_4_Sol_3'): sub('597094',r' (<img [^>]*'+k+r'[^>]*>)',r'<br />\1',1)
# key terms: one spelling
rep('597086',"<strong>Markovnikov's rule, Markovnikov&rsquo;s rule</strong>",'<strong>Markovnikov&rsquo;s rule</strong>')
rep('597100',"<strong>Zaitsev's rule, Zaitsev&rsquo;s rule</strong>",'<strong>Zaitsev&rsquo;s rule</strong>')
rep('597107',"<strong>Benedict's test, Benedict&rsquo;s test, Benedict's reagent, Benedict&rsquo;s reagent</strong>",'<strong>Benedict&rsquo;s test, Benedict&rsquo;s reagent</strong>')
rep('597107',"<strong>Tollens' test, Tollens&rsquo; test, Tollens' reagent, Tollens&rsquo; reagent</strong>",'<strong>Tollens&rsquo; test, Tollens&rsquo; reagent</strong>')
# wording
sub('597108',r'In A, B, and D the marked carbon carries four different groups \(for example,','In A, B, and D one carbon carries four different groups (for example,',2)
rep('597106','begins with <em>levo-</em> or <em>es-</em>,','begins with <em>levo-</em> or, often, <em>es-</em> (as in esomeprazole),')
rep('597196','burning 2 ATP per cycle for nothing','burning ATP for nothing')
sub('597133',r' \(and to the N\)','',2)
# 8.2 example: part b joins the list
sub('597135',r'</ol>\s*<ul>(\s*<li>The structure must have four carbon atoms.*?)</ul>',r'\1</ol>',1)
# table numbers
sub('597060',r'\bTable ([1-4])(?!\d|\.\d)',r'Table 1.7.\1',len(re.findall(r'\bTable [1-4](?!\d|\.\d)',src('597060'))))
sub('597196',r'\bTable ([12])(?!\d|\.\d)',r'Table 13.7.\1',len(re.findall(r'\bTable [12](?!\d|\.\d)',src('597196'))))
sub('597197',r'\bTable ([12])(?!\d|\.\d)',r'Table 13.8.\1',len(re.findall(r'\bTable [12](?!\d|\.\d)',src('597197'))))
# 14.4 picture out of the middle of a sentence
p='597203'; m=re.search(r'<img [^>]*clipboard_eb73030ba5de0f3ee9bc590d9a0304022[^>]*>',src(p)); im=m[0]; s=T[p].replace(im,''); i=s.index('shape of a mushroom'); j=s.index('</p>',i)+4
T[p]=s[:j]+'\n\n<p class="mt-align-center">'+im.replace('margin:0 auto 8px;','margin:0 auto 8px;')+'</p>'+s[j:]
rep('597188','<h2 class="editable">The principal compounds involved','<h2 class="editable" style="clear:both;">The principal compounds involved')
# redrawn figures
rep('597148','src="/@api/deki/files/512579/fig-p597148-1.svg" fileid="512579"','src="'+G+'membrane-transport.svg"')
img('597058','clipboard_e01001a932be358218ed31b6eede67599','CBr4-flat','display:inline-block;max-width:100%;height:auto;'); img('597058','clipboard_e66e3d78f0a517de975ba35545ebd1858','CBr4-3d','display:inline-block;max-width:100%;height:auto;')
img('597059','imageedit_123','but-2-yne')
img('597155','Ex_1_1.jpg','batchFK/Gly-pH12'); img('597155','Ex_1_2.jpg','batchFK/Gly-hcl')
img('597115','Slide19.png','esterification-saponification')
v=src('597148'); k=v.rfind('<figure',0,v.index('fig-p597148-1' if 'fig-p597148-1' in v else 'membrane-transport')); css=re.search(r'<style.*?</style>',v[k:],re.S)[0]; hint=re.search(r'<span class="fig-scroll-hint.*?</span>',v[k:],re.S)[0]
m=re.search(r'<img[^>]*esterification-saponification\.svg"[^>]*>',src('597115')); t=m[0].replace('class="internal"','class="fig-w780 internal"')
T['597115']=T['597115'].replace(m[0],css+hint+'<div class="fig-scroll" tabindex="0" role="region" aria-label="Scroll sideways: esterification and saponification">'+t+'</div>')
rep('597115','From the lecture slides: esterification of acetic acid with 1-pentanol (bottom) and base hydrolysis, saponification, of an ester (top; Section 6.8).','Esterification of acetic acid with 1-pentanol (top) and saponification, the base hydrolysis of an ester (bottom; Section 6.8).')
for f in('1-v2-1','1-v2-2','1-v2-3','2-1','2-2'): rep('597194',f'figures/print/fig-p597194-{f}.svg',f'figures/batchFU/fig-p597194-{f}.svg')
rep('597139','Figure 8.6.3: Sucrose, a non-reducing sugar.','Figure 8.6.3: Sucrose, a non-reducing sugar. The separate ring at the lower left is free fructose, for comparison.')
rep('597145','Figure 9.2.4: Saponification of a triacylglycerol.','Figure 9.2.4: Saponification of a triacylglycerol. Bottom: practice. Predict the products.')
# spacing
rep('597057','difference is 1.0 , hence','difference is 1.0, hence'); rep('597202',r'\(\ce{H2O}\)) , dehydration',r'\(\ce{H2O}\)), dehydration'); sub('597105',r'\bi\.e\. ','i.e., ',1)
rep('597060','as shown in 4th row of Table','as shown in row four of Table'); rep('597060','as shown in row 4th of Table','as shown in row four of Table')
rep('597270','omega-3 and omega-6 are now defined (Chapter 9 key terms and the Glossary).','omega-3 and omega-6 are now defined (Chapter 9 key terms and the Glossary). <em>Figures:</em> several blurry or crowded older pictures were redrawn, including Figures 6.7.2 and 9.5.5.')
for p in T: open('rest/FU/preview/%s.html'%p,'w',newline='',encoding='utf-8').write(T[p])
json.dump({'batch':'FU','pages':{p:{'before':h(B[p]),'after':h(T[p])} for p in T}},open('rest/FU/batchFU_2026-12-23.json','w'),indent=1); print(len(T),'pages',sorted(T))
