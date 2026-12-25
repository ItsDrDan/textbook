import json,os,re,hashlib,subprocess,time,urllib.parse
W="/Users/dan/Desktop/Study Games/CHEM3B-FINAL-PUBLICATION-AUDIT-2026-12-25"
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
rows=json.load(open('review/images.json'))
srcs=sorted(set(x['src'] for x in rows if x['kind']!='qr'))
m={}; miss=[]; dl=0
for s in srcs:
    h=hashlib.sha1(s.encode()).hexdigest()[:12]
    base=re.sub(r'\?.*','',s)
    ext=base.rsplit('.',1)[-1].lower() if '.' in base.rsplit('/',1)[-1] else 'bin'
    if len(ext)>4: ext='bin'
    out=f"imgsrc/{h}.{ext}"
    if not (os.path.exists(out) and os.path.getsize(out)>0):
        local=None
        if s.startswith('https://itsdrdan.github.io/textbook/'):
            p=W+'/'+urllib.parse.unquote(base[len('https://itsdrdan.github.io/textbook/'):])
            if os.path.exists(p): local=p
        if local:
            subprocess.run(['cp',local,out])
        else:
            r=subprocess.run(['curl','-s','-L','-m','40','-A',UA,'-o',out,'-w','%{http_code} %{content_type}',s],capture_output=True,text=True)
            dl+=1
            if not r.stdout.startswith('200'):
                miss.append((s,r.stdout)); 
                if os.path.exists(out): os.remove(out)
                continue
            time.sleep(0.1)
    m[s]=out
json.dump(m,open('review/imgmap.json','w'),indent=0)
print(len(srcs),'unique;',len(m),'have;',dl,'downloaded;',len(miss),'missing')
for x in miss[:40]: print(x)
