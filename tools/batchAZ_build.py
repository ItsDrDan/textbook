"""Batch AZ (2026-11-29): tie the book to the CHEM 3B Virtual Lab Hub (itsdrdan.github.io/chem3blabs, 15 experiments + 2 workshops
as interactive simulations, live since 2026-11-28).
Part A: every "In the Lab" box that ends with a "Lab manual:" line gets a "Virtual lab:" line under it, one link per experiment,
        in the same order (the experiment PDF stays the primary link).
Part B: Course Outline Alignment, Laboratory section: one sentence on the virtual labs, and a "Virtual lab" column in the
        experiment table.
Output: tools/batchAZ_2026-11-29.json, tools/batchAZ_sha_2026-11-29.json, audit/BATCH_AZ_REVIEW.md, audit/preview/<id>.html
Run from the repo root: python3 tools/batchAZ_build.py"""
import json, hashlib, re, glob, os

V = 'https://itsdrdan.github.io/chem3blabs/labs/'
LAB = {'Exp01_FunctionalGroups': 'e01', 'Exp02_StructuresOfAlkanes': 'e02', 'Exp03_Hydrocarbons': 'e03', 'Exp04_AlcoholsPhenols': 'e04',
       'Exp05_AldehydesKetones': 'e05', 'Exp06_CarboxylicAcidsEsters': 'e06', 'Exp07_AminesAmides': 'e07', 'Exp08_TestsForCarbohydrates': 'e08',
       'Exp09_Lipids': 'e09', 'Exp10_Aspirin': 'e10', 'Exp11_AminoAcids': 'e11', 'Exp12_PeptidesProteins': 'e12', 'Exp13_Enzymes': 'e13',
       'Exp14_Vitamins': 'e14', 'Exp15_NucleicAcids': 'e15', 'Workshop_Chirality': 'wchir', 'Workshop_Carbohydrates': 'wcarb'}
pages, E, order = {}, {}, []


def e(p, old, new, note):
    if p not in pages:
        pages[p] = [open('pages/live/%s.html' % p, encoding='utf-8').read()] * 2
        order.append(p)
    t = pages[p][1]
    assert t.count(old) == 1, (p, note, t.count(old))
    pages[p][1] = t.replace(old, new)
    E.setdefault(p, []).append({'old': old, 'new': new, 'count': 1, 'note': note})


A = re.compile(r'<a href="https://itsdrdan\.github\.io/chem3b-lab-manual/pdf/experiments/([A-Za-z0-9_]+)\.pdf" target="_blank" rel="noopener">(.*?) \(PDF\)</a>')
P = re.compile(r'<p style="font-size:0\.95em;"><strong>Lab manual:</strong> .*?</p>')
for f in sorted(glob.glob('pages/live/*.html')):
    pid = os.path.basename(f)[:-5]
    if pid == '597272':
        continue
    t = open(f, encoding='utf-8').read()
    for m in P.finditer(t):
        para = m.group(0)
        links = [(LAB[k], txt) for k, txt in A.findall(para) if k in LAB]
        if not links:
            continue
        vl = '; '.join(f'<a href="{V}{lab}/" target="_blank" rel="noopener">{txt} (simulation)</a>' for lab, txt in links)
        e(pid, para, para + f'\n<p style="font-size:0.95em;"><strong>Virtual lab:</strong> {vl}</p>',
          'In the Lab: virtual lab line for ' + ', '.join(l for l, _ in links))

# ---------- Part B: Course Outline Alignment ----------
T = open('pages/live/597272.html', encoding='utf-8').read()
e('597272', 'Each chapter&rsquo;s &ldquo;In the Lab&rdquo; boxes connect the reading to those experiments; the table lists the sections whose boxes point to each one.</p>',
  'Each chapter&rsquo;s &ldquo;In the Lab&rdquo; boxes connect the reading to those experiments; the table lists the sections whose boxes point to each one. Every experiment and workshop is also an interactive simulation in the <a href="https://itsdrdan.github.io/chem3blabs/" target="_blank" rel="noopener">CHEM 3B Virtual Lab Hub</a>, for practice before lab or a make-up.</p>',
  'Alignment: Virtual Lab Hub sentence')
e('597272', '<thead><tr><th>Lab manual (PDF)</th><th>Book sections</th></tr></thead>', '<thead><tr><th>Lab manual (PDF)</th><th>Book sections</th><th>Virtual lab</th></tr></thead>', 'Alignment: Virtual lab column head')
for k, lab in LAB.items():
    m = re.search(r'(<tr><td data-th="Lab manual"><a href="https://itsdrdan\.github\.io/chem3b-lab-manual/pdf/experiments/' + k + r'\.pdf"[^>]*>[^<]*</a></td><td data-th="Book sections">.*?</td>)</tr>', T)
    if not m:
        print('no table row for', k); continue
    e('597272', m.group(0), m.group(1) + f'<td data-th="Virtual lab"><a href="{V}{lab}/" target="_blank" rel="noopener">Open</a></td></tr>', 'Alignment row ' + k)

h = lambda x: hashlib.sha256(x.encode()).hexdigest()
sha = {p: {'before': h(pages[p][0]), 'after': h(pages[p][1])} for p in order}
os.makedirs('audit/preview', exist_ok=True)
for p in order:
    open('audit/preview/%s.html' % p, 'w', encoding='utf-8').write(pages[p][1])
json.dump({'batch': 'AZ', 'date': '2026-11-29', 'uploads': [], 'edits': E}, open('tools/batchAZ_2026-11-29.json', 'w'), ensure_ascii=False, indent=1)
json.dump(sha, open('tools/batchAZ_sha_2026-11-29.json', 'w'))
print(sum(len(v) for v in E.values()), 'edits on', len(E), 'pages')
