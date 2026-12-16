"""Batch CP (2026-12-16): Chirality Pilot! hands-on lab boxes, the same pattern as batch AJ (frame in ?view=lab) with the
batch AK/AL print block (QR code + short address; the "Not loading?" line in div.hideprint.dd-noprint).
5.5 (597106): Flight School from lesson 1 (chiral carbons, then mirror pairs, diastereomers, Fischer D/L), before "Try It: Chirality".
8.2 (597135): the Polarized light lesson (polarimeter: + or −, racemic mixtures), after the Looking Closer: Polarized Light text.
Writes t/597106lab.html, t/597135lab.html, qr/597106lab.svg, qr/597135lab.svg, tools/batchCP_2026-12-16.json and audit/preview/<id>.html.
Before publishing: re-pull both pages from LibreTexts (pages/live may be older than the live page) and re-run.
Run from the repo root with segno (a venv)."""
import json, hashlib, html, segno

G = 'https://itsdrdan.github.io/chiralitypilot/'
T = 'itsdrdan.github.io/textbook/t/'
BORDER = '#1f8a70'
NOPRINT = '<style type="text/css">/*<![CDATA[*/@media print { .mt-content-container div.hideprint.dd-noprint, div.hideprint.dd-noprint { display: none !important; visibility: hidden !important; } }/*]]>*/</style>\n'

def box(code, title, intro, url, height):
    u = html.escape(url)
    return (f'<div class="box-note" style="border-left:6px solid {BORDER};">\n<p class="boxtitle">{title}</p>\n<p>{intro}</p>\n'
            f'<p class="hideprint"><iframe src="{u}" width="100%" height="{height}" style="border:0;border-radius:12px;background:#f5f6fb;" title="{html.escape(title)}" loading="lazy"></iframe></p>\n'
            + NOPRINT +
            f'<div class="hideprint dd-noprint">\n<p style="font-size:0.9em;">Not loading? <a style="text-decoration:underline" target="_blank" rel="noopener" href="{u}">Open this lab in a new tab</a>.</p>\n</div>\n'
            f'<div class="showprint" style="font-size:0.9em;overflow:hidden;"><img src="https://itsdrdan.github.io/textbook/qr/{code}.svg" alt="QR code for {T}{code}" width="96" height="96" style="float:right;width:96px;height:96px;margin:0 0 6px 12px;" />'
            f'<p>This lab runs online in <em>Chirality Pilot!</em>. Scan the QR code or go to <strong>{T}{code}</strong>.</p></div>\n</div>\n')

PLAN = [
 ('597106', '5.5', '597106lab', 'before "Try It: Chirality"',
  '<div class="box-note" style="border-left:6px solid #86509b;">\n<p class="boxtitle">Try It: Chirality</p>', 'before',
  'Hands-on Lab: Chirality Pilot!',
  'Turn real molecules in 3-D. Fly your ship to each carbon and star the chiral ones, then sort mirror-image pairs '
  '(enantiomers, diastereomers or the same molecule) and dock on the carbon that sets D or L in a Fischer view. '
  'Start with lesson 1; the Map button lists every lesson. Your progress is saved in this browser.',
  G + '?mode=learn&level=1&view=lab', 640),
 ('597135', '8.2', '597135lab', 'after the dextrorotatory/levorotatory paragraph (end of Looking Closer: Polarized Light), before the Summary',
  '\n\n<span id="Summary"></span>', 'before',
  'Hands-on Lab: The polarimeter',
  'Predict what a tube does to plane-polarized light: turn it right (+), turn it left (&minus;), or not at all. '
  'You will meet mirror images (equal and opposite turns), 50:50 mixtures of mirror images, and D sugars that turn light to the left. '
  'Your progress is saved in this browser.',
  G + '?mode=learn&level=11&view=lab', 600),
]
h = lambda x: hashlib.sha256(x.encode()).hexdigest()
edits, sha = {}, {}
tpl = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1">'
       '<title>Open the lab</title><meta http-equiv="refresh" content="0; url={a}"><script>location.replace("{u}")</script></head>'
       '<body style="font-family:system-ui,sans-serif;padding:24px"><p><a href="{a}">Open the lab</a></p></body></html>')
for pid, sec, code, where, anchor, mode, title, intro, url, height in PLAN:
    page = open(f'pages/live/{pid}.html', encoding='utf-8').read()
    assert page.count(anchor) == 1, (pid, page.count(anchor))
    b = box(code, title, intro, url, height)
    new = ('\n' + b + anchor.lstrip('\n')) if anchor.startswith('\n') else (b + '\n' + anchor)
    after = page.replace(anchor, new, 1)
    edits[pid] = [{'old': anchor, 'new': new, 'count': 1, 'note': f'{sec}: {where}', 'why': 'Author request 2026-12-16 ("Work on 1-4, 6-7": item 4, the CHEM 3B textbook box)'}]
    sha[pid] = {'before': h(page), 'after': h(after)}
    open(f'audit/preview/{pid}.html', 'w', encoding='utf-8').write(after)
    open(f't/{code}.html', 'w').write(tpl.format(a=html.escape(url), u=url))
    segno.make('https://' + T + code, micro=False, error='m').save(f'qr/{code}.svg', kind='svg', scale=4, border=2,
        dark='#1f2a44', xmldecl=False, svgclass='segno', lineclass='qrline', omitsize=True)
json.dump({'uploads': [], 'edits': edits}, open('tools/batchCP_2026-12-16.json', 'w'), ensure_ascii=False, indent=1)
json.dump(sha, open('tools/batchCP_sha_2026-12-16.json', 'w'))
print(len(edits), 'pages; forwarders and QR codes:', ', '.join(p[2] for p in PLAN))
