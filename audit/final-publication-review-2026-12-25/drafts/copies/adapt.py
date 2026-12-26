"""ADAPT change list: the bank at the last ADAPT sync (94844cf, 2026-12-11) against the corrected bank plus the drafted book fixes.
Only questions in the live course (1,109). Writes adapt_changes.json. Live ADAPT must be read before any save."""
from build import *
import subprocess
def bank(rev):
    out = {}
    for f in subprocess.run(['git', '-C', W, 'ls-tree', '--name-only', rev, 'bank/'], capture_output=True, text=True).stdout.split():
        if f.endswith('.json'):
            for q in json.loads(subprocess.run(['git', '-C', W, 'show', f'{rev}:{f}'], capture_output=True, text=True).stdout): out[q['id']] = q
    return out
S = bank('94844cf'); T = json.load(open(W + '/adapt/adapt_target_2026-11-12.json'))
CH = {i: int(k) for k, v in T['want'].items() for i in v}
for n in range(2238, 2316): CH[f'fb-3B-{n}'] = int(str(NEW[f'fb-3B-{n}'].get('sec', '0')).split('.')[0] or 0)
adapt = []; 
for b in sorted(CH, key=lambda b: (CH[b], b)):
    if b not in S or b not in TARGET: print('missing', b); continue
    for f in F:
        a, z = get(S[b], f), get(TARGET[b], f)
        if not same(f, a, z): adapt.append(dict(id=b, ch=CH[b], field=f, old=a, new=z, image=f in ('s', 'cs', 'f')))
if __name__ == '__main__':
    json.dump(adapt, open('adapt_changes.json', 'w'), indent=1, ensure_ascii=False)
    vis = [x for x in adapt if x['field'][0] != 'x']; new = [b for b in NEW if b not in S]
    print('live', len(CH), 'questions to update', len({x['id'] for x in vis}), 'fields', len(vis), 'new picture', sorted({x['id'][-4:] for x in vis if x['image']}), 'reasons', len(adapt) - len(vis), 'reason-only questions', len({x['id'] for x in adapt} - {x['id'] for x in vis}))
    print('by chapter', sorted(Counter(c for i, c in {(x['id'], x['ch']) for x in vis}).items())); print('written for the book since the sync, not in ADAPT:', len(new))
    json.dump(dict(new=new), open('adapt_new.json', 'w'))
    print('key wording changes', [(x['id'][-4:], norm(x['old']), norm(x['new'])) for x in vis if x['field'] == 'c[0]' and not re.search('mol', x['old'])][:20])
