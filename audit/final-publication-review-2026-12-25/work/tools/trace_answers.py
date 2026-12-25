#!/usr/bin/env python3
"""For every assessment item not rated fully correct, find the finding that covers it and report its outcome.
Writes merged/answer_trace.json. Prints the ones that are not fixed in the batch."""
import json, os, re, collections
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = json.load(open(f'{W}/merged/assessment_all.json')); D = json.load(open(f'{W}/merged/decisions.json'))
stop = set('the and that this with from only not for are its answer key right correct finding see than does which have page book because one two part'.split())
tok = lambda s: {w for w in re.findall(r'[a-z0-9.+-]{3,}', (s or '').lower())} - stop
by = collections.defaultdict(list)
for d in D:
    by[d['id'].rsplit('-F', 1)[0]].append(d)
out = []
for a in A:
    if a.get('verdict') not in ('incorrect', 'partly correct', 'ambiguous', 'no key'):
        continue
    t = tok((a.get('item') or '') + ' ' + (a.get('note') or '') + ' ' + str(a.get('fix_needed') or ''))
    pid = str(a.get('page') or '')[:6]; bid = re.search(r'fb-3B-\d+', a.get('item') or a.get('id') or '')
    best = []
    for d in by[a['packet']]:
        if bid:
            if d['item'] != bid.group(0):
                continue
        elif pid and (d['page'] or '')[:6] != pid:
            continue
        u = tok((d['where'] or '') + ' ' + (d['issue'] or ''))
        best.append((len(t & u) / (len(u) ** .5 + 1), d))
    best.sort(key=lambda x: -x[0])
    top = [d for s, d in best[:3] if s > 0.35]
    fixed = [d['id'] for d in top if d['result'].startswith(('applied', 'already'))]
    out.append({'packet': a['packet'], 'page': pid or None, 'item': a.get('item') or a.get('id'), 'verdict': a['verdict'], 'note': a.get('note'),
                'fixed_by': fixed, 'related': [{'id': d['id'], 'final': d['final'], 'severity': d['severity'], 'issue': d['issue'][:160]} for d in top]})
json.dump(out, open(f'{W}/merged/answer_trace.json', 'w'), indent=1, ensure_ascii=False)
nf = [o for o in out if not o['fixed_by']]
print('not fully correct:', len(out), '| fix in batch:', len(out) - len(nf), '| no fix:', len(nf))
for o in nf:
    print(f"[{o['verdict'][:6]}] {o['packet']} {o['page']} {str(o['item'])[:55]} | {(o['note'] or '')[:170]}")
    print('      ', '; '.join(f"{r['id']} {r['final'][:8]}: {r['issue'][:75]}" for r in o['related']))
