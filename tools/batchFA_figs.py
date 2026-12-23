"""Batch FA (2026-12-23): 5.3 disaccharide and 7.4 hexanamide figures.
Run from the repo root: python3 tools/batchFA_figs.py"""
import re
# --- 7.4 hexanamide
F='font-family="Helvetica,Arial,sans-serif" font-size="20" fill="#231f20"'
sub='<tspan font-size="13" dy="5">%s</tspan><tspan dy="-5">&#8203;</tspan>'
ch='CH'+sub%3+('CH'+sub%2)*4
open('figures/structures/hexanamide.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 80" width="280" height="80" role="img" aria-label="CH3CH2CH2CH2CH2-C(=O)-NH2"><rect width="280" height="80" fill="#fff"/><text x="184" y="70" text-anchor="end" {F}>{ch}</text><text x="193" y="70" text-anchor="middle" {F}>C</text><text x="193" y="20" text-anchor="middle" {F}>O</text><g stroke="#231f20" stroke-width="1.8"><path d="M190 26V51M196 26V51M203 63H229"/></g><text x="233" y="70" {F}>NH{sub%2}</text></svg>')
# --- 5.3 disaccharides (Haworth)
I='#2d3f4b';R='#9c3346';FN='font-family="Nunito,Helvetica,Arial,sans-serif"'
def t(x,y,s,a='middle',fs=15,c=I,w=700): 
  s=re.sub(r'_(\d)',lambda m:f'<tspan font-size="{fs*.72:.1f}" dy="{fs*.28:.1f}">{m[1]}</tspan><tspan dy="{-fs*.28:.1f}">&#8203;</tspan>',s)
  return f'<text x="{x:.1f}" y="{y+fs*.35:.1f}" text-anchor="{a}" {FN} font-size="{fs}" font-weight="{w}" fill="{c}">{s}</text>'
def l(p,q,w=2.2): return f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{I}" stroke-width="{w}" stroke-linecap="round"/>'
def ring(cx,cy,pts,osub,front):
  P={k:(cx+x,cy+y) for k,(x,y) in pts.items()}; ks=list(P); o=''
  for i,k in enumerate(ks):
    p,q=P[k],P[ks[(i+1)%len(ks)]]
    def cut(a,b):
      d=((b[0]-a[0])**2+(b[1]-a[1])**2)**.5; return (a[0]+(b[0]-a[0])*10/d,a[1]+(b[1]-a[1])*10/d)
    p2=cut(p,q) if k=='O' else p; q2=cut(q,p) if ks[(i+1)%len(ks)]=='O' else q
    o+=l(p2,q2,4.6 if (k,ks[(i+1)%len(ks)]) in front else 2.2)
  return P,o+t(*P['O'],'O',c=R)
PY=dict(C1=(56,0),C2=(30,30),C3=(-30,30),C4=(-56,0),C5=(-30,-30),O=(30,-30))
PF_=[('C1','C2'),('C2','C3'),('C3','C4')]
def subst(P,k,up,s,a='middle',dx=0):
  x,y=P[k]; d=-1 if up else 1; return l((x,y),(x,y+d*20))+t(x+dx,y+d*29,s,a)
def hexo(cx,cy,c4up,skip=(),red=False):
  P,o=ring(cx,cy,PY,0,PF_)
  o+=subst(P,'C5',True,'CH_2OH')+subst(P,'C2',False,'OH')+subst(P,'C3',True,'OH')
  if 'C4' not in skip: o+=subst(P,'C4',c4up,'OH')
  if red:
    x,y=P['C1']; o+=f'<path d="M{x:.1f} {y:.1f} q3.5 -5 7 0 t7 0 t7 0 t7 0" fill="none" stroke="{I}" stroke-width="2"/>'+t(x+32,y,'OH','start')
  return P,o
def link(A,B,m):
  def c(p):
    d=((m[0]-p[0])**2+(m[1]-p[1])**2)**.5; return (m[0]+(p[0]-m[0])*10/d,m[1]+(p[1]-m[1])*10/d)
  return f'<circle cx="{m[0]:.1f}" cy="{m[1]:.1f}" r="22" fill="#fff0a8" stroke="#e8c547" stroke-width="1.4"/>',l(A,c(A))+l(B,c(B))+t(*m,'O',c=R)
W=560; body=''
def name(x,y,a,b,c): 
  return t(x,y,a,'start',18,'#5b4790',900)+t(x,y+24,b,'start',14,'#3b4a63')+t(x,y+46,c,'start',14,'#2c5f9c',800)
# lactose: galactose C1 up (beta), glucose C4 down -> right ring sits higher
A,a=hexo(80,170,True); B,b=hexo(208,102,False,('C4',),True)
h,k=link(A['C1'],B['C4'],((A['C1'][0]+B['C4'][0])/2,136)); body+=h+a+b+k+name(388,96,'Lactose','galactose + glucose','β-1,4 linkage')
# maltose
A,a=hexo(80,302,False); B,b=hexo(236,302,False,('C4',),True)
h,k=link(A['C1'],B['C4'],((A['C1'][0]+B['C4'][0])/2,335)); body+=h+a+b+k+name(388,280,'Maltose','glucose + glucose','α-1,4 linkage')
# sucrose: glucose C1 down (alpha), fructose C2 up (beta)
A,a=hexo(80,442,False); FU=dict(O=(0,-32),C2=(50,-4),C3=(28,30),C4=(-28,30),C5=(-50,-4))
c2=(A['C1'][0]+44,0)
P,f=ring(c2[0]-50,572,FU,0,[('C2','C3'),('C3','C4'),('C4','C5')])
f+=subst(P,'C5',True,'CH_2OH')+subst(P,'C3',True,'OH')+subst(P,'C4',False,'OH')
x,y=P['C2']; f+=l((x,y),(x+14,y+18))+t(x+17,y+27,'CH_2OH','start')
h,k=link(A['C1'],P['C2'],((A['C1'][0]+P['C2'][0])/2,505)); body+=h+a+f+k+name(388,440,'Sucrose','glucose + fructose','α-1,β-2 linkage')
ALT='Ring structures of three disaccharides, with the O that links the two sugar rings highlighted in yellow. Lactose: galactose joined to glucose by a beta-1,4 linkage; the bond from C1 of galactose points up. Maltose: glucose joined to glucose by an alpha-1,4 linkage; the bond from C1 of the left ring points down. Sucrose: glucose joined to fructose by an alpha-1,beta-2 linkage between their two anomeric carbons.'
open('figures/structures/disaccharides.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 650" width="560" height="650" style="max-width:100%;height:auto" role="img" aria-label="{ALT}"><title>{ALT}</title><rect width="100%" height="100%" fill="#fff"/>{body}</svg>')
