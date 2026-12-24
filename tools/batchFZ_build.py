"""Batch FZ: puts the structure versions of cycles and pathways on 13 pages (private copies only).
python3 tools/batchFZ_build.py <outdir>  reads pages/live, writes <outdir>/preview/<id>.html and <outdir>/batchFZ_2026-12-24.json"""
import re,json,hashlib,html,os,sys
O=sys.argv[1]; os.makedirs(O+'/preview',exist_ok=True); A=json.load(open('figures/batchFZ/alts.json')); B='https://itsdrdan.github.io/textbook/figures/'
CR=' (Structures: Daniel Kwasniewski, CC BY 4.0.)</figcaption></figure>\n'; SH='Shaded: the group each step just changed. Curved arrows: what goes in and what comes off.'
def fig(src,alt,cap,w=720,cls='fig-w780'):
    a=html.escape(alt); lab=html.escape(' '.join(alt.split()[:9]))+'&hellip;'
    return f'\n<figure class="figure"><span class="fig-scroll-hint" style="display:none">Swipe sideways to see the whole figure.</span><div class="fig-scroll" tabindex="0" role="region" aria-label="Scroll sideways: {lab}"><img class="{cls}" alt="{a}" width="{w}" style="max-width:100%;height:auto;" src="{B}{src}" /></div><figcaption>{cap}'+CR
def F(n,cap,w=720): return fig(f'batchFZ/{n}.svg',A[n],cap,w)
RX=lambda f,alt,cap: fig('pathways/reactions/'+f,alt,cap,560,'fig-w600')
S={}; 
def after(p,key,new,occ=0):  # after the </figure> that follows key
    s=S[p]; i=[m.start() for m in re.finditer(re.escape(key),s)][occ]; j=s.index('</figure>',i)+9; S[p]=s[:j]+new+s[j:]
def rep(p,a,b,n=1): assert S[p].count(a)==n,(p,S[p].count(a),a[:60]); S[p]=S[p].replace(a,b)
IDS=['597192','597194','597196','597197','597200','597202','597204','597209','597212','597213','597214','597216','597217']
for p in IDS: S[p]=open(f'pages/live/{p}.html',encoding='utf-8').read()
OLD=dict(S)
after('597192','batchFS/pyruvate-fates.svg',RX('pyruvate-lactate.svg','Pyruvate to lactate, catalyzed by lactate dehydrogenase. NADH reduces the C=O of pyruvate to the CH(OH) of lactate, and NAD+ is regenerated.','In working muscle, NADH reduces the C=O of pyruvate to an alcohol. '+SH)
 +RX('pyruvate-acetyl-coa.svg','Pyruvate to acetyl CoA, catalyzed by pyruvate dehydrogenase. The COO minus of pyruvate leaves as CO2, NAD+ becomes NADH, and the remaining two carbons are joined to coenzyme A.','With oxygen, the COO<sup>&minus;</sup> of pyruvate leaves as CO<sub>2</sub> and the other two carbons join coenzyme A. The two yeast steps are drawn next. '+SH))
after('597194','fig-p597194-1-v2-1.svg',F('galactose-entry','Galactose with its structures. Follow the shaded group: a phosphate goes on C1, the sugar joins UDP there, the OH on C4 flips, and the phosphate ends up on C6. GALT is a trade: each galactose that joins UDP sends one glucose off as glucose 1-phosphate.')+F('fructose-entry','Fructose in the liver, drawn open-chain. The new phosphate is shaded; aldolase B then splits the chain into two 3-carbon molecules.'))
after('597194','fig-p597194-2-1.svg',F('pentose-phosphate','The pentose phosphate pathway with its structures. Six carbons become five when CO<sub>2</sub> leaves. '+SH,680))
after('597196','fig-p597196-1-1.svg',F('glycogen','The same map with structures. Steps 1 to 4 store glucose; the dashed arrow releases it. '+SH))
after('597197','fig-p597197-4-v2-1.svg',F('gluconeogenesis-bypasses','The bypass reactions with their structures. The group that changes is shaded: CO<sub>2</sub> goes on and comes off, and two phosphates are removed with water.',680))
after('597197','fig-p597197-5.svg',F('cori-cycle','The Cori cycle with structures. Curved arrows show what each step uses and makes: the NADH from glycolysis is spent making lactate, so NAD<sup>+</sup> is ready for the next glucose. The only group that changes between pyruvate and lactate is shaded.',680))
i=S['597197'].index('converting muscle protein into blood glucose.</p>')+len('converting muscle protein into blood glucose.</p>'); S['597197']=S['597197'][:i]+F('glucose-alanine-cycle','The glucose&ndash;alanine cycle with structures. It works like the Cori cycle, but pyruvate carries an amino group (shaded) to the liver. The glutamate made there passes the nitrogen to the urea cycle.',680)+S['597197'][i:]
after('597200','fig-p597200-1.svg',RX('pyruvate-acetyl-coa.svg','Pyruvate to acetyl CoA, catalyzed by pyruvate dehydrogenase. The COO minus of pyruvate leaves as CO2, NAD+ becomes NADH, and the remaining two carbons are joined to coenzyme A.','The same step with structures. '+SH))
m=re.search(r'<figure class="figure">(?:(?!</figure>).)*fig-p597202-1-v2-1.*?</figure>\n?',S['597202'],re.S)
S['597202']=S['597202'][:m.start()]+F('citric-acid-cycle','Figure 14.3.2: The citric acid cycle. Acetyl CoA enters at the top; two carbons leave as CO<sub>2</sub> in steps 3 and 4; oxaloacetate is regenerated in step 8 and starts the next turn. '+SH,640).lstrip('\n')+S['597202'][m.end():]
t=re.search(r'<img[^>]*fig-p597204-yield-flow\.svg[^>]*/>',S['597204']).group(0); u=re.sub(r' fileid="\d+"','',re.sub(r'src="[^"]*"',f'src="{B}batchFZ/atp-yield-flow.svg"',t)).replace('class="internal fig-w860"','class="fig-w860"'); rep('597204',t,u)
after('597204','malate-aspartate-shuttle.svg',F('malate-aspartate-shuttle','The shuttle with structures. The double row of lipids is the inner mitochondrial membrane; the blue shapes are the carrier proteins that let malate and aspartate through. The four-carbon chain never changes length; only the shaded group does: C=O, then CH(OH), then C=O, then the amino group.'))
after('597209','fig-p597209-1.svg',F('beta-oxidation','The same turn with structures. '+SH))
after('597212','fig-p597212-2.svg',F('fat-release','What the lipases do to the molecule. Water breaks the three ester bonds (shaded).'))
i=S['597213'].index('<p>Technically the middle ketone body'); S['597213']=S['597213'][:i]+F('ketogenesis','Ketone body formation with structures. Steps 2a and 2b are the two halves of step 2 in the table. '+SH,680).lstrip('\n')+S['597213'][i:]
after('597214','print/fa_synthesis-v2-1.svg',F('fatty-acid-synthesis','The first turn with structures. '+SH))
after('597216','fig-p597216-2.svg',F('urea-cycle','The urea cycle with structures. '+SH+' Follow the nitrogen: one arrives on carbamoyl phosphate, one on aspartate, and both leave in urea.',640))
after('597217','print/nonessential_aa-v2-1.svg',F('amino-acids-from-keto-acids','Four of these with structures. In a transamination, the C=O of a keto acid becomes the amino group of an amino acid (shaded).'))
st=re.search(r'<style type="text/css">/\*<!\[CDATA\[\*/\.fig-scroll-hint.*?</style>',OLD['597216'],re.S).group(0)
S['597213']=S['597213'].rstrip('\n')+'\n'+st+'\n'
h=lambda x:hashlib.sha256(x.encode()).hexdigest(); J={'batch':'FZ','pages':{}}
for p in IDS: open(f'{O}/preview/{p}.html','w',encoding='utf-8').write(S[p]); J['pages'][p]={'before':h(OLD[p]),'after':h(S[p])}
json.dump(J,open(f'{O}/batchFZ_2026-12-24.json','w'),indent=1); print(len(IDS),'pages')
