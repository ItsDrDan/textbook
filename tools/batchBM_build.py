"""Batch BM (2026-12-11): CH-A-018, Figure 4.2.2 (4.2, 597091). The slide and its alt called phenol "phenyl alcohol"; an OH directly
on a ring makes a phenol, not an alcohol. Both now say "carbolic acid", the old name 4.7 also gives.
New file name (figures/Slide9-phenol.png), so no cached copy of the old slide is served. Merge to main (Pages) before saving the page.
Run from the repo root: python3 tools/batchBM_build.py"""
import hashlib, json, os
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
im = Image.open('figures/Slide9.png').convert('RGB'); d = ImageDraw.Draw(im); d.rectangle((24, 134, 130, 153), fill='white')
f = ImageFont.truetype('/System/Library/Fonts/Supplemental/PTSerif.ttc', 104)
L = Image.new('L', (1200, 220), 0); ImageDraw.Draw(L).text((20, 20), '(carbolic acid)', font=f, fill=255, stroke_width=1, stroke_fill=255)
L = L.crop(L.getbbox()); w = round(L.width * 13 / L.height); L = L.resize((w, 13), Image.LANCZOS)
im.paste((0, 0, 0), (round(76.5 - w / 2), 138), L); im.save('figures/Slide9-phenol.png', optimize=True)
p = '597091'; t0 = open('pages/live/%s.html' % p, encoding='utf-8').read(); t = t0; E = []
for old, new in (('textbook/figures/Slide9.png', 'textbook/figures/Slide9-phenol.png'), ('phenol (phenyl alcohol), a benzene ring', 'phenol (carbolic acid), a benzene ring')):
    assert t.count(old) == 1; t = t.replace(old, new); E.append({'old': old, 'new': new, 'count': 1, 'note': 'BM CH-A-018'})
h = lambda x: hashlib.sha256(x.encode()).hexdigest()
open('audit/preview/%s.html' % p, 'w', encoding='utf-8').write(t)
json.dump({'batch': 'BM', 'date': '2026-12-11', 'uploads': [], 'edits': {p: E}}, open('tools/batchBM_2026-12-11.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({p: {'before': h(t0), 'after': h(t)}}, open('tools/batchBM_sha_2026-12-11.json', 'w'))
