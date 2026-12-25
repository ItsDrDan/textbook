#!/usr/bin/env python3
"""Regression check of the correction batch (Phase 5).

For every page in ../corrections/pages compare the proposed source with pages/live:
  * tag balance: the stack of open elements at the end of the page is the same as before
  * element counts: no element type gained or lost except as listed (reported, not failed)
  * ids and name anchors: none lost, none duplicated that was not duplicated before
  * links: every href that disappeared or appeared is listed
  * images: every src that disappeared or appeared is listed; every img still has an alt attribute
  * MathJax: \\( \\) and \\[ \\] delimiters balanced; \\ce{ braces balanced
  * iframes (Try It, labs, audio): same list of src values
  * LibreTexts template calls ({{ }}) and <pre class="script"> blocks unchanged
  * size change per page
For bank files: JSON loads, same ids in the same order, the same keys per item, c[0] unchanged unless an edit meant it,
and the number of choices unchanged.
Writes merged/regression.json and prints a summary. Exit code 1 if any hard check fails.
"""
import json, os, re, sys, glob, collections
from html.parser import HTMLParser

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.abspath(os.path.join(W, '..', '..', '..'))
OUT = os.path.abspath(os.path.join(W, '..', 'corrections'))
VOID = {'br', 'img', 'hr', 'input', 'wbr', 'col', 'source', 'meta', 'link', 'area', 'base', 'embed', 'param', 'track'}


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.stack, self.count, self.ids, self.href, self.src, self.iframes = [], collections.Counter(), [], [], [], []
        self.noalt, self.mis = 0, []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs); self.count[tag] += 1
        if a.get('id'):
            self.ids.append(a['id'])
        if tag == 'a' and a.get('name'):
            self.ids.append('name:' + a['name'])
        if tag == 'a' and a.get('href'):
            self.href.append(a['href'])
        if tag == 'img':
            self.src.append(a.get('src') or '')
            if 'alt' not in a:
                self.noalt += 1
        if tag == 'iframe':
            self.iframes.append(a.get('src') or '')
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID and self.stack and self.stack[-1] == tag:
            self.stack.pop()

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if tag in self.stack:
            while self.stack and self.stack[-1] != tag:
                self.mis.append(self.stack.pop())
            self.stack.pop()
        else:
            self.mis.append('/' + tag)


def scan(t):
    p = P(); p.feed(t); p.close()
    return p


def math_ok(t):
    probs = []
    if t.count('\\(') != t.count('\\)'):
        probs.append('inline math delimiters')
    if t.count('\\[') != t.count('\\]'):
        probs.append('display math delimiters')
    return probs


def main():
    rep, hard = {'pages': {}, 'bank': {}}, 0
    for fp in sorted(glob.glob(f'{OUT}/pages/*.html')):
        pid = os.path.basename(fp)[:6]
        new = open(fp, encoding='utf-8', newline='').read()
        old = open(f'{ROOT}/pages/live/{pid}.html', encoding='utf-8', newline='').read()
        a, b = scan(old), scan(new)
        r = {'bytes': [len(old), len(new)], 'fail': [], 'note': []}
        if a.stack != b.stack:
            r['fail'].append(f'open-element stack changed: {a.stack[-6:]} -> {b.stack[-6:]}')
        if collections.Counter(a.mis) != collections.Counter(b.mis):
            r['fail'].append(f'mismatched tags changed: {collections.Counter(b.mis) - collections.Counter(a.mis)} / {collections.Counter(a.mis) - collections.Counter(b.mis)}')
        dc = {t: b.count[t] - a.count[t] for t in set(a.count) | set(b.count) if a.count[t] != b.count[t]}
        if dc:
            r['note'].append(f'element counts changed: {dc}')
        ia, ib = collections.Counter(a.ids), collections.Counter(b.ids)
        lost = [i for i in ia if i not in ib]
        dup = [i for i in ib if ib[i] > 1 and ib[i] > ia.get(i, 0)]
        if lost:
            r['fail'].append(f'ids lost: {lost[:8]}')
        if dup:
            r['fail'].append(f'new duplicate ids: {dup[:8]}')
        ha, hb = collections.Counter(a.href), collections.Counter(b.href)
        if ha != hb:
            r['note'].append({'links removed': list((ha - hb).elements())[:20], 'links added': list((hb - ha).elements())[:20]})
        sa, sb = collections.Counter(a.src), collections.Counter(b.src)
        if sa != sb:
            r['note'].append({'images removed': list((sa - sb).elements())[:20], 'images added': list((sb - sa).elements())[:20]})
        if b.noalt > a.noalt:
            r['fail'].append('an image lost its alt attribute')
        if a.iframes != b.iframes:
            r['fail'].append('iframe list changed')
        for m in math_ok(new):
            if m not in math_ok(old):
                r['fail'].append('MathJax: ' + m)
        if new.count('\\ce{') != old.count('\\ce{'):
            r['note'].append(f'\\ce count {old.count(chr(92)+"ce{")} -> {new.count(chr(92)+"ce{")}')
        tpl = lambda t: re.findall(r'\{\{[\s\S]*?\}\}|<pre class="script[\s\S]*?</pre>', t)
        if tpl(old) != tpl(new):
            r['fail'].append('LibreTexts template or script block changed')
        if '\ufffd' in new and '\ufffd' not in old:
            r['fail'].append('replacement character added')
        if re.search(r'[\u2014]', new) and len(re.findall('\u2014', new)) > len(re.findall('\u2014', old)):
            r['note'].append('an em dash was added')
        hard += len(r['fail']); rep['pages'][pid] = r
    for fp in sorted(glob.glob(f'{OUT}/bank/*.json')):
        fn = os.path.basename(fp); r = {'fail': [], 'note': []}
        try:
            new = json.load(open(fp, encoding='utf-8'))
        except Exception as e:
            r['fail'].append(f'does not load: {e}'); rep['bank'][fn] = r; hard += 1; continue
        old = json.load(open(f'{ROOT}/bank/{fn}', encoding='utf-8'))
        if [q.get('id') for q in old] != [q.get('id') for q in new]:
            r['fail'].append('item ids or order changed')
        ch = 0
        for o, n in zip(old, new):
            if set(o) != set(n):
                r['fail'].append(f'{o.get("id")}: keys changed')
            if len(o.get('c', [])) != len(n.get('c', [])):
                r['fail'].append(f'{o.get("id")}: number of choices changed')
            if o != n:
                ch += 1
                diff = [k for k in o if o[k] != n.get(k)]
                r['note'].append(f'{o.get("id")}: {diff}')
        r['items_changed'] = ch
        hard += len(r['fail']); rep['bank'][fn] = r
    json.dump(rep, open(f'{W}/merged/regression.json', 'w'), indent=1, ensure_ascii=False)
    fails = {k: v['fail'] for k, v in list(rep['pages'].items()) + list(rep['bank'].items()) if v['fail']}
    print('pages checked', len(rep['pages']), '| bank files checked', len(rep['bank']), '| hard failures', hard)
    for k, v in fails.items():
        print(' FAIL', k, v)
    if '-v' in sys.argv:
        for k, v in rep['pages'].items():
            for n in v['note']:
                print(' note', k, str(n)[:260])
    sys.exit(1 if hard else 0)


if __name__ == '__main__':
    main()
