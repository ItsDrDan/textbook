"""Batch BG (2026-12-11): fixes from the final publication review (audit/final-review-2026-12).
Edits = audit/final-review-2026-12/patches/page_edits_2026-12-10.json (S1/S2 chemistry, alt-text answer
leaks, formal-charge box, contradicted claims) + two rights fixes (RTS-01 gecko credit, RTS-02 Malik
"public domain" wording). Starts from pages/live. Writes audit/preview/<page>.html,
tools/batchBG_2026-12-11.json (edits) and tools/batchBG_sha_2026-12-11.json (before/after hashes).
Run from the repo root: python3 tools/batchBG_build.py"""
import hashlib, json, os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src = json.load(open('audit/final-review-2026-12/patches/page_edits_2026-12-10.json', encoding='utf-8'))
EDITS = [(x['page'], x['old'], x['new'], x['expected'], x['finding']) for x in src]

GECKO_OLD = ('(credit photo: modification of work by &ldquo;JC*+A!&rdquo;/Flickr)</em>. (Figure from <em>The Basics of General, '
             'Organic, and Biological Chemistry</em> by Ball, Hill and Scott, CC BY-NC-SA 3.0.)</figcaption>')
GECKO_NEW = ('(credit photo: modification of work by &ldquo;JC*+A!&rdquo;/Flickr)</em>. (Figure from OpenStax, <em>Chemistry 2e</em>, '
             'Section 10.1, <a style="text-decoration:underline" href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>.)</figcaption>')
EDITS.append(('597061', GECKO_OLD, GECKO_NEW, 1, 'RTS-01'))
CC0 = 'href="https://creativecommons.org/publicdomain/zero/1.0/" target="_blank" rel="noopener">'
PDM = 'href="https://creativecommons.org/publicdomain/mark/1.0/" target="_blank" rel="noopener">'
MALIK = [(CC0 + 'CC0 / public domain</a>', PDM + 'public domain</a>'),
         (CC0 + 'Public domain (CC0)</a></td></tr>', PDM + 'Public domain</a></td></tr>'),
         ('(Muhammad Arif Malik; Public domain (CC0))', '(Muhammad Arif Malik; public domain)')]

pages, order = {}, []
def load(p):
    if p not in pages:
        t = open('pages/live/%s.html' % p, encoding='utf-8').read(); pages[p] = [t, t]; order.append(p)
for p in sorted(f[:-5] for f in os.listdir('pages/live') if f.endswith('.html')):
    t = open('pages/live/%s.html' % p, encoding='utf-8').read()
    for a, b in MALIK:
        n = t.count(a)
        if n: EDITS.append((p, a, b, n, 'RTS-02'))

E, problems = {}, []
for p, old, new, n, fid in EDITS:
    load(p)
    t = pages[p][1]
    if t.count(old) != n:
        problems.append((p, fid, 'found %d, expected %d' % (t.count(old), n))); continue
    pages[p][1] = t.replace(old, new)
    E.setdefault(p, []).append({'old': old, 'new': new, 'count': n, 'note': 'BG %s' % fid})
for x in problems: print('PROBLEM', x)
if problems: sys.exit(1)
h = lambda x: hashlib.sha256(x.encode()).hexdigest()
sha = {p: {'before': h(pages[p][0]), 'after': h(pages[p][1])} for p in order}
os.makedirs('audit/preview', exist_ok=True)
for p in order: open('audit/preview/%s.html' % p, 'w', encoding='utf-8').write(pages[p][1])
json.dump({'batch': 'BG', 'date': '2026-12-11', 'uploads': [], 'edits': E}, open('tools/batchBG_2026-12-11.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(sha, open('tools/batchBG_sha_2026-12-11.json', 'w'))
print(sum(len(v) for v in E.values()), 'edits on', len(E), 'pages')
