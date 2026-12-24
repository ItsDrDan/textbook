"""Batch FS: aromatic rings drawn with a double bond on every side -> alternating (Kekule) bonds."""
import re,os,math,collections
S='fable/lt/'; O='rest/FS/fig/'
LN=re.compile(r'<line x1="([-\d.]+)" y1="([-\d.]+)" x2="([-\d.]+)" y2="([-\d.]+)" stroke="([^"]*)" stroke-width="([^"]*)"[^>]*/>')
def load(t): return [(tuple(float(m[i]) for i in range(1,5)),m[5],m[6],m.span()) for m in LN.finditer(t)]
ln=lambda a:math.hypot(a[2]-a[0],a[3]-a[1])
def pairs(L):
    P={}
    for i,(a,s,w,_) in enumerate(L):
        la=ln(a)
        if la<10: continue
        for j,(b,s2,w2,_) in enumerate(L):
            lb=ln(b)
            if i==j or (s,w)!=(s2,w2) or lb>=la*.97 or lb<2: continue
            mx,my=(b[0]+b[2])/2,(b[1]+b[3])/2; ux,uy=(a[2]-a[0])/la,(a[3]-a[1])/la
            per=abs((mx-a[0])*uy-(my-a[1])*ux); al=(mx-a[0])*ux+(my-a[1])*uy
            if abs(ux*(b[3]-b[1])-uy*(b[2]-b[0]))/lb<.06 and la*.13<per<la*.24 and abs(al-la/2)<la*.25: P[i]=j; break
    return P
def benz(L):
    """all-carbon six-rings whose six sides all carry an inner line -> indexes of the three inner lines to drop"""
    P=pairs(L); V=collections.defaultdict(list); pts=[]
    def key(x,y):
        for k,(a,b) in enumerate(pts):
            if math.hypot(a-x,b-y)<1.2: return k
        pts.append((x,y)); return len(pts)-1
    E={}
    for i in P: a=L[i][0]; u,v=key(a[0],a[1]),key(a[2],a[3]); E[i]=(u,v); V[u].append((v,i)); V[v].append((u,i))
    seen=set(); drop=[]; n=0
    for s in list(V):
        def walk(path,ed):
            if len(ed)==6: return ed if path[-1]==s else None
            for v,i in V[path[-1]]:
                if i in ed or (v in path and not(v==s and len(ed)==5)): continue
                r=walk(path+[v],ed+[i])
                if r: return r
        r=walk([s],[])
        if r and not set(r)&seen: seen|=set(r); n+=1; drop+=[P[r[k]] for k in(1,3,5)]
    return drop,n
if __name__=='__main__':
    for f in open('fable/flag12.txt').read().split():
        b=f.split('_',1)[1]
        if b in('fig-p597175-1.svg','fig-p597176-2.svg'): continue
        t=open(S+f).read(); L=load(t)
        if 'raltegravir' in b:
            drop=[4,8,49,20,42,46,51,30,35,53]; n='pyrimidinone, oxadiazole, fluorophenyl'
        else: drop,n=benz(L)
        for i in sorted(drop,key=lambda i:-L[i][3][0]): t=t[:L[i][3][0]]+t[L[i][3][1]:]
        open(O+b,'w').write(t); print(b,'rings',n,'lines removed',len(drop))
    # AMP: the inner line of P=O was a 2-unit speck
    t=open(S+'512598_fig-p597175-3.svg').read(); a='x1="-141.6" y1="-56.8" x2="-141.6" y2="-58.7"'; assert t.count(a)==1
    m='x1="-136.1" y1="-51.7" x2="-136.1" y2="-63.7"'; assert t.count(m)==1
    open(O+'fig-p597175-3.svg','w').write(t.replace(a,'x1="-139.1" y1="-51.7" x2="-139.1" y2="-63.7"').replace(m,'x1="-133.1" y1="-51.7" x2="-133.1" y2="-63.7"'))
