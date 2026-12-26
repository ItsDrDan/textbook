"""Same job as cut_chapter_pdfs.py, for a Mac without pikepdf (needs pypdf and PyMuPDF): tagged chapter PDFs from a full-book PDF.
Keeps tags, language, title and bookmarks; drops links to pages that are not in the file.
Usage: python cut_chapter_pdfs_pypdf.py FULL.pdf OLD_PDF_DIR OUT_DIR [file names without .pdf]"""
import sys, os, json, time, fitz, pypdf
from pypdf.generic import DictionaryObject as Dic, ArrayObject as Arr, NameObject as Nm, NumberObject as Num, IndirectObject as Ref, NullObject, TextStringObject as Txt, StreamObject
sys.setrecursionlimit(50000)
FULL, OLD, OUT = sys.argv[1:4]; only = sys.argv[4:]
NAMES = ['00_FrontMatter', 'Ch01_BondingReview', 'Ch02_AlkanesAndCycloalkanes', 'Ch03_AlkenesAlkynesAndAromaticCompounds', 'Ch04_AlcoholsPhenolsEthersAndThiols', 'Ch05_AldehydesAndKetones', 'Ch06_CarboxylicAcidsAndEsters', 'Ch07_AminesAndAmides', 'Ch08_Carbohydrates', 'Ch09_Lipids', 'Ch10_AminoAcidsAndProteins', 'Ch11_EnzymesAndVitamins', 'Ch12_NucleicAcidsAndProteinSynthesis', 'Ch13_CarbohydrateMetabolism', 'Ch14_MetabolismAndEnergyProduction', 'Ch15_MetabolismOfLipidsAndProteins', '16_BackMatter']
D0 = fitz.open(FULL); TOC = D0.get_toc(); top = [(t, p) for l, t, p in TOC if l == 1]
st = [1] + [next(p for t, p in top if t.startswith(f'{n}: ')) for n in range(1, 16)] + [next(p for t, p in top if t == 'Index')]
F = [(NAMES[k], st[k], (st + [D0.page_count + 1])[k + 1] - 1) for k in range(17)]
g = lambda o: o.get_object() if isinstance(o, Ref) else o
raw = lambda d, k: d.raw_get(k) if k in d else None
idn = lambda r: r.idnum if isinstance(r, Ref) else None
def names(node, out):
    node = g(node)
    if '/Names' in node:
        a = g(node['/Names'])
        for i in range(0, len(a), 2): out[str(g(a[i]))] = g(a[i + 1])
    for k in g(node.get('/Kids', [])) or []: names(k, out)
def cut(base, a, b):
    w = pypdf.PdfWriter(clone_from=FULL); root = w._root_object
    refs = [p.indirect_reference for p in w.pages]; keep = {r.idnum for r in refs[a - 1:b]}
    N = {}; C = g(root['/Dests']) if '/Dests' in root else None
    if '/Names' in root and '/Dests' in g(root['/Names']): names(g(root['/Names'])['/Dests'], N)
    def dest(d):
        d = g(d)
        if isinstance(d, Dic) and '/D' in d: d = g(d['/D'])
        if isinstance(d, Arr): return d
        v = N.get(str(d))
        if v is None and C is not None: v = g(C.get(str(d)))
        if isinstance(v, Dic) and '/D' in v: v = g(v['/D'])
        return v if isinstance(v, Arr) else None
    gone = set(); links = [0, 0]
    for r in refs[a - 1:b]:
        pg = g(r)
        if '/Annots' not in pg: continue
        out = Arr()
        for x in list(list.__iter__(g(pg['/Annots']))):
            an = g(x)
            if an.get('/Subtype') != '/Link': out.append(x); continue
            act = g(an.get('/A')); d = an.get('/Dest')
            if act is not None and act.get('/S') == '/GoTo': d = act.get('/D')
            elif act is not None: out.append(x); continue
            arr = dest(d) if d is not None else None
            if arr and idn(list.__getitem__(arr, 0)) in keep:
                if '/A' in an: del an['/A']
                an[Nm('/Dest')] = Arr(list(list.__iter__(arr))); out.append(x); links[0] += 1
            else: gone.add(idn(x)); links[1] += 1
        pg[Nm('/Annots')] = out
    sr = g(root['/StructTreeRoot']); alive = set()
    def items(e):
        k = raw(e, '/K'); k2 = g(k)
        return list(list.__iter__(k2)) if isinstance(k2, Arr) else [k]
    def prune(ref, pg):
        e = g(ref)
        if '/Pg' in e: pg = idn(raw(e, '/Pg'))
        if '/K' not in e: return pg is None or pg in keep
        new = []
        for x in items(e):
            o = g(x)
            if isinstance(o, (int, Num)) and not isinstance(o, Dic):
                if pg in keep: new.append(x)
            elif isinstance(o, Dic):
                t = o.get('/Type'); p = idn(raw(o, '/Pg')) if '/Pg' in o else pg
                if t == '/MCR':
                    if p in keep: new.append(x)
                elif t == '/OBJR':
                    if p in keep and idn(raw(o, '/Obj')) not in gone: new.append(x)
                elif prune(x, pg): new.append(x)
        if not new: return False
        e[Nm('/K')] = new[0] if len(new) == 1 else Arr(new)
        return True
    tops = [t for t in items(sr) if prune(t, None)]; sr[Nm('/K')] = tops[0] if len(tops) == 1 else Arr(tops)
    def mark(ref):
        alive.add(idn(ref)); e = g(ref)
        if '/K' in e:
            for x in items(e):
                o = g(x)
                if isinstance(o, Dic) and o.get('/Type') not in ('/MCR', '/OBJR'): mark(x)
    for t in tops: mark(t)
    PT = {}
    def ptree(n):
        n = g(n)
        if '/Nums' in n:
            l = g(n['/Nums'])
            for i in range(0, len(l), 2): PT[int(g(list.__getitem__(l, i)))] = list.__getitem__(l, i + 1)
        for x in list(list.__iter__(g(n['/Kids']))) if '/Kids' in n else []: ptree(x)
    ptree(raw(sr, '/ParentTree'))
    used = set()
    for r in refs[a - 1:b]:
        pg = g(r)
        if '/StructParents' in pg: used.add(int(pg['/StructParents']))
        for x in g(pg.get('/Annots', Arr())):
            if '/StructParent' in g(x): used.add(int(g(x)['/StructParent']))
    nums = Arr()
    for k in sorted(used):
        v = PT.get(k)
        if v is None: continue
        o = g(v)
        if isinstance(o, Arr): v = w._add_object(Arr([x if idn(x) in alive else NullObject() for x in list.__iter__(o)]))
        elif idn(v) not in alive: continue
        nums.extend([Num(k), v])
    sr[Nm('/ParentTree')] = w._add_object(Dic({Nm('/Nums'): nums}))
    for k in ('/IDTree',):
        if k in sr: del sr[k]
    for k in ('/Dests', '/Outlines', '/PageLabels', '/PageMode', '/OpenAction'):
        if k in root: del root[k]
    if '/Names' in root and '/Dests' in g(root['/Names']): del g(root['/Names'])['/Dests']
    pages = w._add_object(Dic({Nm('/Type'): Nm('/Pages'), Nm('/Count'): Num(b - a + 1), Nm('/Kids'): Arr(refs[a - 1:b])}))
    for r in refs[a - 1:b]:
        pg = g(r); par = g(pg['/Parent'])
        while par is not None:      # settings a page takes from its parent
            for k in ('/Resources', '/MediaBox', '/CropBox', '/Rotate'):
                if k not in pg and k in par: pg[Nm(k)] = raw(par, k)
            par = g(par.get('/Parent'))
        pg[Nm('/Parent')] = pages
    root[Nm('/Pages')] = pages
    o = pypdf.PdfReader(os.path.join(OLD, base + '.pdf')).metadata
    tmp = os.path.join(OUT, base + '.tmp'); w.write(tmp)
    d = fitz.open(tmp); ent = [x[:3] for x in TOC if a <= x[2] <= b]
    if ent:
        low = min(x[0] for x in ent); toc = []; lv = 0
        for l, t, p in ent: lv = min(l - low + 1, lv + 1); toc.append([lv, t, p - a + 1])
        d.set_toc(toc); d.set_pagemode('UseOutlines')
    m = dict(D0.metadata); m.update(title=o.title, author=o.author, subject=o.subject); m.pop('format', 0); m.pop('encryption', 0); d.set_metadata(m)
    x = d.get_xml_metadata()
    import re, html
    esc = lambda s: html.escape(s or '', quote=False)
    x = re.sub(r'(?s)(<dc:title>.*?<rdf:li[^>]*>).*?(</rdf:li>)', lambda k: k[1] + esc(o.title) + k[2], x)
    x = re.sub(r'(?s)(<dc:creator>.*?<rdf:li[^>]*>).*?(</rdf:li>)', lambda k: k[1] + esc(o.author) + k[2], x)
    x = re.sub(r'(?s)(<dc:description>.*?<rdf:li[^>]*>).*?(</rdf:li>)', lambda k: k[1] + esc(o.subject) + k[2], x)
    if x: d.set_xml_metadata(x)
    dst = os.path.join(OUT, base + '.pdf'); d.save(dst, garbage=3, deflate=True, use_objstms=1); d.close(); os.remove(tmp)
    return os.path.getsize(dst), links
os.makedirs(OUT, exist_ok=True)
for base, a, b in F:
    if only and base not in only: continue
    t = time.time(); s, l = cut(base, a, b)
    json.dump({'first': a, 'last': b, 'pages': b - a + 1, 'bytes': s, 'internal_links': l[0], 'links_removed': l[1]}, open(os.path.join(OUT, base + '.json'), 'w'))
    print(base, b - a + 1, 'pp', round(s / 1048576, 2), 'MB links kept', l[0], 'removed', l[1], round(time.time() - t, 1), 's', flush=True)
