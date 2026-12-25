"""Batch GN: the 1.5 shape table and the 13.4 sulfonylurea structures go in swipe boxes, so their labels are easy to read on a phone.
python3 tools/batchGN_build.py <outdir>"""
import re,sys,os
O=sys.argv[1]; os.makedirs(O,exist_ok=True); rd=lambda p:open(f'pages/live/{p}.html',newline='',encoding='utf-8').read(); S={p:rd(p) for p in('597058','597192')}
def rep(p,a,b): assert S[p].count(a)==1,(p,S[p].count(a),a[:80]); S[p]=S[p].replace(a,b)
HINT='<span class="fig-scroll-hint" style="display:none">Swipe sideways to see the whole figure.</span>'
box=lambda img,label:f'{HINT}<div class="fig-scroll" tabindex="0" role="region" aria-label="Scroll sideways: {label}">{img}</div>'
# the page's own swipe box rules, copied from a page that has them
css=re.search(r'\.fig-scroll-hint \{ display: none !important; \} @media screen and \(max-width: 600px\) \{(?:[^{}]*\{[^{}]*\})*\s*\}',S['597192'])[0]; assert '.fig-w600' in css and '.fig-scroll-hint { display: block' in css
p='597058'; m=re.search(r'<figure>(<img class="dd-gm" [^>]*shape-table\.svg" />)',S[p]); rep(p,m[0],'<figure class="figure">'+box(m[1].replace('class="dd-gm"','class="dd-gm fig-w600"'),'table of molecular shapes'))
i=S[p].rindex('/*]]>*/</style>'); assert '.fig-scroll' not in S[p][i-3000:i]; S[p]=S[p][:i]+' '+css+S[p][i:]
p='597192'; m=re.search(r'<p class="mt-align-center">(<img class="dd-gm" [^>]*sulfonylureas\.svg" />)</p>\s*<p class="mt-align-center"><em>(Three sulfonylureas\. The shaded group is the same in all three\.)</em></p>',S[p])
rep(p,m[0],'<figure class="figure">'+box(m[1].replace('class="dd-gm"','class="dd-gm fig-w660"'),'structures of three sulfonylurea drugs')+f'<figcaption>{m[2]}</figcaption></figure>')
for p in S: open(f'{O}/{p}.html','w',newline='',encoding='utf-8').write(S[p]); print(p,len(rd(p)),len(S[p]))
