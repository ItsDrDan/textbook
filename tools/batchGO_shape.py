"""Batch GO (shape name): "trigonal pyramid" becomes "trigonal pyramidal" in 1.5, the instructor's correction. python3 tools/batchGO_shape.py <outdir>"""
import re,sys,os
O=sys.argv[1]; os.makedirs(O,exist_ok=True); W=re.compile(r'([Tt]rigonal pyramid)(?!al)')
for f in ('figures/batchGM/shape-table.svg','figures/batchFB/bf3-nh3.svg'):
    s=open(f,encoding='utf-8',newline='').read()
    s=s.replace('a trigonal pyramid with a lone pair on N','trigonal pyramidal with a lone pair on N'); n,k=W.subn(r'\1al',s); open(f,'w',encoding='utf-8',newline='').write(n); print(f,k)
f='pages/live/597058.html'; s=open(f,encoding='utf-8',newline='').read()
s=s.replace('forming a trigonal pyramid."','in a trigonal pyramidal shape."').replace('a trigonal pyramid with a lone pair on N','trigonal pyramidal with a lone pair on N')
n,k=W.subn(r'\1al',s); assert 'pyramidalal' not in n; open(O+'/597058.html','w',encoding='utf-8',newline='').write(n); print('page',k)
