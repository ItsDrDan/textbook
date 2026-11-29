"""Space use in the full-book PDF: shaded boxes, images, and short pages (2026-11-29).

For every shaded box (Try It, Hands-on Lab, In the Lab, notes, examples...: any filled rectangle wider than half the text
column) it measures the box, the content inside it (text lines and images), the empty band at the top and bottom, and the
share of the box that is empty. For every image it measures the gap to the nearest text above and below and its width
against the text column. For every page it measures how much of the page is used, and flags a short page whose next page
starts with a box or an image (the box or image did not fit and was pushed over, leaving the gap).

usage: python tools/pdf_spacing.py <Full.pdf> <outdir> [--crops N]
needs PyMuPDF (pip install pymupdf). Writes boxes.csv, images.csv, pages.csv, SUMMARY.md and crops/*.png for the worst cases."""
import sys, os, csv, statistics, collections
import fitz

PDF, OUT = sys.argv[1], sys.argv[2]
NCROP = int(sys.argv[sys.argv.index('--crops') + 1]) if '--crops' in sys.argv else 12
os.makedirs(os.path.join(OUT, 'crops'), exist_ok=True)
d = fitz.open(PDF)
COL_L, COL_R = 45.0, 567.0                    # LibreTexts PDF text column (letter, 0.625 in margins)
COL_W = COL_R - COL_L
TOP, BOT = 54.0, 738.0                        # body area: below the running header, above the footer rule


def area(r):
    return 0 if r.is_empty else r.width * r.height


def ov(a, b):
    return area(fitz.Rect(a) & b)


def fill_name(f):
    r, g, b = f
    if abs(r - g) < 0.02 and abs(g - b) < 0.02:
        return 'gray %.2f' % r
    return 'tint %.2f,%.2f,%.2f' % (r, g, b)


def lines(p):
    out = []
    for b in p.get_text('dict')['blocks']:
        if b['type'] != 0:
            continue
        for l in b['lines']:
            txt = ''.join(s['text'] for s in l['spans']).strip()
            if txt:
                out.append((fitz.Rect(l['bbox']), txt, max(s['size'] for s in l['spans'])))
    return out


boxes, images, pages = [], [], []
LABEL = {}
for pno in range(d.page_count):
    p = d[pno]
    ft = [l[1] for l in lines(p) if l[0].y0 > BOT + 5]
    LABEL[pno + 1] = (ft[-1] if ft else str(pno + 1)).strip()
    L = [l for l in lines(p) if TOP - 2 <= l[0].y0 and l[0].y1 <= BOT + 2]
    I = [fitz.Rect(i['bbox']) for i in p.get_image_info() if i['bbox'][1] >= TOP - 2 and i['bbox'][3] <= BOT + 2
         and (i['bbox'][2] - i['bbox'][0]) > 20]
    # shaded boxes: filled rects at least half the column wide and taller than 12 pt (not rules)
    R = []
    for g in p.get_drawings():
        f, r = g.get('fill'), g['rect']
        if f is None or r.width < COL_W / 2 or r.height < 12 or min(f) > 0.995:
            continue
        if any(abs(r.x0 - q.x0) < 1 and abs(r.y0 - q.y0) < 1 and abs(r.x1 - q.x1) < 1 and abs(r.y1 - q.y1) < 1 for q, _ in R):
            continue
        R.append((r, fill_name(f)))
    for r, col in R:
        inner = [l for l in L if r.contains(l[0].irect) or ov(l[0], r) > 0.6 * area(l[0])]
        ims = [i for i in I if ov(i, r) > 0.6 * area(i)]
        rects = [l[0] for l in inner] + ims
        if rects:
            cy0, cy1 = min(x.y0 for x in rects), max(x.y1 for x in rects)
            used = sum(x.height for x in rects)        # rough: stacked content height
        else:
            cy0 = cy1 = r.y0; used = 0
        title = inner[0][1][:60] if inner else ''
        split_top = r.y0 <= TOP + 1                     # box continues from the previous page
        split_bot = r.y1 >= BOT - 1                     # box continues on the next page
        boxes.append(dict(page=pno + 1, color=col, y0=round(r.y0, 1), y1=round(r.y1, 1), h=round(r.height, 1),
                          pad_top=round(cy0 - r.y0, 1), pad_bot=round(r.y1 - cy1, 1),
                          empty_pct=round(100 * max(0, r.height - used) / r.height) if r.height else 0,
                          lines=len(inner), images=len(ims), split_top=split_top, split_bot=split_bot, title=title))
    for i in I:
        above = [l for l in L if l[0].y1 <= i.y0 + 1 and l[0].x1 > i.x0 - 5 and l[0].x0 < i.x1 + 5]
        below = [l for l in L if l[0].y0 >= i.y1 - 1 and l[0].x1 > i.x0 - 5 and l[0].x0 < i.x1 + 5]
        side = [l for l in L if l[0].y0 < i.y1 and l[0].y1 > i.y0 and (l[0].x0 >= i.x1 or l[0].x1 <= i.x0)]
        images.append(dict(page=pno + 1, x0=round(i.x0, 1), y0=round(i.y0, 1), w=round(i.width, 1), h=round(i.height, 1),
                           width_pct=round(100 * i.width / COL_W), gap_above=round(i.y0 - max(l[0].y1 for l in above), 1) if above else '',
                           gap_below=round(min(l[0].y0 for l in below) - i.y1, 1) if below else '',
                           text_beside=len(side), wrapped=bool(side)))
    content = [l[0] for l in L] + I + [r for r, _ in R]
    last = max((x.y1 for x in content), default=TOP)
    first = min((x.y0 for x in content), default=BOT)
    pages.append(dict(page=pno + 1, used_to=round(last, 1), first_at=round(first, 1),
                      fill_pct=round(100 * (last - TOP) / (BOT - TOP)), lines=len(L), images=len(I), boxes=len(R)))

# a box that runs to the bottom of its page and continues at the top of the next page in the same fill
byp = collections.defaultdict(list)
for b in boxes:
    byp[b['page']].append(b)
for b in boxes:
    pg = pages[b['page'] - 1]
    b['split_bot'] = b['y1'] >= pg['used_to'] - 1 and any(n['split_top'] and n['color'] == b['color'] for n in byp.get(b['page'] + 1, []))
for r in boxes + images + pages:
    r['label'] = LABEL[r['page']]

# a short page followed by a page that opens with a box or an image = something was pushed over
starts = collections.defaultdict(list)
for b in boxes:
    if b['y0'] <= TOP + 4:
        starts[b['page']].append('box')
for i in images:
    if i['y0'] <= TOP + 30:
        starts[i['page']].append('image')
for pg in pages:
    nxt = pg['page'] + 1
    pg['gap_pt'] = round(BOT - pg['used_to'], 1)
    pg['next_starts_with'] = ','.join(sorted(set(starts.get(nxt, []))))
    pg['pushed'] = bool(pg['next_starts_with']) and pg['gap_pt'] > 120

for name, rows in (('boxes', boxes), ('images', images), ('pages', pages)):
    with open(os.path.join(OUT, name + '.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)


def crop(pg, rect, tag):
    pix = d[pg - 1].get_pixmap(dpi=70, clip=rect)
    fn = os.path.join(OUT, 'crops', '%s_p%d.png' % (tag, pg)); pix.save(fn); return os.path.basename(fn)


S = ['# PDF space use: %s' % os.path.basename(PDF), '', '%d pages, %d shaded boxes, %d images.' % (d.page_count, len(boxes), len(images)), '']
bycol = collections.defaultdict(list)
for b in boxes:
    bycol[b['color']].append(b)
S += ['## Shaded boxes by fill', '', '| Fill | Boxes | Median top pad (pt) | Median bottom pad (pt) | Median empty % | Split across pages |', '|---|---|---|---|---|---|']
for col, bs in sorted(bycol.items(), key=lambda x: -len(x[1])):
    whole = [b for b in bs if not b['split_top'] and not b['split_bot']] or bs
    S.append('| %s | %d | %.1f | %.1f | %d | %d |' % (col, len(bs), statistics.median(b['pad_top'] for b in whole),
             statistics.median(b['pad_bot'] for b in whole), statistics.median(b['empty_pct'] for b in whole),
             sum(b['split_top'] for b in bs)))
S += ['', 'Pad = space between the box edge and its first/last line or image. Empty % = box height not covered by lines or images (line spacing counts as empty, so 25 to 40 % is normal for text).', '']
whole = [b for b in boxes if not b['split_top'] and not b['split_bot']]
S += ['## Boxes with the most unused space (whole boxes, by empty points)', '', '| Printed page | Fill | Height | Top pad | Bottom pad | Empty % | Title |', '|---|---|---|---|---|---|---|']
worst = sorted(whole, key=lambda b: -(b['pad_top'] + b['pad_bot'] + b['h'] * b['empty_pct'] / 100))[:25]
for k, b in enumerate(worst):
    c = crop(b['page'], fitz.Rect(COL_L - 5, b['y0'] - 10, COL_R + 5, b['y1'] + 10), 'box') if k < NCROP else ''
    S.append('| %s | %s | %s | %s | %s | %d | %s %s |' % (b['label'], b['color'], b['h'], b['pad_top'], b['pad_bot'], b['empty_pct'], b['title'].replace('|', '/'), '(crops/%s)' % c if c else ''))
S += ['', '## Boxes split across a page break', '', 'A box that starts low on a page and continues: %d boxes. Short tails (under 40 pt on the second page) are listed.' % sum(b['split_bot'] for b in boxes), '']
tails = [b for b in boxes if b['split_top'] and b['h'] < 40]
S += ['| Printed page (tail) | Tail height | First line |', '|---|---|---|'] + ['| %s | %s | %s |' % (b['label'], b['h'], b['title'].replace('|', '/')) for b in tails[:40]]
S += ['', '## Short pages followed by a pushed box or image', '', 'Page used to less than %d pt from the bottom, and the next page opens with a box or an image: %d pages. Total gap: %d pt (about %.0f pages).'
      % (120, sum(p['pushed'] for p in pages), sum(p['gap_pt'] for p in pages if p['pushed']), sum(p['gap_pt'] for p in pages if p['pushed']) / (BOT - TOP)), '']
pushed = sorted([p for p in pages if p['pushed']], key=lambda p: -p['gap_pt'])
S += ['| Printed page | Gap at bottom (pt) | Page filled % | Next page starts with |', '|---|---|---|---|']
for k, p in enumerate(pushed[:40]):
    c = crop(p['page'], fitz.Rect(0, 0, 612, 792), 'short') if k < NCROP else ''
    S.append('| %s | %s | %d | %s %s |' % (p['label'], p['gap_pt'], p['fill_pct'], p['next_starts_with'], '(crops/%s)' % c if c else ''))
S += ['', '## Images', '']
gaps = [i['gap_above'] for i in images if i['gap_above'] != ''] + [i['gap_below'] for i in images if i['gap_below'] != '']
if gaps:
    S.append('Gap between an image and the nearest text above or below: median %.1f pt; %d gaps over 30 pt.' % (statistics.median(gaps), sum(g > 30 for g in gaps)))
narrow = [i for i in images if i['width_pct'] < 45 and not i['wrapped'] and i['h'] > 60]
S += ['', 'Images narrower than 45 %% of the column with no text beside them (white space to the right): %d; total height %d pt.' % (len(narrow), sum(i['h'] for i in narrow)), '',
      '| Printed page | Width % | Height (pt) | Gap above | Gap below |', '|---|---|---|---|---|']
for i in sorted(narrow, key=lambda i: -i['h'])[:40]:
    S.append('| %s | %d | %s | %s | %s |' % (i['label'], i['width_pct'], i['h'], i['gap_above'], i['gap_below']))
big = sorted([i for i in images if i['gap_below'] != '' and i['gap_below'] > 30] + [i for i in images if i['gap_above'] != '' and i['gap_above'] > 30], key=lambda i: -max(i['gap_above'] or 0, i['gap_below'] or 0))
S += ['', '### Largest gaps around images', '', '| Printed page | Width % | Gap above | Gap below |', '|---|---|---|---|']
seen = set()
for i in big:
    if (i['page'], i['y0']) in seen: continue
    seen.add((i['page'], i['y0']))
    S.append('| %s | %d | %s | %s |' % (i['label'], i['width_pct'], i['gap_above'], i['gap_below']))
    if len(seen) >= 30: break
open(os.path.join(OUT, 'SUMMARY.md'), 'w').write('\n'.join(S) + '\n')
print('\n'.join(S[:40]))
