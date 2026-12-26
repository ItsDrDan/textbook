"""Helpers for batch 4 (the smaller items). Every open audit item must end with exactly one outcome: drafted, already settled, or held with a reason."""
import sys, re, json, html
sys.argv = [sys.argv[0], '']
import lib, open_items
from lib import src, REG, ROOT, D
from open_items import F, V, R, DONE3
lib.BATCH[0] = 4
OPEN = {r['ID']: r for r in R}; OUT = {}
PID = {t.split(':')[0]: p for p, t in REG.items()}
NAMED = {'–': '&ndash;', '→': '&rarr;', '°': '&deg;', '′': '&prime;', '’': '&rsquo;', '“': '&ldquo;', '”': '&rdquo;', 'α': '&alpha;', 'β': '&beta;', 'Δ': '&Delta;', '−': '&minus;', 'ω': '&omega;', '×': '&times;', '≈': '&asymp;'}
def ent(s): return ''.join(c if ord(c) < 128 else NAMED.get(c, f'&#{ord(c)};') for c in s)
def mark(ids, state, note=''):
    for i in re.split(r'[,\s]+', ids.strip()):
        assert i in OPEN, i; assert i not in OUT or (state == 'drafted' and OUT[i][0] == 'drafted'), (i, OUT.get(i)); OUT[i] = (state, note)
def done(ids, note): mark(ids, 'already settled', note)
def hold(ids, note): mark(ids, 'held', note)
def ed(p, ids, old, new, why, n=1, kind='text', teach=False, extra=''):
    """extra = a label for edits that belong to no logged item."""
    if ids: mark(ids, 'drafted')
    lib.ed(p, ids or extra, ent(old), ent(new), why, n=n, kind=kind, teach=teach)
def fx(i, why, sub=(), old=None, new=None, page=None, n=1, kind='text', teach=False, also=''):
    """Use the stored edit of a logged item. sub = replacements inside the new text."""
    x, v = F[i], V.get(i, {}); o = old or (v.get('new') and v.get('old')) or x['old']; w = new or v.get('new') or x['new']
    for a, b in sub: assert a in w, (i, a); w = w.replace(a, b)
    p = str(page or x['page']); mark(i + (', ' + also if also else ''), 'drafted'); lib.ed(p, i + (', ' + also if also else ''), o, ent(w), why, n=n, kind=kind, teach=teach)
    core = re.sub(r'^(</?\w+>)+|(</?\w+>)+$', '', o)
    if len(core) > 25 and core in src(p) and core not in w: print('  still on page:', p, i, core[:80])
LIST = '<ol style="list-style-type: lower-alpha;">'; HIDE = ''
def ol(L): return LIST + ''.join(f'<li>{x}</li>' for x in L) + '</ol>'
KEYP = '<div class="answer-key-item"><p style="page-break-after:avoid;break-after:avoid"><strong>'
def practice(sec, ids, stem, qs, ans, why='New printed practice with a hidden answer.', at='<p style="font-size:0.9em;color:#555;">', title=None):
    p = PID[sec]; ti = title or f'Practice {sec}'; assert ti + '<' not in src(p), sec
    a = ent(ol(ans) if isinstance(ans, list) else ans); q = ent(ol(qs)) if qs else ''
    box = f'<div class="box-exercise">\n<p class="boxtitle">{ti}</p>\n<p>{ent(stem)}</p>{q}\n<div class="hideprint answer-inline dd-noprint"><details class="hideprint"><summary>Answer</summary><div>{a}</div></details></div>\n</div>\n'
    s = src(p); i = s.rindex(at); tail = s[i:i + 160]; mark(ids, 'drafted'); lib.ed(p, ids, tail, box + tail, why, kind='row', teach=True)
    item = f'{KEYP}{ti}</strong></p><div>{a}</div></div>\n'; s = src(p); k = s.find('<div class="showprint answer-key">'); assert k > 0, sec
    m = re.compile(r'</div></div>\s*</div></div>').search(s, k); old = s[m.start() - 80:m.end()]; lib.ed(p, ids, old, old[:-len('</div></div>')] + item + '</div></div>', 'Print answer key.', kind='link')
def problem(ch, num, ids, q, a, why, teach=True, extra=''):
    """New problem after the last numbered one of a Practice Problems page, on screen and in the print key."""
    p = {3: '597087', 4: '597101', 5: '597108', 7: '597133', 11: '597174', 12: '597185', 13: '597199'}[ch]; s = src(p); prev = f'Problem {ch}.{num - 1}'; assert f'Problem {ch}.{num}<' not in s
    q, a = ent(q), ent(a); i = s.index(f'<p class="boxtitle">{prev}</p>'); j = s.index('</details></div>\n</div>', i); old = s[j - 90:j + len('</details></div>\n</div>')]
    if ids: mark(ids, 'drafted')
    lib.ed(p, ids or extra, old, old + f'\n\n<div class="box-exercise">\n<p class="boxtitle">Problem {ch}.{num}</p>\n' + (q if q.startswith('<') else f'<p>{q}</p>') + f'\n<div class="hideprint answer-inline"><details class="hideprint"><summary>Answer</summary><div>{a}</div></details></div>\n</div>', why, kind='row', teach=teach)
    s = src(p); i = s.index(f'{KEYP}{prev}</strong>'); j = s.index('\n', s.index('</div></div>', i)); old = s[max(i, j - 160):j]
    lib.ed(p, ids or extra, old, old + f'\n{KEYP}Problem {ch}.{num}</strong></p><div>{a}</div></div>', 'Print answer key.', kind='link')
def addobj(p, ids, after, new, why='Names what the page teaches and tests.'):
    old = f'<li>{ent(after)}</li>'; mark(ids, 'drafted'); lib.ed(p, ids, old, old + ''.join(f'\n<li>{ent(x)}</li>' for x in ([new] if isinstance(new, str) else new)), why, kind='objectives', teach=True)
