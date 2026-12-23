"""Batch FM drawings (Chapters 14 and 15): column structures, fatty acid chains, NAD and FAD rings, ATP synthase.
python3 draw.py  -> writes ../figs/*.svg. FIG[name] = (width, height, alt)."""
import html,math,os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','figs','')
INK,RED,BLUE,HI,ED='#2d3f4b','#b3261e','#2456b3','#ffe08a','#b7791f'; FF='Inter,Helvetica,Arial,sans-serif'; FIG={}
W={'C':13,'H':13,'O':14,'N':13,'S':12,'A':13,'P':12,'R':13,'o':11,'2':7,'3':7,'4':7,'+':8,'−':8,'–':10,' ':5}
wid=lambda s:sum(W.get(c,10) for c in s)
def lab(x,y,s,a='middle',col=None,size=18):
    o='';sh=0
    for c in s:
        k='sub' if c in '234' else 'sup' if c in '+−' else ''
        want={'sub':5,'sup':-7,'':0}[k]; dy=f' dy="{want-sh}"' if want!=sh else ''; sh=want
        f=' font-size="13"' if k else ''; co=col or (RED if c=='O' else BLUE if c=='N' else INK)
        o+=f'<tspan{dy}{f} fill="{co}">{c}</tspan>'
    return f'<text x="{x:.1f}" y="{y+6.3:.1f}" text-anchor="{a}" font-size="{size}" font-weight="700" font-family="{FF}">{o}</text>'
def txt(x,y,s,a='middle',size=17,col=INK,w=700): return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{size}" font-weight="{w}" fill="{col}" font-family="{FF}">{html.escape(s)}</text>'
def ln(x1,y1,x2,y2,w=2.4,d='',col=INK): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"{d}/>'
def box(x0,y0,x1,y1): return f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1-x0:.1f}" height="{y1-y0:.1f}" rx="8" fill="{HI}" stroke="{ED}" stroke-width="1.6"/>'
def save(name,w,h,alt,body):
    a=html.escape(alt,quote=True); w,h=round(w),round(h)
    open(OUT+name+'.svg','w',encoding='utf-8').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{a}"><title>{a}</title><rect width="{w}" height="{h}" fill="#ffffff"/>{body}</svg>'); FIG[name]=(w,h,alt)
def column(name,title,rows,alt,hl=(),dbl=(),part=''):
    """rows, top to bottom: center text, or (left, center, right, up). '=O' as right is a double bond. dbl: row numbers with a C=C to the next row. hl: rows shaded; part "c" = only the center atom (and =O above), "lc" = left group and center."""
    R=[(None,r,None,None) if isinstance(r,str) else tuple(r)+(None,)*(4-len(r)) for r in rows]; B=19
    ext=[]
    for l,c,r,u in R:
        rt=wid(c)-6.5+(B+6+wid(r.lstrip('=')) if r else 0); lf=6.5+(B+6+wid(l) if l else 0); ext.append((lf,rt))
    T=title.split('\n'); tw=max(len(t) for t in T)*9.6/2+4
    L=max(max(e[0] for e in ext)+9,tw); Rr=max(max(e[1] for e in ext)+9,tw); cx=L; w=L+Rr
    y=(52 if R[0][3] else 20); o=bg=''; ys=[]
    for i,(l,c,r,u) in enumerate(R):
        ys.append(y); o+=lab(cx-6.5,y,c,'start')
        if u: o+=ln(cx-3,y-11,cx-3,y-25)+ln(cx+3,y-11,cx+3,y-25)+lab(cx,y-35,u)
        if l: o+=ln(cx-9,y,cx-9-B+3,y)+lab(cx-9-B,y,l,'end')
        if r:
            x0=cx-6.5+wid(c)+2; d=r.startswith('=')
            o+=(ln(x0+1,y-3,x0+B-3,y-3)+ln(x0+1,y+3,x0+B-3,y+3)) if d else ln(x0+1,y,x0+B-3,y); o+=lab(x0+B,y,r.lstrip('='),'start')
        if i in hl: rr=wid(c)-6.5 if part else ext[i][1]; bg+=box(cx-(6.5 if part=='c' else ext[i][0])-6,y-(47 if u else 14),cx+rr+6,y+15)
        if i<len(R)-1:
            if i in dbl: o+=ln(cx-3.2,y+11,cx-3.2,y+29)+ln(cx+3.2,y+11,cx+3.2,y+29)
            else: o+=ln(cx,y+11,cx,y+29)
        y+=40
    y=ys[-1]+42
    for t in T: o+=txt(w/2 if tw>=max(L,Rr)-.1 else cx,y,t); y+=20
    save(name,w,y-8,alt,bg+o)
def both(name,title,rows,alt,hl,hlalt,**k):
    column(name,title,rows,alt,dbl=k.get('dbl',())); column(name+'-hl',title,rows,alt+' '+hlalt,hl=hl,**k)
CO=lambda x:(None,'C',x,'O')
both('acetyl-coa','Acetyl CoA',[CO('S–CoA'),'CH3'],'Acetyl CoA: CH3 bonded to C=O, and the C=O is bonded to S-CoA.',(0,1),'The two carbons of the acetyl group are shaded.',part='c')
column('acetyl-coa-ch3','Acetyl CoA',[CO('S–CoA'),'CH3'],'Acetyl CoA: CH3 bonded to C=O, and the C=O is bonded to S-CoA. The CH3 is shaded.',hl=(1,))
column('pyruvate','Pyruvate',['COO−',(None,'C','=O'),'CH3'],'Pyruvate, 3 carbons: COO minus, C=O, CH3.')
column('pyruvate-hl','Pyruvate',['COO−',(None,'C','=O'),'CH3'],'Pyruvate, 3 carbons: COO minus, C=O, CH3. The C=O is shaded.',hl=(1,))
column('pyruvate-coo','Pyruvate',['COO−',(None,'C','=O'),'CH3'],'Pyruvate, 3 carbons: COO minus, C=O, CH3. The COO minus carbon is shaded.',hl=(0,))
column('lactate-hl','Lactate',['COO−',('HO','C','H'),'CH3'],'Lactate, 3 carbons: COO minus, CH(OH), CH3. The CH(OH) is shaded.',hl=(1,))
both('succinate','Succinate',['COO−','CH2','CH2','COO−'],'Succinate, 4 carbons: COO minus, CH2, CH2, COO minus.',(1,2),'The two CH2 groups are shaded.')
column('succinate-coo','Succinate',['COO−','CH2','CH2','COO−'],'Succinate, 4 carbons: COO minus, CH2, CH2, COO minus. The bottom COO minus is shaded.',hl=(3,))
both('fumarate','Fumarate',['COO−',('H','C',None),(None,'C','H'),'COO−'],'Fumarate, 4 carbons: COO minus, CH, CH, COO minus, with a C=C between the two CH carbons and the H atoms on opposite sides.',(1,2),'The two C=C carbons are shaded.',dbl=(1,))
both('malate','Malate',['COO−',('HO','C','H'),'CH2','COO−'],'Malate, 4 carbons: COO minus, CH(OH), CH2, COO minus.',(1,2),'The CH(OH) and the CH2 are shaded.')
both('alpha-ketoglutarate','α-Ketoglutarate',['COO−','CH2','CH2',(None,'C','=O'),'COO−'],'Alpha-ketoglutarate, 5 carbons: COO minus, CH2, CH2, C=O, COO minus.',(3,4),'The C=O and the COO minus next to it are shaded.')
both('akg','α-Ketoglutarate',['COO−',(None,'C','=O'),'CH2','CH2','COO−'],'Alpha-ketoglutarate, 5 carbons: COO minus, C=O, CH2, CH2, COO minus.',(1,),'The C=O is shaded.')
both('succinyl-coa','Succinyl CoA',['COO−','CH2','CH2',(None,'C','=O'),'S–CoA'],'Succinyl CoA: COO minus, CH2, CH2, then C=O bonded to S-CoA.',(3,4),'The C=O and the S-CoA are shaded.')
both('alanine','Alanine',['COO−',('+H3N','C','H'),'CH3'],'Alanine: COO minus, a carbon with H3N plus and H, and CH3.',(1,),'The carbon with H3N plus is shaded.')
both('glutamate','Glutamate',['COO−',('+H3N','C','H'),'CH2','CH2','COO−'],'Glutamate, 5 carbons: COO minus, a carbon with H3N plus and H, CH2, CH2, COO minus.',(1,),'The carbon with H3N plus is shaded.')
column('oxaloacetate-hl','Oxaloacetate',['COO−',(None,'C','=O'),'CH2','COO−'],'Oxaloacetate, 4 carbons: COO minus, C=O, CH2, COO minus. The C=O is shaded.',hl=(1,))
both('acetoacetyl-coa','Acetoacetyl CoA',[CO('S–CoA'),'CH2',(None,'C','=O'),'CH3'],'Acetoacetyl CoA: C=O bonded to S-CoA, then CH2, C=O, CH3.',(1,2),'The CH2 and the C=O below it are shaded.')
both('acetoacetate','Acetoacetate',['COO−','CH2',(None,'C','=O'),'CH3'],'Acetoacetate, 4 carbons: COO minus, CH2, C=O, CH3.',(2,),'The C=O is shaded.')
both('beta-hydroxybutyrate','β-Hydroxybutyrate',['COO−','CH2',('H','C','OH'),'CH3'],'Beta-hydroxybutyrate, 4 carbons: COO minus, CH2, CH(OH), CH3.',(2,),'The CH(OH) is shaded.')
column('acetoacetate-coo','Acetoacetate',['COO−','CH2',(None,'C','=O'),'CH3'],'Acetoacetate, 4 carbons: COO minus, CH2, C=O, CH3. The COO minus is shaded.',hl=(0,))
column('beta-hydroxybutyrate-coo','β-Hydroxybutyrate',['COO−','CH2',('H','C','OH'),'CH3'],'Beta-hydroxybutyrate, 4 carbons: COO minus, CH2, CH(OH), CH3. The COO minus is shaded.',hl=(0,))
both('acetone','Acetone',['CH3',(None,'C','=O'),'CH3'],'Acetone, 3 carbons: CH3, C=O, CH3.',(1,),'The C=O is shaded.')
both('hmg-coa','HMG-CoA',[CO('S–CoA'),'CH2',('HO','C','CH3'),'CH2','COO−'],'HMG-CoA: C=O bonded to S-CoA, then CH2, a carbon with OH and CH3, CH2, COO minus.',(0,1),'The top two carbons, CH2 and C=O with its S-CoA, are shaded.')
column('acetoacetate-two','Acetoacetate',['COO−','CH2',(None,'C','=O'),'CH3'],'Acetoacetate, 4 carbons: COO minus, CH2, C=O, CH3. The COO minus and the C=O are shaded.',hl=(0,2))
column('beta-hydroxybutyrate-two','β-Hydroxybutyrate',['COO−','CH2',('H','C','OH'),'CH3'],'Beta-hydroxybutyrate, 4 carbons: COO minus, CH2, CH(OH), CH3. The COO minus and the CH(OH) are shaded.',hl=(0,2))
both('acetoacetyl-acp','Acetoacetyl ACP',[CO('S–ACP'),'CH2',(None,'C','=O'),'CH3'],'Acetoacetyl ACP: C=O bonded to S-ACP, then CH2, C=O, CH3.',(2,),'The beta C=O is shaded.')
column('beta-hydroxybutyryl-acp-hl','β-Hydroxybutyryl\nACP',[CO('S–ACP'),'CH2',('H','C','OH'),'CH3'],'Beta-hydroxybutyryl ACP: C=O bonded to S-ACP, then CH2, CH(OH), CH3. The CH(OH) on the beta carbon is shaded.',hl=(2,))
column('citrate-hl','Citrate',['COO−','CH2',('HO','C','COO−'),'CH2','COO−'],'Citrate, 6 carbons: COO minus, CH2, a carbon with OH and COO minus, CH2, COO minus. The carbon with the OH, and the OH, are shaded.',hl=(2,),part='lc')
column('isocitrate-hl','Isocitrate',['COO−','CH2',('H','C','COO−'),('HO','C','H'),'COO−'],'Isocitrate, 6 carbons: COO minus, CH2, a carbon with H and COO minus, CH(OH), COO minus. The CH(OH) is shaded.',hl=(3,))
column('beta-hydroxyacyl-coa-hl','β-Hydroxyacyl CoA',[CO('S–CoA'),'CH2',('HO','C','H'),'R'],'Beta-hydroxyacyl CoA: C=O bonded to S-CoA, then CH2 (the alpha carbon), CH(OH) (the beta carbon), and R, the rest of the chain. The CH(OH) is shaded.',hl=(2,))
column('trans-enoyl-coa','trans-Enoyl CoA',[CO('S–CoA'),('H','C',None),(None,'C','H'),'R'],'Trans-enoyl CoA: C=O bonded to S-CoA, then the alpha carbon and the beta carbon joined by C=C with one H on each, on opposite sides, and R, the rest of the chain.',dbl=(1,))
def urea(name,hl):
    w=220 if hl else 170; cx=w/2; y=62; bg=''; o=ln(cx-3,y-11,cx-3,y-25)+ln(cx+3,y-11,cx+3,y-25)+lab(cx,y-35,'O')+lab(cx,y,'C')+ln(cx-9,y,cx-26,y)+ln(cx+9,y,cx+26,y)+lab(cx-29,y,'H2N','end')+lab(cx+29,y,'NH2','start')
    if hl:
        bg=box(cx-66,y-15,cx-25,y+16)+box(cx+25,y-15,cx+66,y+16)
        for x,t in ((cx-56,('N from','NH4+')),(cx+56,('N from','aspartate'))):
            for i,s in enumerate(t): o+=lab(x,y+34+22*i,s,col=INK,size=17) if '4' in s else txt(x,y+40+22*i,s)
    h=y+(112 if hl else 60); o+=txt(cx,h-14,'Urea')
    save(name,w,h,'Urea: a carbon with a double bond to O and single bonds to two NH2 groups.'+(' Both nitrogen atoms are shaded: the first comes from ammonium ion, the second from aspartate.' if hl else ''),bg+o)
urea('urea',0)
# ---- fatty acid chains ----
def chain(name,n,title,cut):
    s={6:42,12:24,16:21.5,18:19.5}[n]; f=20 if n>12 else 17; x=lambda k:78+(k-2)*s; y=lambda k:46+(9 if k%2 else -9); o=bg=''   # C1 is the COOH carbon
    top=0; o+=lab(8,46+6,'HOOC','start'); pts=[(x(k),y(k)) for k in range(2,n)]
    o+=ln(60,50,*pts[0])
    for a,b in zip(pts,pts[1:]): o+=ln(*a,*b)
    ex,ey=x(n),y(n); px,py=pts[-1]; ux=(ex-px); uy=(ey-py); o+=ln(px,py,px+ux*.62,py+uy*.62)+lab(ex-5,ey+(3 if ey>py else -3),'CH3','start'); w=ex+36; h=122
    if cut:
        m=n//2
        for i in range(1,m):  # cut i is between C(2i) and C(2i+1)
            cx=(x(2*i)+x(2*i+1))/2; o+=ln(cx,20,cx,82,2.6,' stroke-dasharray="5 5"',RED)
        for i in range(1,m+1):
            a=8 if i==1 else (x(2*i-2)+x(2*i-1))/2; b=(x(2*i)+x(2*i+1))/2 if i<m else w-4
            if i%2: bg+=f'<rect x="{a:.1f}" y="22" width="{b-a:.1f}" height="58" fill="{HI}" opacity="0.75"/>'
            o+=txt((a+b)/2,102,str(i),size=f)
        o+=txt(w/2,130,f'{title}: {m-1} cuts, {m} pieces',size=f); h=142
    else: o+=txt(w/2,92,title,size=f); h=104
    save(name,w,h,f'{title.split(" (")[0]}, a straight chain of {n} carbons drawn as a zigzag, with COOH at the left end and CH3 at the right end.'+(f' Dashed lines cut the chain after every second carbon, counting from the COOH end: {n//2-1} cuts give {n//2} two-carbon pieces.' if cut else ''),bg+o)
for nm,n,t in (('palmitic',16,'Palmitic acid'),('stearic',18,'Stearic acid'),('lauric',12,'Lauric acid'),('hexanoic',6,'Hexanoic acid')):
    chain(nm+'-acid',n,f'{t} ({n} C)',0); chain(nm+'-acid-cut',n,t,1)
# ---- coenzyme rings ----
def rings(name,title,atoms,bonds,alt,w,h,sh=()):
    o=bg=''
    for i,j,d,c in bonds:
        (x1,y1,a),(x2,y2,b)=atoms[i],atoms[j]; L=math.hypot(x2-x1,y2-y1); ux,uy=(x2-x1)/L,(y2-y1)/L; s=11 if a else 0; e=11 if b else 0
        if a and a[0]=='C' and len(a)>1: s=13
        if b and b[0]=='C' and len(b)>1: e=13
        p=(x1+ux*s,y1+uy*s,x2-ux*e,y2-uy*e)
        if d==2 and c is None: nx,ny=-uy*3,ux*3; o+=ln(p[0]+nx,p[1]+ny,p[2]+nx,p[3]+ny)+ln(p[0]-nx,p[1]-ny,p[2]-nx,p[3]-ny); continue
        o+=ln(*p)
        if d==2:
            nx,ny=-uy,ux
            if (c[0]-(x1+x2)/2)*nx+(c[1]-(y1+y2)/2)*ny<0: nx,ny=-nx,-ny
            t=.13*L; o+=ln(p[0]+ux*t+nx*6,p[1]+uy*t+ny*6,p[2]-ux*t+nx*6,p[3]-uy*t+ny*6)
    for k,(x,y,a) in atoms.items():
        if not a: continue
        if a=='H3C': o+=lab(x+7,y,a,'end')
        elif a in ('NH2','NH'): o+=lab(x-6.5,y,a,'start')
        elif a=='N+': o+=lab(x,y,'N')+txt(x+13,y+12,'+',size=17,col=BLUE)
        else: o+=lab(x,y,a)
        if k in sh: bg+=f'<circle cx="{x}" cy="{y}" r="13.5" fill="{HI}" stroke="{ED}" stroke-width="1.6"/>'
    o+=lab(w/2,h-16,title,col=INK); save(name,w,h,alt,bg+o)
L=34; q=L*math.sqrt(3)/2
def hexa(cx,cy): return [(cx,cy-L),(cx+q,cy-L/2),(cx+q,cy+L/2),(cx,cy+L),(cx-q,cy+L/2),(cx-q,cy-L/2)]
def nad(red,hl):
    c=(56,82); H=hexa(*c); n=['C4','C3','C2','N','C6','C5']; A={k:(*p,'') for k,p in zip(n,H)}; A['N']=(*H[3],'N' if red else 'N+'); A['R']=(c[0],c[1]+L+34,'R')
    x,y=H[1]; A['Cx']=(x+q,y-L/2,''); A['O']=(x+q,y-L/2-32,'O'); A['NH2']=(x+2*q,y,'NH2')
    db=[('C2','C3'),('C5','C6')] if red else [('C3','C4'),('C5','C6'),('N','C2')]
    R=[('C4','C3'),('C3','C2'),('C2','N'),('N','C6'),('C6','C5'),('C5','C4')]
    B=[(a,b,2 if (a,b) in db or (b,a) in db else 1,c) for a,b in R]+[('N','R',1,None),('C3','Cx',1,None),('Cx','O',2,None),('Cx','NH2',1,None)]
    if red: A['Ha']=(c[0]-17,c[1]-L-27,'H'); A['Hb']=(c[0]+17,c[1]-L-27,'H'); B+=[('C4','Ha',1,None),('C4','Hb',1,None)]
    else: A['Ha']=(c[0],c[1]-L-29,'H'); B+=[('C4','Ha',1,None)]
    nm='nadh' if red else 'nad'
    rings(nm+('-hl' if hl else ''),'NADH' if red else 'NAD+',A,B,('NADH, reactive ring: a six-membered ring with N bonded to R, a C(=O)NH2 group, two C=C bonds, and two H atoms on the top ring carbon.' if red else 'NAD plus, reactive ring: an aromatic six-membered ring with a positively charged N bonded to R, a C(=O)NH2 group, and one H atom on the top ring carbon.')+(' The H atoms on the top ring carbon are shaded.' if hl else ''),184,192,('Ha','Hb') if hl else ())
def fad(red,hl):
    x0,y0=88,98; c1,c2,c3=(x0,y0),(x0+2*q,y0),(x0+4*q,y0); P,Q,S=hexa(*c1),hexa(*c2),hexa(*c3)
    A={'C6':(*P[0],''),'C5a':(*P[1],''),'C9a':(*P[2],''),'C9':(*P[3],''),'C8':(*P[4],''),'C7':(*P[5],''),'N5':(*Q[0],'N'),'C4a':(*Q[1],''),'C10a':(*Q[2],''),'N10':(*Q[3],'N'),
       'C4':(*S[0],''),'N3':(*S[1],'NH'),'C2':(*S[2],''),'N1':(*S[3],'N'),'O4':(S[0][0],S[0][1]-32,'O'),'O2':(S[2][0]+q,S[2][1]+L/2,'O'),'R':(Q[3][0],Q[3][1]+34,'R'),
       'M7':(P[5][0]-q+4,P[5][1]-L/2,'H3C'),'M8':(P[4][0]-q+4,P[4][1]+L/2,'H3C')}
    # H3C labels sit left of the bond end
    B=[('C6','C5a',1,c1),('C5a','C9a',2,c1),('C9a','C9',1,c1),('C9','C8',2,c1),('C8','C7',1,c1),('C7','C6',2,c1),('C5a','N5',1,c2),('N5','C4a',1 if red else 2,c2),('C4a','C10a',2 if red else 1,c3 if red else c2),('C10a','N10',1,c2),('N10','C9a',1,c2),
       ('C4a','C4',1,c3),('C4','N3',1,c3),('N3','C2',1,c3),('C2','N1',1,c3),('N1','C10a',1 if red else 2,c3),('C4','O4',2,None),('C2','O2',2,None),('N10','R',1,None),('C7','M7',1,None),('C8','M8',1,None)]
    if red: A['H5']=(Q[0][0],Q[0][1]-31,'H'); A['H1']=(S[3][0],S[3][1]+31,'H'); B+=[('N5','H5',1,None),('N1','H1',1,None)]
    nm='fadh2' if red else 'fad'
    rings(nm+('-hl' if hl else ''),'FADH2' if red else 'FAD',A,B,('FADH2' if red else 'FAD')+', reactive part: three fused six-membered rings. The left ring has two CH3 groups; the right ring has two C=O groups and an NH. The lower middle N is bonded to R. '+('Two more N atoms each carry an H.' if red else 'Two more N atoms have double bonds to carbon and carry no H.')+((' Those two H atoms are shaded.' if red else ' Those two N atoms are shaded.') if hl else ''),310,222,(('H5','H1') if red else ('N5','N1')) if hl else ())
for r in (0,1):
    for h in (0,1): nad(r,h); fad(r,h)
urea('urea-hl',1)
# ---- ATP synthase, simplified ----
def synth():
    o=f'<rect x="0" y="0" width="330" height="70" fill="#fdecec"/><rect x="0" y="70" width="330" height="62" fill="#fff3d6"/><rect x="0" y="132" width="330" height="178" fill="#e8f1fa"/>'+ln(0,70,330,70,2,'',ED)+ln(0,132,330,132,2,'',ED)
    o+=txt(10,22,'Intermembrane space','start')+lab(10,37,'(many H+)','start',INK,17)
    o+=f'<rect x="118" y="62" width="84" height="78" rx="12" fill="#e3d9f5" stroke="#5b4a9c" stroke-width="2.2"/>'+txt(156,108,'F',size=22)+txt(166,113,'0','start',14)
    o+=f'<rect x="150" y="140" width="20" height="46" fill="#e3d9f5" stroke="#5b4a9c" stroke-width="2.2"/><ellipse cx="160" cy="216" rx="58" ry="34" fill="#ffd9a8" stroke="#a85b12" stroke-width="2.2"/>'+txt(156,223,'F',size=22)+txt(166,228,'1','start',14)
    ar=lambda x,y,a:f'<path d="M{x} {y} l-7 -12 h14 z" fill="{RED}" transform="rotate({a} {x} {y})"/>'
    o+=ln(186,48,186,154,3,'',RED)+ar(186,168,0)+lab(186,36,'H+','middle',RED,19)+lab(200,166,'H+','start',RED,19)
    o+=txt(8,104,'Membrane','start')+lab(214,90,'H+ flows','start',INK,17)+txt(214,118,'through','start')
    o+=txt(252,196,'ADP + P','start',17)+txt(322,201,'i','start',13)+f'<path d="M264 204 C 236 212, 236 232, 258 240" fill="none" stroke="{INK}" stroke-width="2.6"/><path d="M270 244 l-13 2 l5 -12 z" fill="{INK}"/>'+txt(276,250,'ATP','start',17)
    o+=txt(10,296,'Matrix','start'); return o
save('atp-synthase',330,310,'ATP synthase in the inner mitochondrial membrane. The F0 part is a channel that crosses the membrane; a red arrow shows H plus flowing through it from the intermembrane space into the matrix. The F1 part hangs below it in the matrix, where ADP and Pi are joined to make ATP.',synth())
# ---- electron transport sketch for Problem 14.48 ----
def etc():
    o='<rect width="410" height="78" fill="#fdecec"/><rect y="78" width="410" height="110" fill="#fff3d6"/><rect y="188" width="410" height="142" fill="#e8f1fa"/>'+ln(0,78,410,78,2,'',ED)+ln(0,188,410,188,2,'',ED)
    head=lambda x,y,a,c:f'<path d="M{x} {y} l-6.5 -12 h13 z" fill="{c}" transform="rotate({a} {x} {y})"/>'
    o+=txt(8,22,'Intermembrane space','start',19)+txt(8,318,'Matrix','start',19)
    X={'I':40,'CoQ':124,'III':208,'cyt c':292,'IV':370}
    for x in (50,208,360): o+=ln(x,222,x,66,3,'',RED)+head(x,54,180,RED)+lab(x+(24 if x<300 else -24),57,'H+',col=RED,size=19)
    r=lambda x,y,w,t,f,s,rx:f'<rect x="{x-w/2}" y="{y-22}" width="{w}" height="44" rx="{rx}" fill="{f}" stroke="{s}" stroke-width="2.2"/>'+txt(x,y+7,t,size=20)
    for t,x in X.items(): o+=r(x,115,48 if t[0]=='I' else 54,t,*(('#e3d9f5','#5b4a9c',8) if t[0]=='I' else ('#d9efe4','#2d6a4f',22)))
    for a,b in ((64,97),(151,184),(232,265),(319,346)): o+=ln(a+2,115,b-10,115,2.8)+head(b-1,115,-90,INK)
    o+=r(124,188,48,'II','#e3d9f5','#5b4a9c',8)+ln(124,164,124,150,2.8)+head(124,138,180,INK)
    o+=ln(26,248,26,150,2.8)+head(26,138,180,INK)+txt(8,270,'NADH','start',20)
    o+=ln(124,248,124,224,2.8)+head(124,211,180,INK)+lab(124,264,'FADH2',col=INK,size=20)
    o+=ln(382,138,382,232,2.8)+head(382,246,0,INK)+lab(382,264,'O2',col=INK,size=20)
    return o
save('electron-transport',410,330,'Electron transport chain in the inner mitochondrial membrane. Black arrows show the path of electrons: NADH to Complex I to CoQ to Complex III to cyt c to Complex IV to O2. FADH2 passes electrons to Complex II, which passes them to CoQ. Red arrows show H plus leaving the matrix at Complexes I, III and IV.',etc())
if __name__=='__main__': print(len(FIG),'figures')
