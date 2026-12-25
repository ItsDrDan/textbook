#!/usr/bin/env python3
"""Build the correction batch from second-checked findings.

Inputs
  merged/findings_all.json, merged/candidates.json   first-pass findings and their edit candidates
  verify_out/*.json                                  second-check verdicts (APPLY / MODIFY / AUTHOR / REJECT)
  lead_verdicts.json                                 the lead reviewer's own rulings (override everything)

Rules
  * Only APPLY and MODIFY findings are applied.
  * A Critical or Major finding is applied only when lead_verdicts.json confirms it ("lead": "ok").
  * Every edit must match exactly once in the text as it stands when the edit is applied.
  * An edit whose new text opens or closes different HTML tags than its old text is held back.
  * After all edits on a page, each print answer key entry is made equal to its tap-to-open answer.

Outputs (nothing outside the audit folder is touched)
  ../corrections/pages/<id>.html        proposed page source (pages with changes only)
  ../corrections/bank/<topic>.json      proposed bank files (files with changes only)
  ../corrections/manifest.json          sha256 before/after, finding ids per file
  merged/decisions.json                 one row per finding: final verdict, what happened, why
"""
import subprocess
import json, os, re, sys, glob, hashlib, html, collections

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.abspath(os.path.join(W, '..', '..', '..'))
OUT = os.path.abspath(os.path.join(W, '..', 'corrections'))
sha = lambda s: hashlib.sha256(s.encode('utf-8')).hexdigest()
VOID = {'br', 'img', 'hr', 'input', 'wbr', 'col', 'source', 'meta', 'link'}


def tag_delta(old, new):
    """Net change in open/close tags between old and new (empty dict = balanced the same way)."""
    def net(s):
        c = collections.Counter()
        for m in re.finditer(r'<(/?)([a-zA-Z][a-zA-Z0-9]*)\b[^>]*?(/?)>', s):
            t = m.group(2).lower()
            if t in VOID or m.group(3):
                continue
            c[t] += -1 if m.group(1) else 1
        return c
    a, b = net(old), net(new)
    return {t: b[t] - a[t] for t in set(a) | set(b) if b[t] != a[t]}


def broken_markup(new, old=''):
    """Cheap well-formedness guards for a replacement string (an edit may start or end inside a tag,
    so the bracket balance is compared with the text it replaces)."""
    if new.count('<') - new.count('>') != old.count('<') - old.count('>'):
        return 'unbalanced angle brackets'
    if re.search(r'&(?![a-zA-Z]+;|#\d+;|#x[0-9a-fA-F]+;)[a-zA-Z]{2,8}(?=[\s<]|$)', new):
        return 'entity without semicolon'
    if new.count('\\(') != new.count('\\)'):
        return 'unbalanced MathJax delimiters'
    return ''


# ---------- print answer key sync ----------
norm = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
KEY_OPEN = '<div class="showprint answer-key">'
ITEM = '<div class="answer-key-item">'


def inline_answers(body):
    """[(label, raw_content, start, end)] for each tap-to-open answer, labelled like tools/answerkey.js."""
    res = []
    for m in re.finditer(r'<details\b([^>]*)>\s*<summary>Answer</summary>([\s\S]*?)</details>', body):
        before = body[max(0, m.start() - 4000):m.start()]
        bts = list(re.finditer(r'<p class="boxtitle">([\s\S]*?)</p>', before))
        box = before.rfind('<div class="box-')
        label = ''
        if bts and bts[-1].start() >= box:
            label = norm(bts[-1].group(1))
        res.append((label, m.group(2).strip(), m.start(2), m.end(2)))
    return res


def key_items(text):
    """[(label, raw_content, content_start, content_end)] for each entry of the print key."""
    s = text.find(KEY_OPEN)
    if s < 0:
        return []
    res = []
    pos = [m.start() for m in re.finditer(re.escape(ITEM), text) if m.start() > s]
    for n, p in enumerate(pos):
        end = pos[n + 1] if n + 1 < len(pos) else len(text)
        chunk = text[p:end]
        m = re.match(re.escape(ITEM) + r'<p[^>]*><strong>([\s\S]*?)</strong></p>', chunk)
        if not m:
            continue
        cstart = p + m.end()
        # content runs to the </div> that closes the item: walk div depth from the item start
        depth, cend = 0, None
        for t in re.finditer(r'</?div\b[^>]*>', text[p:end]):
            depth += -1 if t.group(0)[1] == '/' else 1
            if depth == 0:
                cend = p + t.start(); break
        if cend is None:
            continue
        res.append((norm(m.group(1)), text[cstart:cend], cstart, cend))
    return res


def key_map(text):
    """Pair each print key entry with its inline answer: {key_index: inline_index}."""
    s = text.find(KEY_OPEN)
    if s < 0:
        return {}
    inl = inline_answers(text[:s]); keys = key_items(text)
    strip = lambda a: re.sub(r'\s*If you missed it, review Section [\d.]+ ?\.$', '', a)
    ntext = [norm(c) for _, c, _, _ in inl]
    used, mp = set(), {}
    for ki, (kl, kc, _, _) in enumerate(keys):          # 1. same text
        kn = norm(kc)
        hit = [i for i, a in enumerate(ntext) if i not in used and (a == kn or strip(a) == kn)]
        if len(hit) >= 1:
            mp[ki] = hit[0]; used.add(hit[0])
    for ki, (kl, kc, _, _) in enumerate(keys):          # 2. same box title, key is a cut-off copy
        if ki in mp:
            continue
        kn = norm(kc).rstrip('. ')
        hit = [i for i, (l, _, _, _) in enumerate(inl) if i not in used and l and l == kl and ntext[i].startswith(kn)]
        if len(hit) == 1:
            mp[ki] = hit[0]; used.add(hit[0])
    return mp


def sync_key(text, mp):
    """Make each mapped print key entry equal to its inline answer. Returns (text, labels changed)."""
    s = text.find(KEY_OPEN)
    if s < 0 or not mp:
        return text, []
    inl = inline_answers(text[:s]); keys = key_items(text)
    changed = []
    for ki in sorted(mp, reverse=True):
        if ki >= len(keys) or mp[ki] >= len(inl):
            continue
        kl, kc, cs, ce = keys[ki]; raw = inl[mp[ki]][1]
        a = re.sub(r'\s*If you missed it, review Section [\d.]+ ?\.$', '', norm(raw))
        if norm(kc) in (norm(raw), a):
            continue
        if 'id="' in raw:
            raw = re.sub(r'\s+id="[^"]*"', '', raw)      # never duplicate an id on the page
        text = text[:cs] + raw + text[ce:]
        changed.append(kl)
    return text, changed[::-1]


# ---------- bank helpers ----------
BASE = 'fece02b'   # last commit before the correction batch


def load_bank():
    files, where = {}, {}
    for fp in sorted(glob.glob(os.path.join(ROOT, 'bank', '*.json'))):
        fn = os.path.basename(fp)
        raw = subprocess.run(['git', '-C', ROOT, 'show', f'{BASE}:bank/{fn}'], check=True, capture_output=True).stdout.decode('utf-8')
        files[fn] = {'raw': raw, 'data': json.loads(raw)}
        d = files[fn]['data']
        items = d if isinstance(d, list) else d.get('q') or d.get('items') or list(d.values())
        for q in items:
            if isinstance(q, dict) and q.get('id'):
                where[q['id']] = (fn, q)
    return files, where


def get_field(q, field):
    m = re.fullmatch(r'(\w+)\[(\d+)\]', field or '')
    try:
        return q[m.group(1)][int(m.group(2))] if m else q[field]
    except Exception:
        return None


def set_field(q, field, val):
    m = re.fullmatch(r'(\w+)\[(\d+)\]', field)
    if m:
        q[m.group(1)][int(m.group(2))] = val
    else:
        q[field] = val


# ---------- book-wide markup passes ----------
HEAD = re.compile(r'<(h[1-6])\b([^>]*)>(.*?)</\1>', re.S)


def heading_pass(t):
    """Give box titles (class box-legend) the level just below the section heading above them.
    Only pages where a box title is an h5, or skips a level, are touched. Returns (text, changes)."""
    end = t.find('<div class="showprint answer-key">')
    body, tail = (t, '') if end < 0 else (t[:end], t[end:])
    hs = [(m, int(m.group(1)[1]), 'box-legend' in m.group(2)) for m in HEAD.finditer(body)]
    prev, skip = 1, False
    for m, lv, leg in hs:
        if leg and (lv > prev + 1 or lv >= 5):
            skip = True
        prev = lv
    if not skip:
        return t, 0
    out, pos, sec, n = [], 0, 2, 0
    for m, lv, leg in hs:
        if not leg:
            sec = lv; continue
        want = min(sec + 1, 6)
        if lv <= 2 or lv == want:
            continue
        out.append(body[pos:m.start()]); out.append(f'<h{want}{m.group(2)}>{m.group(3)}</h{want}>'); pos = m.end(); n += 1
    out.append(body[pos:])
    return ''.join(out) + tail, n


def role_pass(t):
    return re.subn(r'(<figure\b[^>]*?) role="group"', r'\1', t)


def main():
    F = {f['id']: f for f in json.load(open(f'{W}/merged/findings_all.json', encoding='utf-8'))}
    C = {c['id']: c for c in json.load(open(f'{W}/merged/candidates.json', encoding='utf-8'))}
    V, vbatch = {}, {}
    for fp in sorted(glob.glob(f'{W}/verify_out/*.json')):
        try:
            d = json.load(open(fp, encoding='utf-8'))
        except Exception as e:
            print('BAD verify file', fp, e); continue
        for r in d.get('results', []):
            if r.get('id') in F:
                V[r['id']] = r; vbatch[r['id']] = d.get('batch') or os.path.basename(fp)[:-5]
    L = json.load(open(f'{W}/lead_verdicts.json', encoding='utf-8')) if os.path.exists(f'{W}/lead_verdicts.json') else {}

    pages, pre, pmap = {}, {}, {}
    def page(pid):
        if pid not in pages:
            fp = f'{ROOT}/pages/live/{pid}.html'
            pages[pid] = pre[pid] = open(fp, encoding='utf-8', newline='').read()
            pmap[pid] = key_map(pages[pid])
        return pages[pid]
    bfiles, bwhere = load_bank()
    touched_bank = collections.defaultdict(list); touched_page = collections.defaultdict(list)
    D = []

    order = sorted(F, key=lambda i: (F[i]['packet'], F[i]['n']))
    for fid in order:
        f, c, v, l = F[fid], C.get(fid, {}), V.get(fid), L.get(fid)
        row = {'id': fid, 'severity': f['severity'], 'category': f.get('category'), 'page': f.get('page'), 'item': f.get('item'),
               'section': f.get('section'), 'where': f.get('where'), 'issue': f.get('issue'),
               'first_pass_author_call': bool(f.get('author_call')), 'second_check': v.get('verdict') if v else None,
               'second_check_valid': v.get('valid') if v else None, 'second_check_reason': (v or {}).get('reason'),
               'check': (v or {}).get('check'), 'lead': (l or {}).get('lead'), 'lead_note': (l or {}).get('note'),
               'audio': bool((v or {}).get('audio')), 'final': None, 'result': '', 'edits_applied': 0}
        if v and v.get('severity_ok') is False and v.get('severity'):
            row['severity_second_check'] = v['severity']
        verdict = (l or {}).get('verdict') or (v or {}).get('verdict')
        edits = [dict(e) for e in c.get('edits', []) if e.get('count') == 1]
        if isinstance(f.get('edits'), list) and f['edits']:      # lead finding that spans pages
            edits = [dict(e) for e in f['edits']]
        tolerant = bool(f.get('tolerant'))
        if l and l.get('edits') is not None:
            edits = [dict(e) for e in l['edits']]
        elif v:
            if verdict == 'MODIFY' and isinstance(v.get('new'), list):
                for e, n in zip(edits, v['new']):
                    if isinstance(n, str) and n:
                        e['new'] = n
            for e in v.get('extra_edits') or []:
                if isinstance(e, dict) and e.get('old'):
                    edits.append(dict(e))
        if verdict is None:
            row['final'] = 'NOT SECOND-CHECKED' if not edits else 'NOT SECOND-CHECKED (has edit)'
            row['result'] = 'recorded only'
            D.append(row); continue
        row['final'] = verdict
        if verdict == 'MERGED':
            row['result'] = 'covered by ' + str(l.get('into')); D.append(row); continue
        if l and l.get('manual'):
            row['result'] = 'applied by hand: ' + l['manual']; D.append(row); continue
        if verdict not in ('APPLY', 'MODIFY'):
            row['result'] = 'author decision' if verdict == 'AUTHOR' else 'no change'
            D.append(row); continue
        if f['severity'] in ('Critical', 'Major') and (l or {}).get('lead') != 'ok':
            row['result'] = 'HELD: needs lead confirmation'; D.append(row); continue
        if not edits:
            row['result'] = 'HELD: approved but no usable edit text'; D.append(row); continue
        # dry run on copies so a finding is applied whole or not at all
        problems, plan, struct = [], [], []
        tmp_pages, tmp_bank = {}, {}
        for e in edits:
            old, new = e.get('old') or '', e.get('new')
            if e.get('path') is not None:
                old, new = 'x', 'y'
            if new is None or old == new:
                problems.append('empty or identical edit'); continue
            bm = broken_markup(new, old)
            td = tag_delta(old, new)
            if (bm or td) and not (l or {}).get('allow_markup'):
                problems.append(f'markup check: {bm or td}'); continue
            fn = e.get('file') or ''
            if fn.startswith('bank/') or e.get('item'):
                item = e.get('item') or f.get('item')
                if item not in bwhere:
                    problems.append(f'bank item {item} not found'); continue
                bf, q = bwhere[item]
                field = e.get('field')
                if e.get('path') is not None:
                    struct.append((item, field, e['path'], e['value'], bf)); plan.append(('bank', bf, item, field)); continue
                key = (item, field)
                cur = tmp_bank.get(key, get_field(q, field) if field else None)
                if not isinstance(cur, str):
                    problems.append(f'bank field {field} not a text field'); continue
                if cur.count(old) != 1:
                    problems.append(f'bank anchor count {cur.count(old)} in {item}.{field}'); continue
                tmp_bank[key] = cur.replace(old, new); plan.append(('bank', bf, item, field))
            else:
                m = re.search(r'(\d{6})\.html', fn) or re.search(r'(\d{6})', str(f.get('page')))
                if not m or not os.path.exists(f'{ROOT}/pages/live/{m.group(1)}.html'):
                    problems.append(f'no page file for {fn or f.get("page")}'); continue
                pid = m.group(1)
                cur = tmp_pages.get(pid, page(pid))
                n = cur.count(old)
                if n == 0 and tolerant:
                    continue            # a page finding already changed this spot
                if n != 1:
                    problems.append('already applied' if (n == 0 and new in cur) else f'page anchor count {n} in {pid}'); continue
                tmp_pages[pid] = cur.replace(old, new); plan.append(('page', pid))
        real = [p for p in problems if p != 'already applied']
        if real:
            row['result'] = 'HELD: ' + '; '.join(real); D.append(row); continue
        for pid, t in tmp_pages.items():
            pages[pid] = t; touched_page[pid].append(fid)
        for (item, field), t in tmp_bank.items():
            bf, q = bwhere[item]; set_field(q, field, t); touched_bank[bf].append(fid)
        for item, field, path, value, bf in struct:
            node = bwhere[item][1][field]
            for k in path[:-1]:
                node = node[k]
            node[path[-1]] = value; touched_bank[bf].append(fid)
        row['edits_applied'] = len(plan)
        row['result'] = 'applied' if plan else 'already applied by another finding'
        D.append(row)

    passes = {'headings': {}, 'figure_role': {}}
    for fp in sorted(glob.glob(f'{ROOT}/pages/live/*.html')):
        pid = os.path.basename(fp)[:6]
        for name, func in (('headings', heading_pass), ('figure_role', role_pass)):
            t2, n = func(page(pid))
            if n:
                pages[pid] = t2; passes[name][pid] = n; touched_page[pid]
    # print key sync on every page that has a key (also repairs keys that were already cut short)
    key_sync = {}
    for fp in sorted(glob.glob(f'{ROOT}/pages/live/*.html')):
        pid = os.path.basename(fp)[:6]
        t = page(pid)
        t2, ch = sync_key(t, pmap[pid])
        if ch:
            pages[pid] = t2; key_sync[pid] = ch
            if pid not in touched_page:
                touched_page[pid] = []

    os.makedirs(f'{OUT}/pages', exist_ok=True); os.makedirs(f'{OUT}/bank', exist_ok=True)
    for old in glob.glob(f'{OUT}/pages/*.html') + glob.glob(f'{OUT}/bank/*.json'):
        os.remove(old)
    man = {'built_from': 'pages/live and bank at the audit branch', 'pages': {}, 'bank': {}, 'print_key_sync': key_sync, 'book_wide_passes': passes}
    for pid in sorted(touched_page):
        if pages[pid] == pre[pid]:
            continue
        open(f'{OUT}/pages/{pid}.html', 'w', encoding='utf-8', newline='').write(pages[pid])
        man['pages'][pid] = {'before': sha(pre[pid]), 'after': sha(pages[pid]), 'findings': touched_page[pid],
                             'print_key_entries_synced': len(key_sync.get(pid, []))}
    for bf in sorted(touched_bank):
        raw = bfiles[bf]['raw']
        # keep the file's own formatting style: detect indent
        indent = None if '\n' not in raw.strip()[:200] else (1 if raw.startswith('[\n {') or raw.startswith('{\n "') else 2)
        new = json.dumps(bfiles[bf]['data'], ensure_ascii=False, indent=indent, separators=(',', ':') if indent is None else None)
        if raw.endswith('\n'):
            new += '\n'
        open(f'{OUT}/bank/{bf}', 'w', encoding='utf-8', newline='').write(new)
        man['bank'][bf] = {'before': sha(raw), 'after': sha(new), 'findings': touched_bank[bf]}
    json.dump(man, open(f'{OUT}/manifest.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(D, open(f'{W}/merged/decisions.json', 'w'), indent=1, ensure_ascii=False)

    cnt = collections.Counter((r['final'], r['result'].split(':')[0]) for r in D)
    for k, n in sorted(cnt.items(), key=lambda x: str(x)):
        print(f'{n:5d}  {k[0]}  ->  {k[1]}')
    print('pages changed', len(man['pages']), '| bank files changed', len(man['bank']),
          '| print key entries synced', sum(len(v) for v in key_sync.values()), 'on', len(key_sync), 'pages')
    if '-v' in sys.argv:
        for r in D:
            if r['result'].startswith('HELD'):
                print(r['id'], r['severity'], '|', r['result'][:150])


if __name__ == '__main__':
    main()
