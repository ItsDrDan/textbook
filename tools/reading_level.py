"""Reading-level scan of the CHEM 3B book (2026-12-03).

Scores every paragraph and list item on the teaching pages in pages/live/ and writes
audit/reading_level_2026-12-03/ (pages.csv, paragraphs.csv, SUMMARY.md).

Two grades per paragraph (Flesch-Kincaid grade level):
  fk      the usual formula on all words.
  fk_adj  the same, but every word that is a course term (a Glossary entry on page 488232, or a word
          from a chemical name) counts as 1 syllable. Students must learn those words anyway, so fk_adj
          measures the prose around them: sentence length and everyday long words. This is the number
          to rank rewrites by.
Each paragraph is tagged 'own' (after the Lecture Connection heading, or a Dr. Dan box) or 'inherited'
(source text above it), so the scan shows where hard prose comes from.

Run: python3 tools/reading_level.py [output folder under audit/, default reading_level_2026-12-03]
"""
import csv, html, os, re, statistics
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys
OUT = os.path.join(ROOT, 'audit', sys.argv[1] if len(sys.argv) > 1 else 'reading_level_2026-12-03')

# ---------- page list (current titles) ----------
titles = {}
for line in open(os.path.join(ROOT, 'pages', 'LIVE_SNAPSHOT.md'), encoding='utf-8'):
    m = re.match(r'\| \[(\d+)\]\(live/\d+\.html\) \| (.*) \|$', line.strip())
    if m:
        titles[m.group(1)] = m.group(2)
SKIP = re.compile(r'Chapter Guide|Practice Problems|Practice Games|Glossary|Index|Front Matter|Back Matter|TitlePage|InfoPage|'
                  r'Table of Contents|Licensing|Detailed Licensing|About|Course Outline|For Instructors|How to Use|Accessibility|'
                  r'Key Terms|^\d+: ', re.I)
teach = {p: t for p, t in titles.items() if re.match(r'\d+\.\d+: ', t) and not SKIP.search(t)}


# ---------- glossary terms ----------
def glossary_words():
    t = open(os.path.join(ROOT, 'pages', 'live', '488232.html'), encoding='utf-8').read()
    words = set()
    for term in re.findall(r'<(?:strong|b|dt)[^>]*>(.*?)</(?:strong|b|dt)>', t, re.S):
        for w in re.findall(r"[A-Za-z]+", html.unescape(re.sub('<[^>]+>', '', term))):
            if len(w) > 3:
                words.add(w.lower())
    return words


GLOSS = glossary_words()
CHEM = re.compile(r'(meth|eth|prop|but|pent|hex|hept|oct|non|dec|yl|ol|al|one|oic|ate|ide|ine|ase|ose|ene|yne|amide|amine|'
                  r'phosph|glyc|carb|hydr|ox|nitr|sulf|chlor|brom|fluor|iod|cyclo|nucle|ribo|lipid|prote|pept|enzym|amino|acetyl|'
                  r'coenzyme|mito|cyto|lys|kin)', re.I)


def is_term(w):
    lw = w.lower()
    if lw in GLOSS or lw.rstrip('s') in GLOSS:
        return True
    # chemical-looking long words (names of compounds, enzymes, organelles)
    return len(lw) >= 9 and bool(CHEM.search(lw))


def syllables(w):
    w = w.lower()
    if len(w) <= 3:
        return 1
    w = re.sub(r'(?:[^laeiouy]es|ed|[^laeiouy]e)$', '', w)
    w = re.sub(r'^y', '', w)
    return max(1, len(re.findall(r'[aeiouy]{1,2}', w)))


ABBR = re.compile(r'\b(e\.g|i\.e|etc|vs|Fig|approx|ca|Dr|no)\.', re.I)


def sentences(text):
    text = ABBR.sub(lambda m: m.group(0).replace('.', ''), text)
    text = re.sub(r'(\d)\.(\d)', r'\1\2', text)
    text = re.sub(r'([.!?)])\d{1,2}(?:,\d{1,2})*(?=\s)', r'\1', text)   # footnote numbers after a sentence
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z(“"])', text)
    return [s for s in parts if re.search(r'[A-Za-z]{2}', s)]


def grade(text):
    sents = sentences(text)
    words = re.findall(r"[A-Za-z][A-Za-z'’-]*", text)
    if not sents or len(words) < 1:
        return None
    syl = sum(syllables(w) for w in words)
    syl_adj = sum(1 if is_term(w) else syllables(w) for w in words)
    wps = len(words) / len(sents)
    fk = 0.39 * wps + 11.8 * syl / len(words) - 15.59
    fka = 0.39 * wps + 11.8 * syl_adj / len(words) - 15.59
    longest = max(len(re.findall(r"[A-Za-z][A-Za-z'’-]*", s)) for s in sents)
    return dict(words=len(words), sents=len(sents), wps=round(wps, 1), fk=round(fk, 1), fk_adj=round(fka, 1), longest=longest)


# ---------- paragraph extraction ----------
class Grab(HTMLParser):
    """Collects text of <p>, <li>, <dd> blocks (outermost only) with their source offsets, and whether a
    'Lecture Connection' heading or a Dr. Dan box has been passed."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.cur, self.blocks, self.own, self.skip = [], None, [], False, 0
        self.heading = None

    def handle_starttag(self, tag, a):
        a = dict(a)
        cls = a.get('class') or ''
        if tag in ('script', 'style', 'figcaption', 'table', 'math', 'svg'):
            self.skip += 1
        if tag in ('h2', 'h3', 'h4'):
            self.heading = []
        if tag in ('p', 'li', 'dd') and self.cur is None and not self.skip:
            self.cur = {'tag': tag, 'text': [], 'pos': self.getpos(), 'own': self.own or 'box-note' in ' '.join(self.stack),
                        'cls': cls}
        self.stack.append(tag + '.' + cls if tag == 'div' else tag)
        if tag == 'div' and ('box-note' in cls or 'valley-connection' in cls or 'clinical' in cls):
            pass

    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'figcaption', 'table', 'math', 'svg') and self.skip:
            self.skip -= 1
        if tag in ('h2', 'h3', 'h4') and self.heading is not None:
            h = ''.join(self.heading)
            if 'Lecture Connection' in h:
                self.own = True
            self.heading = None
        if self.cur is not None and tag == self.cur['tag']:
            self.cur['end'] = self.getpos()
            self.blocks.append(self.cur)
            self.cur = None
        # pop to matching tag
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i].split('.')[0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, d):
        if self.heading is not None:
            self.heading.append(d)
        if self.cur is not None and not self.skip:
            self.cur['text'].append(d)


def clean(t):
    t = re.sub(r'\\\(.*?\\\)', ' X ', t, flags=re.S)   # inline MathJax -> one word
    t = re.sub(r'\\\[.*?\\\]', ' ', t, flags=re.S)
    t = re.sub(r'\s+', ' ', t).strip()
    return t


def main():
    os.makedirs(OUT, exist_ok=True)
    prows, rows = [], []
    for pid, title in sorted(teach.items(), key=lambda kv: [int(x) for x in kv[1].split(':')[0].split('.')]):
        src = open(os.path.join(ROOT, 'pages', 'live', pid + '.html'), encoding='utf-8').read()
        g = Grab()
        g.feed(src)
        lines = src.split('\n')
        allw = {'own': [], 'inherited': []}
        for b in g.blocks:
            text = clean(''.join(b['text']))
            if len(re.findall(r'[A-Za-z]+', text)) < 25:   # skip short items (labels, list fragments)
                continue
            if re.match(r'(Answer|Solution|Check|Problem|Jump to|Experiment \d|Workshop|Lab manual|Virtual lab)\b', text):
                continue
            if len(re.findall(r'\([a-h]\)', text)) >= 3:   # exercise prompts with parts (a), (b), (c)
                continue
            s = grade(text)
            if not s:
                continue
            kind = 'own' if b['own'] else 'inherited'
            allw[kind].append((s['words'], s['fk'], s['fk_adj']))
            rows.append(dict(page=pid, section=title.split(':')[0], title=title, line=b['pos'][0], kind=kind, **s, text=text))
        row = dict(page=pid, section=title.split(':')[0], title=title)
        for k in ('inherited', 'own'):
            w = sum(x[0] for x in allw[k])
            row[k + '_words'] = w
            row[k + '_fk'] = round(sum(x[0] * x[1] for x in allw[k]) / w, 1) if w else ''
            row[k + '_fk_adj'] = round(sum(x[0] * x[2] for x in allw[k]) / w, 1) if w else ''
        prows.append(row)

    with open(os.path.join(OUT, 'pages.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(prows[0]))
        w.writeheader()
        w.writerows(prows)
    rows.sort(key=lambda r: -r['fk_adj'])
    with open(os.path.join(OUT, 'paragraphs.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    # summary numbers
    def wavg(rs, key):
        tw = sum(r['words'] for r in rs)
        return round(sum(r['words'] * r[key] for r in rs) / tw, 1)
    own = [r for r in rows if r['kind'] == 'own']
    inh = [r for r in rows if r['kind'] == 'inherited']
    print('paragraphs', len(rows), 'own', len(own), 'inherited', len(inh))
    print('book fk', wavg(rows, 'fk'), 'fk_adj', wavg(rows, 'fk_adj'))
    print('own fk', wavg(own, 'fk'), 'adj', wavg(own, 'fk_adj'), '| inherited fk', wavg(inh, 'fk'), 'adj', wavg(inh, 'fk_adj'))
    print('paragraphs fk_adj >= 14:', sum(r['fk_adj'] >= 14 for r in rows), ' >= 16:', sum(r['fk_adj'] >= 16 for r in rows))
    print('sentences over 40 words (paragraphs containing):', sum(r['longest'] > 40 for r in rows))
    return rows, prows


if __name__ == '__main__':
    main()
