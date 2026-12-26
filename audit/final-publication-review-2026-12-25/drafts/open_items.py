"""Lists the audit items that were still open before batch 4, with their suggested edits, and whether the quoted text is still live. Usage: python3 open_items.py <chapter,...>"""
import csv, json, re, glob, sys, os
D = os.path.dirname(os.path.abspath(__file__)); A = D + '/../'; ROOT = A + '../../'
IDS = set(json.load(open(A + 'drafts/batch4_outcomes.json')))  # the 349 items open when batch 4 was drafted
R = [r for r in csv.DictReader(open(A + 'MASTER_AUDIT_LOG.csv', encoding='utf-8-sig', newline='')) if r['ID'] in IDS]
F = {}
for f in glob.glob(A + 'work/findings/*.json') + glob.glob(A + 'work/curriculum/*.json'):
    d = json.load(open(f)); L = d if isinstance(d, list) else d.get('findings', [])
    for i, x in enumerate(L, 1): F[x.get('id') or f'{os.path.basename(f)[:-5]}-F{i:03d}'] = x
V = {}
for f in glob.glob(A + 'work/verify_out/*.json'):
    d = json.load(open(f)); L = d if isinstance(d, list) else d.get('verdicts', d.get('results', []))
    for x in L: V[x.get('id')] = x
DONE3 = set('''cur-a-F001 ch01-b-F025 cur-a-F047 ch02-a-F008 ch02-a-F018 cur-a-F014 ch03-a-F002 ch04-c-F008 cur-a-F036 ch05-a-F009 ch06-a-F036 ch06-b-F022 ch06-b-F025 ch06-c-F015 cur-b-F046 ch07-a-F015 ch07-b-F004 ch07-b-F017 ch07-b-F018 ch07-b-F034 ch08-a-F011 ch08-a-F018 ch09-b-F017 ch10-b-F039 ch10-c-F009 cur-b-F042 cur-b-F043 ch11-a-F008 cur-c-F037 ch12-a-F029 ch12-c-F015 cur-c-F038 cur-c-F040 cur-c-F041 cur-c-F042 ch13-a-F051 cur-c-F046 ch14-a-F033 ch14-b-F005 ch15-a-F015 ch15-b-F006 ch15-c-F003'''.split())
if __name__ == '__main__':
    c = lambda s, n: re.sub(r'\s+', ' ', s or '')[:n]
    for r in R:
        if r['ID'] in DONE3 or r['Chapter'] not in sys.argv[1].split(','): continue
        x = F[r['ID']]; o, n = x.get('old') or '', x.get('new') or ''; v = V.get(r['ID'], {})
        if v.get('new'): o, n = v.get('old') or o, v['new']
        f = r['File']; p = ROOT + f; live = open(p, encoding='utf-8').read() if os.path.isfile(p) else ''
        st = f'live x{live.count(o)}' if o else 'no edit'
        print(f"\n[{r['ID']}] {r['Severity'][:3]} {r['Category'][:5]} p{r['Page id']} {r['Section'][:22]} {r['Bank item']} ({st})\n I: {c(r['Issue'], 480)}")
        if o and n: print(' OLD:', c(o, 420), '\n NEW:', c(n, 520))
        else: print(' F:', c(r['Proposed fix'], 520))
        print(' 2:', c(r['Second check: reason'], 260))
