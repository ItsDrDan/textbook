"""Batch FV: tidy section titles. The titles themselves were changed on LibreTexts with pages/<id>/move (title only, address kept);
this updates the pages that repeat a section title: link hover text and the list of sections in Sources (597271)."""
import re,json,hashlib,html
L='pub/pages/live/'; h=lambda s:hashlib.sha256(s.encode()).hexdigest()
N={'597055':('1.2: Covalent Compounds - Formulas and Names','1.2: Covalent Compounds: Formulas and Names'),
'597060':('1.7: Representing organic compounds','1.7: Representing Organic Compounds'),
'597078':('3.1: Alkenes- Structures and Names','3.1: Alkenes: Structures and Names'),
'597084':('3.7: Aromatic Compounds- Benzene','3.7: Aromatic Compounds: Benzene'),
'597091':('4.2: Alcohols - Nomenclature and Classification','4.2: Alcohols: Nomenclature and Classification'),
'597102':('5.1: Aldehydes and Ketones- Structure and Names','5.1: Aldehydes and Ketones: Structure and Names'),
'597104':('5.3: Adding Alcohols to Aldehydes and Ketones- Hemiacetals and Acetals','5.3: Adding Alcohols to Aldehydes and Ketones: Hemiacetals and Acetals'),
'597109':('6.1: Carboxylic Acids - Structures and Names','6.1: Carboxylic Acids: Structures and Names'),
'597112':('6.4: Chemical Properties of Carboxylic Acids- Ionization and Neutralization','6.4: Chemical Properties of Carboxylic Acids: Ionization and Neutralization'),
'597113':('6.5: Esters - Structures and Names','6.5: Esters: Structures and Names'),
'597118':('6.10: Acid-base reactions','6.10: Acid-Base Reactions'),
'597121':('7.1: Amines - Structures and Names','7.1: Amines: Structures and Names'),
'597124':('7.4: Amides- Structures and Names','7.4: Amides: Structures and Names'),
'597127':('7.7: Chemical Properties of Amides- Hydrolysis','7.7: Chemical Properties of Amides: Hydrolysis'),
'597129':('7.9: Amines in Plants- Alkaloids','7.9: Amines in Plants: Alkaloids'),
'597159':('10.6: Primary structure of proteins','10.6: Primary Structure of Proteins'),
'597160':('10.7: Secondary structure of proteins','10.7: Secondary Structure of Proteins'),
'597161':('10.8: Tertiary structure of proteins','10.8: Tertiary Structure of Proteins'),
'597162':('10.9: Quaternary structure of proteins','10.9: Quaternary Structure of Proteins'),
'597163':('10.10: Protein misfolding and denaturation','10.10: Protein Misfolding and Denaturation'),
'597171':('11.6: Enzyme Regulation- Allosteric Control and Feedback Inhibition','11.6: Enzyme Regulation: Allosteric Control and Feedback Inhibition'),
'597172':('11.7: Enzyme Regulation - Covalent Modification and Genetic Control','11.7: Enzyme Regulation: Covalent Modification and Genetic Control'),
'597178':('12.4: Ribonucleic acid (RNA) and transcription','12.4: Ribonucleic Acid (RNA) and Transcription'),
'597182':('12.9: Genetic engineering','12.9: Genetic Engineering'),
'597188':('13.1: Basics of metabolism','13.1: Basics of Metabolism'),
'597189':('13.2: ATP- the Universal Energy Currency','13.2: ATP: The Universal Energy Currency'),
'597193':('13.5: Oxidation of glucose -the glycolysis','13.5: Glycolysis: The Oxidation of Glucose'),
'597196':('13.7: Glycogen Metabolism- Glycogenesis and Glycogenolysis','13.7: Glycogen Metabolism: Glycogenesis and Glycogenolysis'),
'597197':('13.8: Gluconeogenesis- Glucose Synthesis from Noncarbohydrates','13.8: Gluconeogenesis: Glucose Synthesis from Noncarbohydrates'),
'597202':('14.3: Citric acid cycle','14.3: Citric Acid Cycle'),
'597208':('15.8: Removing the Nitrogen - Transamination and Oxidative Deamination','15.8: Removing the Nitrogen: Transamination and Oxidative Deamination'),
'597209':('15.4: Oxidation of fatty acids','15.4: Oxidation of Fatty Acids')}
out={}; log={}
import glob,os
for f in sorted(glob.glob(L+'*.html')):
    p=os.path.basename(f)[:-5]; s=b=open(f,newline='',encoding='utf-8').read(); n=0
    def tip(m):
        global n
        o,w=N.get(m[3],(None,None))
        if not o: return m[0]
        for x,y in((o,w),(o.split(': ',1)[1],w.split(': ',1)[1])):
            if m[1]==x: n+=1; return m[0].replace('title="%s"'%x,'title="%s"'%y)
        return m[0]
    s=re.sub(r'<a title="([^"]*)"( [^>]*)?href="/@go/page/(\d+)"',lambda m:tip(m),s)
    if p=='597271':
        for o,w in N.values():
            s,k=re.subn(r'(?<=<td>)'+re.escape(o)+r'(?=</td>)|(?<=[;:] )'+re.escape(o)+r'(?=[;.])',lambda m:w,s); n+=k
            if not k: print('597271: no row for',o)
    if s!=b: out[p]=(b,s); log[p]=n
for p,(b,s) in out.items(): open('rest/FV/preview/%s.html'%p,'w',newline='',encoding='utf-8').write(s)
json.dump({'batch':'FV','titles':N,'pages':{p:{'before':h(b),'after':h(s)} for p,(b,s) in out.items()}},open('rest/FV/batchFV_2026-12-23.json','w'),indent=1)
print(log)
