"""Batch FR: close the four biggest mid-section gaps in the printed book."""
import re,json,hashlib
L='pub/pages/live/'; O='rest/FR/'; h=lambda s:hashlib.sha256(s.encode()).hexdigest(); P={}
rd=lambda p:open(L+p+'.html',newline='',encoding='utf-8').read()
def save(p,t,s): assert s!=t; open(O+'preview/%s.html'%p,'w',newline='',encoding='utf-8').write(s); P[p]={'before':h(t),'after':h(s)}
def size(seg,name,w,ht,nw):
    nh=round(ht*nw/w); a=re.compile(r'width:%dpx;(max-width:100%%;margin:4px 8px;"><img alt="[^"]*" )width="%d" height="%d"((?:(?!src=)[^>])*src="[^"]*/%s\.svg")'%(w,w,ht,re.escape(name)))
    seg,n=a.subn(lambda m:'width:%dpx;%swidth="%d" height="%d"%s'%(nw,m[1],nw,nh,m[2]),seg); assert n==1,(name,n); return seg
# 12.2: the only forced page break in the book
p='597176'; t=rd(p); b='<div style="page-break-after: always">&nbsp;</div>\n\n'; assert t.count(b)==1; save(p,t,t.replace(b,''))
# 10.8 Example 2 answer: four drawings, two per row
p='597161'; t=rd(p); i=t.index('Example 2: What holds this fold together'); j=t.index('</figure>',i); s=t[i:j]
for n,w,k in (('Cys-Cys-hl',325,293),('Asp-Lys-hl',345,311),('Thr-Gln-hl',315,284),('Leu-Val-hl',353,318)): s=size(s,n,w,178,k)
save(p,t,t[:i]+s+t[j:])
# 13.7 Example 2: question figure and answer figure, two per row
p='597196'; t=rd(p); i=t.index('Example 2: Classify the enzymes'); j=t.index('</details>',i); s=t[i:j]
s=size(s,'glycogen-end',418,204,318)
for n in ('g1p','g6p','udp-glucose','g6p-hl','g1p-hl'): s=size(s,n,336,238,300)
save(p,t,t[:i]+s+t[j:])
# 15.11: the three-strip diagram prints at 86% width (print only)
p='597217'; t=rd(p); assert t.count('nonessential_aa-v2-')==3
B=[m for m in re.finditer(r'<style.*?</style>',t,flags=re.S) if '@media print' in m[0]]; m=B[-1]; e=m.start()+(m[0].rindex('/*]]>*/</style>') if '/*]]>*/</style>' in m[0] else m[0].rindex('</style>'))
save(p,t,t[:e]+' @media print { img[src*="nonessential_aa-v2"] { width: 86% !important; margin: 0 auto !important; } }'+t[e:])
json.dump({'batch':'FR','pages':P},open(O+'batchFR_2026-12-23.json','w'),indent=1); print(list(P))
