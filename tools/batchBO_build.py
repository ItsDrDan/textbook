"""Batch BO (2026-12-11): animations with a Pause button, PDF descriptions, license note, accessibility report.
- (The frame width was corrected after the first save: width:Npx;max-width:100%. Rerunning this script on the original pages gives the live text.)
- ACC-03: the four looping GIFs (9.3 twice, 10.7, 14.4) are replaced by anim.html (js/anim.js), redrawn for this book, each with a
  Pause/Play button; readers who ask for reduced motion get them paused. Print gets a still (tools/anim_stills.js, figures/anim).
- ACC-01: inline <svg> structures become <img alt> files in figures/inline, because the PDF maker drops the aria-label of an inline SVG.
- RTS-03: mixed-license note on the book home page (488223, where the PDF menu is) and in About This Book (597270).
- ACC-05: accessibility report 598376 corrected; outdated Previous/Next warning removed there and in 598377.
Figures and anim.html go to Pages (main) before the pages are saved. Run from the repo root: python3 tools/batchBO_build.py"""
import glob, hashlib, html, json, os, re
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = 'https://itsdrdan.github.io/textbook/'
E, P, new = {}, {}, {}
def rd(p): return P.setdefault(p, open('pages/live/%s.html' % p, encoding='utf-8').read())
def e(p, old, nw, note):
    t = new.get(p, rd(p)); assert t.count(old) == 1, (p, note, t.count(old), old[:80])
    new[p] = t.replace(old, nw); E.setdefault(p, []).append({'old': old, 'new': nw, 'count': 1, 'note': 'BO ' + note})

# --- animations
W = {'bilayer': (500, 380), 'ventilation': (600, 400), 'insulin': (480, 360), 'atp': (500, 450)}
def box(a, title, still_alt):
    w, h = W[a]
    return ('<div class="hideprint"><iframe src="%sanim.html?a=%s" title="%s" loading="lazy" style="display:block;border:0;width:%dpx;max-width:100%%;aspect-ratio:%d/%d;margin:0 auto"></iframe></div>'
            '<div class="showprint"><img src="%sfigures/anim/%s.png" alt="%s" width="%d" style="max-width:100%%;height:auto" /></div>') % (SITE, a, title, w, w, h + 52, SITE, a, still_alt, w)
def swap(p, src, new_html, tail=''):
    m = [x for x in re.findall(r'<img[^>]*>', rd(p)) if src in x]; assert len(m) == 1, (p, src, len(m)); e(p, m[0], new_html, 'ACC-03 ' + src)
swap('597146', 'Lipid_bilayer_section.gif', box('bilayer', 'Animation with a Pause button: lipid bilayer',
  'Cross-section of a lipid bilayer, one moment from the animation in the online book. Two layers of phospholipids lie between water above and below; the round polar heads face the water and the nonpolar tails point inward.'))
swap('597146', 'Biology_of_ventilation.gif', box('ventilation', 'Animation with a Pause button: a ventilator fills the lungs',
  'A breath given by a ventilator, one moment from the animation in the online book. The ventilator pushes air through a tube into the lungs. A close-up shows an alveolus filled with air: oxygen passes from the alveolus into the blood and carbon dioxide passes from the blood into the alveolus.'))
swap('597160', 'fig-p597160-insulin.gif', box('insulin', 'Animation with a Pause button: rotating insulin model',
  'Ribbon model of a human insulin monomer: three alpha helices as red coiled ribbons, one beta strand as a yellow arrow, and random coils as thin white tubes joining them.'))
swap('597203', 'ATPsyn.gif', box('atp', 'Animation with a Pause button: how the F1 head of ATP synthase makes ATP',
  'The F1 head of ATP synthase seen end on, one moment from the animation in the online book: a circle with three sites around a central stalk labeled gamma. The sites are named open, loose and tight. The loose site holds ADP and Pi, the tight site holds ATP, and the open site, where the stalk points, is letting go of its ATP.'))
e('597146', 'simulation of fluid nature of the lipid bilayer (middle, Bensaccount, Public domain, via Wikimedia Commons)',
  'animation of the fluid nature of the lipid bilayer (middle, drawn by Daniel Kwasniewski, CC BY 4.0, after a public-domain animation by Bensaccount)', 'ACC-03 credit')
m = re.search(r'\(<span style="font-size:1\.1rem;">Eleanor Lutz, CC0, via <a title="[^"]*"[^>]*>Wikimedia Commons</a></span>\)', rd('597146'))
e('597146', m.group(0), '(Drawn by Daniel Kwasniewski, CC BY 4.0, after a CC0 animation by Eleanor Lutz, <a style="text-decoration:underline" href="https://commons.wikimedia.org/wiki/File:Biology_of_ventilation.gif" target="_blank" rel="noopener">Wikimedia Commons</a>.)', 'ACC-03 credit')
e('597160', '\\(\\beta\\)-pleated sheet portion as yellow ribbon, and random coil portions as white tubes. (Ayacop, Public domain, via Wikimedia Commons.)',
  '\\(\\beta\\)-pleated sheet portion as a yellow arrow, and random coil portions as white tubes. (Drawn by Daniel Kwasniewski, CC BY 4.0, from the atom positions in <a style="text-decoration:underline" href="https://www.rcsb.org/structure/3I40" target="_blank" rel="noopener">Protein Data Bank entry 3I40</a>.)', 'ACC-03 credit')
t = rd('597203'); a = t.index('<strong>c)</strong> Mechanism of'); b = t.index('</figcaption>', a)
e('597203', t[a:b], '<strong>c)</strong> how the three \\(\\beta\\) sites of the F<sub>1</sub> head make \\(\\ce{ATP}\\). As the black \\(\\gamma\\) stalk turns, each site goes from open to loose to tight and back to open: \\(\\ce{ADP}\\) and P<sub>i</sub> join to make \\(\\ce{ATP}\\) in the tight site, and the open site lets go of it (Drawn by Daniel Kwasniewski, CC BY 4.0, after a public-domain <a style="text-decoration:underline" href="https://commons.wikimedia.org/w/index.php?curid=3588598" target="_blank" rel="noopener">US government animation</a>)', 'ACC-03 caption')

# --- inline SVG to files
n = 0; files = {}
for f in sorted(glob.glob('pages/live/*.html')):
    p = f[11:17]
    for m in list(re.finditer(r'<svg.*?</svg>', rd(p), re.S)):
        s = m.group(0); head = s[:s.index('>') + 1]; at = dict(re.findall(r'([\w-]+)="([^"]*)"', head)); vb = [float(x) for x in at['viewbox'].split()]
        w = float(at['width']) if 'width' in at else round(float(re.search(r'height:(\d+)px', at['style']).group(1)) * vb[2] / vb[3])
        body = s[len(head):-6]; body = re.sub(r' aria-hidden="true"', '', body)
        x = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" width="%g" height="%g">%s</svg>\n' % (at['viewbox'], w, round(w * vb[3] / vb[2], 1), re.sub(r'></(line|circle)>', '/>', body))
        k = hashlib.sha1(x.encode()).hexdigest()
        if k not in files:
            lab = html.unescape(at['aria-label']); slug = re.sub(r'[^a-z0-9]+', '-', re.sub(r'^(Skeletal|Line) structure of ', '', lab).split(':')[0].lower()).strip('-')[:48]
            files[k] = slug if slug not in files.values() else slug + '-' + k[:4]
            open('figures/inline/%s.svg' % files[k], 'w', encoding='utf-8').write(x)
        centered = 'margin:0 auto' in at['style']
        img = '<img src="%sfigures/inline/%s.svg" alt="%s" width="%g" style="max-width:100%%;height:auto%s" />' % (SITE, files[k], at['aria-label'], w, ';display:block;margin:0 auto' if centered else '')
        cur = new.get(p, rd(p)); i = cur.index(s)
        for c in range(0, 3000, 10):  # widen the context until it is unique
            old = cur[max(0, i - c):i + len(s)]
            if cur.count(old) == 1: break
        e(p, old, old[:-len(s)] + img, 'ACC-01'); n += 1

# --- license note
NOTE = (' <strong>The PDF is a mix of licenses.</strong> The 95 pages adapted from CC BY-NC-SA books stay CC BY-NC-SA 4.0 (noncommercial, share alike); the other pages are CC BY 4.0. '
        'If you copy or share a chapter or the whole PDF, follow the license shown on each page.')
for p in ('488223', '597270'):
    s = 'with its applicable license and attribution information provided where it appears.'; e(p, s + '</p>', s + NOTE + '</p>', 'RTS-03 PDF note')

# --- accessibility report and How to Use
A = '598376'
e('598377', ' While the book is in the LibreTexts Workbench, the Previous and Next arrows at the top of a page can point to another college&rsquo;s book if you are not signed in.', ' or with the Previous and Next arrows at the top of a page.', 'ACC-05 arrows')
e('598377', 'Move between sections with the table of contents. or with', 'Move between sections with the table of contents or with', 'ACC-05 arrows')
e(A, 'supports 39 of the 50 WCAG 2.1 Level A and AA criteria and partially supports 7;', 'supports 40 of the 50 WCAG 2.1 Level A and AA criteria and partially supports 6;', 'ACC-05')
e(A, 'The partial ratings come from four sources:', 'The partial ratings come from three sources:', 'ACC-05')
e(A, ' a few animated figures that cannot be paused;', '', 'ACC-05')
e(A, 'The few animated figures (for example the rotating insulin model in 10.7) have no sound', 'The four animated figures (for example the rotating insulin model in 10.7) have no sound', 'ACC-05')
t = rd(A); a = t.index('<td>Partially supports</td><td>Text and practice boxes never move'); b = t.index('</td></tr>', a)
e(A, t[a:b], '<td>Supports</td><td>Text and practice boxes never move on their own, and videos play only when started. The four animated figures (two in 9.3, one each in 10.7 and 14.4) were redrawn in December 2026. Each has a Pause button that works from the keyboard, and each starts paused for readers whose device asks for reduced motion.', 'ACC-05 2.2.2')
e(A, ' While the book is in the LibreTexts Workbench, the Previous/Next arrows can point to another book for signed-out readers (see Known Issues).', '', 'ACC-05 arrows')
t = new[A]; a = t.index('<li>Previous/Next arrows (LibreTexts platform)'); b = t.index('</li>', a) + 5
e(A, t[a:b] + '\n', '', 'ACC-05 arrows')
e(A, '<li>The four animated figures (two in 9.3, one each in 10.7 and 14.4) have no pause control yet.</li>', '', 'ACC-05')
e(A, 'A listening test with a screen reader (VoiceOver) on pages with math, practice boxes, and figures is planned.', 'A listening test with a screen reader (VoiceOver) on pages with math, practice boxes, and figures is planned but has not been done.', 'ACC-05')
e(A, 'whose first strip carries the description. The 875', 'whose first strip carries the description. Lewis structures typeset as math in 1.7 and four other sections carry a written description of the structure. The 875', 'ACC-05 1.1.1')
allp = [new.get(f[11:17], rd(f[11:17])) for f in glob.glob('pages/live/*.html')]
imgs = [x for t in allp for x in re.findall(r'<img[^>]*>', t)]; fr = [x for t in allp for x in re.findall(r'<iframe[^>]*>', t)]
assert all('alt="' in x for x in imgs) and all(re.search(r'title="[^"]+"', x) for x in fr), [x for x in fr if 'title="' not in x][:2]
empty = sum('alt=""' in x for x in imgs); assert empty == 34, empty
e(A, 'All 1,264 images have alternative text.', 'All {:,} images have alternative text, counting pictures that appear only in print.'.format(len(imgs)), 'ACC-05 count')
e(A, 'alternative text on every image (1,264)', 'alternative text on every image ({:,})'.format(len(imgs)), 'ACC-05 count')
e(A, 'a title on every embedded frame (262)', 'a title on every embedded frame (%d)' % len(fr), 'ACC-05 count')
e(A, 'All 262 embedded frames have titles.', 'All %d embedded frames have titles.' % len(fr), 'ACC-05 count')
e(A, 'no problems in the book&rsquo;s own content.</p>', 'no problems in the book&rsquo;s own content. The image and frame counts and the animations were checked again on December 11, 2026; the full automated scan was not repeated.</p>', 'ACC-05 date')

h = lambda x: hashlib.sha256(x.encode()).hexdigest(); os.makedirs('audit/preview', exist_ok=True)
for p in new: open('audit/preview/%s.html' % p, 'w', encoding='utf-8').write(new[p])
json.dump({'batch': 'BO', 'date': '2026-12-11', 'uploads': [], 'edits': E}, open('tools/batchBO_2026-12-11.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({p: {'before': h(P[p]), 'after': h(new[p])} for p in new}, open('tools/batchBO_sha_2026-12-11.json', 'w'))
print(sum(map(len, E.values())), 'edits,', len(E), 'pages,', n, 'svg ->', len(files), 'files,', len(imgs), 'images,', len(fr), 'frames')
