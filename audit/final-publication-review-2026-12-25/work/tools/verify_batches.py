#!/usr/bin/env python3
"""Build second-check batches (verify_in/<batch>.json) from merged findings + candidates.

A batch holds: every finding with usable edits, plus every Moderate/Major/Critical finding
without edits (validity check only). Minor findings without edits are not second-checked.
Usage: verify_batches.py <packet-prefix> [<packet-prefix> ...]   e.g. ch03 front back bank-amines
"""
import json, os, sys, re

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.abspath(os.path.join(W, '..', '..', '..'))
MAX = 70


def ctx(text, old, n=300):
    i = text.find(old)
    if i < 0:
        return ''
    return text[max(0, i - n):i] + '⟦' + old + '⟧' + text[i + len(old):i + len(old) + n]


def main():
    F = {f['id']: f for f in json.load(open(os.path.join(W, 'merged', 'findings_all.json'), encoding='utf-8'))}
    C = json.load(open(os.path.join(W, 'merged', 'candidates.json'), encoding='utf-8'))
    os.makedirs(os.path.join(W, 'verify_in'), exist_ok=True)
    pages = {}
    made = []
    for prefix in sys.argv[1:]:
        rows = []
        for c in C:
            pk = c['id'].rsplit('-F', 1)[0]
            if not (pk == prefix or pk.startswith(prefix + '-')):
                continue
            f = F[c['id']]
            has_edit = c['status'] == 'ok'
            if not has_edit and f['severity'] == 'Minor' and c['status'] == 'no-edit':
                continue
            row = {k: f.get(k) for k in ('id', 'severity', 'category', 'page', 'section', 'where', 'item', 'field',
                                         'issue', 'evidence', 'fix', 'author_call', 'confidence', 'companion_of') if f.get(k) not in (None, '')}
            row['anchor_status'] = c['status']
            row['edits'] = []
            for e in c['edits']:
                e2 = dict(e)
                if c['kind'] == 'page' and e.get('count') == 1:
                    p = c['page']
                    if p not in pages:
                        pages[p] = open(os.path.join(ROOT, 'pages', 'live', p + '.html'), encoding='utf-8', newline='').read()
                    e2['context'] = ctx(pages[p], e['old'])
                e2.pop('count', None)
                row['edits'].append(e2)
            rows.append(row)
        # split big sets by packet, keeping a packet's findings together where possible
        rows.sort(key=lambda r: r['id'])
        chunks, cur = [], []
        for r in rows:
            if len(cur) >= MAX and (not cur or cur[-1]['id'].rsplit('-F', 1)[0] != r['id'].rsplit('-F', 1)[0] or len(cur) >= MAX + 25):
                chunks.append(cur); cur = []
            cur.append(r)
        if cur:
            chunks.append(cur)
        for i, ch in enumerate(chunks, 1):
            name = f'v-{prefix}-{i}'
            json.dump(ch, open(os.path.join(W, 'verify_in', name + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            made.append((name, len(ch), sum(1 for r in ch if r['edits'])))
    for m in made:
        print(*m)


if __name__ == '__main__':
    main()
