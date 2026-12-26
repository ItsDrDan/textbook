"""Updates index.html and README.md after new chapter PDFs are in pdf/. Usage: python3 tools/update_download_page.py MANIFEST.json FULL_BYTES VERSION "Month Year" "Month D, YYYY" """
import sys, re, json, os
man, full, ver, when, day = sys.argv[1:6]; R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); M = json.load(open(man))
f = os.path.join(R, 'index.html'); s = open(f, encoding='utf-8').read()
def sub(pat, new, s):
    s, n = re.subn(pat, new, s); assert n == 1, (n, pat); return s
total = max(m['last'] for m in M.values())
s = sub(r'· Version [\d.]+, \w+ \d{4}</p>', f'· Version {ver}, {when}</p>', s)
s = sub(r'Full book PDF <small>[^<]*</small>', f'Full book PDF <small>{total:,} pp · about {round(int(full)/1e6)} MB</small>', s)
s = sub(r'were cut from the [^<]*? compile\.', f'were cut from the {day} compile.', s)
for b, m in M.items():
    assert os.path.getsize(os.path.join(R, 'pdf', b + '.pdf')) == m['bytes'], b
    pat = re.compile(r'<li class="lab[^>]*>(?:(?!</li>).)*?href="pdf/' + b + r'\.pdf">(?:(?!</li>).)*?</li>', re.S); x = pat.findall(s); assert len(x) == 1, (b, len(x))
    y = sub(r'pp\. \d+–\d+', f"pp. {m['first']}–{m['last']}", x[0])
    if re.search(r'· \d+ pages', y): y = sub(r'· \d+ pages', f"· {m['pages']} pages", y)
    y = sub(r'PDF <small>[\d.]+ MB</small>', f"PDF <small>{m['bytes']/1e6:.1f} MB</small>", y); s = s.replace(x[0], y)
open(f, 'w', encoding='utf-8').write(s)
iso = __import__('datetime').datetime.strptime(day, '%B %d, %Y').strftime('%Y-%m-%d')
f = os.path.join(R, 'README.md'); t = open(f, encoding='utf-8').read(); t = sub(r'(LibreTexts full-book compile of )\d{4}-\d\d-\d\d', r'\g<1>' + iso, t); open(f, 'w', encoding='utf-8').write(t)
print('updated', total, 'pages,', len(M), 'files')
