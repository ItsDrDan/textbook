"""Batch HB (2026-12-30): four more "See It Happen" boxes. 5.4 (597105): oxidation; reduction.  6.7 (597115): condensation.  6.8 (597116): hydrolysis, the water scissors.
Same box, short addresses and QR codes as batch HA (the shared parts are read from batchHA_build.py). Stills: node tools/batchHA_stills.js <base url> hydrolysis condensation oxidation reduction
Writes t/<code>.html, qr/<code>.svg, tools/batchHB_2026-12-30.json and audit/preview/<id>.html. Run once, from the repo root, on pages without these boxes."""
src = open('tools/batchHA_build.py', encoding='utf-8').read(); exec(src[:src.index('PLAN = {')]); exec(src[src.index('h = lambda'):src.index('edits, sha')])
NOTE = 'Author request 2026-12-30: animate his water scissors, condensation, oxidation and reduction stories ("Publish all four")'
PLAN = {
 '597105': [
  ('5.4', 'at the end of the [H] part, before the box on reduction in biological systems', 'on exams you write [H] over the arrow.</p>\n', '597105red', 'Gain H, or Lose O',
   'Watch [H] reduce an aldehyde or a ketone: one H goes to the carbon and one goes to the oxygen. The third button shows the other side of the definition, a carboxylic acid that loses an O. Keep an eye on the C&ndash;O bond count.', 'a=reduction', 'reduction', 'dd-rx4',
   'Four moments from the animation. 1: ethanal (acetaldehyde), with 2 C-O bonds, and two H from a reducing agent. 2: ethanol, with one new H on the carbon and one on the oxygen, and 1 C-O bond. 3: acetic acid, with 3 C-O bonds, and two H from a reducing agent. 4: acetaldehyde, with 2 C-O bonds; the lost O has left in a water molecule.'),
  ('5.4', 'after the sentence on tertiary alcohols, before the tests for aldehydes', 'there is no hydrogen on the carbon to which the &ndash;OH is attached.</p>\n', '597105ox', 'Lose H, or Gain O',
   'Watch [O] at work on a primary, a secondary and a tertiary alcohol. Before each one, ask: is there an H on the carbon that holds the OH? The C&ndash;O bond count goes up with each oxidation.', 'a=oxidation', 'oxidation', 'dd-rx3',
   'Three moments from the animation. 1: ethanol, a primary alcohol, with 1 C-O bond. 2: the oxidizing agent has taken two H atoms away as water, which leaves an aldehyde with 2 C-O bonds. 3: an O has been added, which gives acetic acid, with 3 C-O bonds.')],
 '597115': [
  ('6.7', 'after the Professor Tip on erasing OH and H, before cyclic esters', 'you can name the ester at once (Section 6.5).</p>\n</div>\n', '597115water', 'Remove the Water',
   'The same idea in motion: OH leaves one molecule, H leaves the other, and they go off together as water. Then the two open ends join. The other buttons make an amide and join two sugars the same way.', 'a=condensation', 'condensation', 'dd-rx3',
   'Three moments from the animation. 1: acetic acid on the left and methanol on the right, with the OH of the acid facing the H of the alcohol. 2: OH and H have left together as water, and each piece has an open end. 3: the open ends have joined, which gives methyl acetate, an ester, plus water.')],
 '597116': [
  ('6.8', 'after the butyl acetate equation, before Example 6.8.1', None, '597116cut', 'Water Scissors',
   'Hydrolysis means &ldquo;to split with water.&rdquo; Picture the water molecule as a pair of scissors. It cuts the bond, then its OH and H cap the two open ends. Predict where the scissors cut an ester. The other buttons cut an amide and a sugar the same way.', 'a=hydrolysis', 'hydrolysis', 'dd-rx3',
   'Three moments from the animation. 1: a water molecule drawn as scissors over the single bond between the C=O carbon and the linking O of methyl acetate. 2: the bond is cut, and each piece has an open end. 3: OH from the water is on the C=O carbon and H is on the other O, which gives acetic acid and methanol.')]}
edits = {}; os.makedirs('audit/preview', exist_ok=True)
for pid, L in PLAN.items():
    page = open(f'pages/live/{pid}.html', encoding='utf-8', newline='').read(); assert 'dd-rx3' not in page; edits[pid] = []
    for sec, where, a, code, title, intro, q, img, cls, alt in L:
        if a is None: i = page.index('figures/batchFB/butyl-acetate.svg" /></div>\n'); a = page[i:page.index('\n', i) + 1]
        assert page.count(a) == 1, (pid, code, page.count(a)); new = a + box(code, title, intro, q, img, cls, alt)
        page = page.replace(a, new, 1); edits[pid].append({'old': a, 'new': new, 'count': 1, 'note': f'{sec}: {where}', 'why': NOTE})
        u = SITE + 'anim.html?' + q; open(f't/{code}.html', 'w').write(tpl.format(a=html.escape(u), u=u))
        segno.make('https://' + T + code, micro=False, error='m').save(f'qr/{code}.svg', kind='svg', scale=4, border=2, dark='#1f2a44', xmldecl=False, svgclass='segno', lineclass='qrline', omitsize=True)
    i = page.rindex('</style>'); j = page.rfind('/*]]>*/', page.rindex('<style', 0, i), i); k = j if j > 0 else i   # the print rule must sit in the page's last style block
    page = page[:k] + ' ' + PRINT + page[k:]; edits[pid].append({'last_style_add': ' ' + PRINT, 'note': 'print size of the stills'})
    open(f'audit/preview/{pid}.html', 'w', encoding='utf-8', newline='').write(page)
json.dump({'uploads': [], 'edits': edits}, open('tools/batchHB_2026-12-30.json', 'w'), ensure_ascii=False, indent=1); print({k: len(v) - 1 for k, v in edits.items()})
