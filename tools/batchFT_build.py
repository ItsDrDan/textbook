"""Batch FT: last small batch from the final review (2026-12-23)."""
import re,json,hashlib
L='pub/pages/live/'; O='rest/FT/'; h=lambda s:hashlib.sha256(s.encode()).hexdigest(); T={}; B={}
def rep(p,a,b,n=1):
    if p not in T: T[p]=B[p]=open(L+p+'.html',newline='',encoding='utf-8').read()
    assert T[p].count(a)==n,(p,a,T[p].count(a)); T[p]=T[p].replace(a,b)
F='CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>CH(CH<sub>2</sub>CH<sub>3</sub>)CH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>CH<sub>3</sub>'
rep('597060',' or '+F+'</figure>','</figure>')
rep('597060','b) two ways of writing condensed formulas, and c)','b) condensed formula, which can also be written on one line as '+F+', and c)')
rep('597118',r'\underset{\small{+}}{\ce{N}}{\ce{H3}}',r'\ce{NH3+}')
p='597113'; t=open(L+p+'.html',newline='').read(); i=t.index('Give the common and IUPAC names for each compound.',t.index('box-exercise"')); i=t.index('<ol>',i); j=t.index('</ol>',i)+5; s=t[i:j]; assert s.count('<li')==1 and s.count('<img')==2
rep(p,s,s.replace('<ol>','<ol style="list-style-type: lower-alpha;">').replace('/><img','/></li>\n    <li class="mt-align-center"><img'))
p='597134'; t=open(L+p+'.html',newline='').read(); i=t.index('box-exercise'); i=t.index('Which compounds would be classified as carbohydrates?</p>\n\n<ol>',i); s=t[i:i+120]
rep(p,s,s.replace('<ol>','<ol start="1" style="list-style-type: lower-alpha;">'))
rep('597104','because every sugar ring in Chapter 8 is a hemiacetal.','because every sugar ring in Chapter 8 has one.')
rep('597145','; see Table 1)',r'; see Table \(\PageIndex{1}\))')
rep('597168','(the fourth curve above)',r'(Figure \(\PageIndex{1}\)b)')
rep('597177','rRNA makes up about two-thirds of the ribosome','rRNA makes up more than half of the ribosome')
rep('597202','The table below calls this a hydrolysis because','The table below says this is much like a hydrolysis because')
rep('597205','the three oxidations that make a C=O (steps 3, 4 and 8) use NAD<sup>+</sup>, the one that makes','the oxidations in steps 3, 4 and 8 use NAD<sup>+</sup>, the one that makes')
a='counted from the CH<sub>3</sub> (omega) end.'; b=a+' Omega-3: the first C=C starts at carbon 3. Omega-6: it starts at carbon 6.'
rep('488232',a,b); rep('597150',a,b)
rep('597218','batchFB/concept-map-ch15.svg','batchFT/concept-map-ch15.svg',2); rep('597218','Lipogenesis (reverse, in cytosol)','Lipogenesis (built in the cytosol)')
s=open('pub/figures/batchFB/concept-map-ch15.svg').read(); assert s.count('reverse, in cytosol')==3
open(O+'figures/batchFT/concept-map-ch15.svg','w').write(s.replace('reverse, in cytosol','built in the cytosol'))
for p in T: open(O+f'preview/{p}.html','w',newline='',encoding='utf-8').write(T[p])
json.dump({'batch':'FT','pages':{p:{'before':h(B[p]),'after':h(T[p])} for p in T}},open(O+'batchFT_2026-12-23.json','w'),indent=1); print(len(T),'pages')
