"""Batch FS: fixes confirmed from the Fable review of 2026-12-23."""
import re,json,hashlib,os
L='pub/pages/live/'; O='rest/FS/'; U='https://itsdrdan.github.io/textbook/figures/batchFS/'; h=lambda s:hashlib.sha256(s.encode()).hexdigest()
T={}; B={}
def rep(p,a,b):
    if p not in T: T[p]=B[p]=open(L+p+'.html',newline='',encoding='utf-8').read()
    assert T[p].count(a)==1,(p,a,T[p].count(a)); T[p]=T[p].replace(a,b)
def lt(p,fid,name): rep(p,f'src="/@api/deki/files/{fid}/{name}" fileid="{fid}"',f'src="{U}{name}"')
for p,fid,n in (('597059','512781','fig-p597059-aspartame-groups.svg'),('597084','512441','fig-p597084-2.svg'),('597085','512447','fig-p597085-5.svg'),('597096','512718','fig-p597096-hexylresorcinol.svg'),('597103','512722','fig-p597103-aldehydes.svg'),('597115','512728','fig-p597115-pet-formation.svg'),('597118','512782','fig-p597118-aspirin-stomach-blood.svg'),('597130','512542','fig-p597130-3.svg'),('597149','512720','fig-p597149-estradiol.svg'),('597181','512732','fig-p597181-raltegravir.svg'),('597175','512598','fig-p597175-3.svg')): lt(p,fid,n)
G='https://itsdrdan.github.io/textbook/figures/'
rep('597203',G+'batchFB/glucose-summary.png',U+'glucose-summary.png'); rep('597192',G+'batchFB/pyruvate-fates.svg',U+'pyruvate-fates.svg')
for k in '12':
    s=open(O+f'fig/KGDAF-{k}.svg').read(); w,ht=re.search(r'viewBox="0 0 (\d+) (\d+)"',s).groups(); t=B.get('597159') or open(L+'597159.html',newline='').read()
    m=re.search(r'width:(\d+)px;(max-width:100%;margin:[^"]*"><img alt="Part '+k+r' of the pentapeptide[^"]*" )width="\d+" height="\d+"([^>]*?)src="[^"]*KGDAF-'+k+r'\.svg"',t); assert m,k
    rep('597159',m[0],f'width:{w}px;{m[2]}width="{w}" height="{ht}"{m[3]}src="{U}KGDAF-{k}.svg"')
rep('597102','because all six carbon atoms are equivalent.','because the C=O carbon of a ring is always C1.')
rep('597129','Cl- &#10230;[R3NH+]Cl- + H2O','Cl- &#10230; [R3NH+]Cl- + H2O')
rep('597093','You already ran the hydration of an alkene in lab;','You already met the hydration of an alkene in @@;')
rep('597094','(Section 4.4 and the lab)','(Section 4.4)')
rep('597166','; also <em>aldolase</em> and most <em>synthases</em> (no ATP; citrate synthase is the exception, a transferase)','; also <em>aldolase</em>')
rep('597212','roughly 11 to 15 kg of TAG','roughly 11 to 12 kg of TAG')
T['597093']=T['597093'].replace('@@','Section 3.4')
os.makedirs(O+'preview',exist_ok=True)
for p in T: open(O+f'preview/{p}.html','w',newline='',encoding='utf-8').write(T[p])
json.dump({'batch':'FS','pages':{p:{'before':h(B[p]),'after':h(T[p])} for p in T}},open(O+'batchFS_2026-12-23.json','w'),indent=1); print(len(T),'pages')
