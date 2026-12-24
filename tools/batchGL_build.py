"""Batch GL: the instructor's own figure credit moves from every caption to one line at the bottom of each page.
Other people's credits, and mixed credits, stay in their captions.   python3 tools/batchGL_build.py <outdir>"""
import re,sys,glob,os,html,json
O=sys.argv[1]; os.makedirs(O,exist_ok=True); D='Daniel Kwasniewski'; BV=r'(?: with the (?:<em>)?Bond Voyage!(?:</em>)?(?: reaction)? engine)?'
OWN=[r'\s*\((?:Structures?|Diagram|Figure|Graphs?): '+D+r', CC BY 4\.0\.?\)', r'\s*\(Structures? (?:re)?drawn by '+D+BV+r'[;,] CC BY 4\.0\.?\)',
 r'\s*\(Structures drawn with the (?:<em>)?Bond Voyage!(?:</em>)? engine(?: and by|; diagram:) '+D+r', CC BY 4\.0\.?\)', r'\s*Drawn by '+D+BV+r'; CC BY 4\.0\.', r'\s*(?:Figure|Diagram) by '+D+r', Fresno City College, CC BY 4\.0\.']
LINE='Captioned figures on this page are by '+D+', CC BY 4.0, unless the caption says otherwise. Pictures from other sources keep their own license.'
BALL=' (Figure from <em>The Basics of General, Organic, and Biological Chemistry</em> by Ball, Hill and Scott, CC BY-NC-SA 3.0.)'
OLDF=re.compile(r'\s*Blocks and figures marked as '+D+r'(?:&rsquo;|’|\'|&#39;)s own work keep the CC BY 4\.0 license shown with them\.')
R={'pages':0,'removed':0,'kept':[],'where':{},'odd':[]}
def strip(c,p):
    n=0
    for a in OWN: c,k=re.subn(a,'',c); n+=k
    R['removed']+=n
    if D in c: R['kept'].append((p,re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',c)))[-190:]))
    return c,n
for f in sorted(glob.glob('pages/live/*.html')):
    p=f[-11:-5]; s=old=open(f,newline='',encoding='utf-8').read(); tot=0; o='';i=0
    for m in re.finditer(r'<figcaption[^>]*>.*?</figcaption>',s,re.S):
        c,n=strip(m[0],p); tot+=n; o+=s[i:m.start()]+c; i=m.end()
    s=o+s[i:]
    if p in('597148','597158'):  # two source pictures that named no source
        key={'597148':'An Idealized Animal Cell','597158':'Ball-and-Stick Model of an'}[p]; m=[x for x in re.finditer(r'<figcaption[^>]*>(?:(?!</figcaption>).)*?</figcaption>',s,re.S) if key in x[0] and 'Sheet' not in x[0]]; assert len(m)==1,(p,len(m)); m=m[0]
        e=re.search(r'(\s*(?:</p>)?\s*)</figcaption>$',m[0]); s=s[:m.start()+e.start()]+BALL+s[m.start()+e.start():]
    if tot:
        note=[m for m in re.finditer(r'<p class="adapted-note"[^>]*>.*?</p>',s,re.S) if 'Adapted from' in m[0]]; att=re.search(r'(?<=</a>\. )Structures drawn by '+D+BV+r'; CC BY 4\.0\.(?=</p>)',s)
        if note:
            assert len(note)==1,(p,'notes',len(note)); m=note[0]; t=OLDF.sub('',m[0]); t=t.replace('or with public-domain images, as credited in their captions','or with public-domain images'); s=s[:m.start()]+t+s[m.end():]
        att=re.search(r'(?<=</a>\. )Structures drawn by '+D+BV+r'; CC BY 4\.0\.(?=</p>)',s)
        if att: s=s[:att.start()]+LINE+s[att.end():]; w='attribution section'
        else:
            k=[x for x in (s.rfind('<div class="hideprint dd-noprint dd-report"'),s.rfind('<div class="showprint answer-key">')) if x>len(s)*.3]
            if not k: R['odd'].append((p,s[-200:])); continue
            j=min(k)
            wr=re.search(r'<p[^>]*>(?:<em>)?Written by '+D+r'(?:(?!</p>).)*</p>\s*$',s[:j],re.S)
            if wr: q=s.rindex('</p>',0,j); s=s[:q]+' '+LINE+s[q:]; w='author note'
            else: s=s[:j]+'<p class="adapted-note" style="font-size:.9em;color:#555;border-top:1px solid #ddd;padding-top:.5em;margin-top:1.2em">'+LINE+'</p>\n'+s[j:]; w='own line'
        R['where'].setdefault(w,[]).append(p)
    if s!=old: R['pages']+=1; open(f'{O}/{p}.html','w',newline='',encoding='utf-8').write(s)
print(R['pages'],'pages; credits removed',R['removed'],{k:len(v) for k,v in R['where'].items()}); print('kept in caption:'); [print('  ',*x) for x in R['kept']]; print('odd endings',R['odd'])
json.dump(R,open(O+'/../report.json','w'))
