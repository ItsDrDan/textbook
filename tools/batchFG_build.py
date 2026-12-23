"""Batch FG draft: (1) 13.8 Try It moved out of the Attribution box; (2) answers that print twice get the working print-hide class."""
import re,glob,html,fitz,json,hashlib,os
S='/private/tmp/claude-501/s/182245962834/scratchpad/'; nz=lambda s:re.sub(r'\s+','',s); cl=lambda x:nz(html.unescape(re.sub('<[^>]+>','',x))); h=lambda x:hashlib.sha256(x.encode()).hexdigest()
A=''.join(nz(p.get_text()) for p in fitz.open(S+'pdf/new.pdf')); L=S+'pub/pages/live/%s.html'
RULE=re.search(r'<style[^>]*>(?:(?!</style>).)*div\.hideprint\.dd-noprint.*?</style>\n?',open(L%'597130').read(),re.S).group(0)
R=re.compile(r'<div class="([^"]*answer-inline[^"]*)"([^>]*)>(<details[^>]*>.*?</details></div>)',re.S)
H={}; tot=0; nokey=[]; added=0
for f in sorted(glob.glob(S+'pub/pages/live/*.html')):
    p=f[-11:-5]; t=open(f).read(); base=t
    if p=='597197': base=open(S+'fg/preview/597197.html').read() if not os.path.exists(S+'fg/p138.html') else open(S+'fg/p138.html').read(); open(S+'fg/p138.html','w').write(base)
    key=cl(''.join(re.findall(r'<div class="showprint[^"]*answer-key.*',base,re.S))); c=[0]
    def sub(m):
        body=re.sub(r'<summary>.*?</summary>','',m.group(3),flags=re.S); k=[x for x in re.split(r'<[^>]+>|\\\(.*?\\\)',body) if len(cl(x))>35][:1]
        if not k or A.count(cl(k[0]))<2: return m.group(0)
        if cl(k[0]) not in key: nokey.append((p,cl(k[0])[:50])); return m.group(0)
        c[0]+=1; return '<div class="%s dd-noprint"%s>%s'%(m.group(1),m.group(2),m.group(3))
    n=R.sub(sub,base)
    if c[0] and 'div.hideprint.dd-noprint { display' not in n:
        i=n.find('<div class="showprint'); assert i>0; n=n[:i]+RULE+n[i:]; added+=1
    if n!=t: open(S+'fg/preview/%s.html'%p,'w').write(n); H[p]={'before':h(t),'after':h(n),'answers':c[0]}; tot+=c[0]
json.dump({'pages':H},open(S+'fg/batchFG_2026-12-23.json','w'),indent=1); print('pages',len(H),'answers',tot,'rule added to',added,'| left alone, not in key:',nokey)
