import json,os,re,collections
from bs4 import BeautifulSoup
reg=json.load(open('review/register.json'))
rows=[];hosts=collections.Counter();perch=collections.Counter()
noalt=[]
for r in reg:
    live=json.load(open(f"live/{r['id']}.json")); b=live['body']; b=b[0] if isinstance(b,list) else b
    soup=BeautifulSoup(b,'lxml')
    for i,im in enumerate(soup.find_all('img')):
        src=im.get('src','')
        if src.startswith('/'): src='https://chem.libretexts.org'+src
        alt=im.get('alt')
        fig=im.find_parent('figure'); cap=None
        if fig and fig.find('figcaption'): cap=' '.join(fig.find('figcaption').get_text().split())
        kind='qr' if '/qr/' in src else 'img'
        rows.append(dict(page=r['id'],chapter=r['chapter'],title=r['title'],n=i,src=src,alt=alt,caption=cap,kind=kind,w=im.get('width'),h=im.get('height'),role=im.get('role')))
        m=re.match(r'https?://([^/]+)',src); hosts[(m.group(1) if m else 'rel')+('|qr' if kind=='qr' else '')]+=1
        if kind!='qr': perch[r['chapter']]+=1
        if alt is None: noalt.append((r['id'],src[:80]))
json.dump(rows,open('review/images.json','w'),indent=0)
print(len(rows),'img tags;',len(set(x['src'] for x in rows if x['kind']!='qr')),'unique non-QR src')
print(hosts.most_common()); print(sorted(perch.items()))
print('no alt attr:',len(noalt),noalt[:10])
empty=[x for x in rows if x['alt']=='' and x['kind']!='qr']; print('empty alt:',len(empty))
ext=collections.Counter(re.sub(r'\?.*','',x['src']).rsplit('.',1)[-1].lower()[:5] for x in rows if x['kind']!='qr'); print(ext.most_common(12))
