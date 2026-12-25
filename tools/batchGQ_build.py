"""Batch GQ: "Listen to this section" box after the Learning Objectives in 13.1-13.9, plus audio files and the words shown in the player."""
import json,re,hashlib,subprocess,os
P=dict(zip(['13.%d'%i for i in range(1,10)],'597188 597189 597191 597192 597193 597194 597196 597197 597195'.split())); W='voice/'; A='rest/AU/site/textbook/audio/'; h=lambda s:hashlib.sha256(s.encode()).hexdigest(); O={}
for s,p in P.items():
    text=json.load(open(W+'src13/%s.show.json'%s)); wj=W+'w/%s.json'%s
    if os.path.exists(wj):
        d=json.load(open(wj)); heads=[t for k,t in text if k]; assert len(heads)==len(d['marks']),(s,len(heads),len(d['marks']))
        d['marks']=[[m[0],t] for m,t in zip(d['marks'],heads)]; d['text']=text; json.dump(d,open(A+s+'.json','w'),ensure_ascii=False,separators=(',',':'))
        if not os.path.exists(A+s+'.m4a') or os.path.getmtime(A+s+'.m4a')<os.path.getmtime(W+'w/%s.wav'%s): subprocess.run(['afconvert','-f','m4af','-d','aac','-b','48000',W+'w/%s.wav'%s,A+s+'.m4a'],check=True)
    x=open('pub/pages/live/%s.html'%p,newline='',encoding='utf-8').read(); u='https://itsdrdan.github.io/textbook/listen.html?s='+s; assert 'listen.html' not in x
    m=re.compile(r'</ul>\n</div>(</section>|\n</div></section>)?\n').search(x,x.index('Learning Objectives')); i=m.end(); assert i<9000,s
    box='''
<div class="hideprint dd-noprint">
<div class="box-note" style="border-left:6px solid #1d4f7a;">
<p class="boxtitle">Listen to this section</p>
<p><iframe src="%s" width="100%%" height="212" style="border:0;border-radius:12px;background:#fff;" title="Listen to Section %s" loading="lazy"></iframe></p>
<p style="font-size:0.9em;">Not loading? <a style="text-decoration:underline" href="%s" target="_blank" rel="noopener">Open the recording in a new tab</a>.</p>
</div>
</div>
'''%(u,s,u)
    n=x[:i]+box+x[i:]; assert n.replace(box,'')==x; open('rest/AX/preview/%s.html'%p,'w',newline='',encoding='utf-8').write(n); O[p]={'section':s,'before':h(x),'after':h(n)}
    css='<style>img{max-width:100%;height:auto}body{font:17px Arial;margin:12px}.box-note,.box-objectives,.box-example,.box-exercise{background:#eef5fb;padding:10px 14px;border-radius:6px;margin:14px 0}.boxtitle{font-size:1.2em;font-weight:600;margin:.2em 0 .5em}</style>'
    q=n.replace('https://itsdrdan.github.io/textbook/listen.html','/textbook/listen.html')
    open('rest/AU/site/p/%s.html'%s,'w').write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>%s draft</title><meta name="viewport" content="width=device-width,initial-scale=1">%s</head><body><main class="mt-content-container"><h1>Section %s (private draft)</h1>%s</main></body></html>'%(s,css,s,q))
json.dump({'batch':'GQ','pages':O},open('rest/AX/batchGQ_2026-12-24.json','w'),indent=1)
print(len(O),'pages; audio',sorted(f for f in os.listdir(A) if f.startswith('13') and f.endswith('m4a')))
