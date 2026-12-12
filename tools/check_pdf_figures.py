"""Check the figures in a compiled LibreTexts PDF.
Usage: python tools/check_pdf_figures.py FULL.pdf      (needs PyMuPDF)
Lists figures with no description (/Alt) and figures whose picture was dropped
(LibreTexts' PDF maker leaves an empty /K when a floated figure does not fit)."""
import sys
import fitz
d = fitz.open(sys.argv[1]); pg = {p.xref: i + 1 for i, p in enumerate(d)}
n = 0; noalt = []; dropped = []
for x in range(1, d.xref_length()):
    try:
        if d.xref_get_key(x, 'S') != ('name', '/Figure'): continue
    except Exception: continue
    n += 1
    alt = d.xref_get_key(x, 'Alt')[1]; k = d.xref_get_key(x, 'K'); p = d.xref_get_key(x, 'Pg')
    page = pg.get(int(p[1].split()[0])) if p[0] != 'null' else None
    if not alt.strip('() ') or alt == 'null': noalt.append(page)
    if k[0] == 'null' or not k[1].strip('[] '): dropped.append((page, alt[:90]))
print('pages', d.page_count, '| figures', n, '| no description', len(noalt), noalt, '| picture dropped', len(dropped))
for r in dropped: print('  ', r)
sys.exit(bool(noalt or dropped))
