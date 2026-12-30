"""Batch HC (2026-12-30): seven more "See It Happen" boxes: 9.2 saponification (plus a link from 6.8), 4.9 disulfide bonds, 15.8 transamination, 15.4 beta-oxidation, 7.3 amine and acid, 3.7 benzene, 10.10 denaturation or hydrolysis.
Same box, short addresses and QR codes as batch HA (the shared parts are read from batchHA_build.py). Stills: node tools/batchHA_stills.js <base url> soap disulfide transamination betaox amine benzene denature
Writes t/<code>.html, qr/<code>.svg, tools/batchHC_2026-12-30.json and audit/preview/<id>.html. Run once, from the repo root, on pages without these boxes."""
src = open('tools/batchHA_build.py', encoding='utf-8').read(); exec(src[:src.index('PLAN = {')]); exec(src[src.index('h = lambda'):src.index('edits, sha')])
NOTE = 'Author request 2026-12-30: seven more reaction animations, revised from his notes ("Prepare all seven")'
PLAN = {
 '597145': [('9.2', 'after Figure 9.2.4 (saponification), before the paragraph on why soap cleans', 'the 18:2 chain). Three NaOH are used.</div></details></div>\n', '597145soap', 'Three Snips Make Soap',
   'Watch three NaOH take a fat apart. The second button is a shortcut for writing the products: trade the positives. The third shows soap lifting grease off skin. Predict which end of the soap goes into the grease.', 'a=soap', 'soap', 'dd-rx4',
   'Four moments from the animation. 1: a fat, glycerol joined to three long chains by three ester links, with three NaOH below it. 2: all three ester links are cut between the C=O carbon and the linking O. 3: glycerol, with an H on each O, and three soaps, each with O minus on the C=O carbon and Na plus beside it. 4: a grease drop above skin cells, surrounded by soap: tails in the grease, negative heads in the water.')],
 '597098': [('4.9', 'after the Professor Tip on thiol oxidation, before Thiols in the mouth', 'the reactant is always <em>two</em> thiol molecules.</p>\n</div>\n', '597098ss', 'Link Up, Break Apart, Curl',
   'Watch [O] take an H from each thiol so the two sulfur atoms can join, then watch [H] break them apart. The third button uses both reactions in order: that is how a hair perm works.', 'a=disulfide', 'disulfide', 'dd-rx4',
   'Four moments from the animation. 1: two protein chains, each with a cysteine whose side chain ends in S-H, and an oxidizing agent, [O]. 2: the two H atoms have left as water and the two S atoms are joined by a disulfide bond. 3: straight hair, two chains side by side held by four S-S bonds. 4: the chains are bent around a roller and three new S-S bonds, between different partners, hold the curl.')],
 '597208': [('15.8', 'after the paragraph on ALT and AST, before Example 1', 'into one molecule, glutamate.</p>\n', '597208trade', 'Trade Places',
   'Watch the amino group and the C=O oxygen trade places, first with alanine and then with aspartate. The third button runs it backward, the way your body makes some amino acids. The molecules are drawn as ions, as they are at pH 7.4.', 'a=transamination', 'transamination', 'dd-rx3',
   'Three moments from the animation. 1: alanine, with NH3 plus and H on its central carbon, next to alpha-ketoglutarate, with a C=O. 2: NH3 plus and H cross to the right while O crosses to the left. 3: pyruvate, now with the C=O, and glutamate, now with NH3 plus and H. The carbon skeletons have not changed.')],
 '597209': [('15.4', 'after the paragraph on counting cycles, before the video', '= 8~\\beta\\text{-oxidation cycles}\\). </p>\n', '597209beta', 'Close the Doors, Open the Doors, Cut',
   'One turn of &beta;-oxidation, one reaction at a time. When H leaves, the doors close and a double bond forms. When water adds, the doors open. Then the scissors cut off two carbons. The second button counts the cuts for a 16-carbon chain.', 'a=betaox', 'betaox', 'dd-rx4',
   'Four moments from the animation. 1: FAD has taken two H, and the alpha and beta carbons share a trans C=C; the cabinet doors are closed. 2: water has added, with OH on the beta carbon and H on the alpha carbon; the doors are open. 3: NAD plus has taken two H, and the beta carbon has a C=O. 4: the chain, two carbons shorter and tied to a new CoA, and the two-carbon piece, acetyl CoA.')],
 '597123': [('7.3', 'after the octylamine equation, before naming amine salts', 'fileid="512726" /></p>\n', '597123proton', 'Donate and Receive',
   'Acids donate protons. Bases receive them. Watch the lone pair on nitrogen receive H<sup>+</sup> from HCl and from the acid in vinegar. Then use the third button to add NaOH and get the free amine back.', 'a=amine', 'amine', 'dd-rx3',
   'Three moments from the animation. 1: methylamine, labeled base, with a lone pair on N, facing HCl, labeled acid. 2: the H plus is now bonded to N, which has four bonds and a plus charge, and Cl minus is left. 3: after OH minus takes the H plus, methylamine has its lone pair back, next to a water molecule.')],
 '597084': [('3.7', 'after the paragraph on substituted benzenes, before Example 1', 'is the core of the sulfa antibiotics.</p>\n', '597084swap', 'Swap One H, or Open the Doors',
   'Benzene and cyclohexene both meet Br<sub>2</sub>. One ring swaps an H. The other opens its doors and adds. Predict which is which, then watch.', 'a=benzene', 'benzene', 'dd-rx4',
   'Four moments from the animation. 1: benzene, drawn with a circle for its six shared electrons, one H shown, and Br2. 2: bromobenzene and HBr; the circle is still there. 3: cyclohexene, its double bond drawn as closed cabinet doors, and Br2. 4: 1,2-dibromocyclohexane, with one Br on each of the two carbons.')],
 '597163': [('10.10', 'at the end of the part on hydrolysis, before Misfolding', 'taken by mouth stops being a drug.</p>\n', '597163cut', 'Unfold It or Cut It',
   'Heat a folded protein and watch what lets go. Then use the water scissors. Keep an eye on the count of peptide bonds: only one of the two changes it.', 'a=denature', 'denature', 'dd-rx3',
   'Three moments from the animation. 1: a folded chain of 15 amino acids held by hydrogen bonds, a salt bridge and nonpolar side chains packed inside. 2: the chain is unfolded, and all 14 peptide bonds are still there. 3: after hydrolysis the 15 amino acids are separate, no peptide bonds are left, and 14 waters were used.')]}
# 6.8: one sentence that points to the box in 9.2
LINK = [('597116', 'One NaOH is used up for each ester.</figcaption></figure>\n', '<p>Watch a fat turn into soap, one snip at a time, in <a title="9.2" href="/@go/page/597145">Section 9.2</a>.</p>\n')]
edits = {}; os.makedirs('audit/preview', exist_ok=True)
for pid, L in PLAN.items():
    page = open(f'pages/live/{pid}.html', encoding='utf-8', newline='').read(); assert 'dd-rx3' not in page; edits[pid] = []
    for sec, where, a, code, title, intro, q, img, cls, alt in L:
        assert page.count(a) == 1, (pid, code, page.count(a)); new = a + box(code, title, intro, q, img, cls, alt)
        page = page.replace(a, new, 1); edits[pid].append({'old': a, 'new': new, 'count': 1, 'note': f'{sec}: {where}', 'why': NOTE})
        u = SITE + 'anim.html?' + q; open(f't/{code}.html', 'w').write(tpl.format(a=html.escape(u), u=u))
        segno.make('https://' + T + code, micro=False, error='m').save(f'qr/{code}.svg', kind='svg', scale=4, border=2, dark='#1f2a44', xmldecl=False, svgclass='segno', lineclass='qrline', omitsize=True)
    i = page.rindex('</style>'); j = page.rfind('/*]]>*/', page.rindex('<style', 0, i), i); k = j if j > 0 else i   # the print rule must sit in the page's last style block
    page = page[:k] + ' ' + PRINT + page[k:]; edits[pid].append({'last_style_add': ' ' + PRINT, 'note': 'print size of the stills'})
    open(f'audit/preview/{pid}.html', 'w', encoding='utf-8', newline='').write(page)
for pid, a, add in LINK:
    page = open(f'pages/live/{pid}.html', encoding='utf-8', newline='').read(); assert page.count(a) == 1, pid
    edits[pid] = [{'old': a, 'new': a + add, 'count': 1, 'note': '6.8: after Figure 6.8.2, a link to the box in 9.2', 'why': NOTE}]
    open(f'audit/preview/{pid}.html', 'w', encoding='utf-8', newline='').write(page.replace(a, a + add, 1))
json.dump({'uploads': [], 'edits': edits}, open('tools/batchHC_2026-12-30.json', 'w'), ensure_ascii=False, indent=1); print({k: len(v) for k, v in edits.items()})
