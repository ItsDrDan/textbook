"""Batch GK: Figure 13.7.3 (597196) prints 6.05 in tall so it fits under its text; if it ever does not fit, the text after it moves up. Print only.
python3 tools/batchGK_build.py <outdir>"""
import re,sys
f='pages/live/597196.html'; s=open(f,newline='',encoding='utf-8').read()
m=[x for x in re.finditer(r'<figure[^>]*>(?:(?!</figure>).)*?</figure>',s,re.S) if 'glycogen-switch.svg' in x[0]]; assert len(m)==1; m=m[0]
n=m[0].replace('<figure class="figure">','<figure class="figure dd-pfloat">',1).replace('class="dd-tall ','class="dd-tall dd-h605 ',1); assert n.count('dd-pfloat')==1 and n.count('dd-h605')==1
s=s[:m.start()]+n+s[m.end():]; t='max-height: 8.2in !important; } }'; i=s.rindex(t)+len(t); assert '<style' not in s[i:]
s=s[:i]+' @media print { img.dd-tall.dd-h605 { max-height: 6.05in !important; } } @media print { figure.dd-pfloat { float: top unless-fit; } }'+s[i:]
open(sys.argv[1]+'/597196.html','w',newline='',encoding='utf-8').write(s)
