"""QTI zips and list rows for the 61 questions added to live ADAPT on 2026-12-26 (fb-3B-2316 to 2376), one zip per chapter.
Same choice order as the live course. Usage: python3 tools/adapt_dec26.py <folder with fb-3B-23xx_s.png>"""
import csv, glob, html, json, os, re, sys, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import adapt_thin as T
R = T.ROOT; T.IMG = sys.argv[1]; P = json.load(open(R + '/adapt/adapt_added_2026-12-26.json'))
B = {q['id']: q for f in glob.glob(R + '/bank/*.json') for q in json.load(open(f))}
T.ALT = {f'{i}_s': p['alt'] for i, p in P.items() if p.get('alt')}; meta = {i: {'s': f'{i}_s.png'} for i, p in P.items() if p.get('alt')}
lic = zipfile.ZipFile(R + '/adapt/CHEM3B_Ch14_nov5_QTI.zip').read('LICENSE.txt')
plain = lambda s: html.unescape(re.sub('<[^>]+>', '', str(s)))
f = R + '/adapt/CHEM3B_ADAPT_question_list.csv'; rows = list(csv.reader(open(f, encoding='utf-8-sig', newline=''))); names = {r[0]: r[1] for r in rows[1:]}; have = {r[2] for r in rows}
for ch in sorted({p['ch'] for p in P.values()}):
    ids = [i for i in P if P[i]['ch'] == ch]; z, n, k = T.build(f'CHEM3B_Ch{ch:02d}_dec26_QTI', f'CHEM 3B Chapter {ch} questions added December 2026', [B[i] for i in ids], meta)
    with zipfile.ZipFile(z, 'a', zipfile.ZIP_DEFLATED) as o: o.writestr('LICENSE.txt', lic)
    at = max(j for j, r in enumerate(rows) if r[0] == str(ch)) + 1
    rows[at:at] = [[str(ch), names[str(ch)], i, B[i]['t'], str(B[i]['d']), plain(B[i]['q']), plain(B[i]['c'][0]), ' | '.join(plain(c) for c in B[i]['c'][1:]), plain(B[i]['w'])] for i in ids if i not in have]
    print(ch, n, k, os.path.basename(z))
with open(f, 'w', newline='', encoding='utf-8-sig') as o: csv.writer(o).writerows(rows)
print('list rows', len(rows) - 1)
