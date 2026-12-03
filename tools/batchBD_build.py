"""Batch BD (2026-12-03): readability rewrites + new hands-on lab boxes.  DRAFT: nothing here is published.

Part A  Plain-language rewrites of the hardest paragraphs found by tools/reading_level.py
        (audit/reading_level_2026-12-03/). Each rewrite keeps every fact and term of the original,
        splits long sentences, and turns asides in brackets into their own sentences. No new content.
Part B  Three Hands-on Lab boxes for game modes built after batch AV (same box format as AJ/AV, QR + short link in print):
          1.7  Lewis Structure Studio, Condensed Formulas (+ link to Skeletal Formulas)   lewisstructures/?course=3B&mode=condensed
          10.2 Peptide Party, Zwitterion & pH                                              aminoacids/?mode=zw&view=lab
          12.2 Peptide Party, Nucleic Acid Bench                                           aminoacids/?mode=na&view=lab
Writes audit/preview/<page>.html, tools/batchBD_2026-12-03.json (edits), tools/batchBD_sha_2026-12-03.json,
t/<code>.html and qr/<code>.svg.
Run: python3 tools/batchBD_build.py  (needs segno for the QR codes)"""
import json, hashlib, os, re, sys

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
pages, E, order = {}, {}, []


def load(p):
    p = str(p)
    if p not in pages:
        pages[p] = [open('pages/live/%s.html' % p, encoding='utf-8').read()] * 2
        order.append(p)
    return p


def e(p, old, new, note, count=1):
    p = load(p)
    t = pages[p][1]
    assert t.count(old) == count, (p, note, t.count(old))
    pages[p][1] = t.replace(old, new)
    E.setdefault(p, []).append({'old': old, 'new': new, 'count': count, 'note': note})


def block(p, start):
    """The whole <p>/<li> block whose text starts with `start` (must be unique on the page)."""
    t = pages[load(p)][1]
    i = t.find(start)
    assert i >= 0 and t.count(start) == 1, (p, start, t.count(start))
    m = list(re.finditer(r'<(p|li)\b[^>]*>', t[:i]))[-1]
    tag = m.group(1)
    j = t.find('</%s>' % tag, i) + len(tag) + 3
    return t[m.start():j], m.group(0), tag


def rw(p, start, new_inner, sec):
    """Replace the inner HTML of the block that starts with `start`."""
    old, open_tag, tag = block(p, start)
    e(p, old, open_tag + new_inner + '</%s>' % tag, 'A %s: plain-language rewrite' % sec)


# ---------------------------------------------------------------- Part A: rewrites
# 14.2 electron carriers
rw(597201, 'Two mobile <strong>electron carriers</strong>',
   'Two mobile <strong>electron carriers</strong> move electrons between the complexes. <strong>Coenzyme Q</strong> (CoQ; the Q is for quinone) '
   'is fat-soluble and moves sideways within the membrane. It carries electrons from complexes I and II to complex III. '
   '<strong>Cytochrome c</strong> is a protein with a heme. Its iron atom is oxidized and reduced over and over, and the heme is held so that it '
   'cannot pick up O<sub>2</sub> the way hemoglobin does. It carries electrons from complex III to complex IV.', '14.2')
rw(597201, 'Know what the acronyms stand for',
   'Know what the acronyms stand for and what the pieces are. ATP is adenosine triphosphate (adenine + ribose + three phosphates). '
   'NAD<sup>+</sup> is nicotinamide adenine dinucleotide (made from niacin). FAD is flavin adenine dinucleotide (made from riboflavin). '
   'CoA is coenzyme A (made from pantothenic acid; it has a reactive &ndash;SH). CoQ is coenzyme Q (a quinone). '
   'GTP is guanosine triphosphate, which the cell uses like ATP.', '14.2')

# 9.1 eicosanoids
rw(597144, "The section's prostaglandins are one of three families",
   "The section's prostaglandins are one of three families of <strong>eicosanoids</strong> (&quot;eicosa&quot; = twenty). All of them are made from "
   "20-carbon unsaturated fatty acids, mainly <strong>arachidonic acid</strong> (20:4, omega-6). The enzyme phospholipase first cuts arachidonic acid "
   "out of a membrane phospholipid. Eicosanoids are not stored in cells. They are made when a stimulus arrives, act within seconds on the cells "
   "right around them, and are destroyed almost at once. That is why they are called short-lived &quot;local hormones.&quot; Two enzyme routes give "
   "three families, and each family has a shape you can recognize in a drawing:", '9.1')
rw(597144, '<strong>Prostaglandins</strong> (made by the <strong>COX</strong>',
   '<strong>Prostaglandins</strong> are made by the <strong>COX</strong> (cyclooxygenase) enzymes, COX-1 and COX-2. The chain is folded into a '
   '<em>five-membered carbon ring</em>, and the members differ in the groups on that ring. Prostaglandins cause inflammation, pain, and fever. '
   'They also protect the stomach lining by stimulating mucus and bicarbonate, help the kidney keep blood flowing, and trigger uterine '
   'contractions in labor.', '9.1')
rw(597144, '<strong>Leukotrienes</strong> (made by <strong>lipoxygenase</strong>',
   '<strong>Leukotrienes</strong> are made by <strong>lipoxygenase</strong> in leukocytes (white blood cells). They have <em>no ring</em>, but they '
   'have three conjugated C=C bonds (double and single bonds alternate), hence &quot;triene.&quot; Leukotrienes drive the inflammatory response. '
   'In asthma they tighten the smooth muscle of the airways and cause mucus and swelling. Newer asthma drugs block leukotriene synthesis or '
   'its receptors, so they treat the cause rather than only the symptoms.', '9.1')

# 11.5 Experiment 14 (lab manual box)
rw(597170, '<strong>Experiment 14 &ndash; Vitamins:</strong>',
   '<strong>Experiment 14 &ndash; Vitamins:</strong> classify vitamins as water- or fat-soluble. Then standardize an iodine solution with a vitamin C '
   'tablet, and measure the vitamin C in a fruit juice and a powdered drink by titration with iodine. Vitamin C reduces I<sub>2</sub>; the first '
   'blue-black color with starch that lasts marks the endpoint. Finally, show that boiling destroys vitamin C.', '11.5')

# 12.4 AUG
rw(597178, 'Codon AUG has two roles',
   'Codon AUG has two roles. In the middle of a series of codons, it codes for methionine. At the beginning of an mRNA, it is the start signal: it '
   'brings in methionine as the first amino acid of the protein. This first methionine is usually removed later from the beginning '
   '(N-terminus) of the protein.', '12.4')

# 2.9 rings
rw(597073, 'Four more ideas complete the picture of rings',
   'Four more ideas complete the picture of rings. (1) The ring formula is C<sub>n</sub>H<sub>2n</sub>. (2) Rings with two or more substituents have '
   'their own numbering rules. (3) Rings of four or more carbons are <strong>not flat</strong>. (4) A ring cannot rotate about its C&ndash;C bonds, '
   'which is why two groups on a ring can be cis or trans.', '2.9')

# 8.5 IMF answer
rw(597138, 'When an exam asks &quot;would you expect monosaccharides',
   'When an exam asks &quot;would you expect monosaccharides to have a high melting point / be water soluble, and why?&quot;, give the IMF answer. '
   'Monosaccharides are polar (dipole&ndash;dipole forces). They also have many hydroxyl groups that both donate and accept hydrogen bonds: with '
   'each other in the solid, and with water in solution.', '8.5')
rw(597138, '<strong>Xylitol</strong> and <strong>sorbitol</strong>, the sugar alcohols',
   '<strong>Xylitol</strong> and <strong>sorbitol</strong> are the sugar alcohols in sugar-free gum and mints. They taste sweet but have no carbonyl, '
   'so cariogenic bacteria ferment them to acid poorly: sorbitol slowly, xylitol almost not at all. (The chemistry of caries is in Section 8.6.) '
   'Xylitol also enters <em>Streptococcus mutans</em> and slows its growth. Chewing raises the flow of saliva, which buffers plaque acid. '
   'Reduction of one carbon is the whole difference between a sugar that feeds plaque and one that does not.', '8.5')

# 12.3 leading/lagging
rw(597177, 'Because the two template strands are antiparallel',
   'Because the two template strands are antiparallel, the two new strands are made differently. One (the <strong>leading strand</strong>) grows '
   'continuously toward the fork. The other (the <strong>lagging strand</strong>) is made in short pieces called <strong>Okazaki fragments</strong>, '
   'each growing away from the fork. Later the primers are replaced by DNA, and <strong>DNA ligase</strong> joins the fragments into one '
   'continuous strand.', '12.3')

# 2.8 haloalkanes
rw(597072, 'Haloalkanes are the first heteroatom-containing family',
   'Haloalkanes are the first family with a heteroatom that this course studies in detail. Lecture treats them as a practice run for everything '
   'that follows. The halogen is named as a prefix, exactly like an alkyl branch. It makes the molecule polar. Moving it along the chain makes a '
   'positional isomer.', '2.8')

# 12.8 viruses
rw(597181, 'The virus attaches to the host cell and its DNA or RNA enters',
   'The virus attaches to the host cell, and its DNA or RNA enters. The host&#39;s enzymes, nucleotides, ribosomes and amino acids then copy the viral '
   'nucleic acid and translate the viral proteins. New virus particles assemble and leave to infect other cells. A <strong>retrovirus</strong> has '
   'one extra first step, <strong>reverse transcription</strong>: reverse transcriptase makes a viral DNA strand from the viral RNA, and that strand '
   'forms its complement. The host then handles the double-stranded viral DNA like one of its own genes. Antiviral drugs block steps that only the '
   'virus performs. For example, the AZT in the section text blocks reverse transcriptase: it is a thymidine look-alike with no 3&prime;-OH, so the '
   'chain cannot grow once AZT is added. <strong>Vaccines</strong> show the immune system a harmless piece of the virus ahead of time. That piece can '
   'be a killed or weakened virus, a recombinant viral protein (hepatitis B, HPV), or, in <strong>mRNA vaccines</strong>, an mRNA that your own '
   'ribosomes translate into one viral protein for a few days.', '12.8')

# 11.4 zymogens
rw(597169, 'Many enzymes are made as inactive <strong>zymogens</strong>',
   'Many enzymes are made as inactive <strong>zymogens</strong> (pepsinogen, trypsinogen, chymotrypsinogen) and are switched on only where they are '
   'needed. Some hormones are switched on the same way, such as insulin from proinsulin. That is regulation, not inhibition; Section 11.7 '
   'covers it.', '11.4')

# 1.1 charge rule
rw(597054, 'You will use this rule constantly',
   'You will use this rule constantly. An amine nitrogen that accepts H<sup>+</sup> becomes N<sup>+</sup> with four bonds (Chapter 7). A carboxylic '
   'acid that loses H<sup>+</sup> leaves an O<sup>&minus;</sup> with one bond and three lone pairs (Chapter 6). The lidocaine in a dental cartridge is '
   'sold in its N<sup>+</sup> form, because the charged ion dissolves in water.', '1.1')

# 5.5 constitutional isomers
rw(597106, 'Constitutional isomers have a different sequence of bonds',
   'Constitutional isomers have their atoms bonded in a different order. That can give three kinds of isomer: a different carbon skeleton '
   '(<strong>skeletal isomers</strong>), different functional groups (<strong>functional group isomers</strong>), or the same functional group in a '
   'different place (<strong>positional isomers</strong>).', '5.5')

# 13.1 where it happens
rw(597188, 'Where it happens is the only cell biology you need',
   'Where it happens is the only cell biology you need. The <strong>cytosol</strong> (the fluid inside the cell) is where glycolysis, glycogen '
   'metabolism, and the pentose phosphate pathway run. The <strong>mitochondrion</strong> is where pyruvate becomes acetyl CoA and where all of '
   'Stage 3 runs. <strong>Ribosomes</strong> are where proteins are made (Chapter 12).', '13.1')
rw(597188, 'Other reactions break down the complex molecules',
   'Other reactions break complex molecules down to release energy. The cell uses that energy as heat, to do work, and to build new molecules; '
   'these reactions also get rid of waste products. For example, the oxidation (catabolism) of glucose is the reverse of photosynthesis.', '13.1')

# 10.3 Experiment 11
rw(597156, '<strong>Experiment 11 &ndash; Amino Acids:</strong>',
   '<strong>Experiment 11 &ndash; Amino Acids:</strong> build amino acid models and classify each one by its R group. Then separate six amino acids by '
   'thin-layer chromatography on cellulose plates. Make the spots visible with <strong>ninhydrin</strong>, which reacts with the free &alpha;-amino '
   'group to give a purple product (the reaction the section text describes). Identify an unknown from its R<sub>f</sub> value: distance moved by '
   'the spot &divide; distance moved by the solvent. Polar, charged side chains stick to the polar cellulose and travel less; nonpolar side chains '
   'travel farther with the solvent.', '10.3')

# 12.7 chemical mutagens
rw(597180, '<strong>Chemicals</strong>: nitrous acid',
   '<strong>Chemicals</strong>: nitrous acid (HNO<sub>2</sub>) deaminates the heterocyclic bases, turning an NH<sub>2</sub> into C=O. Cytosine '
   'becomes uracil, which pairs with A instead of G. Two other kinds of chemical bond to guanine after the liver oxidizes them into reactive '
   'forms: polycyclic aromatic hydrocarbons in tobacco smoke (Chapter 3), and aflatoxin. Aflatoxin is made by molds on poorly stored grain and '
   'nuts, which is why crops such as Valley almonds and pistachios are screened for it. A chemical that causes mutations is a '
   '<strong>mutagen</strong>; one that causes cancer is a <strong>carcinogen</strong>. Most carcinogens are mutagens.', '12.7')

# 7.2 tertiary amines (inherited)
rw(597122, 'The boiling points of tertiary amines',
   'Tertiary amines have no hydrogen atom on the nitrogen, so they cannot form hydrogen bonds with each other. Their boiling points are about the '
   'same as those of ethers of similar molar mass, and a little higher than those of alkanes.', '7.2')

# 15.10 opener
rw(597210, 'The lecture splits amino acid breakdown across three pages',
   'The lecture splits amino acid breakdown across three pages. Transamination and oxidative deamination are classified in Section 15.8, and the '
   'urea cycle gets its own table in Section 15.9. This page covers what the lecture stresses here. The body cannot oxidize nitrogen-containing '
   'compounds for energy, so the N comes off first. Then <strong>20 amino acids give only 7 degradation products</strong>, and every one of them '
   'is a molecule you already know. That makes this the best place to step back and see how carbohydrate, fat, and protein metabolism overlap.', '15.10')

# 1.4 Pauling (inherited)
rw(597057, 'By 1935, Pauling&rsquo;s interest turned to biological molecules',
   'By 1935, Pauling&rsquo;s interest had turned to biological molecules. He won the 1954 Nobel Prize in Chemistry for his research on the chemical '
   'bond and for using it to work out the structures of complex substances such as proteins (Source: Royal Swedish Academy of Sciences, '
   '<a style="text-decoration:underline" href="https://kva.se/en/prize-laureate/linus-carl-pauling-2" rel="noopener" target="_blank">Linus Carl '
   'Pauling</a>). He came very close to finding the double helix structure of <abbr title="Deoxyribonucleic Acid">DNA</abbr>, but James Watson and '
   'Francis Crick announced it first, in 1953. He later won the 1962 Nobel Peace Prize for his work to ban the testing of nuclear weapons.', '1.4')

# 13.7 glycogenolysis (inherited summary list)
rw(597196, 'Glycogenolysis: glycogen phosphorylase',
   'Glycogenolysis: glycogen phosphorylase (a transferase; coenzyme PLP) uses P<sub>i</sub> to release G1P (phosphorolysis). Debranching enzyme moves '
   'three glucose units and hydrolyzes the &alpha;-1,6 bond, freeing glucose (about 10% of the units). G1P &rarr; G6P. In the liver, '
   'glucose-6-phosphatase (a hydrolase) releases free glucose to the blood. Muscle lacks this enzyme, so it sends G6P into glycolysis.', '13.7')

# 14.5 periodontal pocket
rw(597204, 'A deep <em>periodontal pocket</em> is an oxygen-poor environment',
   'A deep <em>periodontal pocket</em> is low in oxygen. The bacteria that thrive there (<em>Porphyromonas gingivalis</em> and other obligate '
   'anaerobes) make their ATP without oxygen, mostly by fermentation. So as a pocket deepens and oxygen falls, the biofilm shifts from the '
   'streptococci of supragingival plaque to anaerobic species. Breaking up the biofilm and reducing pocket depth lets oxygen back in, which shifts '
   'the community toward less harmful organisms. Healing itself needs a lot of oxygen: fibroblasts laying down new collagen and the cells '
   'rebuilding bone need the full 32-ATP yield. That is why tissues with poor blood supply (a smoker&#39;s gingiva, an irradiated jaw) heal slowly, '
   'and why clinicians watch surgical sites in patients with poor circulation.', '14.5')

# 1.8 hydrogen bonding (inherited)
rw(597061, 'Molecules with <strong>hydrogen atoms</strong> bonded to electronegative atoms',
   'Molecules with <strong>hydrogen atoms</strong> bonded to <strong>O, N, or F</strong> attract each other unusually strongly. This strong type of '
   'dipole-dipole attraction is called <strong><span>hydrogen bonding</span></strong>. Two things cause it. First, the electronegativity difference '
   'between H (2.1) and the atom it is bonded to (4.0 for F, 3.5 for O, 3.0 for N) is very large. Second, the H atom is very small, and F, O, and N '
   'are fairly small too. Together these give <strong><em>highly concentrated partial charges</em> </strong>on these atoms. The hydrogen atom has no '
   'electrons except the ones in its covalent bond, so its positive nucleus is almost completely exposed. It is strongly attracted to lone pairs '
   'of electrons on nearby molecules.', '1.8')

# 9.3 glycerophospholipid
rw(597146, 'In lecture a glycerophospholipid is',
   'In lecture, a glycerophospholipid is &quot;a triacylglycerol with the third fatty acid swapped for a phosphodiester bonded to an amino '
   'alcohol.&quot; Learn the four membrane and signaling families by their backbone. Then learn why a polar head on two nonpolar tails is exactly '
   'what a membrane needs.', '9.3')

# 10.7 alpha helix (inherited; keep the image as is)
old, ot, tg = block(597160, 'In the \\(\\alpha\\)-helix portion, the polypeptide chain acquires')
new = old.replace('In the \\(\\alpha\\)-helix portion, the polypeptide chain acquires a coil shape spiraling clockwise from N-terminus  to C-terminus, '
                  'held by hydrogen bonds between the carbonyl groups and amine groups in the backbone and side chains protruding outwards, as illustrated '
                  'in the model shown here.',
                  'In an \\(\\alpha\\)-helix, the polypeptide chain coils clockwise from the N-terminus to the C-terminus, as the model here shows. Hydrogen '
                  'bonds between C=O and N&ndash;H groups of the backbone hold the coil in place, and the side chains point outward.')
assert new != old
e(597160, old, new, 'A 10.7: plain-language rewrite')

# 8.3 glucose names (inherited)
rw(597136, 'D-Glucose, generally referred to as simply glucose',
   'D-Glucose, usually just called glucose, is the most common sugar in nature. Most of the carbohydrates we eat are eventually turned into it, '
   'through a series of reactions that produce energy for our cells. Glucose has three other names. <em>Dextrose</em> comes from the fact that it '
   'rotates plane-polarized light clockwise (dextrorotatory). <em>Corn sugar</em> comes from the fact that, in the United States, glucose is made '
   'commercially by hydrolysis of cornstarch. <em>Blood sugar</em> comes from the fact that it is the carbohydrate in the blood of animals. A normal '
   'fasting blood glucose is about 70&ndash;99 mg/dL of plasma (older sources give upper limits of 105 or 110 mg/dL). Normal urine contains little '
   'or no glucose, 0&ndash;15 mg/dL (Source: MedlinePlus, <a style="text-decoration:underline" href="https://medlineplus.gov/ency/article/003581.htm" '
   'rel="noopener" target="_blank">Glucose Urine Test</a>).', '8.3')

# 13.6 sweeteners
rw(597194, 'A patient on a galactose-free or lactose-free diet',
   'A patient on a galactose-free or lactose-free diet is no safer from <em>dental caries</em>. Plaque bacteria ferment glucose, fructose, and '
   'sucrose just as readily, and the soy formulas and lactose-free products that replace milk often use sucrose or corn-syrup solids as the '
   'carbohydrate. Fructose is no safer either. Agave nectar and &ldquo;natural&rdquo; fruit-juice sweeteners are sold as gentler than sucrose, but '
   'fructose is a six-carbon sugar that oral bacteria feed into glycolysis and turn into lactic acid. A soda sweetened with high-fructose corn syrup '
   'keeps plaque below the critical pH of 5.5 just as long as one sweetened with sucrose. Sucrose does carry one extra penalty: bacteria build '
   'sticky glucans from it. So when a patient asks which sweetener is &ldquo;safe,&rdquo; the honest answer has two parts. Only the non-sugar '
   'sweeteners and the sugar alcohols are low-acid choices (plaque bacteria cannot ferment xylitol, and they ferment sorbitol and erythritol slowly '
   'if at all). And how often a patient has sugar matters more than which sugar it is.', '13.6')

# 15.2 opener (inherited)
rw(597212, 'A nurse weighing a patient in diabetic ketoacidosis',
   'Think of a nurse weighing a patient in diabetic ketoacidosis, a dietitian planning calories for a burn patient, and a dental hygienist who '
   'notices a patient&#39;s weight loss and acetone breath. All three are looking at the same tissue at work: <strong>adipose tissue</strong>, the '
   'body&#39;s fat store. This section follows triacylglycerol into the fat cell after a meal and back out during fasting or stress. It shows how '
   'two hormones you already know, insulin and glucagon, decide which way the traffic runs.', '15.2')

# ---------------------------------------------------------------- Part B: lab boxes
G = 'https://itsdrdan.github.io/'
LINKS = {}


def box(code, title, game, url, body, height):
    LINKS[code] = url
    u = url.replace('&', '&amp;')
    return ('<div class="box-note" style="border-left:6px solid #1f8a70;">\n'
            '<p class="boxtitle">Hands-on Lab: %s</p>\n%s\n'
            '<p class="hideprint"><iframe src="%s" width="100%%" height="%d" style="border:0;border-radius:12px;background:#f5f6fb;" '
            'title="Hands-on Lab: %s" loading="lazy"></iframe></p>\n'
            '<div class="hideprint dd-noprint">\n<p style="font-size:0.9em;">Not loading? <a style="text-decoration:underline" '
            'target="_blank" rel="noopener" href="%s">Open this lab in a new tab</a>.</p>\n</div>\n'
            '<div class="showprint" style="font-size:0.9em;overflow:hidden;"><img src="https://itsdrdan.github.io/textbook/qr/%s.svg" '
            'alt="QR code for itsdrdan.github.io/textbook/t/%s" width="96" height="96" style="float:right;width:96px;height:96px;margin:0 0 6px 12px;" />'
            '<p>This lab runs online in <em>%s</em>. Scan the QR code or go to <strong>itsdrdan.github.io/textbook/t/%s</strong>.</p></div>\n'
            '</div>\n') % (title, body, u, height, title, u, code, code, game, code)


PRINT = ('<style type="text/css">/*<![CDATA[*/@media print { .mt-content-container div.hideprint.dd-noprint, div.hideprint.dd-noprint '
         '{ display: none !important; visibility: hidden !important; } }/*]]>*/</style>')


def print_rule(p):
    t = pages[load(p)][1]
    if 'div.hideprint.dd-noprint {' in t or 'div.hideprint.dd-noprint, div' in t:
        return
    tail = t[-200:]
    assert t.count(tail) == 1
    e(p, tail, tail + '\n' + PRINT, 'B: print rule that hides the "Not loading?" line (same as batch AL pages)')


TRY = '<div class="box-note" style="border-left:6px solid #86509b;">\n<p class="boxtitle">Try It: '

# B1. 1.7 Representing organic compounds: Lewis Structure Studio condensed + skeletal
SKEL = G + 'lewisstructures/?course=3B&mode=skeletal'
B1 = box('597060lab', 'Condensed and skeletal formulas', 'Lewis Structure Studio', G + 'lewisstructures/?course=3B&mode=condensed',
         '<p>Practice moving between the ways of drawing one molecule. You get a name, a skeletal (line-angle) structure or an expanded structure, '
         'and write the condensed formula. When that is easy, switch to '
         '<a style="text-decoration:underline" target="_blank" rel="noopener" href="%s">Skeletal Formulas</a>, which goes the other way: from a '
         'name or condensed formula to the line-angle drawing.</p>' % SKEL.replace('&', '&amp;'), 900)
t = pages[load(597060)][1]
i = t.find('<p class="boxtitle">Summary')
j = t.rfind('<div', 0, i)
anchor = t[j:i + len('<p class="boxtitle">Summary')]
e(597060, anchor, B1 + anchor, 'B 1.7: Hands-on Lab box (Lewis Structure Studio, Condensed / Skeletal Formulas)')
print_rule(597060)

# B2. 10.2 Acid-base properties of amino acids: Peptide Party Zwitterion & pH
B2 = box('597155zw', 'Build the zwitterion', 'Peptide Party', G + 'aminoacids/?mode=zw&view=lab',
         '<p>Move H<sup>+</sup> on a 3-D model of an amino acid. Make the zwitterion first: the &ndash;COOH gives its H<sup>+</sup> to the '
         '&ndash;NH<sub>2</sub>. Then make the form in strong acid and the form in strong base. Set the formal charge on each N and O and give the '
         'net charge. The pH Dial above shows <em>when</em> each group gains or loses H<sup>+</sup>; this lab shows <em>where</em> the H<sup>+</sup> '
         'goes and why the charges come out as they do.</p>', 640)
e(597155, '</div>\n' + TRY + 'Amino acids and charge</p>', '</div>\n' + B2 + TRY + 'Amino acids and charge</p>',
  'B 10.2: Hands-on Lab box (Peptide Party, Zwitterion & pH)')

# B3. 12.2 Nucleic acid structure: Peptide Party Nucleic Acid Bench
B3 = box('597176lab', 'Base pairs and antiparallel strands', 'Peptide Party', G + 'aminoacids/?mode=na&view=lab',
         '<p>Line up two bases and draw the hydrogen bonds between them: A with T, G with C, or a pair that does not work. Then join nucleotides '
         'with phosphodiester bonds, label the 5&prime; and 3&prime; ends, and turn a second strand so that the bases pair and the strands run in '
         'opposite directions.</p>', 900)
t = pages[load(597176)][1]
assert t.count(TRY + 'DNA structure</p>') == 1
e(597176, TRY + 'DNA structure</p>', B3 + TRY + 'DNA structure</p>', 'B 12.2: Hands-on Lab box (Peptide Party, Nucleic Acid Bench)')
print_rule(597176)

# ---------------------------------------------------------------- outputs
try:
    import segno
except ImportError:
    sys.exit('needs segno (use the scratchpad venv)')
RED = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" '
       'content="width=device-width,initial-scale=1"><title>Open the lab</title><meta http-equiv="refresh" content="0; url=%s">'
       '<script>location.replace("%s")</script></head><body style="font-family:system-ui,sans-serif;padding:24px"><p><a href="%s">'
       'Open the lab</a></p></body></html>')
for code, url in LINKS.items():
    ua = url.replace('&', '&amp;')
    open('t/%s.html' % code, 'w').write(RED % (ua, url, ua))
    segno.make('https://itsdrdan.github.io/textbook/t/' + code, micro=False, error='m').save(
        'qr/%s.svg' % code, kind='svg', scale=4, border=2, dark='#1f2a44', xmldecl=False, svgclass='segno', lineclass='qrline', omitsize=True)

h = lambda x: hashlib.sha256(x.encode()).hexdigest()
sha = {p: {'before': h(pages[p][0]), 'after': h(pages[p][1])} for p in order}
os.makedirs('audit/preview', exist_ok=True)
for p in order:
    open('audit/preview/%s.html' % p, 'w', encoding='utf-8').write(pages[p][1])
json.dump({'batch': 'BD', 'date': '2026-12-03', 'uploads': [], 'edits': E}, open('tools/batchBD_2026-12-03.json', 'w'), ensure_ascii=False, indent=1)
json.dump(sha, open('tools/batchBD_sha_2026-12-03.json', 'w'))
print(sum(len(v) for v in E.values()), 'edits on', len(E), 'pages;', len(LINKS), 'short links')
