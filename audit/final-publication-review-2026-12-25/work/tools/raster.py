import json,os,re,io
import resvg_py
from PIL import Image
m=json.load(open('review/imgmap.json'))
out={}; bad=[]
for s,p in m.items():
    h=os.path.basename(p).split('.')[0]
    dst=f"imgs/{h}.png"
    if os.path.exists(dst): out[s]=dst; continue
    data=open(p,'rb').read()
    try:
        head=data[:400].lstrip()
        if head.startswith(b'<?xml') or head.startswith(b'<svg') or b'<svg' in data[:2000]:
            txt=data.decode('utf-8','replace')
            png=bytes(resvg_py.svg_to_bytes(svg_string=txt,width=1000,background='white'))
            im=Image.open(io.BytesIO(png))
        else:
            im=Image.open(io.BytesIO(data))
            if getattr(im,'is_animated',False): im.seek(0)
        im=im.convert('RGBA'); bg=Image.new('RGBA',im.size,'white'); bg.alpha_composite(im); im=bg.convert('RGB')
        w,h_=im.size
        mx=1100
        if max(w,h_)>mx:
            sc=mx/max(w,h_); im=im.resize((int(w*sc),int(h_*sc)),Image.LANCZOS)
        elif w<300 and h_<300:
            im=im.resize((w*2,h_*2),Image.LANCZOS)
        im.save(dst,optimize=True)
        out[s]=dst
    except Exception as e:
        bad.append((s,p,repr(e)[:120]))
json.dump(out,open('review/pngmap.json','w'),indent=0)
print(len(out),'rasterized;',len(bad),'failed')
for b in bad[:30]: print(b)
