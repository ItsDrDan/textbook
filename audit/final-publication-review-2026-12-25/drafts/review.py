"""Side-by-side review page for one draft batch. Usage: python3 review.py <batch>   Writes drafts/REVIEW-BATCH-<n>.html (self-contained)."""
import sys, re, json, html, os, base64, difflib, mimetypes
from lib import ROOT, D, REG
n = int(sys.argv[1]); S = '/private/tmp/claude-501/s/408440171239/scratchpad/'
E = json.load(open(f'{D}/batch{n}_edits.json')); META = json.load(open(f'{D}/batch{n}_meta.json'))
BK = json.load(open(f'{D}/batch{n}_bank.json')) if os.path.exists(f'{D}/batch{n}_bank.json') else []
IM = json.load(open(S + 'review/imgmap.json')); esc = html.escape
def uri(path):
    b = open(path, 'rb').read(); h = b[:300]
    t = 'image/png' if h[:4] == b'\x89PNG' else 'image/jpeg' if h[:2] == b'\xff\xd8' else 'image/gif' if h[:3] == b'GIF' else 'image/svg+xml'
    return f'data:{t};base64,' + base64.b64encode(b).decode()
def local(src):
    src = html.unescape(src); m = re.match(r'https://itsdrdan\.github\.io/textbook/([^?#]*)', src)
    if m and os.path.exists(f'{ROOT}/{m[1]}'): return f'{ROOT}/{m[1]}'
    m = re.search(r'/deki/files/(\d+)/', src)
    return next((S + v for k, v in IM.items() if m and f'/deki/files/{m[1]}/' in k), None)
def prep(t, sec):
    t = re.sub(r'(?s)<style.*?</style>|<iframe.*?</iframe>', '', t)
    t = t.replace('\\(\\PageIndex{', sec + '.').replace('}\\)', '') if '\\PageIndex' in t else t
    t = re.sub(r'\\\(\\ce\{(.*?)\}\\\)', lambda m: '<em>' + re.sub(r'[\\{}]', '', m[1]) + '</em>', t)
    def im(m):
        s = re.search(r'src="([^"]*)"', m[0]); p = local(s[1]) if s else None; w = re.search(r'width[=:]\s*"?(\d+)', m[0])
        a = re.search(r'alt="([^"]*)"', m[0]); cap = f'<span style="display:block;font-size:.85em;color:#4a5666;margin:4px 0">Description for screen readers: {a[1]}</span>' if a and a[1] else ''
        return (f'<img style="max-width:100%;height:auto" {"width=" + w[1] if w else ""} alt="" src="{uri(p)}">' if p else '<span style="display:block;font-size:.85em;color:#4a5666;margin:4px 0">[picture kept on LibreTexts]</span>') + cap
    t = re.sub(r'<img[^>]*>', im, t); t = re.sub(r'(<a\b[^>]*?) href="[^"]*"', r'\1', t)
    t = re.sub(r'\s(id|class|tabindex|role|aria-label)="[^"]*"', '', t); t = re.sub(r'<details>', '<details open>', t)
    t = re.sub(r'<(/?)h[1-6]\b[^>]*>', r'<\1b>', t)
    return t
TOK = re.compile(r'<[^>]+>|&[#\w]+;|\w+|\s+|[^\w\s]')
def diff(a, b):
    A, B = TOK.findall(a), TOK.findall(b); oa, ob = [], []
    for op, i, j, k, l in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        for L, seg, cl in ((oa, A[i:j], 'del'), (ob, B[k:l], 'ins')):
            if op == 'equal': L += seg
            else:
                run = ''
                for t in seg + ['<']:
                    if t.startswith('<'):
                        if run.strip(): L.append(f'<span class="{cl}">{run}</span>')
                        elif run: L.append(run)
                        run = ''
                        if t != '<': L.append(t)
                    else: run += t
    J = lambda L, c: re.sub(rf'</span>(\s+)<span class="{c}">', r'\1', ''.join(L))
    return J(oa, 'del'), J(ob, 'ins')
def close(t):
    """Fragments can start or stop inside a tag: drop stray end tags and close what is left open."""
    st, out = [], []
    for x in re.split(r'(<[^>]+>)', t):
        m = re.match(r'<(/?)([a-zA-Z][\w-]*)', x)
        if not m or x.endswith('/>') or m[2].lower() in ('br', 'img', 'hr', 'col', 'wbr', 'input'): out.append(x); continue
        g = m[2].lower()
        if not m[1]: st.append(g); out.append(x)
        elif g in st:
            while st[-1] != g: out.append(f'</{st.pop()}>')
            st.pop(); out.append(x)
    return ''.join(out) + ''.join(f'</{g}>' for g in reversed(st))
def frag(t):
    """Table rows and list items need a parent to render."""
    t = close(re.sub(r'^[^<>]*>(?=\S)', '', t))
    if re.match(r'\s*<tr', t): return f'<table>{t}</table>'
    if re.match(r'\s*<td', t): return f'<table><tr>{t}</tr></table>'
    if re.match(r'\s*<li', t): return f'<ul>{t}</ul>'
    return t
groups = {}
for e in E: groups.setdefault(e['page'], []).append(e)
body = []; num = 0
order = sorted(groups, key=lambda p: [int(x) for x in re.findall(r'\d+', REG.get(p, '99.99'))[:2]] or [99] if re.match(r'\d', REG.get(p, 'z')) else [99, 0])
for p in order:
    title = REG.get(p, p); sec = (re.match(r'[\d.]+\d', title) or ['Page'])[0]; rows = ''
    for e in groups[p]:
        if e['kind'] == 'link': continue
        num += 1; a, b = prep(e['old'], sec), prep(e['new'], sec)
        if e['kind'] in ('text', 'row', 'objectives') and 'data:image' not in a + b: a, b = diff(a, b)
        fb = frag(b) if re.sub(r'<[^>]+>', '', b).strip() or '<img' in b else '<em>Removed.</em>'
        tags = ('<span class="tag teach">Changes what is taught</span>' if e['teach'] else '') + (f'<span class="tag">Same change in {e["count"]} places</span>' if e['count'] > 1 else '') + ('<span class="tag ask">Needs your answer</span>' if e['kind'] == 'ask' else '')
        rows += f'<div class="item" id="c{num}"><p class="why"><b>{num}.</b> {esc(e["why"])} {tags}</p><div class="two"><div class="old"><h4>Now</h4>{frag(a) or ""}</div><div class="new"><h4>Draft</h4>{fb}</div></div></div>'
    if rows: body.append(f'<section><h2>{esc(title)}</h2>{rows}</section>')
if BK:
    r = ''
    U = [l for l in BK if l['why'].startswith('Units with a slash')]
    for l in BK:
        if l in U[1:]: continue
        num += 1; o, w = l['old'], l['new']; shot = f'{D}/shots/{l["id"]}-new.jpg'; keys = [k for k in w if w[k] != o.get(k)]
        def side(q, other, c):
            t = ''
            for k in keys:
                if k in ('s', 'cs', 'f'): continue
                nm = {'q': 'Question', 'c': 'Choices (the first is the answer)', 'w': 'Why it is right', 'x': 'Feedback for wrong choices', 'h': 'Hint', 'sec': 'Section'}.get(k, k)
                va, vb = [('<br>'.join(str(z) for z in v.get(k, []) if z) if isinstance(v.get(k), list) else str(v.get(k, ''))) for v in (o, w)]
                da, db = diff(va, vb); t += f'<p><b>{nm}:</b><br>{da if c == "old" else db}</p>'
            return t
        pics = {k: (f'<img style="width:100%;max-width:330px" alt="Question {l["id"]} as students see it" src="{uri(D + "/shots/" + l["id"] + "-" + k + ".jpg")}">' if os.path.exists(f'{D}/shots/{l["id"]}-{k}.jpg') else '') for k in ('old', 'new')}
        stem = '' if 'q' in keys else f'<p class="stem">{o["q"]}</p>'
        r += f'<div class="item" id="c{num}"><p class="why"><b>{num}.</b> {l["id"]}: {esc(l["why"])}{" The same change is made in " + str(len(U)) + " questions; only this one is shown." if l in U else ""}</p>{stem}<div class="two"><div class="old"><h4>Now</h4>{side(o, w, "old")}{pics["old"]}</div><div class="new"><h4>Draft</h4>{side(w, o, "new")}{pics["new"]}</div></div></div>'
    body.append(f'<section><h2>Try It questions</h2>{r}</section>')
if META.get('summaries'):
    L = [l for l in json.load(open(D + '/../corrections/page_summaries.json')) if l['change_needed']]
    r = ''.join(f'<tr><td><b>{esc(l["title"])}</b></td><td>{esc(l["current"]) or "<em>Empty</em>"}</td><td>{esc(l["proposed"])}</td></tr>' for l in L)
    body.append(f'<section id="summaries"><h2>Page summaries ({len(L)})</h2><p>These are the short descriptions under each section on the chapter pages.</p><table class="sum"><tr><th>Page</th><th>Now</th><th>Draft</th></tr>{r}</table></section>')
if META.get('held'): body.append('<section><h2>Nothing drafted for these</h2><div class="top"><ul>' + ''.join(f'<li>{x}</li>' for x in META['held']) + '</ul></div></section>')
teach = sum(e['teach'] for e in E)
look = ''.join(f'<li>{x}</li>' for x in META['look'])
css = '''body{font:16px/1.5 -apple-system,Segoe UI,Roboto,Arial,sans-serif;color:#1c2733;background:#f5f6f8;margin:0}main{max-width:1180px;margin:0 auto;padding:20px 16px 60px}h1{font-size:1.6em;margin:.2em 0}h2{font-size:1.2em;margin:1.6em 0 .5em;color:#1d4f7a}
.top,.item,.sum{background:#fff;border:1px solid #d9dee6;border-radius:10px}.top{padding:12px 18px}.item{padding:10px 14px;margin:0 0 14px}.why{margin:0 0 8px}.two{display:grid;grid-template-columns:1fr 1fr;gap:14px}.two>div{min-width:0;overflow-x:auto;border-radius:8px;padding:6px 12px 10px}.old{background:#fbf4f3}.new{background:#f1f8f3}h4{margin:0 0 4px;font-size:.85em;color:#4a5666}
.del{background:#f6c9c4;text-decoration:line-through}.ins{background:#bfe6c9}.tag{display:inline-block;font-size:.8em;border:1px solid #9aa7b6;border-radius:6px;padding:0 7px;margin-left:6px}.teach{border-color:#b36b00;color:#7a4a00;background:#fff5e2}.ask{border-color:#b3261e;color:#8c1d18;background:#fdeeed}.alt{display:block;font-size:.8em;color:#4a5666;margin:4px 0}
table{border-collapse:collapse;font-size:.95em}td,th{border:1px solid #cfd6df;padding:5px 8px;text-align:left;vertical-align:top}.sum{width:100%}.sum td:nth-child(1){width:22%}.stem{margin:0 0 8px;color:#4a5666}@media(max-width:760px){.two{grid-template-columns:1fr}}'''
out = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>CHEM 3B draft batch {n}</title><style>{css}</style></head><body><main><div class="top"><h1>Draft batch {n}: {esc(META["title"])}</h1><p>Nothing here is live. {num} changes{" and 85 page summaries" if META.get("summaries") else ""}; {teach} change what is taught.</p><p><b>Please look at these first</b></p><ul>{look}</ul></div>' + ''.join(body) + '</main></body></html>'
open(f'{D}/REVIEW-BATCH-{n}.html', 'w', encoding='utf-8').write(out); print('review page', n, num, 'changes', round(len(out) / 1e6, 1), 'MB')
