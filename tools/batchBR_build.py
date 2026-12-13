#!/usr/bin/env python3
"""Batch BR (2026-12-13): In the Lab boxes link the three new virtual labs (soap 9.2, digest 13.3, urine 13.9, 15.5, 15.7),
with the same print QR blocks as batch BA. Writes t/vl*.html, qr/vl*.svg and tools/batchBR_2026-12-13.json (edits + SHA-256).
Run from the repo root with segno (a venv). Builds from pages/live as it was before BR. Do not rerun after the save."""
import json, hashlib, re, segno
T = 'itsdrdan.github.io/textbook/t/'
LAB = {'soap': 'Making and Testing Soap', 'digest': 'Digestion of Foods', 'urine': 'Urinalysis'}
url = lambda l: f'https://itsdrdan.github.io/chem3blabs/labs/{l}/'
A = lambda l: f'<a href="{url(l)}" target="_blank" rel="noopener">{LAB[l]} (simulation)</a>'
NOTE = ' (a new lab, not in the lab manual yet)'
IMG = lambda l: (f'<div class="showprint" style="float:right;margin:0 0 6px 12px;"><img src="https://itsdrdan.github.io/textbook/qr/vl{l}.svg" '
                 f'alt="QR code for {T}vl{l}" width="96" height="96" style="width:96px;height:96px;" /></div>')
PR = lambda l, lead: f'\n<div class="showprint" style="font-size:0.9em;overflow:hidden;"><p>{lead} Scan the QR code or go to <strong>{T}vl{l}</strong>.</p></div>'
TITLE = '<p class="boxtitle">In the Lab</p>'
OLD = 'This simulation runs online.'
SCREEN, PRINT = {}, {}
def two(p, lab, short, old_lead):      # a box that already has a Virtual lab line
    h = open(f'pages/live/{p}.html').read(); i = h.index(TITLE)
    ln = re.search(r'<p style="font-size:0\.95em;"><strong>Virtual lab:</strong> .*?</p>', h[i:]).group(0)
    last = re.findall(r'<div class="showprint" style="font-size:0\.9em;overflow:hidden;"><p>[^<]*<strong>[^<]*t/vl\w+</strong>\.</p></div>', h[i:])[-1]
    SCREEN[p] = [[ln, ln[:-4] + '; ' + A(lab) + NOTE + '</p>']]
    PRINT[p] = [[TITLE, TITLE + IMG(lab)], [last, (last.replace(OLD, old_lead) if old_lead else last) + PR(lab, f'The {short} simulation runs online.')]]
def one(p, lab, anchor):               # a box with no link yet
    ln = f'<p style="font-size:0.95em;"><strong>Virtual lab:</strong> {A(lab)}{NOTE}</p>'
    SCREEN[p] = [[anchor, anchor + '\n' + ln]]
    PRINT[p] = [[TITLE, TITLE + IMG(lab)], [ln, ln + PR(lab, OLD)]]
two('597145', 'soap', 'soap', 'The Experiment 9 simulation runs online.')
two('597191', 'digest', 'Digestion of Foods', '')
one('597195', 'urine', 'connect each result to the hormone picture of this section.</p>')
one('597213', 'urine', 'ketones without glucose point to starvation or a very low-carbohydrate diet.</p>')
two('597215', 'urine', 'urinalysis', 'The Experiment 12 simulation runs online.')
SCREEN['598377'] = [['The 30 In the Lab boxes connect a section to an experiment in the free CHEM 3B Laboratory Manual. Most of them (28) also have a <strong>Virtual lab:</strong> link to that experiment&rsquo;s simulation in the CHEM 3B Virtual Lab Hub',
 'The 30 In the Lab boxes connect a section to lab work. Most of them (28) name an experiment in the free CHEM 3B Laboratory Manual, and all 30 have a <strong>Virtual lab:</strong> link to a simulation in the CHEM 3B Virtual Lab Hub']]
# Two saves: SCREEN (links) first; PRINT (QR blocks) only after t/vl*.html and qr/vl*.svg are live on GitHub Pages.
sha = lambda s: hashlib.sha256(s.encode()).hexdigest(); out = {}
def app(n, ed):
    for a, b in ed:
        assert n.count(a) == 1, (n.count(a), a[:80]); n = n.replace(a, b)
    assert n.count('<div') == n.count('</div'); return n
for p in SCREEN:
    h = open(f'pages/live/{p}.html').read(); m = app(h, SCREEN[p]); n = app(m, PRINT.get(p, []))
    out[p] = {'before': sha(h), 'after_screen': sha(m), 'after_print': sha(n), 'screen': SCREEN[p], 'print': PRINT.get(p, [])}
    print(p, sha(h)[:8], sha(m)[:8], sha(n)[:8])
json.dump(out, open('tools/batchBR_2026-12-13.json', 'w'), ensure_ascii=False, indent=1)
tpl = open('t/vle12.html').read()
for l in LAB:
    open(f't/vl{l}.html', 'w').write(tpl.replace(url('e12'), url(l)))
    segno.make('https://itsdrdan.github.io/textbook/t/vl' + l, micro=False, error='m').save(f'qr/vl{l}.svg', kind='svg', scale=4, border=2,
        dark='#1f2a44', xmldecl=False, svgclass='segno', lineclass='qrline', omitsize=True)
