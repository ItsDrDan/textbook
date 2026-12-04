"""Batch BF (2026-12-04): plain-language rewrites of the next hardest paragraphs.  DRAFT: nothing here is published.

Second round after batch BD, from the rescan in audit/reading_level_2026-12-04/ (python3 tools/reading_level.py
reading_level_2026-12-04). The rewrites are listed in tools/batchBF_rewrites.py. Same method as BD: every fact, term,
number and source is kept; long sentences are split; asides in brackets become their own sentences. No new content.
Source-credit notes ("Adapted from ...") and short definitions that read well were left out on purpose.

Starts from pages/live (synced with BD and BE on 2026-12-03). Writes audit/preview/<page>.html,
tools/batchBF_2026-12-04.json (edits), tools/batchBF_sha_2026-12-04.json (before/after hashes).
Run: python3 tools/batchBF_build.py"""
import hashlib, json, os, re, sys

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, 'tools')
from batchBF_rewrites import R

pages, E, order = {}, {}, []


def load(p):
    p = str(p)
    if p not in pages:
        pages[p] = [open('pages/live/%s.html' % p, encoding='utf-8').read()] * 2
        order.append(p)
    return p


def block(p, start):
    """The whole <p>/<li> block whose text starts with `start` (must be unique on the page)."""
    t = pages[load(p)][1]
    assert t.count(start) == 1, (p, start, t.count(start))
    i = t.find(start)
    m = list(re.finditer(r'<(p|li)\b[^>]*>', t[:i]))[-1]
    tag = m.group(1)
    assert '</%s>' % tag not in t[m.end():i], (p, start, 'start is not inside the first part of a block')
    j = t.find('</%s>' % tag, i) + len(tag) + 3
    return t[m.start():j], m.group(0), tag


problems = []
for kind, p, start, body, sec in R:
    p = str(p)
    old, open_tag, tag = block(p, start)
    inner = old[len(open_tag):-(len(tag) + 3)]
    if kind == 'full':
        links = re.findall(r'<a\b[^>]*>.*?</a>', inner, re.S)
        new_inner = body
        for k, a in enumerate(links):
            new_inner = new_inner.replace('{A%d}' % k, a)
        if re.search(r'\{A\d\}', new_inner):
            problems.append((p, start, 'link placeholder left'))
        if len(links) != len(re.findall(r'<a\b', new_inner)):
            problems.append((p, start, 'links: %d before, %d after' % (len(links), len(re.findall(r'<a\b', new_inner)))))
    else:
        new_inner = inner
        for a, b in body:
            if new_inner.count(a) != 1:
                problems.append((p, start, 'sub not found once: ' + a[:60]))
            new_inner = new_inner.replace(a, b)
    # the same tags must survive (sub/sup/strong/em/a)
    for t_ in ('<sub>', '<sup>', '<strong>', '<em>', '<a '):
        if inner.count(t_) != new_inner.count(t_) and not (kind == 'full'):
            problems.append((p, start, 'tag count changed: ' + t_))
    new = open_tag + new_inner + '</%s>' % tag
    t = pages[p][1]
    assert t.count(old) == 1
    pages[p][1] = t.replace(old, new)
    E.setdefault(p, []).append({'old': old, 'new': new, 'count': 1, 'note': 'F %s: plain-language rewrite' % sec})

for x in problems:
    print('PROBLEM', x)
if problems:
    sys.exit(1)

h = lambda x: hashlib.sha256(x.encode()).hexdigest()
sha = {p: {'before': h(pages[p][0]), 'after': h(pages[p][1])} for p in order}
os.makedirs('audit/preview', exist_ok=True)
for p in order:
    open('audit/preview/%s.html' % p, 'w', encoding='utf-8').write(pages[p][1])
json.dump({'batch': 'BF', 'date': '2026-12-04', 'uploads': [], 'edits': E}, open('tools/batchBF_2026-12-04.json', 'w'), ensure_ascii=False, indent=1)
json.dump(sha, open('tools/batchBF_sha_2026-12-04.json', 'w'))
print(sum(len(v) for v in E.values()), 'edits on', len(E), 'pages')
