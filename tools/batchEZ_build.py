"""Batch EZ (2026-12-18): Chirality Pilot! hands-on lab box for 3.2 Cis-Trans Isomers (597079), the batch CP pattern
(frame in ?view=lab, print QR block). The section teaches cis/trans; the box offers the game's E or Z lesson (CHEM 3B lesson 18)
as one step further. Placed after Example 2 (sorbic acid), before the Clinical Connection: Nursing box.
Writes t/597079lab.html, qr/597079lab.svg, tools/batchEZ_2026-12-18.json, tools/batchEZ_sha_2026-12-18.json and audit/preview/597079.html.
Before publishing: re-pull the page from LibreTexts (pages/live may be older than the live page) and re-run.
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
 ('597079', '3.2', '597079lab', 'after Example 2 (sorbic acid), before Clinical Connection: Nursing',
  '<div class="box-note">\n<p class="boxtitle">Clinical Connection: Nursing</p>', 'before',
  'Hands-on Lab: Cis, trans, and E or Z',
  'A C=C bond cannot turn, so its groups stay on one side or the other. This lesson goes one step past this section: it names each alkene '
  '<strong>E</strong> or <strong>Z</strong>, the system chemists use when cis and trans cannot do the job. On each double-bond carbon, find the '
  'higher-ranked group (higher atomic number); same side = Z, opposite sides = E. For 2-butene, cis is Z and trans is E. '
  'Your progress is saved in this browser.',
  G + '?mode=learn&level=18&view=lab', 600),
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
    edits[pid] = [{'old': anchor, 'new': new, 'count': 1, 'note': f'{sec}: {where}', 'why': 'Author request 2026-12-18 ("Build all 6": item 6, a textbook box for section 3.2)'}]
    sha[pid] = {'before': h(page), 'after': h(after)}
    open(f'audit/preview/{pid}.html', 'w', encoding='utf-8').write(after)
    open(f't/{code}.html', 'w').write(tpl.format(a=html.escape(url), u=url))
    segno.make('https://' + T + code, micro=False, error='m').save(f'qr/{code}.svg', kind='svg', scale=4, border=2,
        dark='#1f2a44', xmldecl=False, svgclass='segno', lineclass='qrline', omitsize=True)
json.dump({'uploads': [], 'edits': edits}, open('tools/batchEZ_2026-12-18.json', 'w'), ensure_ascii=False, indent=1)
json.dump(sha, open('tools/batchEZ_sha_2026-12-18.json', 'w'))
print(len(edits), 'pages; forwarders and QR codes:', ', '.join(p[2] for p in PLAN))
