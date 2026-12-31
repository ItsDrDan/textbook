# run from the repo root right after batchHA_stills.js: small file, true colors: median-cut palette plus every exact flat color (labels, beads, charges)
from PIL import Image; import os
from collections import Counter
import sys
for a in sys.argv[1:] or ['enzyme','aaph','protein','glycolysis','cac','etc']:
    p=f'figures/anim-rx/{a}.png'; im=Image.open(p).convert('RGB'); im=im.resize((1950,round(im.height*1950/im.width)),Image.LANCZOS)
    flat=[]
    for col,n in Counter(im.get_flattened_data() if hasattr(im,'get_flattened_data') else im.getdata()).most_common(6000):
        if len(flat)>=110 or n<60: break
        if all(sum(abs(x-y) for x,y in zip(col,k))>26 for k in flat): flat.append(col)
    q=im.quantize(256-len(flat),method=Image.Quantize.MEDIANCUT).getpalette()[:3*(256-len(flat))]
    pal=Image.new('P',(1,1)); L=[v for k in flat for v in k]+q; pal.putpalette((L+[0]*768)[:768])
    im.quantize(palette=pal,dither=Image.Dither.FLOYDSTEINBERG if a in('enzyme','etc','protein','replication') else Image.Dither.NONE).save(p,optimize=True); print(a,len(flat),os.path.getsize(p))
