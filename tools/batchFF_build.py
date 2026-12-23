"""Batch FF: add the book's shared Answer-button style to the 19 pages where batch FC added the first answer drop-down."""
import re,json,hashlib,sys
sys.path.insert(0,'fc'); from boxes import BOX
L='pub/pages/live/%s.html'; s=lambda x:hashlib.sha256(x.encode()).hexdigest()
ref=open(L%'597169').read(); ST=re.match(r'<style type="text/css">.*?</style>\n?',ref,re.S).group(0); assert 'details > summary' in ST
H={}
for k,b in BOX.items():
    p=b[0]; t=open(L%p,encoding='utf-8').read()
    if 'details > summary' in t: continue
    n=ST+t; open('ff/preview/%s.html'%p,'w',encoding='utf-8').write(n); H[p]={'before':s(t),'after':s(n),'section':k}
json.dump({'style':ST,'pages':H},open('ff/batchFF_2026-12-23.json','w'),indent=1); print(len(H),'pages; style',len(ST),'chars, ascii',ST.isascii()); print(ST)
for p in('597130','597137'):
    h=open('ios/s%s.html'%p).read(); i=re.search(r'<section[^>]*class="[^"]*mt-content-container[^"]*"[^>]*>',h).end(); open('ios/f%s.html'%p,'w').write(h[:i]+ST+h[i:])
