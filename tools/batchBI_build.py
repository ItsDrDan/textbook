"""Batch BI (2026-12-11): minor (S3) findings and "partly right" claims from the final publication
review (audit/final-review-2026-12). Edits = audit/final-review-2026-12/patches/s3_edits_*.json
(ch01-05, ch06-10, ch11-15, extra). Starts from pages/live. Writes audit/preview/<page>.html,
tools/batchBI_2026-12-11.json (edits) and tools/batchBI_sha_2026-12-11.json (before/after hashes).
Run from the repo root: python3 tools/batchBI_build.py"""
import hashlib, json, os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = 'audit/final-review-2026-12/patches/'
EDITS = []
for f in ['s3_edits_ch01-05.json', 's3_edits_ch06-10.json', 's3_edits_ch11-15.json', 's3_edits_extra.json']:
    for x in json.load(open(P + f, encoding='utf-8'))['edits']:
        EDITS.append((str(x['page']), x['old'], x['new'], x['count'], x['id']))
pages, order = {}, []
E, problems = {}, []
for p, old, new, n, fid in EDITS:
    if p not in pages:
        t = open('pages/live/%s.html' % p, encoding='utf-8').read(); pages[p] = [t, t]; order.append(p)
    t = pages[p][1]
    if t.count(old) != n:
        problems.append((p, fid, 'found %d, expected %d' % (t.count(old), n), old[:70])); continue
    pages[p][1] = t.replace(old, new)
    E.setdefault(p, []).append({'old': old, 'new': new, 'count': n, 'note': 'BI %s' % fid})
for x in problems: print('PROBLEM', x)
if problems: sys.exit(1)
h = lambda x: hashlib.sha256(x.encode()).hexdigest()
sha = {p: {'before': h(pages[p][0]), 'after': h(pages[p][1])} for p in order}
os.makedirs('audit/preview', exist_ok=True)
for p in order: open('audit/preview/%s.html' % p, 'w', encoding='utf-8').write(pages[p][1])
json.dump({'batch': 'BI', 'date': '2026-12-11', 'uploads': [], 'edits': E}, open('tools/batchBI_2026-12-11.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(sha, open('tools/batchBI_sha_2026-12-11.json', 'w'))
print(sum(len(v) for v in E.values()), 'edits on', len(E), 'pages')
