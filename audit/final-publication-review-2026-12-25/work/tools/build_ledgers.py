#!/usr/bin/env python3
"""Write the three CSV ledgers of the audit from the merged data.

  ../MASTER_AUDIT_LOG.csv         every finding, with second check, lead ruling and final status
  ../ASSESSMENT_VERIFICATION.csv  every problem, example, exercise and bank question that was solved
  ../SOURCE_VERIFICATION.csv      every factual claim, figure credit and outside link that was checked
Run build_corrections.py first (it writes merged/decisions.json).
"""
import json, os, csv, re, collections

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.abspath(os.path.join(W, '..'))
reg = {r['id']: r for r in json.load(open(f'{W}/inventory/register.json'))}
F = {f['id']: f for f in json.load(open(f'{W}/merged/findings_all.json'))}
D = {d['id']: d for d in json.load(open(f'{W}/merged/decisions.json'))}
one = lambda s: re.sub(r'\s+', ' ', str(s or '')).strip()


def chapter_of(f):
    p = str(f.get('page') or '')
    if p in reg:
        return reg[p].get('chapter', '')
    pk = f.get('packet', '')
    m = re.match(r'(ch\d\d|front|back)', pk)
    return m.group(1) if m else ('question bank' if pk.startswith('bank') else 'whole book')


def status(d, f):
    r = d.get('result', '')
    if r.startswith('applied by hand'):
        return 'Fixed on the audit branch (waits for publish OK)'
    if r.startswith('covered by '):
        p = r[11:]; q = D.get(p)
        return f'Merged into {p}: ' + (status(q, F.get(p, {})) if q else '')
    if r == 'applied' or r.startswith('already applied'):
        return 'Fixed in the correction batch (waits for publish OK)'
    if r == 'author decision':
        return 'Open: author decision'
    if r == 'no change':
        return 'Closed: second check rejected it (no change)'
    if r.startswith('HELD'):
        return 'Open: ' + r[6:]
    if d.get('final', '').startswith('NOT SECOND-CHECKED'):
        return 'Recorded: Minor note, not second-checked, no change made'
    return r or 'Recorded'


CA = {c['id']: c for c in json.load(open(f'{W}/merged/candidates.json'))}
LV = json.load(open(f'{W}/lead_verdicts_explicit.json'))
txt = lambda t: one(re.sub(r'<[^>]+>', ' ', str(t or '')))


def vfile(fid):
    v = f'{W}/verify_out'
    if not hasattr(vfile, 'd'):
        vfile.d = {}
        for fn in os.listdir(v):
            j = json.load(open(f'{v}/{fn}'))
            for x in (j if isinstance(j, list) else j.get('verdicts') or j.get('results') or []):
                vfile.d[x.get('id')] = x
    return vfile.d.get(fid, {})


def actual(fid, d):
    if LV.get(fid, {}).get('manual') and d.get('result', '').startswith('applied'):
        return one(LV[fid]['manual'])
    if d.get('result') != 'applied':
        return ''
    ed = LV.get(fid, {}).get('edits') or vfile(fid).get('edits') or CA.get(fid, {}).get('edits') or []
    out = [f"{x.get('file') or x.get('path') or ''}: {txt(x.get('new', x.get('value')))[:420] or '(text removed)'}" for x in ed[:4]]
    return ' // '.join(out) + (f' // and {len(ed) - 4} more places' if len(ed) > 4 else '') or one(LV.get(fid, {}).get('note')) or 'see the matching files in corrections/'


SEV = {'Critical': 0, 'Major': 1, 'Moderate': 2, 'Minor': 3}
rows = []
for fid, f in F.items():
    d = D.get(fid, {})
    sev = d.get('severity_second_check') or f['severity']
    rows.append({
        'ID': fid, 'Severity': sev, 'Severity (first pass)': f['severity'], 'Category': f.get('category', ''),
        'Chapter': chapter_of(f), 'Page id': f.get('page') or '', 'Bank item': f.get('item') or '',
        'Section': one(f.get('section')), 'File': (f"pages/live/{f['page']}.html" if str(f.get('page') or '').isdigit() else f"bank item {f['item']}" if f.get('item') else 'repository or whole book'),
        'Location': one(f.get('where') or f.get('field')),
        'Issue': one(f.get('issue')), 'Evidence': one(f.get('evidence')), 'Proposed fix': one(f.get('fix')),
        'First-pass confidence': f.get('confidence') or '', 'First pass: author call': 'yes' if f.get('author_call') else '',
        'Second check': d.get('second_check') or 'not second-checked',
        'Second check: how it was confirmed': one(d.get('check')), 'Second check: reason': one(d.get('second_check_reason')),
        'Lead ruling': one(d.get('lead')), 'Lead note': one(d.get('lead_note')),
        'Actual correction': actual(fid, d),
        'Verification method': ('second reviewer read the source and worked it again; edit matched to the exact text; structure check after the edit' if d.get('result') == 'applied' and d.get('second_check') else 'lead read the source; repository check or rendered picture' if d.get('result', '').startswith('applied') else 'second reviewer read the source' if d.get('second_check') else 'lead ruling' if d.get('lead') else 'first pass only'),
        'Final status': status(d, f), 'Edits applied': d.get('edits_applied', 0),
        'Read-aloud needs re-recording': 'yes' if (d.get('audio') and d.get('result') == 'applied') else '',
    })
rows.sort(key=lambda r: (SEV.get(r['Severity'], 9), r['Chapter'], r['ID']))
with open(f'{A}/MASTER_AUDIT_LOG.csv', 'w', newline='', encoding='utf-8-sig') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

# ---------- assessment ----------
AS = json.load(open(f'{W}/merged/assessment_all.json'))
TR = {(t['packet'], t['item']): t for t in json.load(open(f'{W}/merged/answer_trace.json'))}


def after(a):
    if a.get('verdict') == 'correct':
        return 'no change needed'
    if a.get('verdict') == 'not checkable':
        return 'open task or live widget with no fixed key'
    t = TR.get((a['packet'], a.get('item') or a.get('id')))
    if t and t['fixed_by']:
        return 'fixed in the batch (' + ' '.join(t['fixed_by']) + ')'
    if 'fb-3B-0853' in str(a.get('item')):
        return 'fixed in the batch (bank-lipids-1-F001)'
    if t and t['related']:
        return 'not changed: ' + '; '.join(f"{x['id']} {D[x['id']].get('final','')}" for x in t['related'])
    return 'not changed: ' + ('open task, no key expected' if a.get('verdict') == 'no key' else 'see the note')
# link each assessment row to findings on the same page/item that mention its label
by_item = collections.defaultdict(list)
for fid, f in F.items():
    if f.get('item'):
        by_item[f['item']].append(fid)
arow = []
for a in AS:
    bank = a['packet'].startswith('bank-')
    item = one(a.get('item'))
    arow.append({
        'Chapter': (lambda m: str(int(m.group(1))) if m else 'back matter')(re.match(r'(?:ch)?(\d+)', str(reg.get(str(a.get('page')), {}).get('chapter') or a.get('section') or ''))),
        'Where': 'Try It question bank' if bank else (reg.get(str(a.get('page')), {}).get('title') or one(a.get('section'))),
        'Page id': '' if bank else a.get('page') or '', 'Section': one(a.get('section')), 'Item': item,
        'Type': one(a.get('type')), 'Topic': one(a.get('topic')), 'Thinking level': one(a.get('bloom')),
        'Reviewer answer (worked before reading the key)': one(a.get('my_answer')), 'Book answer': one(a.get('book_answer')),
        'Verdict': one(a.get('verdict')), 'Ambiguity': 'yes, see note' if a.get('verdict') == 'ambiguous' else 'none found' if a.get('verdict') == 'correct' else 'see note', 'Note': one(a.get('note')), 'Fix needed': one(a.get('fix_needed')), 'After this audit': after(a),
        'Findings on this item': ' '.join(by_item.get(item.split()[0] if bank and item else '', [])) if bank else '',
        'Review packet': a['packet'],
    })
with open(f'{A}/ASSESSMENT_VERIFICATION.csv', 'w', newline='', encoding='utf-8-sig') as fh:
    w = csv.DictWriter(fh, fieldnames=list(arow[0])); w.writeheader(); w.writerows(arow)

# ---------- sources ----------
CL = json.load(open(f'{W}/merged/claims_all.json'))
srow = []
for c in CL:
    srow.append({'Kind': one(c.get('kind')), 'Page id': c.get('page') or '', 'Section': one(c.get('section')),
                 'Claim, figure or credit': one(c.get('text')), 'Source given in the book': one(c.get('source_given')),
                 'Status': one(c.get('status')), 'Note': one(c.get('note')), 'Review packet': c.get('packet', '')})
lc = json.load(open(f'{W}/inventory/linkcheck.json'))
lc2 = json.load(open(f'{W}/inventory/linkcheck2.json'))
for url, v in sorted(lc.items()):
    code = str(v[0]) if isinstance(v, list) else str(v)
    final = v[1] if isinstance(v, list) and len(v) > 1 else ''
    note = ''
    if url in lc2:
        x = lc2[url]; code = f'{code}; opened in a browser: {x[0]}'; note = one(x[1]) if len(x) > 1 else ''
    ok = code.startswith(('200', 'yt:200')) or 'browser: 200' in code
    if code.startswith('yt:200'):
        note = 'YouTube reports the video exists and can be embedded; the video was not watched'
    srow.append({'Kind': 'outside link', 'Page id': '', 'Section': '', 'Claim, figure or credit': url,
                 'Source given in the book': final if final != url else '',
                 'Status': 'link opens' if ok else 'link not confirmed by machine (open by hand)', 'Note': (code + ' ' + note).strip(),
                 'Review packet': 'lead link check 2026-12-25'})
with open(f'{A}/SOURCE_VERIFICATION.csv', 'w', newline='', encoding='utf-8-sig') as fh:
    w = csv.DictWriter(fh, fieldnames=list(srow[0])); w.writeheader(); w.writerows(srow)

print('findings', len(rows), collections.Counter(r['Final status'].split(':')[0] for r in rows).most_common())
print('assessment rows', len(arow), collections.Counter(r['Verdict'].lower() for r in arow).most_common())
print('source rows', len(srow), collections.Counter(r['Status'] for r in srow).most_common())
