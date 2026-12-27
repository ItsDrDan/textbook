"""Review page for batch 10: counts by chapter and the heading list a screen reader user will hear."""
import json, re, html
from lib import D, REG
P = json.load(open(D + '/batch10_pages.json'))['pages']; e = html.escape
def heads(p):
    s = re.sub(r'(?s)<(style|script)\b.*?</\1>', '', open(f'{D}/pages/{p}.html').read()); s = re.sub(r'(?s)<div class="showprint answer-key">.*', '', s)
    for m in re.finditer(r'(?s)<h([1-6])\b[^>]*>(.*?)</h\1>|<p class="boxtitle" role="heading" aria-level="(\d)"[^>]*>(.*?)</p>', s):
        t = re.sub(r'\\\(\\PageIndex\{(\d+)\}\\\)', r'\1', re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', m[2] or m[4] or '')))
        yield int(m[3] or m[1]), bool(m[3]), t.replace('&nbsp;', ' ').strip()
G = {}
for p in P:
    t = REG.get(p, p); m = re.match(r'(\d+)[.:]', t); G.setdefault('Chapter ' + m[1] if m else 'Front and back matter', []).append(p)
o = []
for g in sorted(G, key=lambda g: int(g.split()[1]) if g.startswith('Ch') else 99):
    ps = sorted(G[g], key=lambda p: [int(x) for x in re.findall(r'\d+', REG[p].split(':')[0])] or [99])
    o.append(f'<h2>{g}: {sum(P[p] for p in ps)} boxes on {len(ps)} pages</h2>')
    for p in ps:
        li = ''.join(f'<li class="{"n" if x else ""}" style="margin-left:{(l - 2) * 22}px">{e(html.unescape(t))[:110]}</li>' for l, x, t in heads(p))
        o.append(f'<details><summary>{e(REG[p])} ({P[p]} new)</summary><ul>{li}</ul></details>')
css = 'body{font:16px/1.5 -apple-system,Segoe UI,Arial,sans-serif;color:#1c2733;background:#f5f6f8;margin:0}main{max-width:900px;margin:0 auto;padding:20px 16px 60px}.top,details{background:#fff;border:1px solid #d9dee6;border-radius:10px;padding:10px 16px;margin:8px 0}h1{font-size:1.5em;margin:.2em 0}h2{font-size:1.15em;color:#1d4f7a;margin:1.4em 0 .3em}summary{cursor:pointer}ul{list-style:none;padding:0}li{padding:1px 6px;color:#4a5666}li.n{background:#dff2e4;color:#1c2733;border-radius:4px;margin-bottom:2px}'
open(D + '/REVIEW-BATCH-10.html', 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>CHEM 3B draft batch 10</title><style>{css}</style></head><body><main><div class="top"><h1>Draft batch 10: box titles as headings</h1><p>Nothing here is live. {sum(P.values()):,} box titles on {len(P)} pages become headings for screen readers, the same way as in Chapter 1.</p><ul style="list-style:disc;padding-left:20px"><li style="color:inherit">No words change and nothing looks different.</li><li style="color:inherit">Open a page below to see its headings in reading order. <span style="background:#dff2e4;padding:0 6px;border-radius:4px">Green</span> ones are new.</li></ul></div>' + ''.join(o) + '</main></body></html>')
print(len(G), 'groups')
