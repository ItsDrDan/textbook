"""Bring the QTI zips and the question list in adapt/ up to date with the Try It bank (no change to live ADAPT).
First build fresh copies in a scratch copy of the repo (SCRATCH): adapt_export.py, adapt_nov5.py, and
adapt_more.py ids / render_thin.js / adapt_more.py build. Then, from the repo root:
  python3 tools/adapt_sync_exports.py SCRATCH [image ids whose drawing changed, e.g. fb-3B-0764_s ...]
Only the question XML and the named images are replaced; LICENSE.txt and everything else are copied as they are,
so images that differ only in font smoothing do not churn."""
import csv, glob, io, os, re, shutil, sys, zipfile
new, imgs = sys.argv[1], {'images/%s.png' % i for i in sys.argv[2:]}
qti = lambda z: [i for i in z.namelist() if i.endswith('.xml') and 'meta' not in i and 'manifest' not in i][0]
used = set()
for f in sorted(glob.glob('adapt/*.zip')):
    a = zipfile.ZipFile(f); b = zipfile.ZipFile(os.path.join(new, f)); q = qti(a); assert q == qti(b), f
    t = lambda z: re.findall(r'<item [^>]*title="([^"]*)"', z.read(q).decode())
    assert t(a) == t(b), (f, 'different question list')
    rep = {}
    if a.read(q) != b.read(q): rep[q] = b.read(q)
    for i in imgs & set(a.namelist()): rep[i] = b.read(i); used.add(i)
    if not rep: continue
    out = io.BytesIO()
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        for i in a.infolist(): z.writestr(i, rep.get(i.filename, a.read(i.filename)))
    a.close(); open(f, 'wb').write(out.getvalue()); print(f, sorted(rep))
assert used == imgs, imgs - used
shutil.copy(os.path.join(new, 'adapt/CHEM3B_ADAPT_question_list.csv'), 'adapt/CHEM3B_ADAPT_question_list.csv')
