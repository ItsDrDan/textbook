"""Draft question fixes for the four games. Prints a summary; writes game_fixes.json. Changes no repo."""
from build import *
MESO = {B(i) for i in '0778 0779 0787 0790 0804 0805 0806 0807 0808 0809 0811 0812'.split()}
FORCE = {'functionalgroups': {'0063', '0227', '0228', '0396', '0402', '0599', '0777', '0782', '0810', '0813', '0917'}, 'organicreactions': {'0681', '0682', '0692', '0237', '0238', '0239', '0246', '0914', '0915', '0916', '0926'},
         'aminoacids': {'0147', '0192', '0445'}, 'carbohydrates': set()}
def bookitem(b, old):
    t = TARGET[b]; n = {k: v for k, v in old.items() if k in ('id', 't', 'g')}
    for k in ('q', 'c', 'h', 'w', 'k', 'd', 's', 'cs', 'f'):
        if t.get(k) is not None: n[k] = copy.deepcopy(t[k])
    n['t'] = t['t']; n['y'] = t['x'][1:]; return {k: n[k] for k in [*[k for k in old if k in n], *[k for k in n if k not in old]]}
gfix = []; GOUT = {}
def gget(q, f): return (q.get('y') or [None] * 3)[int(f[2]) - 1] if f[0] == 'x' else get(q, f)
for r in GM:
    raw = open(G + r + '/index.html').read(); j = json.loads(re.search(r'id="fbxItems">(.*?)</script>', raw, re.S).group(1)); out = []
    tops = {t[0] for t in j['topics']}
    for q in j['items']:
        b, i = q['id'], q['id'][-4:]
        if b in MESO: gfix.append(dict(game=r, id=b, kind='remove', old=q['q'], new=None)); continue
        n = copy.deepcopy(q); t = TARGET[b]; o = OLD[b]; whole = not q.get('y')
        if whole:
            n = bookitem(b, q); assert n.get('g') or n['t'] in tops, (r, i, n['t']); gfix.append(dict(game=r, id=b, kind='replace', old=q, new=n))
        else:
            for f in F:
                a, z, y = get(o, f), get(t, f), gget(q, f)
                if same(f, y, z): continue
                if same(f, a, z) and i not in FORCE[r]: continue
                gfix.append(dict(game=r, id=b, kind='text', field=f, old=y, new=z))
                if f[0] == 'x': n['y'][int(f[2]) - 1] = z
                elif z is None: n.pop(f, None)
                else: put(n, f, copy.deepcopy(z))
        out.append(n)
    j['items'] = out; GOUT[r] = j
if __name__ == '__main__':
    json.dump(gfix, open('game_fixes.json', 'w'), indent=1, ensure_ascii=False)
    for r in GM:
        g = [x for x in gfix if x['game'] == r]; print(r, len(GOUT[r]['items']), 'items;', Counter(x['kind'] for x in g), 'on', len({x['id'] for x in g if x['kind'] == 'text'}), 'ids')
        print('  replaced', [(x['id'][-4:], norm(x['new']['q'])[:70]) for x in g if x['kind'] == 'replace'])
        print('  sample', [(x['id'][-4:], x['field']) for x in g if x['kind'] == 'text'][:200])
    left = [(r, q['id'], m.group()) for r in GM for q in GOUT[r]['items'] for m in re.finditer(r'meso\b|sulfide \(thio|hydride ion|S form of|sigmoid|g mol|H<sub>2</sub>, Ni', json.dumps(q, ensure_ascii=False))]
    print('left', Counter((a, c) for a, b, c in left), left[:12])
