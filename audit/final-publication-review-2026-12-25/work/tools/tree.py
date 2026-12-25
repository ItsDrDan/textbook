import json,os
t=json.load(open('tree.json'))
rows=[]
def walk(p,depth,parent):
    rows.append((p['@id'],depth,p.get('title'),p.get('uri.ui'),parent))
    sp=p.get('subpages')
    if not sp: return
    ch=sp.get('page') if isinstance(sp,dict) else None
    if not ch: return
    if isinstance(ch,dict): ch=[ch]
    for c in ch: walk(c,depth+1,p['@id'])
walk(t['page'],0,None)
W="/Users/dan/Desktop/Study Games/CHEM3B-FINAL-PUBLICATION-AUDIT-2026-12-25"
have=set(f[:-5] for f in os.listdir(W+"/pages/live") if f.endswith('.html'))
live=set(r[0] for r in rows)
print(len(rows),"live pages; repo",len(have),"missing in repo",live-have,"extra in repo",have-live)
json.dump(rows,open('tree_rows.json','w'))
for r in rows:
    if r[1]<=1: print(r[0],r[1],r[2])
