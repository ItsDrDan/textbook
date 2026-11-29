"""Batch BB (2026-11-29): Key Terms in every Chapter Guide (the CHEM 3A book's Chapter Guides have them; 3B had none).
Terms, meanings and Spanish come from the Glossary page (488232), the same source students see A to Z; each term is listed
under the chapter of the section the Glossary links it to, in teaching order, with that section linked. The table goes
just before "Worked Examples" (every guide has that heading). No Key Equations: CHEM 3B chapters have no equations to list.
Phone: the table sits in a sideways-scroll box and does not use mt-responsive-table (which drops headers on phones; see
batches AC/AD). Print: plain table, header row repeats.
Output: tools/batchBB_2026-11-29.json, tools/batchBB_sha_2026-11-29.json, audit/preview/<id>.html
Run from the repo root: python3 tools/batchBB_build.py"""
import json, hashlib, re, os, html

GUIDE = {1: '597062', 2: '597074', 3: '597086', 4: '597100', 5: '597107', 6: '597119', 7: '597132', 8: '597141',
         9: '597150', 10: '597164', 11: '597173', 12: '597184', 13: '597198', 14: '597205', 15: '597218'}
G = open('pages/live/488232.html', encoding='utf-8').read()
ROW = re.compile(r'<tr><td data-th="Word\(s\)">(.*?)</td><td data-th="Definition">(.*?)</td>.*?<td data-th="Link"><a href="(/@go/page/\d+)">Section (\d+)\.(\d+)</a></td>', re.S)
terms = {}
for i, (w, d, href, c, s) in enumerate(ROW.findall(G)):
    m = re.search(r'<br />\s*<span lang="es"><em>Espa&ntilde;ol:</em> (.*?)</span>', d)
    es = m.group(1) if m else ''
    d = re.sub(r'<br />\s*<span lang="es">.*?</span>', '', d).strip()
    terms.setdefault(int(c), []).append((int(s), i, w, es, d, href))
assert sum(map(len, terms.values())) == 329, sum(map(len, terms.values()))

pages, E, order = {}, {}, []


def e(p, old, new, note):
    if p not in pages:
        pages[p] = [open('pages/live/%s.html' % p, encoding='utf-8').read()] * 2
        order.append(p)
    t = pages[p][1]
    assert t.count(old) == 1, (p, note, t.count(old))
    pages[p][1] = t.replace(old, new)
    E.setdefault(p, []).append({'old': old, 'new': new, 'count': 1, 'note': note})


for ch, pid in GUIDE.items():
    rows = []
    for s, _, w, es, d, href in sorted(terms[ch]):
        sp = f'<br /><span lang="es" style="font-size:0.9em;"><em>Espa&ntilde;ol:</em> {es}</span>' if es else ''
        rows.append(f'<tr><td><strong>{w}</strong>{sp}</td><td>{d}</td><td><a href="{href}">{ch}.{s}</a></td></tr>')
    block = ('<div class="mt-section"><h2 class="editable">Key Terms</h2>\n'
             f'<p>The {len(rows)} terms this chapter defines, in the order they are taught. Each section number links back to where the term is explained; '
             'the <a href="/@go/page/488232">Glossary</a> lists every term in the book from A to Z, with the same Spanish equivalents.</p>\n'
             f'<div style="overflow-x:auto;max-width:100%;" tabindex="0" role="region" aria-label="Key terms for Chapter {ch} (scrolls sideways)">\n' +
             '<table style="width:100%;min-width:30em;border-collapse:collapse;">\n'
             f'<caption>Key terms for Chapter {ch}</caption>\n'
             '<thead><tr><th scope="col" style="width:28%;">Term</th><th scope="col">Meaning</th><th scope="col" style="width:4.5em;">Section</th></tr></thead>\n'
             '<tbody>\n' + '\n'.join(rows) + '\n</tbody>\n</table>\n</div>\n</div>')
    t = open('pages/live/%s.html' % pid, encoding='utf-8').read()
    m = re.search(r'<div class="mt-section" id="section_\d+"><h2 class="editable">Worked Examples</h2>', t)
    assert m, pid
    e(pid, m.group(0), block + m.group(0), f'Chapter {ch} Guide: Key Terms table ({len(rows)} terms) before Worked Examples')

h = lambda x: hashlib.sha256(x.encode()).hexdigest()
sha = {p: {'before': h(pages[p][0]), 'after': h(pages[p][1])} for p in order}
os.makedirs('audit/preview', exist_ok=True)
for p in order:
    open('audit/preview/%s.html' % p, 'w', encoding='utf-8').write(pages[p][1])
json.dump({'batch': 'BB', 'date': '2026-11-29', 'uploads': [], 'edits': E}, open('tools/batchBB_2026-11-29.json', 'w'), ensure_ascii=False, indent=1)
json.dump(sha, open('tools/batchBB_sha_2026-11-29.json', 'w'))
print(sum(len(v) for v in E.values()), 'edits on', len(E), 'pages;', {c: len(v) for c, v in sorted(terms.items())})
