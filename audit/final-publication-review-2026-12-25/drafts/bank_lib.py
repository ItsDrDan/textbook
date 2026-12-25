"""Draft bank edits: reads bank/*.json, writes changed files to drafts/bank/ and a before/after list per batch."""
import json, os, copy
from lib import ROOT, D
FILES = {}; WHERE = {}; LOG = []
for f in sorted(os.listdir(ROOT + '/bank')):
    if f.endswith('.json'):
        raw = open(f'{ROOT}/bank/{f}', encoding='utf-8').read(); j = json.loads(raw)
        items = j if isinstance(j, list) else j.get('items') or j.get('questions') or []
        FILES[f] = [raw, j, None]
        for q in items:
            if isinstance(q, dict) and 'id' in q: WHERE[q['id']] = (f, q)
def fmt(f):
    raw, j, _ = FILES[f]
    for kw in (dict(separators=(',', ':')), dict(), dict(separators=(', ', ': '))):
        for nl in ('', '\n'):
            for ea in (False, True):
                if json.dumps(j, ensure_ascii=ea, **kw) + nl == raw: return dict(ensure_ascii=ea, **kw), nl
    return None
FMT = {f: fmt(f) for f in FILES}
def bk(batch, qid, why, **ch):
    f, q = WHERE[qid]; assert FMT[f], 'format ' + f; old = copy.deepcopy(q)
    for k, v in ch.items(): q[k] = v(q[k]) if callable(v) else v
    assert old != q, qid; LOG.append(dict(batch=batch, id=qid, file=f, why=why, old=old, new=copy.deepcopy(q))); FILES[f][2] = 1
def finish_bank(n):
    os.makedirs(D + '/bank', exist_ok=True)
    for f, (raw, j, ch) in FILES.items():
        if ch: kw, nl = FMT[f]; open(f'{D}/bank/{f}', 'w', encoding='utf-8').write(json.dumps(j, **kw) + nl)
    json.dump([l for l in LOG if l['batch'] == n], open(f'{D}/batch{n}_bank.json', 'w'), indent=1, ensure_ascii=False); print(f'bank batch {n}:', sum(l['batch'] == n for l in LOG), 'questions')
