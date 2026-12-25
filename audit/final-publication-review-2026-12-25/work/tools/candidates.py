#!/usr/bin/env python3
"""Turn merged reviewer findings into edit candidates and check every anchor.

For each finding that carries old/new strings, count how often `old` occurs in
its target (a page snapshot in pages/live, or one field of one bank question).
Only a count of exactly 1 is a usable anchor. Writes merged/candidates.json.
"""
import subprocess
import json, os, re, sys, collections

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.abspath(os.path.join(W, '..', '..', '..'))
PAIRS = [('old', 'new'), ('old_printkey', 'new_printkey'), ('old2', 'new2'), ('old_2', 'new_2'),
         ('old_print', 'new_print'), ('old_printkey_2', 'new_printkey_2')]


def load_bank():
    bank = {}
    for fn in sorted(os.listdir(os.path.join(ROOT, 'bank'))):
        if not fn.endswith('.json'):
            continue
        d = json.loads(subprocess.run(['git', '-C', ROOT, 'show', f'fece02b:bank/{fn}'], check=True, capture_output=True).stdout.decode('utf-8'))
        items = d if isinstance(d, list) else d.get('q') or d.get('items') or list(d.values())
        for q in items:
            if isinstance(q, dict) and q.get('id'):
                bank[q['id']] = (fn, q)
    return bank


def field_value(q, field):
    m = re.fullmatch(r'(\w+)\[(\d+)\]', field)
    try:
        if m:
            return q[m.group(1)][int(m.group(2))]
        return q[field]
    except (KeyError, IndexError, TypeError):
        return None


def main():
    F = json.load(open(os.path.join(W, 'merged', 'findings_all.json'), encoding='utf-8'))
    bank = load_bank()
    pages = {}
    out = []
    stat = collections.Counter()
    for f in F:
        pairs = [(f.get(a) or '', f.get(b) or '') for a, b in PAIRS if (f.get(a) or '')]
        c = {'id': f['id'], 'severity': f['severity'], 'category': f['category'], 'author_call': bool(f.get('author_call')),
             'confidence': f.get('confidence'), 'edits': [], 'status': ''}
        if f.get('item'):
            c['kind'] = 'bank'; c['item'] = f['item']; c['field'] = f.get('field')
            if not pairs:
                c['status'] = 'no-edit'
            elif f['item'] not in bank:
                c['status'] = 'item-missing'
            else:
                fn, q = bank[f['item']]
                for old, new in pairs:
                    hit = [k for k in ([f.get('field')] if f.get('field') and field_value(q, f['field']) is not None else [])
                           if isinstance(field_value(q, k), str) and field_value(q, k).count(old) == 1]
                    if not hit:  # search every string field
                        for k, v in q.items():
                            if isinstance(v, str) and v.count(old) == 1:
                                hit.append(k)
                            elif isinstance(v, list):
                                for i, x in enumerate(v):
                                    if isinstance(x, str) and x.count(old) == 1:
                                        hit.append(f'{k}[{i}]')
                    c['edits'].append({'file': 'bank/' + fn, 'item': f['item'], 'field': hit[0] if len(hit) == 1 else None,
                                       'old': old, 'new': new, 'count': len(hit)})
                c['status'] = 'ok' if all(e['count'] == 1 for e in c['edits']) else 'bad-anchor'
        else:
            c['kind'] = 'page'; c['page'] = str(f.get('page'))
            if not pairs:
                c['status'] = 'no-edit'
            else:
                p = c['page']
                if p not in pages:
                    fp = os.path.join(ROOT, 'pages', 'live', p + '.html')
                    pages[p] = open(fp, encoding='utf-8', newline='').read() if os.path.exists(fp) else None
                if pages[p] is None:
                    c['status'] = 'page-missing'
                else:
                    for old, new in pairs:
                        c['edits'].append({'file': f'pages/live/{p}.html', 'old': old, 'new': new, 'count': pages[p].count(old)})
                    c['status'] = 'ok' if all(e['count'] == 1 for e in c['edits']) else 'bad-anchor'
        stat[(c['kind'], c['status'])] += 1
        out.append(c)
    json.dump(out, open(os.path.join(W, 'merged', 'candidates.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    for k, v in sorted(stat.items()):
        print(k, v)
    if '-v' in sys.argv:
        for c in out:
            if c['status'] in ('bad-anchor', 'page-missing', 'item-missing'):
                print(c['id'], c['status'], [e['count'] for e in c['edits']])


if __name__ == '__main__':
    main()
