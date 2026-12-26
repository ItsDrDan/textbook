"""Structure check of the draft pages against pages/live. Usage: python3 check.py"""
import re, os, glob, collections
from html.parser import HTMLParser
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(D + '/../../..')
VOID = set('br img hr input wbr col source meta link area base embed param track'.split())


class P(HTMLParser):
    def __init__(s, t):
        super().__init__(convert_charrefs=False)
        s.st, s.bad, s.ids, s.href, s.src, s.fr, s.noalt, s.nest = [], [], [], [], [], [], 0, []
        s.feed(t)

    def handle_starttag(s, t, a):
        a = dict(a)
        if a.get('id'): s.ids.append(a['id'])
        if t == 'a': s.href.append(a.get('href'))
        if t == 'img': s.src.append(a.get('src')); s.noalt += 'alt' not in a
        if t == 'iframe': s.fr.append(a.get('src'))
        if t in ('p', 'ul', 'ol', 'table', 'div', 'figure', 'h2', 'h3', 'h4') and 'p' in s.st: s.nest.append((t, s.getpos()))
        if t not in VOID: s.st.append(t)

    def handle_startendtag(s, t, a):
        s.handle_starttag(t, a)
        if t not in VOID: s.st.pop()

    def handle_endtag(s, t):
        if t in VOID: return
        if s.st and s.st[-1] == t: s.st.pop()
        else: s.bad.append((t, s.getpos(), s.st[-3:]))


hard = 0
for f in sorted(glob.glob(D + '/pages/*.html')):
    i = os.path.basename(f)[:-5]
    a = P(open(f'{ROOT}/pages/live/{i}.html').read()); tb = open(f).read(); b = P(tb); R = []
    if len(b.bad) > len(a.bad) or b.st != a.st: R.append(('TAGS', b.bad[:3], b.st))
    if b.noalt: R.append(('NOALT', b.noalt))
    if len(b.nest) > len(a.nest): R.append(('BLOCK IN P', b.nest[-2:]))
    lost = set(a.ids) - set(b.ids)
    dup = [k for k, n in collections.Counter(b.ids).items() if n > collections.Counter(a.ids)[k] and n > 1]
    if lost or dup: R.append(('IDS', lost, dup))
    if a.fr != b.fr: R.append(('frames', [x for x in b.fr if x not in a.fr], [x for x in a.fr if x not in b.fr]))
    for o, c in (('\\(', '\\)'), ('\\[', '\\]')):
        if tb.count(o) != tb.count(c): R.append(('MATH', o))
    for s in b.src + [h for h in b.href if h]:
        m = re.match(r'https://itsdrdan\.github\.io/textbook/([^?#]*)', s or '')
        if m and m[1] and not m[1].startswith('t/') and not os.path.exists(f'{ROOT}/{m[1]}'): R.append(('MISSING FILE', m[1]))
    if re.search(r'alt="[^"]*[^\x00-\x7f][^"]*"', ''.join(re.findall(r'<img[^>]*batchG[VW][^>]*>', tb))): R.append(('ALT SYMBOL',))
    hard += sum(r[0].isupper() for r in R)
    if R: print(i, R)
print('pages', len(glob.glob(D + '/pages/*.html')), 'hard problems', hard)
