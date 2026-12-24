"""Batch GG: the older small structures of Chapters 1 to 7, the alcohol map (4.5) and NADH (5.4) put on the page copies (private copies only).
python3 tools/batchGG_build.py <repo clone> <folder with batchGG_sizes.json and tools/>   reads pages/live, writes preview/<id>.html and batchGG.json"""
import re, json, hashlib, html, os, sys
R, O = sys.argv[1:3]
os.makedirs(O + '/preview', exist_ok=True)
A = json.load(open(O + '/tools/batchGG_alts.json'))
FROM = json.load(open(O + '/tools/batchGG_from.json'))      # drawing -> file name of the picture it replaces
SIZE = json.load(open(O + '/batchGG_sizes.json'))
B = 'https://itsdrdan.github.io/textbook/figures/batchGG/'
CR = '(Diagram: Daniel Kwasniewski, CC BY 4.0.)'
HINT = '<span class="fig-scroll-hint" style="display:none">Swipe sideways to see the whole figure.</span>'
S = {}
OLD = {}
COUNT = {}


def scroll(name, alt, w, cls, hint=HINT):
    lab = ' '.join(alt.split()[:9]) + '&hellip;'
    return (f'{hint}<div class="fig-scroll" tabindex="0" role="region" aria-label="Scroll sideways: {lab}"><img class="{cls}" alt="{alt}" width="{w}" '
            f'style="max-width:100%;height:auto;" src="{B}{name}.svg" /></div>')


def page(p):
    if p not in S:
        S[p] = OLD[p] = open(f'{R}/pages/live/{p}.html', newline='', encoding='utf-8').read()
        COUNT[p] = 0


def find(p, f):
    m = [x for x in re.finditer(r'<img[^>]*>', S[p]) if re.search(r'src="[^"]*/' + re.escape(f) + '"', x.group(0))]
    assert m, (p, f)
    return m


def put(p, a, b, new):
    S[p] = S[p][:a] + new + S[p][b:]


# 1. the small structures: same place, same alt text unless batchGG_alts.json changes it
for n, f in FROM.items():
    p = n[1:].split('-')[0]
    page(p)
    w, h = SIZE[n]
    k = 0
    while True:                                             # a picture can stand on its page twice
        m = [x for x in re.finditer(r'<img[^>]*>', S[p]) if re.search(r'src="[^"]*/' + re.escape(f) + '"', x.group(0))]
        if not m:
            break
        x = m[0]
        alt = re.search(r'alt="([^"]*)"', x.group(0)).group(1)
        for a, b in A['changes'].get(n, []):
            if k == 0:
                assert alt.count(a) == 1, (n, a, alt)
                alt = alt.replace(a, b)
        if w <= 480:
            put(p, x.start(), x.end(), f'<img alt="{alt}" width="{w}" height="{h}" style="max-width:100%;height:auto;margin:6px 0;" src="{B}{n}.svg" />')
        else:
            new = scroll(n, alt, w, 'fig-w480' if w < 510 else 'fig-w540')
            q = re.match(r'\s*</p>', S[p][x.end():])
            o = re.search(r'<p class="mt-align-center">\s*$', S[p][:x.start()])
            if o and q:
                put(p, o.start(), x.end() + q.end(), '<figure class="figure">' + new + '</figure>')
            else:
                assert S[p].rfind('<figure', 0, x.start()) > S[p].rfind('</figure>', 0, x.start()), n
                put(p, x.start(), x.end(), new)
        k += 1
        COUNT[p] += 1
    assert k, (n, f)

# 2. the credit of a figure whose pictures are now all ours
BALL = re.compile(r'\(Figure from <em>The Basics of General, Organic, and Biological Chemistry</em> by Ball, Hill and Scott, CC BY-NC-SA 3\.0\.\)')
for p in S:
    def credit(m):
        g = m.group(0)
        im = re.findall(r'<img[^>]*>', g)
        return BALL.sub(CR, g) if im and all('batchGG/' in i for i in im) else g
    S[p] = re.sub(r'<figure[^>]*>(?:(?!</?figure).)*</figure>', credit, S[p], flags=re.S)

m = '(Figure from <em>Introduction to Organic and Biochemistry</em> (Malik), public domain.)'    # cis- and trans-but-2-ene: both redrawn
assert S['597106'].count(m) == 1
S['597106'] = S['597106'].replace(m, CR)

# 3. 4.5, Figure 1: the alcohol map
page('597094')
x = find('597094', 'alcohol-reactions.jpg')
assert len(x) == 1
a = S['597094'].rfind('<figure', 0, x[0].start())
b = S['597094'].index('</figure>', a) + 9
cap = ('Figure \\(\\PageIndex{1}\\): Reactions of Alcohols. Oxidation and dehydration of alcohols are considered here. The atoms that leave or change are shaded; '
       'R, R&prime; and R&Prime; stand for carbon groups. ' + CR)
put('597094', a, b, '<figure class="figure">' + '\n'.join(scroll(n, html.escape(A[n]), 680, 'fig-w780', '' if i else HINT) for i, n in enumerate(('alcohol-oxidation', 'alcohol-dehydration', 'alcohol-ester'))) + f'\n<figcaption>{cap}</figcaption>\n</figure>')
COUNT['597094'] += 1

# 4. 5.4: NADH gives up hydrogen
page('597105')
x = find('597105', 'clipboard_e088725e6d635758cd3fd48997501f928.png')
assert len(x) == 1
a = S['597105'].rfind('<p class="mt-align-center">', 0, x[0].start())
b = S['597105'].index('</p>', a) + 4
assert S['597105'][a:x[0].start()].strip() == '<p class="mt-align-center">' and S['597105'][x[0].end():b].strip() == '</p>'
cap = ('Top: NADH. Bottom: only the shaded ring changes when NADH gives two H atoms to a C=O group. One H atom comes from the ring and the other from H<sup>+</sup>, '
       'and the ring becomes the NAD<sup>+</sup> form. ' + CR)
put('597105', a, b, '<figure class="figure">' + scroll('nadh-whole', html.escape(A['nadh-whole']), 480, 'fig-w540') + '\n' + scroll('nadh-change', html.escape(A['nadh-change']), 680, 'fig-w780', '') + f'\n<figcaption>{cap}</figcaption>\n</figure>')
COUNT['597105'] += 1

# 5. the swipe-hint style where a page has none yet
st = re.search(r'<style type="text/css">/\*<!\[CDATA\[\*/\.fig-scroll-hint.*?</style>', open(f'{R}/pages/live/597216.html', newline='', encoding='utf-8').read(), re.S).group(0)
for p in S:
    if 'fig-scroll-hint' in S[p] and not re.search(r'<style[^>]*>(?:(?!</style>).)*\.fig-scroll-hint', S[p], re.S):
        S[p] = S[p].rstrip('\n') + '\n' + st + '\n'
        print('style block added to', p)

h = lambda x: hashlib.sha256(x.encode()).hexdigest()
J = {'batch': 'GG', 'pages': {}}
for p in sorted(S):
    open(f'{O}/preview/{p}.html', 'w', newline='', encoding='utf-8').write(S[p])
    J['pages'][p] = {'before': h(OLD[p]), 'after': h(S[p])}
json.dump(J, open(f'{O}/batchGG.json', 'w'), indent=1)
json.dump(COUNT, open(f'{O}/batchGG_counts.json', 'w'))
print(len(S), 'pages,', sum(COUNT.values()), 'pictures replaced')
