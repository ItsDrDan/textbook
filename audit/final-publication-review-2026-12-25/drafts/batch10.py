"""Batch 10 (draft, not live): box titles in Chapters 2-15 and the front and back matter become headings for screen readers, as in Chapter 1 (batch 4, b4_heads.py). Code only: no words change."""
import json, re, os, glob, collections, lib
from html.parser import HTMLParser
from lib import src, D, LIVE, REG
VOID = set('br img hr input wbr col source meta link area base embed param track'.split())
class N(HTMLParser):
    """Level of each box title: one below the heading that names the block it sits in (same rule as Chapter 1)."""
    def __init__(s, t):
        super().__init__(convert_charrefs=False); s.st = []; s.lv = []; s.feed(t)
    def handle_starttag(s, t, a):
        if t in VOID: return
        a = dict(a)
        if re.match(r'h[1-6]$', t) and s.st: s.st[-1][1] = int(t[1])
        if a.get('class') == 'boxtitle' and t == 'p': s.lv.append(1 + max([1] + [x[1] for x in s.st if x[1]]))
        s.st.append([t, 0])
    def handle_startendtag(s, t, a): pass
    def handle_endtag(s, t):
        for i in range(len(s.st) - 1, -1, -1):
            if s.st[i][0] == t: del s.st[i:]; break
TAG = '<p class="boxtitle"'
def run():
    out, lev, titles = {}, collections.Counter(), collections.Counter()
    for f in sorted(glob.glob(LIVE + '*.html')):
        p = os.path.basename(f)[:-5]; s = src(p)
        if TAG not in s or TAG + ' role="heading"' in s: continue
        lv = N(s).lv; assert len(lv) == s.count(TAG), p; it = iter(lv)
        new = re.sub(re.escape(TAG), lambda m: f'{TAG} role="heading" aria-level="{min(6, next(it))}"', s)
        assert re.sub(r' role="heading" aria-level="\d"', '', new) == re.sub(r' role="heading" aria-level="\d"', '', s), p
        lib.SRC[p] = new; out[p] = len(lv); lev.update(lv)
        titles.update(re.sub(r'[\d.]+', '#', re.sub('<[^>]+>', '', t)).split(':')[0].strip()[:28] for t in re.findall(re.escape(TAG) + r'[^>]*>(.*?)</p>', s, re.S))
    return out, lev, titles
if __name__ == '__main__':
    out, lev, titles = run()
    os.makedirs(D + '/pages', exist_ok=True)
    for p in out: open(f'{D}/pages/{p}.html', 'w', encoding='utf-8').write(lib.SRC[p])
    json.dump({'pages': out, 'levels': dict(lev)}, open(D + '/batch10_pages.json', 'w'), indent=1)
    print(len(out), 'pages', sum(out.values()), 'titles', dict(lev)); print(titles.most_common(30))
