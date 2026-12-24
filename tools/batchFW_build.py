"""Batch FW: body text centered by mistake (10.2 Example 10.2.1, one paragraph each in 4.4 and 6.4)."""
import json,hashlib
L='pub/pages/live/'; h=lambda s:hashlib.sha256(s.encode()).hexdigest(); O={}
W='<div class="mt-align-center">\n'
for p,a,e in (('597155',W+'<section class="box-example">','</section>\n</div>'),('597093',W+'<p>A generalization called Markovnikov','</p>\n</div>'),('597112',W+'<section class="box-emphasis">\n<p>The salts of long-chain','</section>\n</div>')):
    s=open(L+p+'.html',newline='',encoding='utf-8').read(); assert s.count(a)==1,p
    i=s.index(a); j=s.index(e,i); n=s[:i]+a[len(W):]+s[i+len(a):j]+e[:-len('\n</div>')]+s[j+len(e):]
    assert len(s)-len(n)==len(W)+7; open('rest/FW/preview/%s.html'%p,'w',newline='',encoding='utf-8').write(n); O[p]={'before':h(s),'after':h(n)}
json.dump({'batch':'FW','pages':O},open('rest/FW/batchFW_2026-12-23.json','w'),indent=1); print(O.keys())
