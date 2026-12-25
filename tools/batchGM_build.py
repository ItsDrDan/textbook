"""Batch GM: fixes from the full drawing scan. Five drawings corrected, small label fixes, untraceable pictures in 1.3, 1.5 and 13.4 redrawn,
and a shorter credit line on every page that has one. The corrected drawings keep their file names, so most pages only need new alt text.
python3 tools/batchGM_build.py <outdir>"""
import re,sys,json,html,os,glob
B='https://itsdrdan.github.io/textbook/figures/batchGM/'; O=sys.argv[1]; os.makedirs(O,exist_ok=True)
S={f[-11:-5]:open(f,newline='',encoding='utf-8').read() for f in glob.glob('pages/live/*.html')}; OLD=dict(S); IMG=re.compile(r'<img\b[^>]*>')
def rep(p,a,b,n=1): assert S[p].count(a)==n,(p,S[p].count(a),a[:80]); S[p]=S[p].replace(a,b)
def size(n,d='batchGM'): m=re.search(r'width="(\d+)" height="(\d+)"',open(f'figures/{d}/{n}.svg').read()); return int(m[1]),int(m[2])
def img(p,key,n,alt,w=None,cls=''):  # swap a LibreTexts file for a drawing
    m=[x for x in IMG.finditer(S[p]) if key in x[0]]; W,H=size(n); w=w or W; h=round(H*w/W)
    assert m,(p,key); new=f'<img {cls}alt="{html.escape(alt)}" width="{w}" height="{h}" style="max-width:100%;height:auto;margin:6px 0;" src="{B}{n}.svg" />'
    for x in reversed(m): S[p]=S[p][:x.start()]+new+S[p][x.end():]
    return len(m)
def css(p,rule): i=S[p].rindex('</style>'); j=S[p].rindex('/*]]>*/',0,i) if '/*]]>*/' in S[p][S[p].rindex('<style'):i] else i; S[p]=S[p][:j]+' @media print { '+rule+' }'+S[p][j:]
OLDL='Captioned figures on this page are by Daniel Kwasniewski, CC BY 4.0, unless the caption says otherwise. Pictures from other sources keep their own license.'; NEWL='Captioned figures: Daniel Kwasniewski, CC BY 4.0, unless noted.'
n=0
for p in S: k=S[p].count(OLDL); assert k<2; n+=k; S[p]=S[p].replace(OLDL,NEWL)
assert n==145,n
# alt text that follows a corrected drawing
esc=lambda t:html.escape(t,quote=True)
for p,key,f,k in (('597203','complex-1.svg','GB','complex-1'),('597203','complex-2.svg','GB','complex-2'),('597192','pyruvate-fates.svg','GB','pyruvate-fates'),('597178','rna-types.svg','GD','rna-types'),('597191','stages-structures.svg','GA','stages-structures'),('597216','urea-cycle-map.svg','GJ','urea-cycle-map'),('597209','stearic-1.svg','GI','stearic-1')):
    m=[x for x in IMG.finditer(S[p]) if key in x[0]]; assert len(m)==1,(p,key,len(m)); a=json.load(open(f'tools/batch{f}_alts.json'))[k]; t=re.sub(r'alt="[^"]*"',lambda _:f'alt="{esc(a)}"',m[0][0]); assert t!=m[0][0],(p,k); S[p]=S[p].replace(m[0][0],t)
W,H=size('p597104-461','batchGG'); m=[x[0] for x in IMG.finditer(S['597104']) if 'p597104-461' in x[0]]; assert len(m)==1
S['597104']=S['597104'].replace(m[0],re.sub(r'width="\d+" height="\d+"',f'width="{W}" height="{H}"',m[0]).replace('Acetone plus HO-CH3 (excess)','Acetone plus 2 HO-CH3 (excess)')); assert 'Acetone plus 2 HO-CH3' in S['597104']
rep('597112','alt="CH3(CH2)14COO minus Na plus,','alt="CH3(CH2)13CH2COO minus Na plus,')
rep('597214','<td>3. 3-Hydroxybutyryl ACP &rarr;','<td>3. 3-Hydroxybutyryl ACP (&beta;-hydroxybutyryl ACP) &rarr;')
# 1.3, 1.5, 13.4: redrawn
img('597056','fileid="66737"','dot-pairing','Three examples of pairing unpaired electrons, shown in red. H with one dot plus Br with one unpaired electron gives H:Br. Two H atoms plus S with two unpaired electrons give H2S, with one shared pair to each H and two lone pairs on S. N with three unpaired electrons plus another N gives N2, with three shared pairs between the atoms and one lone pair on each.')
P='597058'
img(P,'fileid="81551"','model-becl2','Ball-and-stick model of BeCl2: a beryllium ball in the center with a chlorine ball on each side, in a straight line.',154)
img(P,'fileid="81555"','model-bf3','Ball-and-stick model of BF3: a boron ball in the center bonded to three fluorine balls, evenly spread in a flat triangle.',130)
img(P,'fileid="296523"','model-ch2o','Ball-and-stick model of formaldehyde: a carbon ball joined by two sticks to an oxygen ball above it and by one stick to each of two hydrogen balls below, in a flat trigonal arrangement.',112)
img(P,'fileid="294831"','model-nh3','Ball-and-stick model of ammonia: a large nitrogen ball with three hydrogen balls attached below it, forming a trigonal pyramid.',122)
img(P,'fileid="296724"','model-h2o','Ball-and-stick model of water: an oxygen ball bonded to two hydrogen balls below it, in a bent shape.',122)
img(P,'fileid="294083"','shape-table','Table of molecular shapes by the number of bonds plus lone pairs on the central atom A. Two bonds, no lone pair: linear, 180 degrees. Three bonds, no lone pair: trigonal planar, 120 degrees; two bonds and one lone pair: bent or angular, less than 120 degrees. Four bonds, no lone pair: tetrahedral, 109.5 degrees; three bonds and one lone pair: trigonal pyramid, less than 109.5 degrees; two bonds and two lone pairs: bent or angular, less than 109.5 degrees. A yellow lobe with two dots marks each lone pair.',600,'class="dd-gm" ')
img(P,'fileid="294092"','shape-tetrahedral','General tetrahedral shape: central atom A bonded to four X atoms, drawn with wedge and dash bonds, with a 109.5 degree angle marked.')
img(P,'fileid="294093"','shape-trigonal-pyramid','General trigonal pyramid: central atom A with a yellow lone-pair lobe on top and three X atoms below, with the angle marked as less than 109.5 degrees.')
assert img(P,'fileid="294094"','shape-bent','General bent or angular shape: central atom A with a yellow lone-pair lobe on top and two X atoms below, with the angle marked as less than 120 degrees.')==2
img(P,'fileid="78328"','co2-h2o-dipoles','Carbon dioxide and water compared. Carbon dioxide, O=C=O, is linear: its two bond-dipole arrows point in opposite directions and cancel, so there is no net dipole. Water, H-O-H, is bent: its two bond dipoles both point toward oxygen and add to a net dipole pointing up, toward the oxygen.')
CR=' (Figure from <em>The Basics of General, Organic, and Biological Chemistry</em> by Ball, Hill and Scott, CC BY-NC-SA 3.0.)'
rep(P,'affects its polarity.'+CR,'affects its polarity.')if S[P].count('affects its polarity.'+CR)==1 else sys.exit('1.5.1 credit')
rep(P,'If a molecule has 2 bonds and 2 lone pairs, it is bent or angular.'+CR,'If a molecule has 2 bonds and 2 lone pairs, it is bent or angular.'); css(P,'img.dd-gm { width: 5.4in !important; max-width: 5.4in !important; height: auto !important; max-height: 4.3in !important; }')
P='597192'; img(P,'fileid="128222"','sulfonylureas','Structures of three sulfonylurea drugs: tolbutamide and chlorpropamide (first generation) and glyburide (second generation). In each one a benzene ring is bonded to a shaded group, SO2-NH-C(=O)-NH. Tolbutamide has CH3 on the ring and a four-carbon chain on the last N; chlorpropamide has Cl and a three-carbon chain; glyburide is larger, with an amide, a second ring carrying Cl and OCH3, and a cyclohexane ring on the last N.',None,'class="dd-gm" ')
i=S[P].index('sulfonylureas.svg'); j=S[P].index('</p>',i)+4; S[P]=S[P][:j]+'\n\n<p class="mt-align-center"><em>Three sulfonylureas. The shaded group is the same in all three.</em></p>'+S[P][j:]
css(P,'img.dd-gm { width: 5.6in !important; max-width: 5.6in !important; height: auto !important; max-height: 4.2in !important; }')
C=[p for p in sorted(S) if S[p]!=OLD[p]]
for p in C: open(f'{O}/{p}.html','w',newline='',encoding='utf-8').write(S[p])
print(len(C),'pages;',[p for p in C if S[p]!=OLD[p].replace(OLDL,NEWL)])
