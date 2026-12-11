"""Batch BJ (2026-12-11): plaque-pH recovery time made consistent and sourced (author's choice: 30-60 minutes,
Hurlbutt, Novy and Young, CDHA Journal, Winter 2010). 13.5 (597193) gets the time and the source; the Chapter 13
problems page (597199) changes 20-40 to 30-60 in Problem 13.51 and Cumulative Problem 13.6 (inline answers and key).
Starts from pages/live. Writes audit/preview/<page>.html, tools/batchBJ_2026-12-11.json, tools/batchBJ_sha_2026-12-11.json.
Run from the repo root: python3 tools/batchBJ_build.py"""
import hashlib, json, os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
A = 'style="text-decoration:underline"'
CDHA = ('Hurlbutt, Novy and Young, <em>CDHA Journal</em>, Winter 2010, <a %s href="https://www.dentalhealthcolorado.com/wp-content/uploads/2012/03/pHMediatedDisease.pdf" '
        'rel="noopener" target="_blank">Dental Caries: A pH-mediated disease</a>' % A)
EDITS = [
 ('597193', 'and recovers gradually as saliva clears and buffers the acid (Source: Dentalcare (Procter &amp; Gamble), <a style="text-decoration:underline" href="https://www.dentalcare.com/en-us/ce-courses/ce713/stephan-curve" rel="noopener" target="_blank">Caries Process, Prevention and Management: The Diet, Stephan Curve</a>);',
  'and returns to normal over about 30&ndash;60 minutes as saliva clears and buffers the acid (Sources: Dentalcare (Procter &amp; Gamble), <a style="text-decoration:underline" href="https://www.dentalcare.com/en-us/ce-courses/ce713/stephan-curve" rel="noopener" target="_blank">Caries Process, Prevention and Management: The Diet, Stephan Curve</a>; ' + CDHA + ');', 1),
 ('597199', 'would normally recover in 20&ndash;40 minutes as saliva buffers it,', 'would normally recover in about 30&ndash;60 minutes as saliva buffers it (Section 13.5),', 2),
 ('597199', 'release lactic acid for about 20&ndash;40 minutes afterward (the &ldquo;Stephan curve&rdquo;).', 'release lactic acid; plaque pH stays low for about 30&ndash;60 minutes afterward (the &ldquo;Stephan curve,&rdquo; Section 13.5).', 1),
 ('597199', 'drops the plaque pH below 5.5 for about 20&ndash;40 minutes, the time it takes saliva to buffer and wash the acid away.', 'drops the plaque pH, often below 5.5, and it takes about 30&ndash;60 minutes for saliva to buffer and wash the acid away.', 2),
]
pages, order, E, problems = {}, [], {}, []
for p, old, new, n in EDITS:
    if p not in pages:
        t = open('pages/live/%s.html' % p, encoding='utf-8').read(); pages[p] = [t, t]; order.append(p)
    t = pages[p][1]
    if t.count(old) != n: problems.append((p, t.count(old), n, old[:60])); continue
    pages[p][1] = t.replace(old, new); E.setdefault(p, []).append({'old': old, 'new': new, 'count': n, 'note': 'BJ plaque-pH time 30-60 min'})
if problems: print(problems); sys.exit(1)
h = lambda x: hashlib.sha256(x.encode()).hexdigest()
sha = {p: {'before': h(pages[p][0]), 'after': h(pages[p][1])} for p in order}
for p in order: open('audit/preview/%s.html' % p, 'w', encoding='utf-8').write(pages[p][1])
json.dump({'batch': 'BJ', 'date': '2026-12-11', 'uploads': [], 'edits': E}, open('tools/batchBJ_2026-12-11.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(sha, open('tools/batchBJ_sha_2026-12-11.json', 'w'))
print(sum(len(v) for v in E.values()), 'edits on', len(E), 'pages'); assert '20&ndash;40 min' not in pages['597199'][1]
