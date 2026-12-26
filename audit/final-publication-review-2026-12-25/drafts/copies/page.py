"""Review page for the question-copy fixes: python3 page.py -> ../REVIEW-QUESTION-COPIES.html (self-contained)."""
from games import *
from adapt import adapt, S
import html, difflib
src = open('../review.py').read(); exec(src[src.index('TOK = '):src.index('def close')])
NAME = {'boss': 'Final Boss', 'adapt': 'ADAPT', 'book': 'Book bank', 'carbohydrates': 'Carbohydrates', 'aminoacids': 'Amino Acids', 'functionalgroups': 'Functional Groups', 'organicreactions': 'Organic Reactions'}
LAB = {'q': 'Question', 'h': 'Hint', 'w': 'Explanation', 's': 'Drawing', 'cs': 'Choice drawings', 'f': 'Figure'}
lab = lambda f: LAB.get(f) or ('Right answer' if f == 'c[0]' else 'Wrong choice ' + f[2] if f[0] == 'c' else 'Reason for wrong choice ' + f[2])
SECCH = lambda b: int(str(NEW[b].get('sec') or '0').split('.')[0] or 0) if b in NEW else 0
rows = {}
def add(b, f, old, new, where, why, tag): 
    k = (b, f, json.dumps(new, sort_keys=True)); r = rows.setdefault(k, dict(id=b, f=f, old=old, new=new, where=[], why=why)); r['where'].append((where, tag)); 
    if r['why'] == 'book' and why != 'book': r['why'] = why
for x in book: add(x['id'], x['field'], x['old'], x['new'], 'book', x['why'], '')
for x in fixes: add(x['book'] or x['id'], x['field'], x['old'], x['new'], 'boss', x['why'], x['id'])
for x in gfix:
    if x['kind'] == 'text': add(x['id'], x['field'], x['old'], x['new'], x['game'], 'book', '')
for x in adapt:
    if x['field'][0] != 'x': add(x['id'], x['field'], x['old'], x['new'], 'adapt', 'book', '')
R = list(rows.values()); esc = html.escape; items = {}
for r in R: items.setdefault(r['id'], []).append(r)
def chips(ws): return ''.join(f'<span class="chip c-{w}">{NAME[w]}{" " + t if t else ""}</span>' for w, t in ws)
FIGS = []
def cell_(r, side):
    v = r[side]
    if r['f'] in ('s', 'cs', 'f'):
        if v is None: return '<p class="none">No drawing now</p>' if side == 'old' else '<p class="none">Taken out</p>'
        FIGS.append([r['f'], v]); return f'<div class="figslot" data-n="{len(FIGS)-1}"></div>'
    if v is None: return '<p class="none">Nothing now</p>'
    a, b = diff(str(r['old'] or ''), str(r['new'] or '')); return re.sub(r'§([A-D])', r'Structure \1', a if side == 'old' else b)
def block(b, rs):
    q = NEW.get(b); boss = b.startswith('3B-'); title = (q or FB[int(b[3:])])['q']
    ws = []; [ws.append(w) for r in rs for w in r['where'] if w not in ws]
    out = [f'<article class="it" data-w="{" ".join(w for w, _ in ws)}"><h4>{re.sub("<br>", " ", title) if not any(r["f"] == "q" for r in rs) else "Question wording changes"}</h4><p class="m">{esc(b)} {chips(ws)}</p>']
    for r in sorted(rs, key=lambda r: F.index(r['f'])):
        only = '' if r['where'] == ws or set(r['where']) == set(ws) else ' <small>(' + ', '.join(NAME[w] for w, _ in r['where']) + ')</small>'
        why = '' if r['why'] == 'book' else f'<p class="why">{esc(r["why"])}</p>'
        out.append(f'<div class="ch"><p class="lab">{lab(r["f"])}{only}</p>{why}<div class="pair"><div class="now"><b>Now</b><div>{cell_(r, "old")}</div></div><div class="new"><b>Draft</b><div>{cell_(r, "new")}</div></div></div></div>')
    return ''.join(out) + '</article>'
CHN = {0: 'Final Boss only questions'}
chap = {}
for b, rs in items.items(): chap.setdefault(SECCH(b), []).append((b, rs))
body = []
for c in sorted(chap, key=lambda c: c or 99):
    L = sorted(chap[c]); body.append(f'<details class="chap"><summary><b>{"Chapter " + str(c) if c else "Final Boss only questions"}</b> <span class="n">{len(L)} questions</span></summary>{"".join(block(b, rs) for b, rs in L)}</details>')
qtext = lambda q: f'<p>{q["q"]}</p><ol type="A">' + ''.join(f'<li>{"(drawing)" if str(c).startswith("§") else c}{" ✓" if k == 0 else ""}</li>' for k, c in enumerate(q['c'])) + '</ol>'
meso = ''.join(f'<li><b>{x["id"]}</b> {x["old"]}</li>' for x in gfix if x['kind'] == 'remove')
repl = ''.join(f'<div class="ch"><p class="lab">{x["id"]} <span class="chip c-{x["game"]}">{NAME[x["game"]]}</span></p><div class="pair"><div class="now"><b>Now</b>{qtext(x["old"])}</div><div class="new"><b>Draft</b>{qtext(x["new"])}</div></div></div>' for x in gfix if x['kind'] == 'replace')
bk = {}; [bk.setdefault(r['id'], []).append(r) for r in R if any(w == 'book' for w, _ in r['where'])]
bkh = ''.join(block(b, [dict(r, where=[w for w in r['where'] if w[0] == 'book']) for r in rs]) for b, rs in sorted(bk.items()))
nA = len({x['id'] for x in adapt if x['field'][0] != 'x'}); nB = len({x['id'] for x in fixes} | {'3B-1161'}); nG = {r: len({x['id'] for x in gfix if x['game'] == r}) for r in GM}
pics = len({x['id'] for x in adapt if x['image']}); newq = len([b for b in NEW if b not in S])
FBX = open(W + '/js/fbx.js').read().replace('</script', '<\\/script')
css = '''*{box-sizing:border-box}body{font:17px/1.55 system-ui,sans-serif;margin:0;background:#f5f7f9;color:#1d2b36}main{max-width:1080px;margin:0 auto;padding:20px 16px 80px}h1{font-size:1.7rem;margin:.2em 0}h2{font-size:1.3rem;margin:1.8em 0 .4em}h4{font-size:1rem;margin:0 0 4px}
table.sum{border-collapse:collapse;width:100%;background:#fff}.sum th,.sum td{border:1px solid #cfd8df;padding:8px 10px;text-align:left;vertical-align:top}.sum th{background:#e8eef2}
details{background:#fff;border:1px solid #cfd8df;border-radius:10px;margin:10px 0;padding:0 14px}summary{cursor:pointer;padding:12px 0}.n{color:#4a5b67}.it{border-top:1px solid #dbe2e7;padding:14px 0}.m{margin:2px 0 8px;color:#4a5b67;font-size:.9rem}
.chip{display:inline-block;font-size:.8rem;border:1px solid #8fa0ac;border-radius:99px;padding:1px 9px;margin:2px 4px 2px 0;background:#f3f6f8;color:#1d2b36}.c-adapt{background:#fff1d6}.c-boss{background:#e3ecff}.c-book{background:#e2f4e6}
.lab{font-weight:700;margin:10px 0 4px}.lab small{font-weight:400}.why{margin:0 0 6px;color:#4a5b67}.pair{display:grid;grid-template-columns:1fr 1fr;gap:10px}.now,.new{border-radius:8px;padding:8px 12px;min-width:0;overflow-wrap:anywhere;overflow-x:auto}.now{background:#fdf1ef}.new{background:#eef8f0}.pair>div>b{font-size:.8rem;color:#4a5b67}
.del{background:#f7c9c2;text-decoration:line-through}.ins{background:#bfe8c8}.none{color:#4a5b67;font-style:italic;margin:4px 0}.call{background:#fff;border-left:5px solid #2f6f9f;border-radius:8px;padding:12px 16px;margin:12px 0}.call h3{margin:0 0 6px;font-size:1.08rem}.rec{font-weight:600}.ok{margin:0 0 6px;font-weight:700;color:#1c6b35}.now svg,.new svg{max-width:100%;height:auto}
.filt{position:sticky;top:0;background:#f5f7f9;padding:8px 0;z-index:3;display:flex;flex-wrap:wrap;gap:6px}.filt button{font:inherit;font-size:.92rem;min-height:40px;border:1px solid #6d808d;background:#fff;color:#1d2b36;border-radius:8px;padding:4px 12px;cursor:pointer}.filt button[aria-pressed=true]{background:#1f5c88;color:#fff}ol{margin:4px 0 4px 1.2em;padding:0 0 0 .6em}.figslot table{border-collapse:collapse}.figslot td,.figslot th{border:1px solid #b5c1c9;padding:3px 8px}@media(max-width:700px){.pair{grid-template-columns:1fr}}'''
FJ = json.dumps(FIGS, ensure_ascii=False).replace('</', '<\\/')
P = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Question copies: draft fixes</title><style>{css}</style></head><body><main>
<h1>Question copies: draft fixes</h1><p>I compared the book's corrected questions with the copies in ADAPT, Final Boss and four games. Nothing here is live. Every fix was tried on test copies only.</p>
<table class="sum"><tr><th>Copy</th><th>What changes</th></tr>
<tr><td>Final Boss (CHEM 3B)</td><td>{nB} of {len(FB):,} questions</td></tr><tr><td>ADAPT</td><td>{nA} of 1,109 live questions; {pics} need a new picture</td></tr>
<tr><td>Functional Groups</td><td>{nG["functionalgroups"]} of 312 questions; 12 of these are removed and 2 replaced</td></tr><tr><td>Organic Reactions</td><td>{nG["organicreactions"]} of 168 questions; 8 of these are replaced</td></tr>
<tr><td>Amino Acids</td><td>{nG["aminoacids"]} of 65 questions</td></tr><tr><td>Carbohydrates</td><td>{nG["carbohydrates"]} of 70 questions</td></tr><tr><td>The book's own question bank</td><td>{len(bk)} questions, found while comparing</td></tr></table>
<h2>Your calls</h2>
<div class="call"><h3>1. Remove 12 meso questions from Functional Groups</h3><p class="ok">✓ Approved December 26</p><p>You took meso compounds out of CHEM 3B on November 11, and the book dropped these 12 questions. The game still has them.</p><p class="rec">Drafted: remove them. The game keeps 300 questions.</p><details><summary>See the 12 questions</summary><ul>{meso}</ul></details></div>
<div class="call"><h3>2. Replace 10 old questions in the games</h3><p class="ok">✓ Approved December 26</p><p>The book rewrote these. The game versions are the old ones, some on topics the book no longer covers, and they give no reasons for the wrong choices.</p><p class="rec">Drafted: use the book's versions.</p><details><summary>See all 10</summary>{repl}</details></div>
<div class="call"><h3>3. pKa and sp², sp³ in Final Boss</h3><p class="ok">✓ Approved December 26</p><p>The book does not use pKa. Three Final Boss questions (3B-1122, 3B-1141, 3B-1142) still do, and four more (3B-1143, 3B-1157, 3B-1162, 3B-1216) mention sp² or sp³. I reworded all seven; the answers stay the same.</p><p>One question, 3B-1161, asks for the hybridization of the carbons in benzene. It cannot be reworded.</p><p class="rec">Drafted: retire 3B-1161. It stays in the file, switched off, so no other question changes number.</p></div>
<div class="call"><h3>4. Fix {len(bk)} questions in the book's own bank</h3><p class="ok">✓ Approved December 26</p><p>Final Boss had the better wording in several places. Some book explanations say "the first structure" or "the last choice", but the choices are shuffled. One reason names the wrong end of a chain.</p><p class="rec">Drafted: fix them in the book too. ADAPT and the games then get the same wording.</p><details><summary>See the {len(bk)} questions</summary>{bkh}</details></div>
<div class="call"><h3>5. ADAPT needs you to sign in</h3><p>ADAPT is signed out in the browser here, so I compared with the versions recorded at the last match on December 11, not the live questions. Before saving, I would read each live question first.</p><p>The book also has {newq} newer practice questions that are not in ADAPT. I did not draft adding them.</p></div>
<h2>Also in the draft</h2><ul><li>Screen readers: in the four games, answer choices that are drawings are now described, so a student who cannot see them can tell them apart. Graphs, cycles and pathways are described in the games and in Final Boss.</li><li>I kept Final Boss's own wording in {len(kept)} places where it already says the same thing or was written for the game.</li><li>New on December 26: the shared question bank, which some games read, ignores retired questions. An osmolality question retired from Final Boss is still in it. I drafted a one-line fix so retired questions stay out there too.</li></ul>
<h2>All changes by chapter</h2><p>Each change shows once. The tags show which copies it goes to. Unless a reason is given, the draft is the corrected book's wording.</p>
<div class="filt" role="group" aria-label="Show one copy">{"".join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if k == "all" else "false"}">{v}</button>' for k, v in [("all", "All"), *NAME.items()])}</div>
{"".join(body)}</main><script>{FBX}</script><script>
const FIGS={FJ};
function draw(root){{root.querySelectorAll('.figslot:empty').forEach(d=>{{const[t,v]=FIGS[+d.dataset.n];d.innerHTML=t==='f'?FBX.figBlock(v):t==='s'?FBX.structBlock(v):v.map((m,i)=>m?'<div><b>'+'ABCD'[i]+'</b> '+FBX.molSVG(m,.8)+'</div>':'').join('')}})}}
document.querySelectorAll('details').forEach(d=>d.addEventListener('toggle',()=>d.open&&draw(d)));
document.querySelectorAll('.filt button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.filt button').forEach(x=>x.setAttribute('aria-pressed',x===b));document.querySelectorAll('.chap').forEach(c=>{{let n=0;c.querySelectorAll('.it').forEach(i=>{{const s=b.dataset.f==='all'||i.dataset.w.split(' ').includes(b.dataset.f);i.hidden=!s;n+=s}});c.hidden=!n;c.querySelector('.n').textContent=n+(n===1?' question':' questions')}})}});
</script></body></html>'''
open('../REVIEW-QUESTION-COPIES.html', 'w').write(P)
print(len(P) // 1024, 'KB', len(R), 'changes on', len(items), 'questions; figures', len(FIGS), 'book', len(bk), nG, nA, nB)
