"""Load the book bank (before the audit, and now), Final Boss and the four games. Read only."""
import json,re,glob,subprocess,html,difflib
from collections import Counter,defaultdict
W="/Users/dan/Desktop/Study Games/CHEM3B-FINAL-PUBLICATION-AUDIT-2026-12-25"; G="/Users/dan/Desktop/Study Games/github/"
def bank(rev=None):
    d={}
    for f in sorted(glob.glob(W+'/bank/*.json')):
        r=f[len(W)+1:]; t=subprocess.run(['git','-C',W,'show',f'{rev}:{r}'],capture_output=True,text=True).stdout if rev else open(f).read()
        for q in json.loads(t): d[q['id']]=q
    return d
def cell(q):  # flat fields
    o={'q':q['q'],'h':q.get('h',''),'w':q.get('w','')}
    for i,c in enumerate(q['c']): o[f'c[{i}]']=c
    x=q['x'] if 'x' in q else [None]+(q.get('y') or [])
    for i,c in enumerate(x):
        if i: o[f'x[{i}]']=c or ''
    for k in ('s','cs','f'):
        if q.get(k): o[k]=json.dumps(q[k],ensure_ascii=False,sort_keys=True)
    return o
def norm(s): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',str(s)))).strip()
OLD=bank('fece02b'); NEW=bank()
FB=json.load(open(G+'finalexam/data/bank-3B.json'))
GM={}
for r in ['carbohydrates','aminoacids','functionalgroups','organicreactions']:
    s=open(G+r+'/index.html').read(); GM[r]=json.loads(re.search(r'id="fbxItems">(.*?)</script>',s,re.S).group(1))['items']
# match FB -> bank
def key(q): return (norm(q['q']),tuple(sorted(norm(c) for c in q['c'])),json.dumps([q.get('s'),q.get('cs'),q.get('f')],sort_keys=True))
idx=defaultdict(list)
for B in (NEW,OLD):
    for i,q in B.items():
        if i not in idx[key(q)]: idx[key(q)].append(i)
m={}
for n,q in enumerate(FB):
    L=idx.get(key(q))
    if L: m[n]=L
if __name__=='__main__':
    print('FB',len(FB),'exact',len(m),'ambiguous',sum(len(v)>1 for v in m.values()))
    same=[n for n in m if f'fb-3B-{n:04d}' in m[n]]; print('index = id for',len(same)); 
    off=Counter(int(m[n][0][-4:])-n for n in m); print(off.most_common(12))
    print([ (k,min(n for n in m if int(m[n][0][-4:])-n==k),max(n for n in m if int(m[n][0][-4:])-n==k)) for k,_ in off.most_common(8)])
