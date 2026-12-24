"""White space at the bottom of each page, from rendered ink (footer excluded). Splits section-ending pages from mid-section gaps."""
import fitz,re,json,sys,collections
from multiprocessing import Pool
F=sys.argv[1]; TOP,BOT=45,740
def work(r):
    d=fitz.open(F); o=[]
    for i in range(*r):
        p=d[i]; px=p.get_pixmap(dpi=36,colorspace=fitz.csGRAY,clip=fitz.Rect(0,TOP,612,BOT)); w,h,s=px.width,px.height,px.samples
        rows=[y for y in range(h) if min(s[y*px.stride:y*px.stride+w])<200]
        last=TOP+(rows[-1]+1)*2 if rows else TOP
        t=p.get_text(); m=re.search(r'\((\d+(?:\.\d+)*)\.(\d+)\)\s*$',t.strip()) or re.search(r'\((\d+\.\d+)\.(\d+)\)',t)
        o.append((i+1,round((BOT-last)/(BOT-TOP),2),m[1] if m else '', 'is shared under a' in t))
    return o
if __name__=='__main__':
    n=len(fitz.open(F))
    with Pool(6) as P: R=sorted(x for y in P.map(work,[(a,min(n,a+50)) for a in range(0,n,50)]) for x in y)
    mid=[]; end=[]
    for k,x in enumerate(R):
        nx=R[k+1] if k+1<n else None
        (mid if nx and nx[2] and nx[2]==x[2] else end).append(x)
    for nm,L in(('mid-section',mid),('section end/other',end)):
        print(nm,len(L),'pages | gap >25%%: %d  >40%%: %d  >60%%: %d'%tuple(sum(x[1]>q for x in L) for q in(.25,.4,.6)),'| avg gap %.0f%%'%(100*sum(x[1] for x in L)/max(1,len(L))))
    W=sorted(mid,key=lambda x:-x[1]); json.dump(W,open('pdf/white-%s.json'%F.split('/')[-1][:-4],'w')); print('worst mid:',W[:24])
    c=collections.Counter(x[2].split('.')[0] for x in mid if x[1]>.4); print('over 40% by chapter',dict(c))
