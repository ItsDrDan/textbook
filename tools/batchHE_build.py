"""Batch HE (2026-12-30, version 1.6): eight "See It Happen" boxes on seven pages of each edition, and the version 1.6 wording.
7.6 and 7.7 amides, 8.6 disaccharides (two boxes), 12.3 DNA replication (new), 13.3, 15.1 and 15.7 digestion.
Same box, short addresses and QR codes as batch HA. Both editions share the short addresses, because the scenes name no section numbers.
Stills: node tools/batchHA_stills.js <base url> join-amide cut-amide join-sugars cut-sugar digest replication, then tools/shrink_stills.py
Writes t/<code>.html, qr/<code>.svg, tools/batchHE_2026-12-30.json (keys: page numbers of both editions) and audit/preview/<id>.html.
python3 tools/batchHE_build.py <folder with the built pages of the Properties and Reactions Edition>. Run on pages without these boxes.
Set DATE to the day it is published."""
import sys
src = open('tools/batchHA_build.py', encoding='utf-8').read(); exec(src[:src.index('PLAN = {')]); exec(src[src.index('h = lambda'):src.index('edits, sha')])
HER = sys.argv[1].rstrip('/') + '/'; DATE = 'December 30, 2026'
NOTE = 'Author request 2026-12-30: "Draft all three" (reuse the animations, DNA replication, version 1.6)'
SNIP = ' One bond is cut and one water is used, every time.'
# main page, her page, her file, section, where, text the box goes after (or before), level of the box title, code, title, intro, address, picture, picture text
PLAN = [
 ('597126', '600290', '5.8', '7.6', 'after Example 1 (the same two molecules), before the Professor Tip', r'the same bookkeeping you will reverse in Section [\d.]+</p></div></details>\n</div>\n', 0, 4, '597126join', 'Remove the Water',
  'Here are acetic acid and methylamine from the example again. Predict what has to leave, then watch the amide link form.', 'a=condensation&v=1', 'join-amide',
  'Three moments from the animation. 1: acetic acid and methylamine, with the OH of the acid facing an H on the N of the amine. 2: the OH and the H have left together as water, and each molecule has an open end. 3: the C=O carbon and the N are joined, which makes N-methylacetamide, an amide, plus water.'),
 ('597127', '600292', '5.9', '7.7', 'after the first paragraph of "Same cut, different salts", before the table with the same amide', r'What changes is what the second piece does afterward\.</p>\n', 0, 4, '597127cut', 'Water Scissors Cut an Amide',
  'The water scissors are back. Predict which bond they cut, then watch. Choose &ldquo;Cut an ester&rdquo; to compare: the cut lands in the same place.', 'a=hydrolysis&v=1', 'cut-amide',
  'Three moments from the animation. 1: a water molecule drawn as scissors lines up over the bond between the C=O carbon and the N of N-methylacetamide. 2: the bond is cut, and each piece has an open end. 3: OH is on the C=O carbon and H is on the N, which gives acetic acid and methylamine.'),
 ('597139', '600309', '6.6', '8.6', 'after the picture of maltose forming, before the three common disaccharides', r'identifies the disaccharide as alpha-maltose\."[^>]*/></p>\n', 0, 3, '597139join', 'Join Two Sugars',
  'Two glucose molecules meet. Predict what has to leave, then watch the glycosidic bond form.', 'a=condensation&v=2', 'join-sugars',
  'Three moments from the animation. 1: two glucose rings, with an OH on carbon 1 of the first facing an H on an OH of the second. 2: OH and H have left together as water. 3: an O links the two rings, which makes maltose, plus water.'),
 ('597139', '600309', '6.6', '8.6', 'after the equation for the hydrolysis of maltose, before the reducing sugar paragraph', r'<p>Maltose is a <a title="Reducing Sugar"', 1, 4, '597139cut', 'Water Scissors Cut a Sugar',
  'Now run it backward. Predict where the water scissors cut maltose, then watch.', 'a=hydrolysis&v=2', 'cut-sugar',
  'Three moments from the animation. 1: a water molecule drawn as scissors lines up over the glycosidic bond of maltose. 2: the bond is cut, and each piece has an open end. 3: OH is on carbon 1 of the first glucose and H is on the O of the second, which gives two glucose molecules.'),
 ('597177', '600347', '9.3', '12.3', 'after the figure of the replication fork, before the Professor Tip', r'on the lagging strand; ligase joins the fragments\.</figcaption>\n</figure>\n', 0, 4, '597177copy', 'One Helix Becomes Two',
  'Unzip the DNA and copy both strands, one letter at a time. Then choose &ldquo;The replication fork&rdquo; to see why one new strand is made in a single piece and the other in short pieces.', 'a=replication', 'replication',
  'Four moments from the animation. 1: helicase has separated the two old strands. 2: two copies, each with one old strand in blue and one new strand in orange. 3: at the replication fork, the leading strand is one long piece that grows toward the fork, and the lagging strand is three Okazaki fragments that grow away from it, each starting with an RNA primer. 4: DNA has replaced the primers, and ligase seals the gaps.'),
 ('597191', '600359', '10.3', '13.3', 'after the enzyme table and its summary, before the Professor Tip', r'What happens at the brush border and afterward is below\.</p>\n', 0, 4, '597191cut', 'Digestion Is Water Scissors',
  'Every enzyme in this table does the same thing: it cuts a bond with water. Watch maltase cut maltose. The other two buttons show a fat and a protein.' + SNIP, 'a=digest', 'digest',
  'Three moments from the animation. 1: water scissors cut maltose next to the linking O. 2: pancreatic lipase has cut the two outer ester bonds of a fat and left the middle one. 3: small scissors cut a protein chain, one peptide bond at a time.'),
 ('597211', '600377', '12.1', '15.1', 'after the figure of fat digestion, before the Professor Tip', r'lipoprotein lipase releases fatty acids at the tissues\.</figcaption></figure>\n', 0, 4, '597211cut', 'Lipase Cuts Two',
  'How many of the three fatty acids does pancreatic lipase cut off? Make your prediction, then watch the water scissors at work on a fat.', 'a=digest&v=1', 'digest',
  'Three moments from the animation. 1: water scissors cut maltose next to the linking O. 2: pancreatic lipase has cut the two outer ester bonds of a fat and left the middle one. 3: small scissors cut a protein chain, one peptide bond at a time.'),
 ('597215', '600383', '12.7', '15.7', 'at the end of the adapted text, after the figure of the peptidases', r'would catalyze hydrolysis of the peptide bonds\.</p>\n', 0, 3, '597215cut', 'Cut a Protein into Amino Acids',
  'The protein is already unfolded, thanks to stomach acid. Predict how many waters it takes to free 15 amino acids, then watch every peptide bond get cut.', 'a=digest&v=2', 'digest',
  'Three moments from the animation. 1: water scissors cut maltose next to the linking O. 2: pancreatic lipase has cut the two outer ester bonds of a fat and left the middle one. 3: small scissors cut a protein chain, one peptide bond at a time.')]

IMG = 'src="/@api/deki/files/128190/clipboard_e59adac2eba78e674c1b814824f4c5950.png" /></p>\n'
LIVE = {('597139', '597139join'): IMG, ('600309', '597139join'): IMG, ('597139', '597139cut'): '<p class="lt-chem-597139">Maltose is a <a title="Reducing Sugar"'}  # the live source of 8.6 differs a little (read 2026-12-30)
ISAID = 'the step-by-step animations use ordinary buttons, describe each step in words, and skip the movement if your device is set to reduce motion'
WHATS = ('<em>Animations:</em> 31 step-by-step &ldquo;See It Happen&rdquo; animations on 27 pages show reactions and pathways as they happen, from the &ldquo;water scissors&rdquo; of hydrolysis to DNA replication. Each one asks you to predict before you watch, and the PDF has still pictures and a QR code. ')
TEXT = {  # (page, her file): [(old, new, note)]
 '488226': [('Version 1.5, December 2026', 'Version 1.6, December 2026', 'title page')],
 '597270': [('<strong>Version 1.5, December 2026</strong> (last updated December 26, 2026).', f'<strong>Version 1.6, December 2026</strong> (last updated {DATE}).', 'version line'),
  ('Daniel Kwasniewski remixed and wrote the book.', 'Daniel Kwasniewski, Ph.D., Instructor of Chemistry, remixed and wrote the book.', 'degree and title, About page only (instructor, 2026-12-30)'),
  ('This is version 1.5. It has been reviewed', 'This is version 1.6. It has been reviewed', 'review paragraph'),
  ('code the Try It boxes, the study games and the virtual lab simulations,', 'code the Try It boxes, the step-by-step animations, the study games and the virtual lab simulations,', 'what AI tools helped with'),
  ('The Try It boxes use ordinary buttons and text fields and work from the keyboard.', 'The Try It boxes use ordinary buttons and text fields and work from the keyboard; ' + ISAID + '.', 'accessibility'),
  ('<ul>\n<li><strong>Update (December 26, 2026).</strong> New <a', f'<ul>\n<li><strong>1.6 ({DATE}).</strong> {WHATS}<em>Authors:</em> Alexandra Aloia is now the second author. <em>Corrections:</em> an equation in 13.1 that showed an error message was fixed, and wide equations in 1.7, 13.1 and 14.3 now scroll on a phone. <em>Audio:</em> the recordings of the pages with new animations were updated. Section numbers did not change.</li>\n<li><strong>Update (December 26, 2026).</strong> New <a', "what's new")],
 '600391': [('Built from version 1.5 of the regular book (December 2026). By', 'Built from version 1.6 of the regular book (December 2026). By', 'version line'),
  ('Daniel Kwasniewski remixed and wrote the book.', 'Daniel Kwasniewski, Ph.D., Instructor of Chemistry, remixed and wrote the book.', 'degree and title, About page only (instructor, 2026-12-30)'),
  ('code the Try It boxes, the study games and the virtual lab simulations,', 'code the Try It boxes, the step-by-step animations, the study games and the virtual lab simulations,', 'what AI tools helped with'),
  ('The Try It boxes use ordinary buttons and text fields and work from the keyboard.', 'The Try It boxes use ordinary buttons and text fields and work from the keyboard; ' + ISAID + '.', 'accessibility'),
  ('This edition has no recordings of the text yet; the read-aloud tool in your browser works on every page.', 'Most section pages also have a &ldquo;Listen to this section&rdquo; recording, and the read-aloud tool in your browser works on every page.', 'out of date: this edition has recordings now'),
  ('<li><strong>Draft (December 2026).</strong> First complete draft', f'<li><strong>Draft, updated {DATE}.</strong> {WHATS}<em>Authors:</em> Alexandra Aloia is now the second author. <em>Corrections:</em> an equation in 10.1 that showed an error message was fixed. This draft now matches version 1.6 of the regular book.</li>\n<li><strong>Draft (December 2026).</strong> First complete draft', "what's new")]}
if __name__ == '__main__':
    edits, pages = {}, {}; os.makedirs('audit/preview', exist_ok=True)
    def load(p, f):
        if p not in pages: pages[p] = open(f, encoding='utf-8', newline='').read(); assert 'dd-rx3' not in pages[p], p; edits[p] = []
    for m, hp, hf, sec, where, rx, before, lvl, code, title, intro, q, img, alt in PLAN:
        new = box(code, title, intro, q, img, 'dd-rx3', alt).replace('height="720"', 'height="750"').replace('aria-level="4"', f'aria-level="{lvl}"')
        for p, f, s in ((m, f'pages/live/{m}.html', sec), (hp, HER + hf + '.html', hf)):
            load(p, f); M = re.findall(rx, pages[p]); assert len(M) == 1, (p, code, len(M)); a = M[0]
            pages[p] = pages[p].replace(a, new + a if before else a + new, 1); edits[p].append({'kind': 'box', 'a': a, 'before': bool(before), 'add': new, 'note': f'{s}: {where}'}); (p, code) in LIVE and edits[p][-1].update(a2=LIVE[p, code])
        u = SITE + 'anim.html?' + q; open(f't/{code}.html', 'w').write(tpl.format(a=html.escape(u), u=u))
        segno.make('https://' + T + code, micro=False, error='m').save(f'qr/{code}.svg', kind='svg', scale=4, border=2, dark='#1f2a44', xmldecl=False, svgclass='segno', lineclass='qrline', omitsize=True)
    for p in pages:  # the print rule must sit in the page's last style block
        t = pages[p]; i = t.rindex('</style>'); j = t.rfind('/*]]>*/', t.rindex('<style', 0, i), i); k = j if j > 0 else i
        pages[p] = t[:k] + ' ' + PRINT + t[k:]; edits[p].append({'kind': 'style', 'add': ' ' + PRINT, 'note': 'print size of the stills'})
    for p, L in TEXT.items(): edits[p] = [{'kind': 'rep', 'a': a, 'b': b, 'note': n} for a, b, n in L]
    for p, t in pages.items(): open(f'audit/preview/{p}.html', 'w', encoding='utf-8', newline='').write(t)
    json.dump({'why': NOTE, 'edits': edits}, open('tools/batchHE_2026-12-30.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print({k: len(v) for k, v in edits.items()})
