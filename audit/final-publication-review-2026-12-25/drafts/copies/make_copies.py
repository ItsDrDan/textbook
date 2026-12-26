"""Make patched scratch copies of Final Boss and the four games. python3 make_copies.py <empty folder>. The real repos are only read."""
import sys, os, subprocess, json, re, difflib
from games import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
run = lambda *a, **k: subprocess.run(a, check=True, capture_output=True, text=True, **k).stdout
for r in ['finalexam', *GM]:
    if not os.path.isdir(f'{OUT}/{r}'): run('git', 'clone', '-q', '--no-hardlinks', G + r, f'{OUT}/{r}')
    run('git', '-C', f'{OUT}/{r}', 'checkout', '-q', '--', '.')
NEWJS = open(W + '/js/fbx.js').read(); OLDJS = run('git', '-C', W, 'show', 'fece02b:js/fbx.js')
def one(t, a, b, n=1): assert t.count(a) == n, (t.count(a), a[:120]); return t.replace(a, b)
# ---- the four games: book drawing code, each game's own practice screen ----
FBXCUT = '/* ---------- '
def drawing(t): i = t.index('const optHTML='); return t[:i]
for r in GM:
    p = f'{OUT}/{r}/index.html'; h = open(p).read()
    data = json.dumps(GOUT[r], ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    h = re.sub(r'(id="fbxItems">)(.*?)(</script>)', lambda m: m.group(1) + data + m.group(3), h, count=1, flags=re.S)
    m = re.search(r'(<script id="fbx-module">)(.*?)(</script>)', h, re.S); g = m.group(2)
    gm, nm = g.index('function fbxMount'), NEWJS.index('function fbxMount')
    head = NEWJS[:nm]; cut = head.index('/* OpenStax-style molar-mass sums'); tail = head.index('function fbxW(w)'); tail = head.index('\n', tail) + 1
    head = head[:cut] + head[tail:]
    head = head.replace(head[:head.index('\n')], g[:g.index('\n')], 1)
    ui = g[gm:]
    ui = one(ui, """E('opts').innerHTML=S.order.map((k,i)=>`<button type="button" class="fbx-opt" data-k="${k}" aria-pressed="false"><span""",
             """E('opts').innerHTML=S.order.map((k,i)=>{const al=optLabel(q,k,'ABCD'[i]);return `<button type="button" class="fbx-opt" data-k="${k}" aria-pressed="false"${al?` aria-label="${esc(al)}"`:''}><span""")
    ui = one(ui, "${optHTML(q,k)}</span></button>`).join('')", "${optHTML(q,k)}</span></button>`}).join('')")
    ui = one(ui, 'qHTML,optHTML,molSVG,', 'qHTML,optHTML,optLabel,optLabels,molDesc,stemDesc,molWalk,molWhere,molSVG,')
    h = h[:m.start(2)] + head + ui + h[m.end(2):]; open(p, 'w').write(h)
cp = f'{OUT}/carbohydrates/tools/check-mathfmt.js'; c = open(cp).read(); assert c.count('342\\.3 g mol⁻¹<') == 1
open(cp, 'w').write(c.replace('342\\.3 g mol⁻¹<', '342\\.3 g\\/mol<').replace('342.3 g mol⁻¹', '342.3 g/mol'))
# ---- Final Boss: question fixes through its own tool, and the shared label code ----
FD = f'{OUT}/finalexam'; fx = []
raw = lambda v: json.dumps(v, ensure_ascii=False, separators=(',', ':'))
BT = open(FD + '/data/bank-3B.json').read(); dec = json.JSONDecoder(); spans = []; k = BT.index('[') + 1
while True:
    while k < len(BT) and BT[k] in ' \n\r\t,': k += 1
    if BT[k] == ']': break
    _, e = dec.raw_decode(BT, k); spans.append((k, e)); k = e
assert len(spans) == len(FB)
def stored(n, f):                                   # the exact stored text of one top-level field
    s = BT[slice(*spans[n])]; i = 1; 
    while s[i] != '}':
        key, i = dec.raw_decode(s, i); i += 1; st = i; _, i = dec.raw_decode(s, i)
        if key == f: return '"%s":%s' % (f, s[st:i])
        if s[i] == ',': i += 1
for x in fixes:
    why = 'Matches the corrected CHEM 3B book (audit 2026-12-25)' if x['why'] == 'book' else x['why']; n = int(x['id'][3:])
    if x['field'] in ('s', 'cs', 'f'):
        o = stored(n, x['field']); nw = '"%s":%s' % (x['field'], raw(x['new']))
        if o is None: o = stored(n, 'k') or stored(n, 't'); nw = o + ',' + nw
        assert o; fx.append(dict(id=x['id'], field='raw', old=o, new=nw, why=why))
    else: fx.append(dict(id=x['id'], field=x['field'], old=x['old'], new=x['new'], why=why))
o = stored(1161, 'src'); assert 'hybridization of each carbon' in FB[1161]['q'] and o
fx.append(dict(id='3B-1161', field='raw', old=o, new=o + ',"off":1', why='Retired: CHEM 3B does not teach hybridization (Dr. Dan, 2026-12-26). The question keeps its place so no id moves.'))
json.dump(fx, open('finalboss_fixes.json', 'w'), indent=1, ensure_ascii=False)
O, N = OLDJS.splitlines(), NEWJS.splitlines(); hp = FD + '/index.html'; h = open(hp).read(); L = h.splitlines()
done = skipped = 0
for t, a, b, c, d in difflib.SequenceMatcher(None, O, N, autojunk=False).get_opcodes():
    if t == 'equal': continue
    old, new = O[a:b], N[c:d]
    if t == 'insert': old = O[a - 1:a]; new = old + new       # hang the new lines on the line before
    idx = [i for i in range(len(L)) if L[i:i + len(old)] == old]
    if len(idx) != 1: skipped += 1; continue
    L[idx[0]:idx[0] + len(old)] = new; done += 1
h = '\n'.join(L) + ('\n' if h.endswith('\n') else '')
blk = re.sub(r'\besc\(', 'attrEsc(', NEWJS[NEWJS.index("/* figure data in words"):NEWJS.index('/* STEM-A11Y-END */')])
h = one(h, 'function structBlock(sp)', blk + 'function structBlock(sp)')
h = one(h, 'role="img" aria-label="graph">', 'role="img" aria-label="${plotDesc(f)}">')
h = one(h, 'viewBox="-50 0 ${W+100} ${H}" width="${W+100}" height="${H}" role="img" aria-label="metabolic cycle">', 'viewBox="${-Math.ceil(ext)} 0 ${W+2*Math.ceil(ext)} ${H}" width="${W+2*Math.ceil(ext)}" height="${H}" role="img" aria-label="${cycleDesc(f)}">')
h = one(h, 'role="img" aria-label="metabolic pathway">', 'role="img" aria-label="${pathDesc(f)}">')
enz = re.findall(r'aria-label="enzyme diagram"', h); h = h.replace('aria-label="enzyme diagram"', 'aria-label="${enzymeDesc(p,tg)}"')
open(hp, 'w').write(h); print('Final Boss code: lines ported', done, 'left alone', skipped, 'enzyme labels', len(enz)); print('fixes', len(fx), 'games ok')
