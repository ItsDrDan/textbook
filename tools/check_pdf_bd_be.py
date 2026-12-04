"""Check a full-book PDF for batches BD and BE (2026-12-03).

Run: <venv with pymupdf>/bin/python tools/check_pdf_bd_be.py <Full.pdf> [edits json, default tools/batchBD_2026-12-03.json]
(for batch BF: ... <Full.pdf> tools/batchBF_2026-12-04.json; any rewrite batch with notes 'A '/'F ' works)
Checks: things that must never print (feedback line, phone hints, "Not loading?"), the three new lab QR blocks,
and every BD rewrite (a phrase only the new text has must print; a phrase only the old text had must not)."""
import html, json, re, sys
import fitz

pdf = fitz.open(sys.argv[1])
pages = [p.get_text() for p in pdf]


def norm(s):
    s = re.sub(r'-\n(?=[a-z])', '', s)          # words split across lines
    s = s.replace('­', '')
    s = re.sub(r'[‘’]', "'", s)
    s = re.sub(r'[“”]', '"', s)
    s = re.sub(r'\s+', ' ', s)
    s = s.replace('/ ', '/').replace(' /', '/')   # web addresses that wrap at a slash
    return s


text = [norm(t) for t in pages]
full = ' '.join(text)
print('pages', len(pdf))

def count(s):
    return full.count(s)

def where(s):
    return [i + 1 for i, t in enumerate(text) if s in t]

print('\n== must not print')
for s in ['Tell Dr. Dan', 'confusing or wrong', 'no name is sent', 'Not loading', 'Swipe sideways', 'curated by .', '(opens in a new tab)',
          'Open this lab in a new tab', '�']:
    print('  %-30r %d' % (s, count(s)))

print('\n== new lab boxes')
for code, title in [('597060lab', 'Condensed and skeletal formulas'), ('597155zw', 'Build the zwitterion'),
                    ('597176lab', 'Base pairs and antiparallel strands')]:
    print('  %-10s title on pp %s | short link on pp %s' % (code, where('Hands-on Lab: ' + title), where('textbook/t/' + code)))

print('\n== rewrites')
bd = json.load(open(sys.argv[2] if len(sys.argv) > 2 else 'tools/batchBD_2026-12-03.json', encoding='utf-8'))['edits']
plain = lambda h: norm(html.unescape(re.sub(r'<[^>]+>', ' ', h))).replace(' .', '.').replace(' ,', ',')
ok = bad = 0
for p, es in bd.items():
    for e in es:
        if not e['note'].startswith(('A ', 'F ')):
            continue
        o, n = plain(e['old']), plain(e['new'])
        ow, nw = o.split(), n.split()
        oset = {' '.join(ow[i:i + 5]) for i in range(len(ow) - 4)}
        nset = {' '.join(nw[i:i + 5]) for i in range(len(nw) - 4)}
        new_only = [' '.join(nw[i:i + 5]) for i in range(len(nw) - 4) if ' '.join(nw[i:i + 5]) not in oset and '\\(' not in ' '.join(nw[i:i + 5])]
        old_only = [' '.join(ow[i:i + 5]) for i in range(len(ow) - 4) if ' '.join(ow[i:i + 5]) not in nset and '\\(' not in ' '.join(ow[i:i + 5])]
        hit_new = sum(1 for s in new_only if s in full)
        hit_old = sum(1 for s in old_only if s in full)
        good = new_only and hit_new >= max(1, len(new_only) // 2) and hit_old <= len(old_only) // 10
        ok += bool(good)
        bad += not good
        if not good:
            print('  CHECK %s %s: new phrases found %d/%d, old phrases found %d/%d' % (p, e['note'], hit_new, len(new_only), hit_old, len(old_only)))
print('  rewrites printing as new text: %d of %d' % (ok, ok + bad))
