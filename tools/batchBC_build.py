"""Batch BC (2026-11-30): print space use, from the Nov 30 full-PDF check (audit/pdf_spacing_2026-11-30/FINDINGS.md).
Screen layout does not change; every change is print-only.

1. Figures: one print style, LAST on each page that has a <figure> outside a box, with `float: top unless-fit` (the rule
   the CHEM 3A book uses since 2026-11-19, tools/print_layout.py there). When a figure does not fit under the text above it,
   Prince moves it to the top of the next page and lets the text keep filling the page, instead of leaving the bottom of
   the page blank (69 pages, about 21 pages of blank space in the Nov 30 PDF). Figures in boxes, lists, tables and
   <details> stay where they are. 8.3 (597136): the three food photos print in one row instead of stacked down a page.
2. Videos: each embedded YouTube video (78 embeds) gets class "hideprint dd-vid" on its wrapper, so the LibreTexts
   "This interactive element is not available" placeholder (about 100 pt, half empty) no longer prints; a print-only line
   with a small QR code (qr/yt<ID>.svg) and the short address youtu.be/<ID> prints in its place. The title, description,
   Jump-to list and "Watch it on YouTube" line already print.
3. In the Lab: the virtual-lab QR code moves to the top right of its box (print only), so the box text wraps beside it
   instead of the QR sitting alone under the last line.
Output: tools/batchBC_2026-11-30.json, tools/batchBC_sha_2026-11-30.json, audit/preview/<id>.html, qr/yt*.svg
Run from the repo root: <venv with segno>/bin/python tools/batchBC_build.py"""
import json, hashlib, re, os, glob, sys

DATE = '2026-11-30'
pages, E, order = {}, {}, []


def e(p, old, new, note):
    if p not in pages:
        pages[p] = [open('pages/live/%s.html' % p, encoding='utf-8').read()] * 2
        order.append(p)
    t = pages[p][1]
    assert t.count(old) == 1, (p, note, t.count(old))
    pages[p][1] = t.replace(old, new)
    E.setdefault(p, []).append({'old': old, 'new': new, 'count': 1, 'note': note})


def cur(p):
    return pages[p][1] if p in pages else open('pages/live/%s.html' % p, encoding='utf-8').read()


def unique_tail(t, n=120):
    s = t.rstrip()
    while s.count(s[-n:]) != 1 or t.count(s[-n:]) != 1:
        n += 40
    return s[-n:]


# ---------- 2. videos ----------
VA = re.compile(r'<div style="max-width:[^"]*">\s*<div style="width:\s*100%;\s*position:\s*relative;\s*aspect-ratio:\s*16/9;?">\s*'
                r'<iframe[^>]*src="https://www\.youtube(?:-nocookie)?\.com/embed/([\w-]{11})[^>]*></iframe>\s*</div>\s*</div>')
VB = re.compile(r'<div class="(mt-video-widget[^"]*)" data-video-url="https?://www\.youtube\.com/embed/([\w-]{11})">'
                r'<div style="[^"]*"><iframe[^>]*></iframe></div></div>')
qr_ids = set()


def vline(vid):
    qr_ids.add(vid)
    return ('<div class="showprint" style="font-size:0.9em;overflow:hidden;margin:0.2em 0 0.4em;">'
            f'<img src="https://itsdrdan.github.io/textbook/qr/yt{vid}.svg" alt="QR code for youtu.be/{vid}" width="60" height="60" '
            'style="float:right;width:60px;height:60px;margin:0 0 4px 12px;" />'
            f'<p>Video: scan the QR code or go to <strong>youtu.be/{vid}</strong>.</p></div>')


files = sorted(glob.glob('pages/live/*.html'))
ids = [os.path.basename(f)[:-5] for f in files if re.fullmatch(r'\d+', os.path.basename(f)[:-5])]
nvid = 0
for p in ids:
    t = cur(p)
    for m in VA.finditer(t):
        old = m.group(0)
        new = old.replace('<div style="max-width:', '<div class="hideprint dd-vid" style="max-width:', 1) + vline(m.group(1))
        e(p, old, new, f'video {m.group(1)}: placeholder hidden in print, QR line instead'); nvid += 1
    t = cur(p)
    for m in VB.finditer(t):
        old = m.group(0)
        new = old.replace(f'class="{m.group(1)}"', f'class="{m.group(1)} hideprint dd-vid"', 1) + vline(m.group(2))
        e(p, old, new, f'video {m.group(2)}: placeholder hidden in print, QR line instead'); nvid += 1
    assert len(re.findall(r'<iframe[^>]*youtube', cur(p))) == cur(p).count('dd-vid'), p

# ---------- 3. In the Lab QR codes ----------
QB = re.compile(r'<div class="showprint" style="font-size:0\.9em;overflow:hidden;">(<img src="https://itsdrdan\.github\.io/textbook/qr/(vl\w+)\.svg" '
                r'alt="[^"]*" width="96" height="96" style="float:right;width:96px;height:96px;margin:0 0 6px 12px;" />)')
nlab = 0
for p in ids:
    t = cur(p)
    for m in list(QB.finditer(t)):
        t = cur(p)
        box = t.rfind('<div class="box-note">', 0, m.start())
        title = '<p class="boxtitle">In the Lab</p>'
        assert box >= 0 and t.find(title, box) == box + len('<div class="box-note">\n'), (p, m.group(2))
        # find this box's first-paragraph anchor (title + the next 80 chars) and the QR block start
        img = m.group(1)
        e(p, m.group(0), '<div class="showprint" style="font-size:0.9em;overflow:hidden;">', f'{m.group(2)}: QR image moved to the top of the box')
        t = cur(p)
        seg = t[box:box + len('<div class="box-note">\n') + len(title) + 80]
        top = ('<div class="showprint" style="float:right;margin:0 0 6px 12px;">' +
               img.replace(' style="float:right;width:96px;height:96px;margin:0 0 6px 12px;"', ' style="width:96px;height:96px;"') + '</div>')
        # two QR codes in one box: the second goes right after the first
        anchor = seg if t.count(seg) == 1 else None
        assert anchor, (p, m.group(2))
        e(p, anchor, anchor.replace(title, title + top, 1), f'{m.group(2)}: QR printed at the top right of In the Lab')
        nlab += 1

# ---------- 1. figures + page print style (last on the page) ----------
FIG_RULE = ('figure { float: top unless-fit; } '
            'div[class^="box"] figure, section[class^="box"] figure, li figure, td figure, details figure, .showprint figure { float: none; } ')
ROW = ('figure.dd-row { float: none !important; } figure.dd-row td { border: 0 !important; background: none !important; } '
       'figure.dd-row img { width: auto !important; height: auto !important; max-width: 100% !important; max-height: 1.9in !important; } ')
VID = '.hideprint.dd-vid { display: none !important; } '


def fig_outside_box(t):
    for m in re.finditer(r'<figure\b', t):
        pre = t[:m.start()]
        opens = [(x.start(), x.group(0)) for x in re.finditer(r'<(div|section) class="box[^"]*"|<li\b|<td\b|<details\b', pre)]
        inside = False
        for pos, tag in opens:
            name = re.match(r'<(\w+)', tag).group(1)
            seg = t[pos:m.start()]
            if seg.count('<' + name) > seg.count('</' + name + '>'):
                inside = True; break
        if not inside:
            return True
    return False


# 8.3: three photos side by side. In LibreTexts' PDF they printed stacked down a page; a CSS row (inline-block, then
# flex) did not hold in Prince (single-page compiles 2026-11-30), so the photos sit in a one-row layout table (screen too:
# same three-across look), and this figure is kept out of the top-float.
p83 = '597136'
m83 = re.search(r'<figure>(<img alt="Photograph of a bunch of red grapes.*?)\s*<figcaption>', cur(p83), re.S)
imgs83 = re.findall(r'<img [^>]*/>', m83.group(1))
assert len(imgs83) == 3
cells = ''.join('<td style="width:%s;text-align:center;vertical-align:top;border:0;padding:0 0.3em;">%s</td>'
                % (w, re.sub(r'style="max-width:\d+%;height:auto;"', 'style="max-width:100%;height:auto;"', im))
                for w, im in zip(('31%', '36%', '31%'), imgs83))
e(p83, '<figure>' + m83.group(1), '<figure class="dd-row"><table role="presentation" style="width:100%;border:0;border-collapse:collapse;margin:0 auto;"><tr>'
  + cells + '</tr></table>', '8.3 Figure 1: three photos in a one-row layout table')

nfig = 0
for p in ids:
    t = cur(p)
    rules = ''
    if fig_outside_box(t):
        rules += FIG_RULE; nfig += 1
    if 'dd-row' in t:
        rules += ROW
    if 'dd-vid' in t:
        rules += VID
    if not rules:
        continue
    style = '<style type="text/css">@media print { ' + rules + '}</style>'
    tail = unique_tail(t)
    e(p, tail, tail + '\n' + style, 'print style (figures / videos), last on the page')

# ---------- QR images for videos ----------
try:
    import segno
except ImportError:
    sys.exit('needs segno (use a venv with segno)')
for vid in sorted(qr_ids):
    segno.make('https://youtu.be/' + vid, micro=False, error='m').save(
        'qr/yt%s.svg' % vid, kind='svg', scale=4, border=2, dark='#1f2a44', xmldecl=False, svgclass='segno', lineclass='qrline', omitsize=True)

h = lambda x: hashlib.sha256(x.encode()).hexdigest()
sha = {p: {'before': h(pages[p][0]), 'after': h(pages[p][1])} for p in order}
os.makedirs('audit/preview', exist_ok=True)
for p in order:
    open('audit/preview/%s.html' % p, 'w', encoding='utf-8').write(pages[p][1])
json.dump({'batch': 'BC', 'date': DATE, 'uploads': [], 'edits': E}, open(f'tools/batchBC_{DATE}.json', 'w'), ensure_ascii=False, indent=1)
json.dump(sha, open(f'tools/batchBC_sha_{DATE}.json', 'w'))
print(sum(len(v) for v in E.values()), 'edits on', len(E), 'pages;', nvid, 'videos,', len(qr_ids), 'video QR codes,',
      nlab, 'In the Lab QR codes moved,', nfig, 'pages with the figure rule')
