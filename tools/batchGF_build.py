"""Batch GF: older pictures replaced on 8.3, 8.7, 9.1, 9.2, 9.3 and 9.5 (private copies only).
python3 tools/batchGF_build.py <outdir>  reads pages/live, writes <outdir>/preview/<id>.html and <outdir>/batchGF.json"""
import re,json,hashlib,html,os,sys
O=sys.argv[1]; os.makedirs(O+'/preview',exist_ok=True); A=json.load(open('tools/batchGF_alts.json')); B='https://itsdrdan.github.io/textbook/figures/batchGF/'
CR=' (Diagram: Daniel Kwasniewski, CC BY 4.0.)'; esc=lambda n:html.escape(A[n])
def F(n,cap,w=680):
    lab=html.escape(' '.join(A[n].split()[:9]))+'&hellip;'
    return f'<figure class="figure"><span class="fig-scroll-hint" style="display:none">Swipe sideways to see the whole figure.</span><div class="fig-scroll" tabindex="0" role="region" aria-label="Scroll sideways: {lab}"><img class="fig-w780" alt="{esc(n)}" width="{w}" style="max-width:100%;height:auto;" src="{B}{n}.svg" /></div><figcaption>{cap}{CR}</figcaption></figure>'
IDS=['597136','597140','597144','597145','597146','597148']; S={p:open(f'pages/live/{p}.html',newline='',encoding='utf-8').read() for p in IDS}; OLD=dict(S)
def rep(p,a,b): assert S[p].count(a)==1,(p,S[p].count(a),a[:70]); S[p]=S[p].replace(a,b)
def swap(p,tag,key,new):  # the whole <tag> that holds key
    m=[x for x in re.finditer(rf'<{tag}\b[^>]*>(?:(?!</{tag}>).)*?</{tag}>',S[p],re.S) if key in x.group(0)]; assert len(m)==1,(p,key,len(m)); S[p]=S[p][:m[0].start()]+new+S[p][m[0].end():]
def img(p,key,n,**kw):  # same <img>, new file and alt text
    m=[x for x in re.finditer(r'<img[^>]*>',S[p]) if key in x.group(0)]; assert len(m)==1,(p,key,len(m)); a=m[0].group(0)
    b=re.sub(r'alt="[^"]*"',lambda _:f'alt="{esc(n)}"',a); b=re.sub(r'src="[^"]*"',f'src="{B}{kw.get("file",n)}.svg"',b); b=re.sub(r' fileid="\d+"','',b); b=re.sub(r'class="internal ?([^"]*)"',r'class="\1"',b); S[p]=S[p].replace(a,b)
N='\\(\\PageIndex{%d}\\)'
swap('597136','p','152705812599903164',F('artificial-sweeteners','Five artificial sweeteners. The shaded groups in the bottom row are the three OH groups of sucrose that become Cl in sucralose.'))
swap('597140','figure','batchFB/amylopectin.jpg',F('branch-point','Figure '+N%2+': Representation of the Branching in Amylopectin and Glycogen. Both amylopectin and glycogen contain branch points that are linked through &alpha;-1,6-linkages (shaded). These branch points occur more often in glycogen.'))
swap('597144','p','151590641374775478',F('arachidonic-prostaglandins','From arachidonic acid to prostaglandins. The shaded parts are the ones that change.'))
swap('597145','p','125334/Figure_5.png',F('soap-micelle','A soap micelle around a drop of grease. The tails dissolve in the grease and the ionic heads stay in the water.'))
img('597146','bilayer-dimensions.png','bilayer-sizes')
rep('597146','illustration of hydrophilic and hydrophobic layers in contact with water on the interior and exterior of cells (left, MDougM, public domain, via Wikimedia Commons)','illustration of hydrophilic and hydrophobic layers in contact with water on the interior and exterior of cells, with the thickness of each layer (left, drawn by Daniel Kwasniewski, CC BY 4.0)')
img('597148','batchFU/membrane-transport.svg','membrane-transport'); img('597148','512784/fig-p597148-rbc-tonicity.svg','rbc-tonicity'); img('597148','fig-p597148-rbc-tonicity-phone.svg','rbc-tonicity',file='rbc-tonicity-phone')
st=re.search(r'<style type="text/css">/\*<!\[CDATA\[\*/\.fig-scroll-hint.*?</style>',open('pages/live/597216.html',newline='',encoding='utf-8').read(),re.S).group(0)
for p in ('597136','597140','597145'): S[p]=S[p].rstrip('\n')+'\n'+st+'\n'
h=lambda x:hashlib.sha256(x.encode()).hexdigest(); J={'batch':'GF','pages':{}}
for p in IDS: open(f'{O}/preview/{p}.html','w',newline='',encoding='utf-8').write(S[p]); J['pages'][p]={'before':h(OLD[p]),'after':h(S[p])}
json.dump(J,open(f'{O}/batchGF.json','w'),indent=1); print(len(IDS),'pages')
