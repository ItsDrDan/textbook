"""Batch FP2: move the FP print rule from the first style block to the last print block, which the PDF maker keeps on every page."""
import re,json,hashlib,glob,collections
L='pub/pages/live/'; O='rest/FP2/'; h=lambda s:hashlib.sha256(s.encode()).hexdigest()
RULE=' @media print { details > summary { display: block !important; break-after: avoid; page-break-after: avoid; } }'
P={}; pos=collections.Counter()
for p in json.load(open('pub/tools/batchFP_2026-12-23.json'))['pages']:
    t=open(L+p+'.html',newline='',encoding='utf-8').read()
    if p=='597204' and RULE not in t: continue
    assert t.count(RULE)==1,p; s=t.replace(RULE,'')
    B=[m for m in re.finditer(r'<style.*?</style>',s,flags=re.S) if '@media print' in m[0]]
    assert B,p; m=B[-1]; e=m.start()+(m[0].rindex('/*]]>*/</style>') if '/*]]>*/</style>' in m[0] else m[0].rindex('</style>'))
    # anything printable after the block?
    pos[round(m.start()/len(s),1)]+=1
    s=s[:e]+RULE+s[e:]
    open(O+'preview/%s.html'%p,'w',newline='',encoding='utf-8').write(s); P[p]={'before':h(t),'after':h(s)}
json.dump({'batch':'FP2','pages':P},open(O+'batchFP2_2026-12-23.json','w'),indent=1); print(len(P),'block position in page:',dict(pos))
