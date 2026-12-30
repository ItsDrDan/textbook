"""Batch HD (2026-12-30): six biochemistry "See It Happen" boxes: 11.4 enzymes and inhibitors, 10.2 amino acids and pH, 12.6 DNA to protein (plus a link from 12.4), 13.5 glycolysis, 14.3 citric acid cycle, 14.4 electron transport.
Same box, short addresses and QR codes as batch HA (the shared parts are read from batchHA_build.py). Stills: node tools/batchHA_stills.js <base url> enzyme aaph protein glycolysis cac etc
Writes t/<code>.html, qr/<code>.svg, tools/batchHD_2026-12-30.json and audit/preview/<id>.html. Run once, from the repo root, on pages without these boxes."""
src = open('tools/batchHA_build.py', encoding='utf-8').read(); exec(src[:src.index('PLAN = {')]); exec(src[src.index('h = lambda'):src.index('edits, sha')])
NOTE = 'Author request 2026-12-30: six biochemistry animations, polished from his notes ("prepare the boxes, stills and QR codes for all six")'
PLAN = {
 '597169': [('11.4', 'after the paragraph on noncompetitive inhibitors, before the Summary', 'does <em>not</em> reverse the inhibitory effect.</p>\n', '597169park', 'One Parking Spot',
   'Think of the active site as a parking spot. Watch sucrase cut sucrose. Then watch one inhibitor take the spot and another change its shape. Predict which one you can beat by adding more substrate.', 'a=enzyme', 'enzyme', 'dd-rx3',
   'Four moments from the animation. 1: sucrose, glucose joined to fructose, sits in the active site of sucrase. 2: glucose and fructose have left and the active site is open again. 3: a competitive inhibitor, shaped like the substrate, sits in the active site while the substrate waits outside. 4: a noncompetitive inhibitor sits in the allosteric site; the active site has changed shape, and more substrate does not fit.')],
 '597155': [('10.2', 'after the three rules for the sign of the net charge, before Electrophoresis', 'the amino group is still &ndash;NH<sub>3</sub><sup>+</sup>.)</li>\n</ul>\n', '597155ph', 'Low pH, Add H. High pH, Remove H.',
   'Acids donate protons. Bases receive them. Watch alanine do both to make a zwitterion, then move the pH down and up. The third button shows lysine, which has a second amino group.', 'a=aaph', 'aaph', 'dd-rx3',
   'Four moments from the animation, each with a pH scale. 1: alanine at pH 1, with NH3 plus and COOH, net charge +1. 2: alanine at its pI, pH 6.0, with NH3 plus and COO minus, net charge 0. 3: alanine at pH 12, with NH2 and COO minus, net charge -1. 4: lysine at pH 7.4, with two NH3 plus groups and one COO minus, net charge +1.')],
 '597179': [('12.6', 'after the four steps of elongation, before the history of the genetic code', 'will be repeated until the ribosome reaches a stop codon.</li>\n</ul>\n', '597179make', 'DNA to Protein',
   'Follow a tiny gene from the nucleus to a ribosome. First copy the DNA into mRNA, then read the mRNA three letters at a time. The third button changes one letter, the change behind sickle cell disease.', 'a=protein', 'protein', 'dd-rx3',
   'Four moments from the animation. 1: RNA polymerase moves along the DNA template strand and builds mRNA, with U across from A. 2: the mRNA leaves the nucleus through a pore and heads to a ribosome. 3: on the ribosome, a tRNA with the anticodon AAA pairs with the codon UUU, and its Phe is now joined to Met. 4: after one letter changes, Val replaces Glu; normal red blood cells are round and the changed ones are sickle-shaped.')],
 '597193': [('13.5', 'after the ten reactions, before the video', 'Step 10 also runs twice per glucose, so it makes 2 ATP.</p>\n', '597193cut', 'Spend, Cut, Earn',
   'Start with the simple carbon count. Then use the Reactions buttons to see the full structures. A purple tag names the organic reaction at each step, so you can see where you met it before. The last two buttons show what happens to pyruvate.', 'a=glycolysis', 'glycolysis', 'dd-rx3',
   'Four moments from the animation. 1: glucose 6-phosphate, a ring with a phosphate on carbon 6; one ATP has been spent. 2: the open chain has been cut between carbons 3 and 4 into DHAP and G3P, each with one phosphate. 3: the aldehyde of G3P has been oxidized to 1,3-bisphosphoglycerate, and NADH is made. 4: PEP has handed its phosphate to ADP, which makes ATP and leaves an enol. A simple count of carbons, ATP and NADH is at the side of each picture.')],
 '597202': [('14.3', 'after the totals for two turns, before the note on predicting energetic molecules', 'worth 20 ATP in all after electron transport (Section 14.5).</p>\n</section>\n', '597202turn', 'Two In, Two Out',
   'Watch two carbons join the cycle and two leave as CO<sub>2</sub>. The Reactions buttons show the full structures and name the organic reaction at each step. Watch for the doors: they close when H leaves and open when water adds.', 'a=cac', 'cac', 'dd-rx3',
   'Four moments from the animation. 1: the CH2 of acetyl CoA, in gold, has added to the C=O of oxaloacetate; the cabinet doors are open. 2: isocitrate has been oxidized; its C-OH is now C=O, and NADH is made. 3: succinate has lost two H and become fumarate, with a trans C=C; the doors are closed and FADH2 is made. 4: water has added to fumarate and made malate, with a new OH; the doors are open. A small wheel at the side of each picture shows the place in the cycle.')],
 '597203': [('14.4', 'after the F1 part of ATP synthase, before Heating the body', 'and the ATP is released (Figure \\(\\PageIndex{2}\\) c).</p>\n', '597203pump', 'Pump, Then Spin',
   'Zoom into a mitochondrion and follow two electrons from NADH to oxygen. Watch H<sup>+</sup> pile up on one side, then rush back and spin ATP synthase. The third button shows what cyanide and an uncoupler do.', 'a=etc', 'etc', 'dd-rx3',
   'Four moments from the animation, all at the inner membrane with Complexes I to IV and ATP synthase. 1: NADH has dropped off two electrons, which are now on Q, and Complex I has pumped H plus into the intermembrane space. 2: oxygen has received the electrons and become water, and H plus is crowded in the intermembrane space. 3: H plus flows back through ATP synthase, which spins and makes ATP. 4: cyanide blocks Complex IV, the electrons are stuck, no H plus is pumped and no ATP is made.')]}
# 12.4: one sentence that points to the box in 12.6
LINK = [('597178', 'the sequence of a gene is usually written as its coding strand.</p>\n', '<p>Watch a gene being copied into mRNA, one letter at a time, in <a title="12.6" href="/@go/page/597179">Section 12.6</a>.</p>\n')]
edits = {}; os.makedirs('audit/preview', exist_ok=True)
for pid, L in PLAN.items():
    page = open(f'pages/live/{pid}.html', encoding='utf-8', newline='').read(); assert 'dd-rx3' not in page; edits[pid] = []
    for sec, where, a, code, title, intro, q, img, cls, alt in L:
        assert page.count(a) == 1, (pid, code, page.count(a)); new = a + box(code, title, intro, q, img, cls, alt).replace('height="720"', 'height="750"')  # room for the longest captions on a narrow phone
        page = page.replace(a, new, 1); edits[pid].append({'old': a, 'new': new, 'count': 1, 'note': f'{sec}: {where}', 'why': NOTE})
        u = SITE + 'anim.html?' + q; open(f't/{code}.html', 'w').write(tpl.format(a=html.escape(u), u=u))
        segno.make('https://' + T + code, micro=False, error='m').save(f'qr/{code}.svg', kind='svg', scale=4, border=2, dark='#1f2a44', xmldecl=False, svgclass='segno', lineclass='qrline', omitsize=True)
    i = page.rindex('</style>'); j = page.rfind('/*]]>*/', page.rindex('<style', 0, i), i); k = j if j > 0 else i   # the print rule must sit in the page's last style block
    page = page[:k] + ' ' + PRINT + page[k:]; edits[pid].append({'last_style_add': ' ' + PRINT, 'note': 'print size of the stills'})
    open(f'audit/preview/{pid}.html', 'w', encoding='utf-8', newline='').write(page)
for pid, a, add in LINK:
    page = open(f'pages/live/{pid}.html', encoding='utf-8', newline='').read(); assert page.count(a) == 1, pid
    edits[pid] = [{'old': a, 'new': a + add, 'count': 1, 'note': '12.4: after the template and coding strands, a link to the box in 12.6', 'why': NOTE}]
    open(f'audit/preview/{pid}.html', 'w', encoding='utf-8', newline='').write(page.replace(a, a + add, 1))
json.dump({'uploads': [], 'edits': edits}, open('tools/batchHD_2026-12-30.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print({k: len(v) for k, v in edits.items()})
