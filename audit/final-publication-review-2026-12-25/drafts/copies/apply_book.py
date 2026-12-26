"""Apply book_bank_fixes.json to bank/*.json, touching only the changed strings."""
import json, glob, re
from compare import W
E = lambda s: json.dumps(s, ensure_ascii=False)
fx = json.load(open('book_bank_fixes.json')); left = list(fx); dec = json.JSONDecoder()
def span(t, i):
    k = t.index('[') + 1
    while True:
        while t[k] in ' \n\r\t,': k += 1
        q, e = dec.raw_decode(t, k)
        if q['id'] == i: return k, e
        k = e
for p in sorted(glob.glob(W + '/bank/*.json')):
    t = open(p).read(); data = json.loads(t); mine = [x for x in fx if any(q['id'] == x['id'] for q in data)]
    for x in mine:
        a, e = span(t, x['id']); seg = t[a:e]
        f = x['field']; before = json.loads(seg)
        cur = before[f] if '[' not in f else before[f[0]][int(f[2])]; assert cur == x['old'], (x['id'], f)
        if f == 'f':
            o, n = 'g mol<sup>−1</sup>', 'g/mol'; k = seg.index('"f"'); assert seg[k:].count(o) == 1; new = seg[:k] + seg[k:].replace(o, n)
        else:
            assert seg.count(E(x['old'])) == 1, (x['id'], f, seg.count(E(x['old']))); new = seg.replace(E(x['old']), E(x['new']))
        after = json.loads(new); want = json.loads(seg)
        if '[' in f: want[f[0]][int(f[2])] = x['new']
        else: want[f] = x['new']
        assert after == want, (x['id'], f); t = t[:a] + new + t[e:]; left.remove(x)
    if mine: open(p, 'w').write(t); print(p.split('/')[-1], len(mine))
assert not left; print('applied', len(fx))
