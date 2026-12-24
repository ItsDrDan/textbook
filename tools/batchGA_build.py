"""Batch GA: seven older pictures replaced on 13.1, 13.3, 14.4, 15.4, 15.5 and 15.10 (private copies only).
python3 tools/batchGA_build.py <outdir>  reads pages/live, writes <outdir>/preview/<id>.html and <outdir>/batchGA_2026-12-24.json"""
import re,json,hashlib,html,os,sys
O=sys.argv[1]; os.makedirs(O+'/preview',exist_ok=True); A=json.load(open('tools/batchGA_alts.json')); B='https://itsdrdan.github.io/textbook/figures/batchGA/'
CR=' (Diagram: Daniel Kwasniewski, CC BY 4.0.)'
def F(n,cap,w=680):
    a=html.escape(A[n]); lab=html.escape(' '.join(A[n].split()[:9]))+'&hellip;'
    return f'<figure class="figure"><span class="fig-scroll-hint" style="display:none">Swipe sideways to see the whole figure.</span><div class="fig-scroll" tabindex="0" role="region" aria-label="Scroll sideways: {lab}"><img class="fig-w780" alt="{a}" width="{w}" style="max-width:100%;height:auto;" src="{B}{n}.svg" /></div><figcaption>{cap}{CR}</figcaption></figure>'
IDS=['597188','597191','597203','597209','597210','597213']; S={p:open(f'pages/live/{p}.html',newline='',encoding='utf-8').read() for p in IDS}; OLD=dict(S)
def rep(p,a,b): assert S[p].count(a)==1,(p,S[p].count(a),a[:70]); S[p]=S[p].replace(a,b)
def swap(p,key,new):  # the whole <figure> that holds key
    m=[x for x in re.finditer(r'<figure[^>]*>(?:(?!</figure>).)*?</figure>',S[p],re.S) if key in x.group(0)]; assert len(m)==1,(p,key,len(m)); S[p]=S[p][:m[0].start()]+new+S[p][m[0].end():]
def dropimg(p,key): m=[x for x in re.finditer(r'<img[^>]*>',S[p]) if key in x.group(0)]; assert len(m)==1; S[p]=S[p].replace(m[0].group(0),'')
N='\\(\\PageIndex{%d}\\)'; ce=lambda x:'\\(\\ce{%s}\\)'%x
# 13.1
dropimg('597188','clipboard_e043534b3c6db9d66a0954dd34769eb55'); rep('597188','<p>The catabolism of food starts from the digestion of food.',F('stages-in-the-cell','The three stages of catabolism, from food to ATP. The arrows cross into the cell through carrier proteins (blue). Most fats reach the blood by way of the lymph (Section 15.1).')+'\n\n<p>The catabolism of food starts from the digestion of food.')
rep('597188',' (<em>Diagram modified from Tim Vickers, vectorized by Fvasconcellos, public domain, via Wikimedia Commons</em>)','')
swap('597188','fig-p597188-nad-nadh',F('nad-nadh','Figure '+N%2+': The coenzyme nicotinamide adenine dinucleotide. Left: the oxidized form, '+ce('NAD^{+}')+'. Right: only the shaded ring changes when it is reduced to '+ce('NADH')+' by '+ce('2H^{+}')+' + '+ce('2e^{-}')+'.'))
swap('597188','clipboard_ebfd50d4ea43cb38a2ee231dcba617316',F('fad-fadh2','Figure '+N%3+': The coenzyme flavin adenine dinucleotide. Left: the oxidized form, '+ce('FAD')+'. Right: only the shaded ring system changes when it is reduced to '+ce('FADH_{2}')+' by '+ce('2H^{+}')+' + '+ce('2e^{-}')+'.'))
# 13.3
swap('597191','fig-p597191-energy-conversions',F('stages-structures','Figure '+N%1+': The three stages of catabolism with structures. Curved arrows: what goes in and what comes off.'))
# 14.4
dropimg('597203','clipboard_e15887bf68ebeefe24148908ba2fc9566'); rep('597203',ce('FADH2')+', as shown in the figure.</p>',ce('FADH2')+', as shown at the bottom of Figure '+N%3+'.</p>')
swap('597203','batchFS/glucose-summary.png',F('glucose-totals','Figure '+N%3+': One glucose, oxidized all the way: glycolysis, oxidative decarboxylation of pyruvate, and two turns of the citric acid cycle, with the '+ce('ATP')+', '+ce('GTP')+', '+ce('NADH')+' and '+ce('FADH2')+' made at each stage.'))
# 15.4
swap('597209','fig-p597209-beta-oxidation.png',F('stearic-acid-rounds','Figure '+N%1+': \\(\\beta\\)-Oxidation of stearic acid. Each round cuts off the shaded two carbons as acetyl CoA. The four reactions of a round are drawn above.'))
# 15.10
swap('597210','clipboard_ec62911aa5953ce1bb43b8c98e83b602d',F('amino-acid-entry','Figure '+N%1+': Where amino acid carbon skeletons enter metabolism, and which amino acids are glucogenic (G), ketogenic (K), or both. Texts differ on threonine.'))
# 15.5: the old map goes; the structure version (batch FZ) moves up into its place
m=re.search(r'<figure class="figure">(?:(?!</figure>).)*batchFZ/ketogenesis\.svg.*?</figure>\n?',S['597213'],re.S); k=m.group(0).rstrip('\n'); S['597213']=S['597213'][:m.start()]+S['597213'][m.end():]
c='Ketone body formation with structures. Steps 2a and 2b are the two halves of step 2 in the table.'; assert k.count(c)==1; k=k.replace(c,'How the liver makes ketone bodies. Steps 2a and 2b are the two halves of step 2 in the Lecture Connection table.')
m=re.search(r'<div class="informalfigure large mt-align-center"><img[^>]*fig-p597213-ketone-bodies\.png[^>]*/></div>',S['597213']); S['597213']=S['597213'][:m.start()]+k+S['597213'][m.end():]
# 13.3 has no swipe-hint style yet
st=re.search(r'<style type="text/css">/\*<!\[CDATA\[\*/\.fig-scroll-hint.*?</style>',open('pages/live/597216.html',newline='',encoding='utf-8').read(),re.S).group(0); S['597191']=S['597191'].rstrip('\n')+'\n'+st+'\n'
h=lambda x:hashlib.sha256(x.encode()).hexdigest(); J={'batch':'GA','pages':{}}
for p in IDS: open(f'{O}/preview/{p}.html','w',newline='',encoding='utf-8').write(S[p]); J['pages'][p]={'before':h(OLD[p]),'after':h(S[p])}
json.dump(J,open(f'{O}/batchGA_2026-12-24.json','w'),indent=1); print(len(IDS),'pages')
