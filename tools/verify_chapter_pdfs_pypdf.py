"""Same checks as verify_chapter_pdfs.py without pikepdf (needs pypdf and PyMuPDF). Every chapter page is compared with its page in the full book: text, picture of the page, and number of tagged pieces.
Usage: python verify_chapter_pdfs_pypdf.py FULL.pdf OUT_DIR"""
import sys, os, re, json, hashlib, fitz, pypdf
from multiprocessing import Pool
from pypdf.generic import DictionaryObject as Dic, ArrayObject as Arr, IndirectObject as Ref
sys.setrecursionlimit(50000)
FULL, OUT = sys.argv[1:3]
g = lambda o: o.get_object() if isinstance(o, Ref) else o
def counts(path):
    r = pypdf.PdfReader(path); at = {p.indirect_reference.idnum: i for i, p in enumerate(r.pages)}; c = {}; bad = [0]; fig = [0, 0]
    def raw(d, k): return d.raw_get(k)
    def hit(p):
        if p in at: c[at[p]] = c.get(at[p], 0) + 1
        else: bad[0] += 1
    def w(e, pg):
        e = g(e)
        if '/Pg' in e: pg = raw(e, '/Pg').idnum
        if e.get('/S') == '/Figure': fig[0] += 1; fig[1] += not str(e.get('/Alt', '')).strip()
        if '/K' not in e: return
        k = g(raw(e, '/K'))
        for x in (list.__iter__(k) if isinstance(k, Arr) else [raw(e, '/K')]):
            o = g(x)
            if isinstance(o, Dic):
                t = o.get('/Type')
                if t == '/MCR': hit(raw(o, '/Pg').idnum if '/Pg' in o else pg)
                elif t != '/OBJR': w(x, pg)
            elif isinstance(o, int): hit(pg)
    root = r.trailer['/Root'].get_object(); w(root['/StructTreeRoot'], None)
    return c, bad[0], fig, dict(lang=str(root.get('/Lang')), marked=bool(g(root.get('/MarkInfo', Dic())).get('/Marked')), title=bool(g(root.get('/ViewerPreferences', Dic())).get('/DisplayDocTitle')))
def one(b):
    m = json.load(open(f'{OUT}/{b}.json')); f = f'{OUT}/{b}.pdf'; a = m['first']; G = fitz.open(FULL); fitz.TOOLS.reset_mupdf_warnings(); d = fitz.open(f); P = []
    if len(d) != m['pages']: P.append('pages')
    for i in range(len(d)):
        q = G[a - 1 + i]
        if d[i].get_text() != q.get_text(): P.append(f'text {i+1}')
        h = [hashlib.md5(x.get_pixmap(dpi=45, annots=False).samples).digest() for x in (d[i], q)]
        if h[0] != h[1]: P.append(f'picture {i+1}')
    L = [l for p in d for l in p.get_links()]; go = [l for l in L if l['kind'] in (fitz.LINK_GOTO, fitz.LINK_NAMED)]
    P += ['link'] * sum(not 0 <= l['page'] < len(d) for l in go)
    uri = [sorted(l['uri'] for p in D for l in p.get_links() if l['kind'] == fitz.LINK_URI) for D in (d, [G[a - 1 + i] for i in range(len(d))])]
    if uri[0] != uri[1]: P.append('web links')
    if d.is_repaired: P.append('repaired')
    return b, m, len(d.get_toc()), len(uri[0]), len(go), P, d.metadata['title'], counts(f)
def full(_): return counts(FULL)
if __name__ == '__main__':
    B = sorted(x[:-5] for x in os.listdir(OUT) if x.endswith('.json') and x != 'manifest.json')
    with Pool(5) as p:
        F = p.map_async(full, [0]); R = p.map(one, B, chunksize=1); FC, _, ff, _ = F.get()[0]
    bad = 0; n = 0; fg = 0; nxt = 1; M = {}
    for b, m, toc, u, go, P, title, (c, foreign, fig, meta) in sorted(R, key=lambda r: r[1]['first']):
        if m['first'] != nxt: P.append(f"range starts {m['first']}, expected {nxt}")
        nxt = m['last'] + 1; n += m['pages']; fg += fig[0]; M[b] = m
        miss = [i + 1 for i in range(m['pages']) if c.get(i, 0) != FC.get(m['first'] - 1 + i, 0)]
        if miss: P.append(f'tags differ on {miss[:6]} ({len(miss)})')
        if foreign: P.append(f'{foreign} tags to other pages')
        if fig[1]: P.append(f'{fig[1]} figures without description')
        if meta != dict(lang='en', marked=True, title=True) or not title: P.append(f'settings {meta} {title}')
        bad += len(P); print(b[:24].ljust(25), f"{m['first']}-{m['last']}", 'bookmarks', toc, 'figures', fig[0], 'web links', u, 'inside links', go, 'OK' if not P else P[:6])
    json.dump(M, open(f'{OUT}/manifest.json', 'w'), indent=1)
    print('pages', n, 'of', len(fitz.open(FULL)), '| figures', fg, 'of', ff[0], '| MB', round(sum(m['bytes'] for m in M.values()) / 1048576, 1), '| problems', bad)
