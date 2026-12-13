#!/usr/bin/env python3
"""Batch BS (2026-12-13): a print-only caption under each QR code in the In the Lab boxes that have more than one (9.2, 10.3, 13.3, 15.7).
Builds from pages/live as it was before BS. Do not rerun after the save."""
import json, hashlib, re
P = {'597145': {'vle09': 'Exp 9', 'vlsoap': 'Soap'}, '597156': {'vle11': 'Exp 11', 'vle12': 'Exp 12'},
     '597191': {'vle08': 'Exp 8', 'vle13': 'Exp 13', 'vldigest': 'Digestion'}, '597215': {'vle12': 'Exp 12', 'vlurine': 'Urinalysis'}}
sha = lambda s: hashlib.sha256(s.encode()).hexdigest(); out = {}
for p, c in P.items():
    h = n = open(f'pages/live/{p}.html').read(); ed = []
    assert set(re.findall(r'qr/(vl\w+)\.svg', h)) == set(c), p
    for k, t in c.items():
        a = f'alt="QR code for itsdrdan.github.io/textbook/t/{k}" width="96" height="96" style="width:96px;height:96px;" /></div>'
        b = a[:-6] + f'<p style="width:96px;margin:2px 0 0;font-size:0.8em;line-height:1.2;text-align:center;"><strong>{t}</strong></p></div>'
        assert n.count(a) == 1, (p, k); n = n.replace(a, b); ed.append([a, b])
    out[p] = {'before': sha(h), 'after': sha(n), 'edits': ed}; print(p, sha(h)[:8], sha(n)[:8])
json.dump(out, open('tools/batchBS_2026-12-13.json', 'w'), ensure_ascii=False, indent=1)
