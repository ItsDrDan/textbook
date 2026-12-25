#!/usr/bin/env python3
"""Cross-batch consistency checks on the approved edits (lead review aid).

1. Template sentences: an approved page edit whose old text (30+ characters) also occurs on other pages.
   Such a sentence should change on every page or on none.
2. Heading-level edits (a visible, book-wide template choice).
3. Learning Objectives edits (the author's call by the audit's own rule).
4. Two approved edits that touch the same stretch of text on a page.
Prints a report and writes merged/consistency.json. Changes nothing.
"""
import json, os, re, glob, collections
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.abspath(os.path.join(W, '..', '..', '..'))
F = {f['id']: f for f in json.load(open(f'{W}/merged/findings_all.json'))}
C = {c['id']: c for c in json.load(open(f'{W}/merged/candidates.json'))}
L = json.load(open(f'{W}/lead_verdicts.json')) if os.path.exists(f'{W}/lead_verdicts.json') else {}
V = {}
for fp in glob.glob(f'{W}/verify_out/*.json'):
    for r in json.load(open(fp)).get('results', []):
        V[r['id']] = r
pages = {os.path.basename(p)[:6]: open(p, encoding='utf-8').read() for p in glob.glob(f'{ROOT}/pages/live/*.html')}
strip = lambda s: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s)).strip()
spage = {p: strip(b) for p, b in pages.items()}
out = {'template': [], 'heading': [], 'objectives': [], 'overlap': []}
spans = collections.defaultdict(list)
for fid, v in V.items():
    verdict = (L.get(fid) or {}).get('verdict') or v.get('verdict')
    if verdict not in ('APPLY', 'MODIFY') or fid not in C:
        continue
    eds = [e for e in C[fid].get('edits', []) if e.get('count') == 1] + [e for e in (v.get('extra_edits') or []) if isinstance(e, dict)]
    for e in eds:
        fn = e.get('file') or ''
        m = re.search(r'(\d{6})\.html', fn)
        if not m:
            continue
        pid, old = m.group(1), e.get('old') or ''
        if pid in pages and pages[pid].count(old) == 1:
            i = pages[pid].find(old); spans[pid].append((i, i + len(old), fid))
        if re.search(r'<h[1-6]\b', old) and re.findall(r'<(h[1-6])\b', old) != re.findall(r'<(h[1-6])\b', e.get('new') or ''):
            out['heading'].append(fid)
        # is the edit inside the Learning Objectives box?
        if pid in pages and pages[pid].count(old) == 1:
            i = pages[pid].find(old); j = pages[pid].rfind('Learning Objectives', 0, i)
            if j >= 0 and '</div>' not in pages[pid][j:i] and i - j < 3000:
                out['objectives'].append(fid)
        # template sentence: the changed words themselves occur on other pages
        t = strip(old)
        if len(t) >= 30:
            # use the longest sentence-like chunk of the old text
            chunks = [c.strip() for c in re.split(r'(?<=[.?!:])\s+', t) if len(c.strip()) >= 30]
            new_t = strip(e.get('new') or '')
            for ch in chunks:
                if ch in new_t:
                    continue            # this sentence is unchanged by the edit
                others = [p for p, b in spage.items() if p != pid and ch in b] if len(ch) < 400 else []
                if others:
                    out['template'].append({'id': fid, 'page': pid, 'phrase': ch[:140], 'also_on': len(others), 'pages': sorted(others)[:20]})
                    break
for pid, sp in spans.items():
    sp.sort()
    for a, b in zip(sp, sp[1:]):
        if b[0] < a[1] and a[2] != b[2]:
            out['overlap'].append({'page': pid, 'ids': [a[2], b[2]]})
out['heading'] = sorted(set(out['heading'])); out['objectives'] = sorted(set(out['objectives']))
json.dump(out, open(f'{W}/merged/consistency.json', 'w'), indent=1, ensure_ascii=False)
print('heading-level edits approved:', len(out['heading']), out['heading'])
print('Learning Objectives edits approved:', len(out['objectives']), out['objectives'])
print('overlapping edits:', out['overlap'])
g = collections.defaultdict(list)
for t in out['template']:
    g[t['phrase'][:60]].append(t)
print('template phrases:', len(g))
for k, v in sorted(g.items(), key=lambda x: -x[1][0]['also_on']):
    print(f"  [{v[0]['also_on']} other pages] {v[0]['phrase'][:110]} <- {[t['id'] for t in v]}")
