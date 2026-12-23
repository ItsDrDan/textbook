"""Batch FC (2026-12-23): in-section practice from the final review. Works on a private clone, publishes nothing.
Reads boxes.py (written Practice boxes) and qs.py (new bank questions); writes edits.json, hashes.json, preview/, bank/, t/, and qr list."""
import json, glob, re, hashlib, os, html, sys, urllib.parse
S = '/private/tmp/claude-501/s/182245962834/scratchpad/'; R = S + 'pub/'; O = S + 'fc/out/'
sys.path.insert(0, S + 'fc'); from boxes import BOX; from qs import Q
for d in ('preview', 'bank', 't', 'qr'): os.makedirs(O + d, exist_ok=True)
def fm(s):
    def f(m):
        x = m.group(1).replace('_n', '<sub><i>n</i></sub>') if False else m.group(1)
        x = re.sub(r'\^(\d+|[+−])', r'<sup>\1</sup>', x)
        x = re.sub(r'C_nH_2n([+−]2)?', lambda k: 'C<sub><em>n</em></sub>H<sub>2<em>n</em>%s</sub>' % (k.group(1) or ''), x)
        return re.sub(r'(?<=[A-Za-z)])(\d+)(?![^<]*</su[bp]>)', r'<sub>\1</sub>', x)
    return re.sub(r'\{([^{}]*)\}', f, s)
ent = lambda s: ''.join(c if ord(c) < 128 else {'–':'&ndash;','—':'&mdash;','°':'&deg;','≡':'&equiv;','→':'&rarr;','α':'&alpha;','β':'&beta;','−':'&minus;','×':'&times;','’':'&rsquo;','“':'&ldquo;','”':'&rdquo;','′':'&prime;'}[c] for c in s)
P = lambda s: ent(fm(s))
# ---------- bank
bank = {os.path.basename(f)[:-5]: json.load(open(f, encoding='utf-8')) for f in sorted(glob.glob(R + 'bank/*.json'))}
have = {q['q'] for d in bank.values() for q in d}; nid = max(int(q['id'][-4:]) for d in bank.values() for q in d); NEW = {}; new = []
for t, sec, d, stem, c, h, w, x, st in Q:
    nid += 1; i = 'fb-3B-%04d' % nid
    if st is None: assert fm(stem) not in have, stem
    assert len(c) == 4 == len(set(c)) and len(x) == 3 and '<b>' in w, stem
    q = {'t': t, 'q': fm(stem), 'c': [fm(k) for k in c], 'h': fm(h), 'w': fm(w), 'k': 0, 'd': d, 'id': i, 'x': [None] + [fm(k) for k in x], 'sec': sec}
    if st: q['s'] = st
    bank[t].append(q); NEW.setdefault(sec, []).append(i); new.append(q)
for t, d in bank.items(): open(O + 'bank/%s.json' % t, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
json.dump(new, open(O + 'new_questions.json', 'w'), ensure_ascii=False, indent=1)
TOP = {q['id']: t for t, d in bank.items() for q in d}
N = lambda *a: ['fb-3B-%s' % k for s in a for k in s.split()]
n = lambda *secs: [i for s in secs for i in NEW[s]]
# ---------- new Try It sets: page, title, sentence, ids
TRY = {
 '597060': ('Structural formulas', 'Match condensed, line and expanded formulas.', N('0009 0010 0404 0405 0535 0536 0537 0538 0539 0540 0541 0542 0543 0544 0545 0546 0547 0548 0549 0550')),
 '597068': ('Read and classify carbons', 'Read condensed and line formulas and classify each carbon.', N('0014 2061 2062 2063 0548 0913')),
 '597073': ('Naming cycloalkanes', 'Name rings with one, two and three groups.', N('0017 0918') + n('2.9')),
 '597079': ('Cis and trans alkenes', 'Decide which alkenes have cis and trans isomers, and name them.', N('0016 0211 0216 0218 0353 0396 0573 0574 0575 0576 0577 0578 0579 0580 0921')),
 '597083': ('Alkynes', 'Name alkynes and predict their products.', N('0026 0349 0621 0657')),
 '597084': ('Reactions of benzene', 'Choose the reagents and predict the products of halogenation, nitration and sulfonation.', N('0029 0034 0414 0525 0526 0715 0716 0717 0718 0719') + n('3.7')),
 '597096': ('Phenols', 'Name phenols and compare them with alcohols.', N('0040 0041 0413 0640') + n('4.7')),
 '597110': ('Making carboxylic acids', 'Go up and down the oxidation ladder.', N('2008') + n('6.2')),
 '597111': ('Properties of carboxylic acids', 'Rank acids and explain their boiling points and solubility.', N('0076 0408 0907 2003 2004')),
 '597130': ('Polyesters and polyamides', 'Name the links and find the monomers.', N('0089') + n('7.10')),
 '597136': ('Important hexoses', 'Identify D-glucose, D-galactose and D-fructose.', N('0093 0415 0724 0725 0726')),
 '597147': ('Phospholipids and sphingolipids', 'Tell glycerophospholipids, sphingomyelin and cerebrosides apart.', N('0109 0110 0432 0856')),
 '597156': ('Reactions of amino acids', 'Disulfide bonds and the ninhydrin and biuret tests.', N('0448 0757 0863 2106 2107 2108')),
 '597157': ('Peptides', 'Name peptides, count peptide bonds and find the ends.', N('0118 0119 0120 0273 0441 0442 0447 0751 0752 0866 0867 0953 2091')),
 '597159': ('Levels of structure and primary structure', 'Sort the levels of structure and compare sequences.', N('0121 0126') + n('10.5', '10.6')),
 '597160': ('Secondary structure', 'Helices, sheets and what holds them together.', N('0122 0193 0276 0869')),
 '597161': ('Tertiary structure', 'Name the interaction between two side chains.', N('0123 0127 0277 0440 0445 0862 0951 0981')),
 '597162': ('Hemoglobin and quaternary structure', 'Subunits, oxygen binding and what can go wrong.', N('0124 0194 0278 0444 0872 0873')),
 '597163': ('Denaturation', 'Decide what each treatment breaks.', N('0125 0340 0443 0868 2111')),
 '597182': ('Viruses and genetic engineering', 'Virus types, recombinant DNA and PCR.', N('0150 0293 2097 2098 2099') + n('12.8', '12.9')),
 '597197': ('Gluconeogenesis and the Cori cycle', 'Trace glucose, lactate and ATP between muscle and liver.', N('0162 0964 1012 2021 2029') + n('13.8')),
 '597211': ('Digesting and carrying fat', 'Bile salts, lipase and lipoproteins.', N('0176 0342 2045 2046') + n('15.1')),
 '597215': ('Protein digestion and nitrogen balance', 'Follow amino acids into and out of the pool.', N('0305 0307 2056 2057 2103 2104 2105')),
 '597208': ('Transamination and deamination', 'Predict the products and name the coenzymes.', N('0155 2051 2052 2060')),
}
# ---------- new questions added to Try It sets that already exist: page -> (index of the set, ids)
EXT = {'597069': [(0, n('2.5'))], '597092': [(0, n('3.3', '4.3'))], '597102': [(0, n('5.1'))], '597137': [(0, n('8.4')), (1, n('8.4'))],
       '597202': [(0, n('14.3'))], '597203': [(0, n('14.4'))], '597207': [(0, n('15.3', '15.1'))], '597209': [(0, n('15.4')), (1, n('15.4'))]}
B = 'https://itsdrdan.github.io/textbook/'; T = 'itsdrdan.github.io/textbook/t/'
tpl = '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Open the practice</title><meta http-equiv="refresh" content="0; url={a}"><script>location.replace("{u}")</script></head><body style="font-family:system-ui,sans-serif;padding:24px"><p><a href="{a}">Open the practice</a></p></body></html>\n'
def tryit(p, title, say, ids):
    assert len(ids) == len(set(ids)) >= 4 and all(i in TOP for i in ids), p
    ts = ','.join(sorted({TOP[i] for i in ids})); u = B + 'practice.html?t=%s&ids=%s&n=10&title=%s' % (ts, ','.join(ids), urllib.parse.quote(title)); a = u.replace('&', '&amp;'); code = p + 'p'
    assert not os.path.exists(R + 't/%s.html' % code); open(O + 't/%s.html' % code, 'w').write(tpl.format(a=a, u=u)); QR.append(code)
    return (f'<div class="box-note" style="border-left:6px solid #86509b;">\n<p class="boxtitle">Try It: {title}</p>\n<p>{ent(say)} Your progress is saved in this browser.</p>\n'
            f'<p><iframe src="{a}" width="100%" height="620" style="border:0;border-radius:12px;background:#f5f6fb;" title="Try It: {title}" loading="lazy"></iframe></p>\n'
            f'<div class="hideprint dd-noprint">\n<p style="font-size:0.9em;">Not loading? <a style="text-decoration:underline" href="{a}" target="_blank" rel="noopener">Open this practice in a new tab</a>.</p>\n</div>\n'
            f'<div class="showprint" style="font-size:0.9em;overflow:hidden;"><img src="{B}qr/{code}.svg" alt="QR code for {T}{code}" width="96" height="96" style="float:right;width:96px;height:96px;margin:0 0 6px 12px;" /><p>This practice runs online. Scan the QR code or go to <strong>{T}{code}</strong>.</p></div>\n</div>\n')
def box(sec, intro, parts, check):
    ol = '<ol style="list-style-type: lower-alpha;">'; ans = ol + ''.join('<li>%s</li>' % P(a) for _, a in parts) + '</ol><p><strong>Check.</strong> %s</p>' % P(check)
    b = (f'<div class="box-exercise">\n<p class="boxtitle">Practice {sec}</p>\n<p>{P(intro)}</p>{ol}' + ''.join('<li>%s</li>' % P(q) for q, _ in parts) +
         f'</ol>\n<div class="hideprint answer-inline"><details class="hideprint"><summary>Answer</summary><div>{ans}</div></details></div>\n</div>\n')
    return b, f'<div class="answer-key-item"><p style="page-break-after:avoid;break-after:avoid"><strong>Practice {sec}</strong></p><div>{ans}</div></div>\n'
def close(t, i):
    """index just before the </div> that closes the div opening at i"""
    d = 0
    for m in re.finditer(r'<(/?)div\b[^>]*>', t[i:]):
        d += -1 if m.group(1) else 1
        if d == 0: return i + m.start()
sha = lambda s: hashlib.sha256(s.encode()).hexdigest()
QR, ED, HS = [], {}, {}; secof = {p: s for s, (p, *_) in BOX.items()}
for p in sorted(set(TRY) | set(EXT) | set(secof)):
    t0 = t = open(R + 'pages/live/%s.html' % p, encoding='utf-8').read(); ed = []
    def sub(old, neu, note):
        global t
        assert t.count(old) == 1, (p, note, t.count(old)); t = t.replace(old, neu); ed.append({'old': old, 'new': neu, 'count': 1, 'note': note})
    ins = ''
    if p in secof: b, key = box(secof[p], *BOX[secof[p]][1:]); ins += b
    if p in TRY: ins += tryit(p, *TRY[p])
    if ins:
        anc = [m.group(0) for m in re.finditer(r'<p[^>]*>(?:<em>)?(?:Written by Daniel Kwasniewski|Lecture Connection by Daniel Kwasniewski)[^<]{0,40}', t)]
        assert len(anc) == 1, (p, anc); sub(anc[0], ins + anc[0], 'practice before the attribution line')
    if p in secof:
        k = t.find('<div class="showprint answer-key">')
        if k >= 0:
            m = t.index('<div class="mt-section">', k); e = close(t, m); old = t[e - 90:e + 12]; assert t.count(old) == 1, (p, 'key tail'); sub(old, old[:90] + key + old[90:], 'print answer key')
        else:
            r = t.index('<div class="hideprint dd-noprint dd-report"'); e = close(t, r) + 6; old = t[r:e]
            sub(old, old + '\n<div class="showprint answer-key"><div class="mt-section"><h2 class="editable">Answers</h2>\n' + key + '</div></div>\n', 'print answer key (new)')
    if p in EXT:
        fr = list(dict.fromkeys(re.findall(r'<iframe src="([^"]*practice\.html\?[^"]*)"', t)))
        for ix, ids in EXT[p]:
            src = fr[ix]; m = re.search(r'\?t=([^&]*)&amp;ids=([^&]*)', src); all_ = m.group(2).split(',') + [i for i in ids if i not in m.group(2)]
            ns = src.replace(m.group(0), '?t=%s&amp;ids=%s' % (','.join(dict.fromkeys(m.group(1).split(',') + [TOP[i] for i in ids])), ','.join(all_)))
            sub('<iframe src="%s"' % src, '<iframe src="%s"' % ns, 'add new questions to the set'); sub('href="%s"' % src, 'href="%s"' % ns, 'same, new-tab link')
            hit = [f for f in glob.glob(R + 't/%s*.html' % p) if src in open(f).read()]; assert len(hit) == 1, (p, ix, hit)
            open(O + 't/' + os.path.basename(hit[0]), 'w').write(tpl.format(a=ns, u=ns.replace('&amp;', '&')))
    assert t.count('<div') - t.count('</div') == t0.count('<div') - t0.count('</div'), p
    ED[p] = ed; HS[p] = {'before': sha(t0), 'after': sha(t)}; open(O + 'preview/%s.html' % p, 'w', encoding='utf-8').write(t)
json.dump({'batch': 'FC', 'date': '2026-12-23', 'edits': ED}, open(O + 'edits.json', 'w'), indent=1); json.dump(HS, open(O + 'hashes.json', 'w')); json.dump(QR, open(O + 'qr/list.json', 'w'))
print('pages', len(ED), 'edits', sum(map(len, ED.values())), 'boxes', len(BOX), 'parts', sum(len(v[2]) for v in BOX.values()), 'new Try Its', len(TRY), 'sets extended', sum(map(len, EXT.values())), 'new questions', len(new), new[0]['id'], new[-1]['id'])
