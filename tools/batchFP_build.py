"""Batch FP: keep printed Solution/Answer labels with their answers; Figure 14.5.2 panel inside its frame."""
import re,glob,json,hashlib,os
L='pub/pages/live/'; O='rest/FP/'; RULE=' @media print { details > summary { display: block !important; break-after: avoid; page-break-after: avoid; } }'
h=lambda s:hashlib.sha256(s.encode()).hexdigest(); rd=lambda f:open(f,newline='',encoding='utf-8').read()
svg=rd('pub/figures/pages/batchT/fig-p597204-2.svg'); a='<rect x="560" y="20" width="532"'; assert svg.count(a)==1
open(O+'figures/batchFP/malate-aspartate-shuttle.svg','w').write(svg.replace(a,'<rect x="560" y="20" width="502"'))
P={}; KEY='.mt-content-container details > summary { display:inline-flex'
for f in sorted(glob.glob(L+'*.html')):
    t=s=rd(f); p=f[-11:-5]
    n=len([d for d in re.findall(r'<details[^>]*>',t) if 'hideprint' not in d])-len(re.findall(r'<div class="[^"]*hideprint[^"]*"[^>]*>\s*<details>',t))
    if n>0:
        assert t.count(KEY)==1,(p,t.count(KEY)); i=t.index(KEY); e=t.index('/*]]>*/</style>',i) if '/*]]>*/</style>' in t[i:] else t.index('</style>',i)
        assert '</style>' not in t[i:e]; s=t[:e]+RULE+t[e:]
    if p=='597204':
        m='src="/@api/deki/files/512624/fig-p597204-2.svg" fileid="512624"'; assert s.count(m)==1
        s=s.replace(m,'src="https://itsdrdan.github.io/textbook/figures/batchFP/malate-aspartate-shuttle.svg"')
    if s!=t: open(O+'preview/%s.html'%p,'w',newline='').write(s); P[p]={'before':h(t),'after':h(s)}
json.dump({'batch':'FP','pages':P},open(O+'batchFP_2026-12-23.json','w'),indent=1); print('pages',len(P))
