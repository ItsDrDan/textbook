"""Batch GI: the two tall 15.4 pictures as stacked strips, so their labels print at a readable size (private copy only).
python3 tools/batchGI_build.py <outdir>  reads pages/live/597209.html, writes <outdir>/preview/597209.html and <outdir>/batchGI.json
Only the <img> tags change: figure, caption, number and swipe hint stay as they are."""
import re,json,hashlib,html,os,sys
O=sys.argv[1]; os.makedirs(O+'/preview',exist_ok=True); A=json.load(open('tools/batchGI_alts.json')); B='https://itsdrdan.github.io/textbook/figures/batchGI/'
P='597209'; old=s=open(f'pages/live/{P}.html',newline='',encoding='utf-8').read()
for key,names in (('batchGA/stearic-acid-rounds.svg',['stearic-1','stearic-2','stearic-3']),('batchFZ/beta-oxidation.svg',['beta-turn-1','beta-turn-2'])):
    m=[x for x in re.finditer(r'<img[^>]*/>',s) if key in x[0]]; assert len(m)==1,(key,len(m))
    s=s.replace(m[0][0],''.join(f'<img class="fig-w780" alt="{html.escape(A[n])}" width="720" style="display:block;margin:0 auto;max-width:100%;height:auto;" src="{B}{n}.svg" />' for n in names))
h=lambda x:hashlib.sha256(x.encode()).hexdigest()
open(f'{O}/preview/{P}.html','w',newline='',encoding='utf-8').write(s); json.dump({'batch':'GI','pages':{P:{'before':h(old),'after':h(s)}}},open(f'{O}/batchGI.json','w'),indent=1); print('1 page')
