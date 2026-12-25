import json,os,re,hashlib
from conv import conv
W="/Users/dan/Desktop/Study Games/CHEM3B-FINAL-PUBLICATION-AUDIT-2026-12-25"
rows=json.load(open('tree_rows.json'))
os.makedirs('review',exist_ok=True)
def norm(s):
    s=re.sub(r'\[IMG[^\]]*\]','[IMG]',s); s=re.sub(r'\]\([^)]*\)',']',s)
    return re.sub(r'\W+','',s).lower()
chap=None; reg=[]; diffs=[]
for pid,depth,title,uri,parent in rows:
    raw=open(f"{W}/pages/live/{pid}.html").read()
    live=json.load(open(f"live/{pid}.json"))
    lb=live['body']; lb=lb[0] if isinstance(lb,list) else lb
    t_repo=conv(raw); t_live=conv(lb)
    if depth==1: chap=title
    m=re.match(r'(\d+)(?:\.(\d+))?:',title or '')
    key=('ch%02d'%int(m.group(1))) if m else ('front' if (chap=='Front Matter' or depth==0) else 'back')
    reg.append(dict(id=pid,depth=depth,title=title,uri=uri,chapter=key,chars_html=len(raw),chars_text=len(t_repo),live_rev=live.get('@revision')))
    a,b=norm(t_repo),norm(t_live)
    if a!=b:
        import difflib
        sm=difflib.SequenceMatcher(None,a,b,autojunk=False) if max(len(a),len(b))<60000 else None
        ratio=sm.ratio() if sm else -1
        diffs.append((pid,title,len(a),len(b),round(ratio,4)))
    os.makedirs(f'review/{key}',exist_ok=True)
    open(f'review/{key}/{pid}.txt','w').write(f"PAGE {pid} | {title}\nURL {uri}\nRAW HTML: pages/live/{pid}.html\n{'='*70}\n"+t_live)
json.dump(reg,open('review/register.json','w'),indent=1)
print(len(reg),'pages;',len(diffs),'differ repo vs live (normalized text)')
for d in diffs: print(d)
import collections
c=collections.Counter(); s=collections.Counter()
for r in reg: c[r['chapter']]+=1; s[r['chapter']]+=r['chars_text']
for k in sorted(c): print(k,c[k],'pages',s[k],'chars text')
