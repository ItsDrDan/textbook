"""Batch GC: older pictures redrawn on 15.1, 15.2, 15.4, 15.7 and 15.8 (private copies only).
python3 tools/batchGC_build.py <outdir>  reads pages/live, writes <outdir>/preview/<id>.html and <outdir>/batchGC.json
A tall figure is a stack of wide strips in one scroll box, because the PDF maker caps each picture at 216 pt tall."""
import re,json,hashlib,html,os,sys
O=sys.argv[1]; os.makedirs(O+'/preview',exist_ok=True); A=json.load(open('tools/batchGC_alts.json')); B='https://itsdrdan.github.io/textbook/figures/batchGC/'
CR=' (Diagram: Daniel Kwasniewski, CC BY 4.0.)'
ST=re.search(r'<style type="text/css">/\*<!\[CDATA\[\*/\.fig-scroll-hint.*?</style>',open('pages/live/597216.html',newline='',encoding='utf-8').read(),re.S).group(0)
def F(names,cap,style='',cr=CR,w=720):
    im=''.join(f'<img class="fig-w780" alt="{html.escape(A[n])}" width="{w}" style="display:block;margin:0 auto;max-width:100%;height:auto;" src="{B}{n}.svg" />' for n in names); lab=html.escape(' '.join(A[names[0]].split()[:9]))+'&hellip;'
    return f'<figure class="figure">{style}<span class="fig-scroll-hint" style="display:none">Swipe sideways to see the whole figure.</span><div class="fig-scroll" tabindex="0" role="region" aria-label="Scroll sideways: {lab}">{im}</div><figcaption>{cap}{cr}</figcaption></figure>'
IDS=['597211','597212','597209','597215','597208']; S={p:open(f'pages/live/{p}.html',newline='',encoding='utf-8').read() for p in IDS}; OLD=dict(S)
def swap(p,key,new):  # the whole <figure> that holds key; its swipe style block, if any, stays
    m=[x for x in re.finditer(r'<figure[^>]*>(?:(?!</figure>).)*?</figure>',S[p],re.S) if key in x.group(0)]; assert len(m)==1,(p,key,len(m)); a=m[0].group(0); st=re.search(r'<style.*?</style>',a,re.S)
    if st: assert st.group(0)==ST,(p,key); new=new.replace('<figure class="figure">','<figure class="figure">'+ST,1)
    S[p]=S[p][:m[0].start()]+new+S[p][m[0].end():]
def swapp(p,key,new):  # a centered paragraph that holds only one picture
    m=[x for x in re.finditer(r'<p class="mt-align-center"><img[^>]*/></p>',S[p]) if key in x.group(0)]; assert len(m)==1,(p,key,len(m)); S[p]=S[p].replace(m[0].group(0),new)
N='\\(\\PageIndex{%d}\\)'
# 15.1
swap('597211','image8.png',F(['lipoproteins'],'Figure '+N%1+': Lipoprotein Classes. The major types of lipoproteins are classified by density. Under each particle: its density range, percent lipid, percent protein and diameter. Not to scale.',cr=' (Diagram: Daniel Kwasniewski, CC BY 4.0. Data from Vikram Jairam, Koji Uchida and Vasanthy Narayanaswami, “<a href="https://www.intechopen.com/chapters/39567" target="_blank" rel="external noopener nofollow" class="link-https">Pathophysiology of Lipoprotein Oxidation</a>,” in <em>Lipoproteins: Role in Health and Diseases</em>, IntechOpen, 2012, <a href="https://creativecommons.org/licenses/by/3.0" target="_blank" rel="external noopener nofollow" class="link-https">CC BY 3.0</a>.)'))
swap('597211','fig-p597207-1.svg',F(['fat-digestion-1','fat-digestion-2','fat-digestion-3'],'Figure 15.1.2: Fat digestion and absorption. Bile salts emulsify, pancreatic lipase (a hydrolase) cuts two ester bonds, micelles deliver the pieces to the intestinal cell, chylomicrons carry rebuilt triacylglycerol through lymph to the blood, and lipoprotein lipase releases fatty acids at the tissues.'))
# densities in the list now match the chart and its source (instructor, 2026-12-24)
for a,b in (('0.96-1.006','0.95-1.006'),('1.007-1.019','1.006-1.019'),('1.020-1.062','1.019-1.063')): assert S['597211'].count('('+a+' g/cm')==1; S['597211']=S['597211'].replace('('+a+' g/cm','('+b+' g/cm')
# 15.2
swap('597212','fig-p597212-1.svg',F(['fat-storage-1','fat-storage-2'],'Figure 15.2.1: Fat storage in the fed state. Lipoprotein lipase on the capillary wall releases fatty acids from chylomicrons and VLDL; inside the adipocyte they are activated and esterified to glycerol 3-phosphate made from glucose. Insulin turns on both lipoprotein lipase and GLUT4 glucose uptake (green arrows, +) and keeps hormone-sensitive lipase off (red bar, −). Shaded: the group each step changed.'))
# 15.4
swapp('597209','clipboard_e30d89372ef33842c41d51ab6540b7b45',F(['activation-1'],'Activation, part 1. ATP gives its AMP part (shaded) to the fatty acid, and pyrophosphate leaves.'))
swapp('597209','clipboard_e66aca90bd493171fb4eb01dd64553905',F(['activation-2'],'Activation, part 2. Coenzyme A takes the place of AMP. The shaded thioester is what β-oxidation starts from.'))
swap('597209','clipboard_e5abe9b9a9db8093205c6c68be2e79587',F(['bmi'],'Figure '+N%2+': Body mass index (BMI) chart. Go up from a person’s mass and across from their height; the region where the two lines meet gives the BMI range.'))
# 15.7
swap('597215','e31e40f59c3f141cd3aab1fe2757a4db',F(['protein-digestion-1','protein-digestion-2'],'Figure '+N%1+': The Principal Events and Sites of Protein Digestion. Each bead is one amino acid.'))
swap('597215','1bc62c4710798ee463be7f6501d96d7d',F(['enzyme-activation'],'Figure '+N%2+': Activation of Some Protein-Digesting Enzymes in the Stomach and Small Intestine. The gray piece blocks the active site of each inactive form until it is removed. Green arrows (+) show what switches each enzyme on.'))
swap('597215','113db12a488ee98cb0add4aef752975c',F(['cut-sites'],'Figure '+N%3+': Hydrolysis of a Peptide by Several Peptidases. The peptide bonds are shaded.'))
S['597215']=S['597215'].rstrip('\n')+'\n'+ST+'\n'
# 15.8
swap('597208','20.19.jpg',F(['transamination-a','transamination-b'],'Figure '+N%1+': Two Transamination Reactions. In both reactions, the final acceptor of the amino group is α-ketoglutarate, and the final product is glutamate. Shaded: the groups that trade places.'))
h=lambda x:hashlib.sha256(x.encode()).hexdigest(); J={'batch':'GC','pages':{}}
for p in IDS: open(f'{O}/preview/{p}.html','w',newline='',encoding='utf-8').write(S[p]); J['pages'][p]={'before':h(OLD[p]),'after':h(S[p])}
json.dump(J,open(f'{O}/batchGC.json','w'),indent=1); print(len(IDS),'pages')
