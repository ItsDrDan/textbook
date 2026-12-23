"""Batch FD (2026-12-23): the five author decisions from the final review. Draft only."""
import json,hashlib,re,os,shutil,html
S='/private/tmp/claude-501/s/182245962834/scratchpad/'; D='/Users/dan/Desktop/Study Games/CHEM3B-TEXTBOOK-FINAL-REVIEW-2026-12-23/fix-batch-4/'
NC=' <a style="text-decoration:underline" href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank" rel="noopener">CC BY-NC-SA 4.0</a>'
BY='<a style="text-decoration:underline" href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>'
def fig(lead): return (lead+'(CC BY 4.0; OpenStax)</figcaption>', lead+'(Figure from OpenStax, <em>Chemistry 2e</em>, Section 10.1,'+NC+'.)</figcaption>')
# (decision, page, section, times, old, new)
E=[
(1,'597120','Problem 6.65(e) (answer and print key)',2,'(e) <strong>Positional</strong>: both are C<sub>5</sub>H<sub>10</sub>O<sub>2</sub> acids with a four-carbon chain ending in the COOH group (always C1); only the position of the methyl branch differs (C2 vs. C3).',
 '(e) <strong>Skeletal</strong>: both are C<sub>5</sub>H<sub>10</sub>O<sub>2</sub> acids, but the methyl branch is in a different place (C2 vs. C3), so the carbon skeletons are different (Section 2.3).'),
(2,'597122','7.2',1,'so small 3&deg; amines dissolve too, just not as well.','so small 3&deg; amines dissolve too.'),
(2,'597125','7.5',1,'3&deg; amides dissolve too, but less well, because they can only accept.','3&deg; amides have no N&ndash;H, but small ones dissolve too because the C=O oxygen accepts hydrogen bonds from water.'),
(2,'597133','Problem 7.68(b) (answer and print key)',2,'it is water soluble, though less so than a 1&deg; or 2&deg; amide of the same size.','it is water soluble.'),
(3,'597097','4.8, first paragraph',1,'Consequently, an ether has about the same solubility in water as the alcohol that is isomeric with it.','Consequently, the solubility of an ether in water is often similar to that of the alcohol that is isomeric with it.'),
(3,'597097','4.8, first paragraph',1,'O) are completely soluble in water, whereas','O) are both very soluble in water, whereas'),
(3,'597097','4.8, second paragraph',1,'Ethanol and dimethyl ether mix with water in any proportion, but diethyl ether and 1-butanol dissolve only to about 8 g per 100 mL, and any more forms a separate layer.',
 'Ethanol mixes with water in any proportion. Dimethyl ether, a gas at room temperature, is very soluble in water but not miscible. Diethyl ether and 1-butanol dissolve only to about 8 g per 100 mL, and any more forms a separate layer.'),
(4,'597061','1.8, states of matter figure',1,*fig('is much greater than shown.) ')),
(4,'597061','1.8, intermolecular forces figure',1,*fig('of a substance&rsquo;s properties.&nbsp;')),
(4,'597061','1.8, gecko figure',1,'Section 10.1, '+BY+'.)','Section 10.1,'+NC+'.)'),
(5,'597270','Source table, Malik row',1,'<a style="text-decoration:underline" href="https://creativecommons.org/publicdomain/zero/1.0/" target="_blank" rel="noopener">Public domain (CC0)</a>','Public domain'),
(5,'597270','License list',1,'<strong>Public domain (CC0).</strong>','<strong>Public domain.</strong>'),
]
sha=lambda s:hashlib.sha256(s.encode()).hexdigest(); ED={};H={};P={}
for d,p,w,n,a,b in E:
    t=P.setdefault(p,open(S+'pub/pages/live/%s.html'%p,encoding='utf-8').read()); assert t.count(a)==n,(p,w,t.count(a)); assert all(ord(c)<128 for c in b)
    P[p]=t.replace(a,b); ED.setdefault(p,[]).append({'old':a,'new':b,'count':n,'note':'decision %d: %s'%(d,w)})
for p,t in P.items():
    o=open(S+'pub/pages/live/%s.html'%p,encoding='utf-8').read(); H[p]={'before':sha(o),'after':sha(t)}; open(S+'fd/preview/%s.html'%p,'w',encoding='utf-8').write(t)
    c=lambda x:[len(re.findall('<%s\\b'%k,x)) for k in('div','p','figure','img','li')]; assert c(o)==c(t)
json.dump({'batch':'FD','date':'2026-12-23','edits':ED},open(S+'fd/edits.json','w'),indent=1); json.dump(H,open(S+'fd/hashes.json','w'))
T={1:('Isomer type in Problem 6.65(e)','Matches the definition in Section 2.3 and the example in Section 5.5.'),2:('Solubility of 3&deg; amines and amides','Removes a rule that Table 7.2.1 and the DMF example contradict.'),3:('Dimethyl ether in water','Published values are limited, so &ldquo;in any proportion&rdquo; now describes ethanol only.'),4:('License on three OpenStax figures','Matches the license OpenStax lists now and the other two OpenStax figures on the page.'),5:('Malik&rsquo;s text on the credits page','The source says only &ldquo;public domain.&rdquo; The link to the CC0 deed is removed too.')}
o=''
for k in T:
    o+=f'<h2>{k}. {T[k][0]}</h2><p>{T[k][1]}</p>'
    for d,p,w,n,a,b in E:
        if d==k: o+=f'<section><h3>{w} <a href="https://chem.libretexts.org/@go/page/{p}">open page {p}</a></h3><div class="g"><div class="o"><b>Now</b><div>{a.replace("</figcaption>","")}</div></div><div class="n"><b>Draft</b><div>{b.replace("</figcaption>","")}</div></div></div></section>'
css='body{font:16px/1.5 system-ui,Arial,sans-serif;color:#24303c;background:#fff;max-width:1000px;margin:0 auto;padding:20px 16px}h2{margin:32px 0 4px;color:#5b4790}h3{font-size:1.05em;margin:0 0 6px}h3 a{font-weight:400;font-size:.9em}section{padding:10px 0}.g{display:grid;grid-template-columns:1fr 1fr;gap:12px}.g>div{border:1px solid #cfd6de;border-radius:6px;padding:10px 12px;min-width:0;overflow-wrap:anywhere}.o{background:#fdf5f5}.n{background:#f3faf5}@media(max-width:640px){.g{grid-template-columns:1fr}}'
os.makedirs(D+'preview',exist_ok=True)
open(D+'REVIEW.html','w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>CHEM 3B fix batch 4: five decisions</title><style>{css}</style></head><body><main><h1>CHEM 3B fix batch 4: five decisions</h1><p>Draft only. Nothing here is published. {sum(e[3] for e in E)} replacements on {len(P)} pages.</p>{o}</main></body></html>')
for f in('edits.json','hashes.json','build.py'): shutil.copy(S+'fd/'+f,D)
for p in P: shutil.copy(S+'fd/preview/%s.html'%p,D+'preview/')
print(len(P),'pages',len(E),'edits',sum(e[3] for e in E),'replacements')
