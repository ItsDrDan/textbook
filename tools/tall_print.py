"""Let tall drawings use more of the page in the LibreTexts PDF, which holds every picture to 3 in high.
Marks the pictures that would print word labels under 6 pt (class dd-tall) and adds one print rule to the page's LAST style block.
python3 tools/tall_print.py <in.html> <out.html>   (run from the repo root; prints what it marked)"""
import re,sys,os
RULE='@media print { img.dd-tall { width: auto !important; height: auto !important; max-width: 6.8in !important; max-height: 8.2in !important; } }'
def info(f):
    s=open(f,encoding='utf-8').read(); v=[float(x) for x in re.search(r'viewBox="([^"]+)',s).group(1).replace(',',' ').split()]; z=[]
    for m in re.finditer(r'<text([^>]*)>(.*?)</text>',s,re.S):
        fs=re.search(r'font-size[=:]\s*"?([\d.]+)',m[1])
        if fs and re.search(r'[A-Za-z]{4}',re.sub(r'<[^>]+>','',m[2])): z.append(float(fs[1]))
    return v[2],v[3],min(z) if z else None
def small(tag):
    m=re.search(r'src="https://itsdrdan\.github\.io/textbook/(figures/[^"?]+\.svg)',tag)
    if not m or 'phone' in m[1] or not os.path.exists(m[1]): return None
    W,H,z=info(m[1])
    if not z: return None
    w=re.search(r'(?<![-\w])width[=:]\s*"?([\d.]+)(%?)',tag); wp=522 if not w or w[2] else min(522,float(w[1])*.75); now=min(wp,216*W/H)
    return (m[1],round(z*now/W,1),round(z*min(522,590*W/H)/W,1)) if now<wp-1 and z*now/W<5.95 else None
def fix(s):
    done=[]
    def f(m):
        a=m[0]; r=small(a)
        if not r or 'dd-tall' in a: return a
        done.append(r); return re.sub(r'class="',r'class="dd-tall ',a,1) if re.search(r'\sclass="',a) else a.replace('<img','<img class="dd-tall"',1)
    s=re.sub(r'<img[^>]*>',f,s)
    if done and 'img.dd-tall {' not in s:
        i=s.rindex('</style>'); j=s.rfind('/*]]>*/',s.rindex('<style',0,i),i); k=j if j>0 else i; s=s[:k]+' '+RULE+s[k:]
    return s,done
if __name__=='__main__':
    s,d=fix(open(sys.argv[1],newline='',encoding='utf-8').read()); open(sys.argv[2],'w',newline='',encoding='utf-8').write(s); print(os.path.basename(sys.argv[2]),[(os.path.basename(a),b,c) for a,b,c in d])
