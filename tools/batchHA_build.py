"""Batch HA (2026-12-30): "See It Happen" boxes with the stepped reaction animations (anim.html + js/anim-rx.js).
3.4 (597081): open the doors; hydrogen makes friends.  4.5 (597094): predator and prey.  5.3 (597104): hemiacetal and acetal.
8.4 (597137): glucose, the snake bites its own tail; Fischer to Haworth and back.
On screen: the animation in a frame. In print: key moments (figures/anim-rx/*.png, made by tools/batchHA_stills.js), a QR code and a short address.
Writes t/<code>.html, qr/<code>.svg, tools/batchHA_2026-12-30.json, tools/batchHA_sha_2026-12-30.json and audit/preview/<id>.html.
Before publishing: re-pull the four pages from LibreTexts (signed in) and re-run. Run from the repo root with segno on the path."""
import json, hashlib, html, os, re, segno
SITE = 'https://itsdrdan.github.io/textbook/'; T = 'itsdrdan.github.io/textbook/t/'; NOTE = 'Author request 2026-12-30: animate his lecture stories so students can see the reactions'
PRINT = '@media print { img.dd-rx3 { width: 6in !important; height: auto !important; max-width: 100% !important; max-height: 8in !important; } img.dd-rx4 { width: 4.4in !important; height: auto !important; max-width: 100% !important; max-height: 8in !important; } }'

def box(code, title, intro, q, img, cls, alt):
    u = html.escape(SITE + 'anim.html?' + q)
    return (f'<div class="box-note" style="border-left:6px solid #1b5fa8;page-break-inside:avoid;">\n<p class="boxtitle" role="heading" aria-level="4">See It Happen: {title}</p>\n<p>{intro}</p>\n'
            f'<p class="hideprint"><iframe src="{u}" width="100%" height="720" style="border:0;border-radius:12px;background:#fff;" title="Step-by-step animation: {title}" loading="lazy"></iframe></p>\n'
            f'<div class="hideprint dd-noprint">\n<p style="font-size:0.9em;">Not loading? <a style="text-decoration:underline" target="_blank" rel="noopener" href="{u}">Open this animation in a new tab</a>.</p>\n</div>\n'
            f'<div class="showprint" style="text-align:center;page-break-inside:avoid;"><img class="{cls}" src="{SITE}figures/anim-rx/{img}.png" alt="{html.escape(alt)}" width="{576 if cls == "dd-rx3" else 422}" style="max-width:100%;height:auto;" /></div>\n'
            f'<div class="showprint" style="font-size:0.9em;overflow:hidden;page-break-inside:avoid;"><img src="{SITE}qr/{code}.svg" alt="QR code for {T}{code}" width="96" height="96" style="float:right;width:96px;height:96px;margin:0 0 6px 12px;" />'
            f'<p>This animation runs online. Scan the QR code or go to <strong>{T}{code}</strong>.</p></div>\n</div>\n')

PLAN = {
 '597081': [
  ('3.4', 'after the "open the double doors" Professor Tip, before the reagent table', 'and the C=C becomes a C&ndash;C single bond. Two reactants become one product.</p>\n</div>\n', '597081door', 'Open the Doors',
   'Watch the double bond open like a pair of cabinet doors. Choose Br<sub>2</sub> or H<sub>2</sub>, then step through with Next.', 'a=doors', 'doors', 'dd-rx3',
   'Three moments from the animation. 1: ethene with its double bond drawn as closed doors, and Br2 above it. 2: the doors are open, and each carbon has an open spot. 3: one Br is on each carbon, which is 1,2-dibromoethane.'),
  ('3.4', 'after the "Hydrogen wants to make the most friends" Professor Tip', 'The new H joins the carbon that already has the most hydrogens.</p>\n</div>\n', '597081friend', 'Hydrogen Makes Friends',
   'Which carbon will the new H choose? Make your prediction, then watch HCl or H<sub>2</sub>O add to propene.', 'a=friends', 'friends', 'dd-rx3',
   'Three moments from the animation. 1: HCl above propene; the left carbon of the double bond has 2 H and the right carbon has 1 H. 2: the double bond opens. 3: H has joined the left carbon and Cl the right carbon, which is 2-chloropropane.')],
 '597094': [
  ('4.5', 'after Figure 4.5.2 (so the worked example with the same alcohol comes first), before the ring example', '(two alkyl groups on the C=C) and a little 1-butene (one alkyl group).</figcaption></figure>\n', '597094hunt', 'Predator and Prey',
   'Here is the 2-butanol from the example again. Think predator versus prey: the OH hunts for the loneliest hydrogen next door. Predict which carbon loses its H, then watch the double bond form.', 'a=hunt', 'hunt', 'dd-rx3',
   'Three moments from the animation. 1: 2-butanol; the carbon to the left of the OH carbon has 3 H and the carbon to the right has 2 H. 2: the OH has taken one H from the right carbon. 3: water has left and a double bond has formed, which gives 2-butene.')],
 '597104': [
  ('5.3', 'after Figure 5.3.4, before the paragraph on reversible arrows', '<p>Because every arrow is reversible, the reaction direction', '597104hemi', 'Break 2, Form 2',
   'Watch the two bonds that break and the two bonds that form, first for the hemiacetal and then for the acetal. The second button shows the same reaction inside one molecule, when a chain closes into a ring.', 'a=hemiacetal', 'hemiacetal', 'dd-rx4',
   'Four moments from the animation. 1: ethanal and methanol line up, with partial charges attracting O to H and C to O. 2: X marks show one C=O bond and the O-H bond breaking, and arrows show the two new bonds. 3: the hemiacetal, one carbon holding OH and OCH3. 4: the acetal, one carbon holding two OCH3 groups, plus water.')],
 '597137': [
  ('8.4', 'after Figure 8.4.3 (formation of the cyclic hemiacetal)', 'Formation of the cyclic hemiacetal forms of D-glucose.</figcaption></figure>\n', '597137snake', 'The Snake Bites Its Own Tail',
   'Picture open-chain glucose as a snake. The aldehyde is the head, and the OH on the last chiral carbon is the tail. Step through to see the snake curl up and bite its own tail. The last step shows mutarotation: in water, glucose settles at about 36% &alpha; and 64% &beta;.', 'a=snake', 'snake', 'dd-rx4',
   'Four moments from the animation. 1: the Fischer projection of D-glucose, with the aldehyde, carbon 1, as the head. 2: the chain has curled so the O on carbon 5, the tail, is next to carbon 1. 3: X marks show one C=O bond and the O-H bond breaking. 4: the ring is closed, and carbon 1, the anomeric carbon, holds the ring O and an OH.'),
  ('8.4', 'after the "From Haworth back to Fischer" paragraph', 'same side as the CH<sub>2</sub>OH, means &beta;.</p>\n', '597137turn', 'Fischer to Haworth, and Back',
   'Watch D-glucose rotate, twist and close into a Haworth ring, first &beta; and then &alpha;, and see how mutarotation gives a mixture of about 36% &alpha; and 64% &beta;. Then choose Haworth to Fischer to run it backward with galactose.', 'a=haworth', 'haworth', 'dd-rx4',
   'Four moments from the Haworth to Fischer animation. 1: the Haworth ring of beta-D-galactose, with carbon 1 at the right. 2: the ring is open, and carbon 1 is an aldehyde. 3: the chain is straight and lies on its side, with the OH groups on carbons 3 and 4 up and the OH groups on carbons 2 and 5 down. 4: the chain is upright, the Fischer projection of D-galactose, with the OH groups on carbons 3 and 4 on the left and on carbons 2 and 5 on the right.')]}
h = lambda x: hashlib.sha256(x.encode()).hexdigest()
tpl = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1">'
       '<title>Open the animation</title><meta http-equiv="refresh" content="0; url={a}"><script>location.replace("{u}")</script></head>'
       '<body style="font-family:system-ui,sans-serif;padding:24px"><p><a href="{a}">Open the animation</a></p></body></html>')
edits, sha = {}, {}; os.makedirs('audit/preview', exist_ok=True)
for pid, L in PLAN.items():
    page = before = open(f'pages/live/{pid}.html', encoding='utf-8', newline='').read(); edits[pid] = []
    for sec, where, a, code, title, intro, q, img, cls, alt in L:
        assert page.count(a) == 1, (pid, code, page.count(a)); b = box(code, title, intro, q, img, cls, alt)
        new = b + a if a.startswith('<p>Because') else a + b
        page = page.replace(a, new, 1); edits[pid].append({'old': a, 'new': new, 'count': 1, 'note': f'{sec}: {where}', 'why': NOTE})
        u = SITE + 'anim.html?' + q; open(f't/{code}.html', 'w').write(tpl.format(a=html.escape(u), u=u))
        segno.make('https://' + T + code, micro=False, error='m').save(f'qr/{code}.svg', kind='svg', scale=4, border=2, dark='#1f2a44', xmldecl=False, svgclass='segno', lineclass='qrline', omitsize=True)
    i = page.rindex('</style>'); j = page.rfind('/*]]>*/', page.rindex('<style', 0, i), i); k = j if j > 0 else i   # the print rule must sit in the page's last style block
    page = page[:k] + ' ' + PRINT + page[k:]; edits[pid].append({'last_style_add': ' ' + PRINT, 'note': 'print size of the stills'})
    sha[pid] = {'before': h(before), 'after': h(page)}; open(f'audit/preview/{pid}.html', 'w', encoding='utf-8', newline='').write(page)
json.dump({'uploads': [], 'edits': edits}, open('tools/batchHA_2026-12-30.json', 'w'), ensure_ascii=False, indent=1); json.dump(sha, open('tools/batchHA_sha_2026-12-30.json', 'w'))
print(len(edits), 'pages,', sum(len(v) for v in PLAN.values()), 'boxes')
