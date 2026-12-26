"""Heading test, Chapter 1 only: box titles become headings for screen readers. Run after every other edit."""
from b4 import *
from html.parser import HTMLParser
CH1 = ['597039', '597054', '597055', '597056', '597057', '597058', '597059', '597060', '597061', '597062', '597063', '597232']
class N(HTMLParser):
    def __init__(s, t):
        super().__init__(convert_charrefs=False); s.st = []; s.lv = []; s.feed(t)
    def handle_starttag(s, t, a):
        if t in lib_void: return
        if re.match(r'h[1-6]$', t) and s.st: s.st[-1][1] = int(t[1])  # this heading names the block it sits in
        if dict(a).get('class') == 'boxtitle' and t == 'p': s.lv.append(1 + max([1] + [x[1] for x in s.st if x[1]]))
        s.st.append([t, 0])
    def handle_startendtag(s, t, a): pass
    def handle_endtag(s, t):
        for i in range(len(s.st) - 1, -1, -1):
            if s.st[i][0] == t: del s.st[i:]; break
lib_void = set('br img hr input wbr col source meta link area base embed param track'.split())
def run():
    tot = 0; seen = {}
    for p in CH1:
        s = src(p); lv = iter(N(s).lv); out = re.sub(r'<p class="boxtitle"', lambda m: f'<p class="boxtitle" role="heading" aria-level="{min(6, next(lv))}"', s)
        n = out.count('role="heading"'); assert n == s.count('<p class="boxtitle"') and next(lv, None) is None, p
        lib.SRC[p] = out; tot += n
        for k in re.findall(r'aria-level="(\d)"', out): seen[k] = seen.get(k, 0) + 1
    lib.EDITS.append(dict(batch=4, page='597057', id='ch01-a-F002', title=f'Chapter 1 heading test ({len(CH1)} pages, {tot} box titles)', old='<p class="boxtitle">Professor Tip</p>', new='<p class="boxtitle">Professor Tip</p>', count=1, why='A screen reader user can now jump from box to box (Professor Tip, Example 1, Try It). Nothing looks different. If the site keeps the new code and it works for you, the other 14 chapters can follow.', kind='row', teach=False))
    mark('ch01-a-F002', 'drafted'); print('headings', tot, seen)
