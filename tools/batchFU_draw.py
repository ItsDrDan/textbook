import re,html
O='rest/FU/figures/batchFU/'; INK,RED,BLUE,GR='#2d3f4b','#c0392b','#1f4fc4','#1e5b7a'
F='font-family="Inter,Helvetica,Arial,sans-serif"'
def T(x,y,s,a='middle',z=20,w=700,c=INK,it=False):
    """_2 subscript, ^+ superscript; O red"""
    out='';sh=0
    for t in re.findall(r'_\d+|\^[^\s\w]|O|[^_^O]+',s):
        k,v=(7,t[1:]) if t[0]=='_' else (-8,t[1:]) if t[0]=='^' else (0,t)
        d=k-sh; sh=k; col=f' fill="{RED}"' if t=='O' and c==INK else ''
        out+=f'<tspan{f" dy=%s"%chr(34)+str(d)+chr(34) if d else ""}{f" font-size=%s{z-6}%s"%(chr(34),chr(34)) if k else ""}{col}>{html.escape(v)}</tspan>'
    return f'<text x="{x}" y="{y+z*.35:.1f}" text-anchor="{a}" font-size="{z}" font-weight="{w}" fill="{c}"{" font-style=%sitalic%s"%(chr(34),chr(34)) if it else ""} {F}>{out}</text>'
L=lambda a,b,c,d,w=2.4:f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round"/>'
def save(n,w,h,alt,b):
    a=html.escape(alt); open(O+n+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{a}"><title>{a}</title><rect width="{w}" height="{h}" fill="#fff"/>{b}</svg>')
def acyl(x,y,right,rx=0):  # CH3-C(=O)-right ; x = left edge
    c=x+82; return T(x,y,'CH_3','start')+L(x+44,y,c-12,y)+T(c,y,'C')+L(c-4,y-14,c-4,y-36)+L(c+4,y-14,c+4,y-36)+T(c,y-50,'O')+L(c+12,y,c+34,y)+T(c+40,y,right,'start')
def arrow(x1,x2,y): return L(x1,y,x2-8,y)+f'<path d="M{x2} {y} l-12 -5 v10 z" fill="{INK}"/>'
def eq(x1,x2,y): return L(x1,y-4,x2,y-4,2.2)+L(x2,y-4,x2-10,y-11,2.2)+L(x1,y+4,x2,y+4,2.2)+L(x1,y+4,x1+10,y+11,2.2)
n=lambda x,y,a,b='':T(x,y,a,z=14,c=GR)+(T(x,y+17,b,z=13,w=400,c=GR) if b else '')
b=T(14,22,'Esterification (reversible)','start',16,800,GR); y=100
b+=acyl(14,y,'OH')+n(92,y+34,'acetic acid')+T(192,y,'+')+T(214,y,'HO','start')+L(246,y,264,y)+T(270,y,'(CH_2)_4CH_3','start')+n(300,y+34,'1-pentanol')
b+=eq(402,472,y)+T(437,y-24,'H^+',z=15)+T(437,y+24,'heat',z=14)
b+=acyl(490,y,'O')+L(628,y,646,y)+T(652,y,'(CH_2)_4CH_3','start')+n(630,y+34,'pentyl acetate','(pear flavor)')+T(788,y,'+')+T(806,y,'H_2O','start')
b+=f'<line x1="14" y1="172" x2="846" y2="172" stroke="#c9d6de" stroke-width="1.5"/>'+T(14,196,'Saponification (goes one way)','start',16,800,GR); y=272
b+=acyl(14,y,'O')+L(152,y,170,y)+T(176,y,'CH_2CH_3','start')+n(130,y+34,'ethyl acetate','(ester)')+f'<line x1="117" y1="{y-26}" x2="117" y2="{y+18}" stroke="{RED}" stroke-width="2.4" stroke-dasharray="5 4"/>'+T(124,y-26,'this bond is cut','start',13,700,RED,True)
b+=T(288,y,'+')+T(330,y,'NaOH')+arrow(402,472,y)
b+=acyl(490,y,'O^−')+T(643,y,'Na^+','start')+n(585,y+34,'sodium acetate','(carboxylate salt)')+T(705,y,'+')+T(724,y,'HO','start')+L(755,y,771,y)+T(776,y,'CH_2CH_3','start')+n(785,y+34,'ethanol','(alcohol)')
save('esterification-saponification',870,336,'Two reactions. Top, esterification, a reversible reaction: acetic acid, CH3-COOH, plus 1-pentanol, HO-(CH2)4CH3, with H plus and heat, in equilibrium with pentyl acetate, CH3-CO-O-(CH2)4CH3 (pear flavor), plus H2O. Bottom, saponification, one way: ethyl acetate, CH3-CO-O-CH2CH3, with the bond between the carbonyl carbon and the oxygen marked as cut, plus NaOH, gives sodium acetate, CH3-COO minus Na plus (a carboxylate salt), plus ethanol, HO-CH2CH3.',b)
br=lambda x,y:T(x,y,'Br')
c=80;save('CBr4-flat',160,150,'CBr4 drawn flat: C in the center bonded to four Br atoms (up, down, left, right).',T(c,75,'C')+L(c,61,c,33)+L(c,89,c,117)+L(66,75,40,75)+L(94,75,120,75)+br(c,18)+br(c,133)+br(24,75)+br(137,75))
h=''.join(f'<line x1="{93+i*5.5:.1f}" y1="{80+i*2-1-i*.7:.1f}" x2="{93+i*5.5-(1+i*.7)*.7:.1f}" y2="{80+i*2+1+i*.9:.1f}" stroke="{INK}" stroke-width="2"/>' for i in range(6))
save('CBr4-3d',180,160,'CBr4 drawn with wedge and dash bonds to show its tetrahedral shape: C bonded to four Br atoms, one up, one lower left in the plane, one hashed (going back) and one on a solid wedge (coming forward).',T(80,72,'C')+L(80,58,80,34)+br(80,18)+L(68,81,42,100)+br(27,110)+h+br(143,95)+f'<path d="M86 86 L104 118 L115 111 Z" fill="{INK}"/>'+br(119,134))
save('but-2-yne',200,50,'CH3C triple bond CCH3: two carbons joined by a triple bond, each with a CH3 group.',T(76,25,'CH_3C','end')+L(84,18,116,18)+L(84,25,116,25)+L(84,32,116,32)+T(124,25,'CCH_3','start'))
g=open('rest/fu_glut.svg').read()
g=g.replace('<text x="375.0" y="234.0" text-anchor="middle"','<text x="384" y="262" text-anchor="start"'); assert g.count('x="384"')==2
g=g.replace('y="176.0"','y="164"').replace('<tspan dy="6">-ATPase</tspan></text>','</text>').replace('y="194.0"','y="198"')
i=g.index('<text x="645.0" y="198"'); g=g[:i]+'<text x="645" y="182" text-anchor="middle" font-size="12" font-weight="700" fill="#5b3a72" font-family="Nunito,Inter,Helvetica,Arial,sans-serif">ATPase</text>'+g[i:]
open(O+'membrane-transport.svg','w').write(g)
for f in('1-v2-1','1-v2-2','1-v2-3','2-1','2-2'):
    s=open(f'pub/figures/print/fig-p597194-{f}.svg').read(); open(O+f'fig-p597194-{f}.svg','w').write(s.replace('&lt;-&gt;','↔').replace('-&gt;','→'))
