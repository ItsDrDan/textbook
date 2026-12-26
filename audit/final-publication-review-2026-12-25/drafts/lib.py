"""Draft builder. Each batch file calls ed()/rx() to list edits. Nothing here writes to pages/live or bank/; drafts go to drafts/pages and drafts/bank.
Published 2026-12-25 as batch GV. pages/live now holds the new text, so these scripts only run again from commit 9709761."""
import re, json, html, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')); D = os.path.dirname(os.path.abspath(__file__)); LIVE = ROOT + '/pages/live/'
REG = {str(r['id']): r['title'] for r in json.load(open(D + '/../work/inventory/register.json'))}
SRC = {}; EDITS = []; BATCH = [0]
GV = 'https://itsdrdan.github.io/textbook/figures/batchGV/'
ALTS = json.load(open(ROOT + '/figures/batchGV/alts.json'))
def src(p):
    p = str(p)
    if p not in SRC: SRC[p] = open(LIVE + p + '.html', encoding='utf-8').read()
    return SRC[p]
def _put(p, old, new, n, fid, why, kind, teach):
    s = src(p); c = s.count(old); assert c == n, f'{p} {fid}: found {c}, expected {n}: {old[:90]!r}'
    assert old != new, (p, fid); SRC[str(p)] = s.replace(old, new)
    EDITS.append(dict(batch=BATCH[0], page=str(p), id=fid, title=REG.get(str(p), str(p)), old=old, new=new, count=n, why=why, kind=kind, teach=teach))
def ed(p, fid, old, new, why, n=1, kind='text', teach=False): _put(p, old, new, n, fid, why, kind, teach)
def rx(p, fid, pat, new, why, n=1, kind='text', teach=False):
    """Replace the one block matched by a regular expression (used where the old code is long)."""
    ms = set(re.findall('(?s)' + pat, src(p))); assert len(ms) == 1, f'{p} {fid}: {len(ms)} different matches for {pat[:80]}'
    _put(p, ms.pop(), new, n, fid, why, kind, teach)
def altx(a):
    """Symbols in alt text are written as HTML codes."""
    return ''.join(c if ord(c) < 128 else f'&#{ord(c)};' for c in html.escape(a, quote=True))
CSS = re.search(r'<style type="text/css">/\*<!\[CDATA\[\*/\.fig-scroll-hint.*?</style>', src('597130'), re.S)[0]
def img(name, w=None, h=None, base=GV, alt=None, style='max-width:100%;height:auto;', cls=''):
    a = alt or ALTS[name]
    if not w:
        t = open(ROOT + f'/figures/batchGV/{name}.svg').read(600); m = re.search(r' width="(\d+)" height="(\d+)"', t); w, h = int(m[1]), int(m[2])
    return f'<img{cls} alt="{altx(a)}" width="{w}"' + (f' height="{h}"' if h else '') + f' style="{style}" src="{base}{name}.svg" />'
def wide(name, cls, w=None, h=None, css=True):
    """Drawing wider than a phone: scrolls sideways inside its own box."""
    a = ALTS[name]; short = a[:60].rsplit(' ', 1)[0]
    return (CSS if css else '') + '<span class="fig-scroll-hint" style="display:none">Swipe sideways to see the whole figure.</span>' + f'<div class="fig-scroll" tabindex="0" role="region" aria-label="Scroll sideways: {altx(short)}&hellip;">' + img(name, w, h, cls=f' class="{cls}"') + '</div>'
def finish(n):
    os.makedirs(D + '/pages', exist_ok=True)
    pages = sorted({e['page'] for e in EDITS if e['page'] in SRC and SRC[e['page']] != open(LIVE + e['page'] + '.html', encoding='utf-8').read()})
    for p in pages: open(f'{D}/pages/{p}.html', 'w', encoding='utf-8').write(SRC[p])
    json.dump([e for e in EDITS if e['batch'] == n], open(f'{D}/batch{n}_edits.json', 'w'), indent=1, ensure_ascii=False)
    print(f'batch {n}:', sum(e['batch'] == n for e in EDITS), 'edits on', len({e['page'] for e in EDITS if e['batch'] == n}), 'pages')
