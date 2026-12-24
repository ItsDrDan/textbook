"""Batch FX: "Listen to this section" box after the Learning Objectives in 10.1-10.10, plus audio files and transcripts."""
import json,re,hashlib,subprocess,os,sys
P=dict(zip(['10.%d'%i for i in range(1,11)],[str(597154+i) for i in range(10)])); W='voice/'; A='rest/AU/site/textbook/audio/'; h=lambda s:hashlib.sha256(s.encode()).hexdigest()
def show(t):
    for a,b in [(r'\bN H 3 plus','NH₃⁺'),(r'\bH plus','H⁺'),(r'\bP H\b','pH'),(r'\bP I\b','pI'),(r'\bN H 2\b','NH₂'),(r'\bC H 2\b','CH₂'),(r'\bC O O H\b','COOH'),(r'\b([NOS]) H\b',r'\1H'),(r'\beh\b','A'),(r'\bled\b(?=,? and)','lead'),(r'(?<=and )led\b','lead'),('U-S','U.S.'),('U C Davis','UC Davis'),('C D C','CDC'),('E R,','ER,'),('P K U','PKU'),('Y L','-yl'),('R F value','Rf value'),('three-D','3-D'),(r'\bG D A\b','GDA'),(r'\bA C G\b','ACG'),(r'\bS G V\b','SGV'),('P V T, Tim','PVT TIM'),('iron two plus','iron 2+'),('iron three plus','iron 3+'),('PVT TIM Hall','PVT TIM HALL')]: t=re.sub(a,b,t)
    return t
O={}
for s,p in P.items():
    L=[l for l in open(W+'s/%s.txt'%s).read().strip().split('\n') if l!='~']
    text=[[1 if l.startswith('# ') else 2 if l.startswith('## ') else 0,show(re.sub('^#+ ','',l)).rstrip('.') if l[0]=='#' else show(l)] for l in L]
    if os.path.exists(W+'w/%s.json'%s):
        d=json.load(open(W+'w/%s.json'%s)); d['marks']=[[t,show(x).rstrip('.')] for t,x in d['marks']]; d['text']=text; json.dump(d,open(A+s+'.json','w'),ensure_ascii=False,separators=(',',':'))
        if not os.path.exists(A+s+'.m4a') or os.path.getmtime(A+s+'.m4a')<os.path.getmtime(W+'w/%s.wav'%s): subprocess.run(['afconvert','-f','m4af','-d','aac','-b','48000',W+'w/%s.wav'%s,A+s+'.m4a'],check=True)
    x=open('pub/pages/live/%s.html'%p,newline='',encoding='utf-8').read(); u='https://itsdrdan.github.io/textbook/listen.html?s='+s
    k='</div></section>\n'; i=x.index(k)+len(k); assert x.index('Learning Objectives')<i<9000,s
    box='''
<div class="hideprint dd-noprint">
<div class="box-note" style="border-left:6px solid #1d4f7a;">
<p class="boxtitle">Listen to this section</p>
<p><iframe src="%s" width="100%%" height="212" style="border:0;border-radius:12px;background:#fff;" title="Listen to Section %s" loading="lazy"></iframe></p>
<p style="font-size:0.9em;">Not loading? <a style="text-decoration:underline" href="%s" target="_blank" rel="noopener">Open the recording in a new tab</a>.</p>
</div>
</div>
'''%(u,s,u)
    n=x[:i]+box+x[i:]; open('rest/AU/preview/%s.html'%p,'w',newline='',encoding='utf-8').write(n); O[p]={'section':s,'before':h(x),'after':h(n)}
    css='<style>img{max-width:100%;height:auto}body{font:17px Arial;margin:12px}.box-note,.box-objectives,.box-example,.box-exercise{background:#eef5fb;padding:10px 14px;border-radius:6px;margin:14px 0}.boxtitle{font-size:1.2em;font-weight:600;margin:.2em 0 .5em}</style>'
    q=n.replace('https://itsdrdan.github.io/textbook/listen.html','/textbook/listen.html')
    open('rest/AU/site/p/%s.html'%s,'w').write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>%s draft</title><meta name="viewport" content="width=device-width,initial-scale=1">%s</head><body><main class="mt-content-container"><h1>Section %s (private draft)</h1>%s</main></body></html>'%(s,css,s,q))
json.dump({'batch':'FX','pages':O},open('rest/AU/batchFX_2026-12-24.json','w'),indent=1)
print(len(O),'pages; audio',sorted(f for f in os.listdir(A) if f.endswith('m4a')))
