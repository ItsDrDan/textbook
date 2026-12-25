import re,glob,json,os,sys,html,collections
norm=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).strip()
out=[];pages=pairs=0
for f in sorted(glob.glob('pages/live/*.html')):
    b=open(f,encoding='utf-8').read(); pid=os.path.basename(f)[:6]
    s=b.find('<div class="showprint answer-key">')
    body=b if s<0 else b[:s]; key='' if s<0 else b[s:]
    inl=[norm(m) for m in re.findall(r'<details\b[^>]*>\s*<summary>Answer</summary>([\s\S]*?)</details>',body)]
    if not inl: continue
    pages+=1
    if s<0: out.append(dict(page=pid,kind='no print key',inline=len(inl))); continue
    parts=key.split('<div class="answer-key-item">')[1:]
    items=[]
    for n,p in enumerate(parts):
        if n==len(parts)-1: p=re.split(r'</div>\s*</div>\s*(?:</div>\s*)*(?:<style|$)',p)[0]
        m=re.match(r'<p[^>]*><strong>([\s\S]*?)</strong></p>([\s\S]*)',p)
        if m: items.append((norm(m.group(1)),norm(m.group(2))))
    if len(items)!=len(inl): out.append(dict(page=pid,kind='count',inline=len(inl),key=len(items)))
    for i in range(min(len(items),len(inl))):
        pairs+=1; a,k=inl[i],items[i][1]
        a2=re.sub(r'\s*If you missed it, review Section [\d.]+ ?\.$','',a)
        if k==a or k==a2: continue
        j=0
        while j<min(len(a),len(k)) and a[j]==k[j]: j+=1
        kind='key shorter (cut off)' if a.startswith(k.rstrip('. ')) else 'inline shorter' if k.startswith(a.rstrip('. ')) else 'different text'
        out.append(dict(page=pid,kind=kind,label=items[i][0],at=j,inline=a[max(0,j-60):j+140],key=k[max(0,j-60):j+140],li=len(a),lk=len(k)))
print('pages',pages,'pairs',pairs,'mismatch',len(out)); print(collections.Counter(o['kind'] for o in out))
json.dump(out,open(sys.argv[1],'w'),indent=1,ensure_ascii=False)
c=collections.defaultdict(collections.Counter)
for o in out: c[o['kind']][o['page']]+=1
for k,v in c.items(): print(k,dict(v))
for o in out:
    if o['kind'] in('different text','inline shorter','count','no print key'): print(json.dumps(o,ensure_ascii=False)[:520])
