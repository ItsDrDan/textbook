"""Batch GD: older pictures replaced on 12.2, 12.4, 12.6, 12.7, 12.8 and 12.9, and the 12.6 codon table repeated in the chapter guide (private copies only).
python3 tools/batchGD_build.py <outdir>  reads pages/live, writes <outdir>/preview/<id>.html and <outdir>/batchGD.json"""
import re,json,hashlib,html,os,sys
O=sys.argv[1]; os.makedirs(O+'/preview',exist_ok=True); A=json.load(open('tools/batchGD_alts.json')); B='https://itsdrdan.github.io/textbook/figures/batchGD/'
CR=' (Diagram: Daniel Kwasniewski, CC BY 4.0.)'; HINT='<span class="fig-scroll-hint" style="display:none">Swipe sideways to see the whole figure.</span>'
def I(n,w=760):
    a=html.escape(A[n]); lab=html.escape(' '.join(A[n].split()[:9]))+'&hellip;'
    return f'<div class="fig-scroll" tabindex="0" role="region" aria-label="Scroll sideways: {lab}"><img class="fig-w780" alt="{a}" width="{w}" style="max-width:100%;height:auto;" src="{B}{n}.svg" /></div>'
def F(names,cap): return f'<figure class="figure">{HINT}'+'\n'.join(I(n) for n in names)+f'<figcaption>{cap}{CR}</figcaption></figure>'
IDS=['597176','597178','597179','597180','597181','597182','597184']; S={p:open(f'pages/live/{p}.html',newline='',encoding='utf-8').read() for p in IDS}; OLD=dict(S)
def rep(p,a,b): assert S[p].count(a)==1,(p,S[p].count(a),a[:70]); S[p]=S[p].replace(a,b)
def one(p,pat,key,new):
    m=[x for x in re.finditer(pat,S[p],re.S) if key in x.group(0)]; assert len(m)==1,(p,key,len(m)); S[p]=S[p][:m[0].start()]+new+S[p][m[0].end():]
def swap(p,key,new): one(p,r'<figure[^>]*>(?:(?!</figure>).)*?</figure>',key,new)
def swapp(p,key,new):  # 12.2: picture paragraph + caption paragraph
    one(p,r'<p class="title"[^>]*>(?:(?!</p>).)*</p>\s*<p class="para"[^>]*><em><strong>(?:(?!</p>).)*</p>',key,new)
N='Figure \\(\\PageIndex{%s}\\): '
# 12.2
swapp('597176','19.5.jpg',F(['dna-strand'],N%1+'Structure of a segment of DNA. A similar segment of RNA would have OH groups on each C2&prime;, and uracil would replace thymine.'))
swapp('597176','19.6a.jpg',F(['double-helix'],N%2+'DNA double helix. (a) The two backbones twist around each other, with the base pairs between them. (b) The same strands drawn flat, showing the complementary bases and their hydrogen bonds.'))
swapp('597176','fig-p597176-base-pairs-v2.jpg',F(['base-pairs'],N%3+'Complementary base pairing. Complementary bases engage in hydrogen bonding with one another: (a) thymine and adenine; (b) cytosine and guanine.'))
# 12.4
swap('597178','clipboard_ebfa895cc304588dc379b4510909df592',F(['rna-strand','rna-types'],N%1+'Top: the structure of a short piece of single-stranded RNA, an alternating phosphate-ribose backbone with a nitrogen base on each ribose. Bottom: the three types of RNA involved in protein synthesis: messenger RNA (mRNA), transfer RNA (tRNA) and ribosomal RNA (rRNA).'))
swap('597178','clipboard_ecbf1f9bd23d3e3a403956feed7f6788f',F(['transcription-in-the-cell'],N%3+'The transcription process in a cell. The boxes in the RNA are exons.'))
swap('597178','clipboard_ed7f9f1997c7fd1f1a2d4805923ab93f1',F(['codons-anticodons'],N%4+'Codons on mRNA and the corresponding anticodons on tRNA for the synthesis of proteins.'))
swap('597178','clipboard_ef40915e260855a07ce902c22ff1af74b',F(['codon-wheel'],N%5+"The 64 codons comprising three consecutive nucleotides in an mRNA read from 5' to 3' direction. The codon is read along the radius from the center to the periphery; e.g., UGG is a codon specifying tryptophan."))
# 12.6: four pictures become one; their captions become steps (a) to (d) under it
AC=lambda x:f'<span class="acronym-ignore">{x}</span>'
new=F(['elongation-four-steps'],N%2+'The elongation steps in protein synthesis. P and A mark the P site and the A site of the ribosome. Anticodons are printed 3&prime;&rarr;5&prime; so they line up with the codons.')+f'''

<p>The four steps in the figure:</p>
<ul style="list-style-type:none">
<li>(a) Protein synthesis is already in progress at the ribosome. The growing polypeptide chain is attached to the tRNA that brought in the previous amino acid (in this illustration, Cys).</li>
<li>(b) An activated tRNA, which has the anticodon {AC('AAA')}, binds to the ribosome next to the previously bound tRNA and interacts with the mRNA molecule through base pairing of the codon and anticodon. The amino acid Phe is being incorporated into the polypeptide chain by the formation of a peptide linkage between the carboxyl group of Cys and the amino group of the Phe. This reaction is catalyzed by the enzyme peptidyl transferase, a component of the ribosome.</li>
<li>(c) The Cys-Phe linkage is now complete, and the growing polypeptide chain remains attached to the tRNA for Phe. The empty tRNA leaves.</li>
<li>(d) The ribosome moves to the right along the mRNA strand. This shift brings the next codon, {AC('GUC')}, into its correct position on the surface of the ribosome. Note that an activated tRNA molecule, containing the next amino acid to be attached to the chain, is moving to the ribosome. Steps (b)&ndash;(d) will be repeated until the ribosome reaches a stop codon.</li>
</ul>'''
one('597179',r'<figure><img alt="Elongation step \(a\).*?\\PageIndex\{2d\}.*?</figure>','PageIndex{2a}',new)
swap('597179','fig-p597179-elongation.svg','<p>Figure \\(\\PageIndex{2}\\) shows one elongation cycle, with the P site and the A site marked: a tRNA enters the A site (a), a peptide bond forms (b), the empty tRNA leaves (c), and the ribosome moves one codon, which is translocation (d). The growing chain is then back in the P site.</p>')
# 12.7, 12.8, 12.9
swap('597180','batchFB/mutations.jpg',F(['mutations'],N%1+'Three types of mutations: substitution (a point mutation), insertion and deletion. The DNA shown is the template strand, read 3&prime;&rarr;5&prime;, so the mRNA below it is its complement.'))
swap('597181','19.18v2.jpg',F(['retrovirus-cycle'],N%2+'Life cycle of a retrovirus.'))
swap('597182','clipboard_e2d4977991ff559290bbb5b6a3de7ca39',F(['recombinant-dna'],N%1+'Recombinant DNA is formed by inserting a DNA fragment of interest into the plasmid of a bacterial cell. In the host cells it replicates and produces the desired protein, using the cell machinery of the host.'))
swap('597182','clipboard_edf5f96153d5d81a38dee34f2786fba5b',F(['pcr'],N%2+'Polymerase chain reaction (PCR): each cycle of PCR doubles the selected DNA segment. The temperatures are typical values.'))
# Chapter 12 guide: the text codon table of 12.6 again, as a reference before the Worked Examples (Dr. Dan, 2026-12-24)
tab=re.search(r'<style type="text/css">/\*<!\[CDATA\[\*/@media screen and \(max-width: 600px\) \{ \.codon-scroll.*?</table></div>',OLD['597179'],re.S).group(0)
assert tab.count('<div class="codon-scroll">')==1; tab=tab.replace('<div class="codon-scroll">','<div class="codon-scroll" tabindex="0" role="region" aria-label="Genetic code table">')
rep('597184','</div><div class="mt-section" id="section_14"><h2 class="editable">Worked Examples</h2>','</div><div class="mt-section" id="section_codon_table"><h2 class="editable">Reference: The Genetic Code</h2>\n<p>Find the first base (5&prime;) in the left column, the second base across the top, and the third base (3&prime;) in the right column. Section 12.6 explains the code, and Section 12.4 shows it as a wheel.</p>\n'+tab+'\n</div><div class="mt-section" id="section_14"><h2 class="editable">Worked Examples</h2>')
# swipe-hint style where a page has none yet; it goes in front of the last style block, because the print rules must stay last
st=re.search(r'<style type="text/css">/\*<!\[CDATA\[\*/\.fig-scroll-hint.*?</style>',open('pages/live/597216.html',newline='',encoding='utf-8').read(),re.S).group(0)
for p in IDS:
    if '.fig-scroll-hint {' in OLD[p] or 'batchGD/' not in S[p]: continue
    k=S[p].rfind('<style')
    S[p]=S[p][:k]+st+'\n'+S[p][k:] if k>=0 else S[p].rstrip('\n')+'\n'+st+'\n'
h=lambda x:hashlib.sha256(x.encode()).hexdigest(); J={'batch':'GD','pages':{}}
for p in IDS: open(f'{O}/preview/{p}.html','w',newline='',encoding='utf-8').write(S[p]); J['pages'][p]={'before':h(OLD[p]),'after':h(S[p])}
json.dump(J,open(f'{O}/batchGD.json','w'),indent=1); print(len(IDS),'pages')
