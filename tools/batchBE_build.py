"""Batch BE (2026-12-03): "Tell Dr. Dan" feedback link at the end of every chapter page.  DRAFT: nothing published.

Every page titled N.M (sections, Chapter Guides, Practice Problems; not Practice Games) gets one screen-only line:
  "Was something on this page confusing or wrong? Tell Dr. Dan (no name is sent)."
The link opens report.html?p=<page id> (GitHub Pages), which posts {type:"report", game:"textbook-3b"} to the shared
stats script: rows go to the "Question reports" tab, the same tab as the TEAS and MCAT report buttons.
The line sits before the print-only answer key when the page has one, otherwise before the page's trailing style
blocks and closing divs. It is never placed inside a box, details, or print-only block (checked below). It is hidden
in print the batch AL way (div.hideprint.dd-noprint + the per-page CDATA print rule, added where missing).

Built ON TOP OF batch BD: pages that BD changes start from BD's result, so publish BD first.
Also fills the SECTIONS map (page id -> current title) in report.html from pages/LIVE_SNAPSHOT.md.
Run: python3 tools/batchBE_build.py"""
import json, hashlib, os, re
from html.parser import HTMLParser

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

titles = {}
for line in open('pages/LIVE_SNAPSHOT.md', encoding='utf-8'):
    m = re.match(r'\| \[(\d+)\]\(live/\d+\.html\) \| (.*) \|$', line.strip())
    if m:
        titles[m.group(1)] = m.group(2)
targets = sorted((p for p, t in titles.items() if re.match(r'\d+\.\d+: ', t) and 'Practice Games' not in t),
                 key=lambda p: [int(x) for x in titles[p].split(':')[0].split('.')])

# start from batch BD's result where BD touches a page
bd = json.load(open('tools/batchBD_2026-12-03.json', encoding='utf-8'))['edits']
base = {}
for p in targets:
    t = open('pages/live/%s.html' % p, encoding='utf-8').read()
    for x in bd.get(p, []):
        assert t.count(x['old']) == x['count'], (p, x['note'])
        t = t.replace(x['old'], x['new'])
    base[p] = t

LINE = ('<div class="hideprint dd-noprint dd-report" style="margin:1.5em 0 0.5em;padding-top:8px;border-top:1px solid #d9deea;font-size:0.9em;">'
        '<p>Was something on this page confusing or wrong? <a style="text-decoration:underline" '
        'href="https://itsdrdan.github.io/textbook/report.html?p=%s" target="_blank" rel="noopener">Tell Dr. Dan</a> (no name is sent).</p></div>\n')
PRINT = ('<style type="text/css">/*<![CDATA[*/@media print { .mt-content-container div.hideprint.dd-noprint, div.hideprint.dd-noprint '
         '{ display: none !important; visibility: hidden !important; } }/*]]>*/</style>')
TAIL = re.compile(r'(?:\s*<style type="text/css">(?:(?!</style>).)*</style>|\s*</div>|\s*</section>)*\s*$', re.S)
BAD = re.compile(r'\b(box|showprint|answer|details|hideprint|valley|clinical|mt-responsive)', re.I)


class Open(HTMLParser):
    """Stack of open elements at the end of the fed text."""
    VOID = {'img', 'br', 'hr', 'input', 'meta', 'link', 'source', 'wbr', 'col', 'area', 'embed', 'track', 'param'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.st = []

    def handle_starttag(self, tag, a):
        if tag not in self.VOID:
            self.st.append((tag, dict(a).get('class') or ''))

    def handle_startendtag(self, tag, a):
        pass

    def handle_endtag(self, tag):
        for i in range(len(self.st) - 1, -1, -1):
            if self.st[i][0] == tag:
                del self.st[i:]
                break


E, after, problems = {}, {}, []
for p in targets:
    t = base[p]
    k = t.find('<div class="showprint answer-key"')
    if k < 0:
        k = TAIL.search(t).start()
    o = Open()
    o.feed(t[:k])
    bad = [c for tag, c in o.st if tag in ('details', 'section', 'figure', 'table', 'ul', 'ol', 'p') or BAD.search(c)]
    if bad:
        problems.append((p, titles[p], bad))
        continue
    # anchor: the 120 characters before the insertion point must be unique
    n = 120
    while t.count(t[max(0, k - n):k]) != 1:
        n += 80
        assert n < 4000, (p, 'anchor not unique')
    pre = t[max(0, k - n):k]
    new = t[:k] + ('\n' if not pre.endswith('\n') else '') + LINE % p + t[k:]
    edits = [{'old': pre, 'new': pre + ('\n' if not pre.endswith('\n') else '') + LINE % p, 'count': 1,
              'note': 'BE %s: "Tell Dr. Dan" feedback line' % titles[p].split(':')[0]}]
    if 'div.hideprint.dd-noprint {' not in new and 'div.hideprint.dd-noprint, div' not in new:
        tail = new[-200:]
        assert new.count(tail) == 1
        edits.append({'old': tail, 'new': tail + '\n' + PRINT, 'count': 1,
                      'note': 'BE: print rule that hides the line (same as batch AL pages)'})
        new = new + '\n' + PRINT
    # replay the edit list on the base to be sure it reproduces `new`
    r = t
    for x in edits:
        assert r.count(x['old']) == 1
        r = r.replace(x['old'], x['new'])
    assert r == new, p
    E[p], after[p] = edits, new

h = lambda x: hashlib.sha256(x.encode()).hexdigest()
sha = {p: {'before': h(base[p]), 'after': h(after[p]), 'after_bd': p in bd} for p in E}
os.makedirs('audit/preview', exist_ok=True)
for p in E:
    open('audit/preview/%s.html' % p, 'w', encoding='utf-8').write(after[p])
json.dump({'batch': 'BE', 'date': '2026-12-03', 'builds_on': 'BD', 'uploads': [], 'edits': E},
          open('tools/batchBE_2026-12-03.json', 'w'), ensure_ascii=False, indent=1)
json.dump(sha, open('tools/batchBE_sha_2026-12-03.json', 'w'))

# report.html section map
sec = {p: titles[p] for p in targets}
r = open('report.html', encoding='utf-8').read()
r = re.sub(r'/\*SECTIONS\*/.*?/\*END\*/', lambda m: '/*SECTIONS*/' + json.dumps(sec, ensure_ascii=False, separators=(',', ':')) + '/*END*/', r, flags=re.S)
open('report.html', 'w', encoding='utf-8').write(r)

print(len(E), 'pages,', sum(len(v) for v in E.values()), 'edits;', sum(len(v) == 2 for v in E.values()), 'needed the print rule;',
      sum(p in bd for p in E), 'start from batch BD')
for x in problems:
    print('SKIPPED (insertion point inside a block):', x)
