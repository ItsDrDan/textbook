#!/usr/bin/env python3
"""Lead findings that span pages. Writes two finding files, then merge.py picks them up.

findings/lead-secondcheck.json : new findings raised by the second checkers (their edits kept as given)
findings/lead-templates.json   : book-wide template fixes found by the lead (one wording on every page)
Each finding may carry "edits": [{"file","old","new"}] across several pages and "tolerant": true
(an edit whose old text is already gone, because a page finding fixed it, is skipped).
"""
import json, os, re, glob
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.abspath(os.path.join(W, '..', '..', '..'))
pages = {os.path.basename(p)[:6]: open(p, encoding='utf-8', newline='').read() for p in sorted(glob.glob(f'{ROOT}/pages/live/*.html'))}

# ---- second checkers' new findings
sec = []
for fp in sorted(glob.glob(f'{W}/verify_out/*.json')):
    d = json.load(open(fp, encoding='utf-8'))
    for k, nf in enumerate(d.get('new_findings') or []):
        f = {'page': str(nf.get('page') or nf.get('item') or 'global'), 'section': nf.get('section', ''), 'where': nf.get('where', ''),
             'category': nf.get('category', 'EDITORIAL'), 'severity': nf.get('severity', 'Minor'), 'issue': nf.get('issue', ''),
             'evidence': nf.get('evidence', ''), 'fix': nf.get('fix', ''), 'author_call': bool(nf.get('author_call')),
             'confidence': nf.get('confidence', 'high'), 'raised_by': nf.get('id') or f"{os.path.basename(fp)[:-5]}-N{k+1:03d}",
             'audio': bool(nf.get('audio'))}
        eds = nf.get('edits')
        if isinstance(eds, list) and eds:
            f['edits'] = [{'file': e.get('file'), 'old': e.get('old'), 'new': e.get('new')} for e in eds if e.get('old')]
        m = re.match(r'\d{6}', f['page'])
        if not m or ',' in f['page'] or ' ' in f['page'].strip():
            f['where'] = (f['page'] + '; ' + f['where']).strip('; '); f['page'] = 'global'
        sec.append(f)
json.dump(sec, open(f'{W}/findings/lead-secondcheck.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)

# ---- book-wide templates
T = []
def per_page(old, new):
    return [{'file': f'pages/live/{pid}.html', 'old': old, 'new': new} for pid, t in pages.items() if t.count(old) == 1]

old = 'Cover the purple boxes and try to fill them in from memory.'
new = 'Cover the bottom row of boxes (shaded purple) and try to fill them in from memory.'
T.append({'page': 'global', 'section': '', 'where': 'Concept Map line on all 15 Chapter Guide pages', 'category': 'ACCESSIBILITY', 'severity': 'Minor',
          'issue': 'The study tip names the boxes by colour only ("Cover the purple boxes"). A reader who cannot tell the colours apart, or who prints in black and white, cannot tell which boxes are meant. Seven chapter reviewers raised it with seven different rewordings.',
          'evidence': 'The sentence is on 15 pages. All 15 maps are drawn by one script (tools/concept_maps.py): centre box in row 0, branch boxes in row 1.25, the shaded note boxes in the bottom row. Eight second checkers opened their chapter map and confirmed the purple boxes are the bottom row.',
          'fix': 'One sentence on all 15 pages: "' + new + '"', 'author_call': False, 'confidence': 'high', 'tolerant': True,
          'edits': per_page(old, new)})

eds = []
for pid, t in pages.items():
    for m in re.finditer(r'[ \t]*\n?[ \t]*<(ol|ul)\b[^>]*>\s*</\1>', t):
        if t.count(m.group(0)) == 1:
            eds.append({'file': f'pages/live/{pid}.html', 'old': m.group(0), 'new': ''})
T.append({'page': 'global', 'section': '', 'where': 'Empty lists left in the page code of 29 pages', 'category': 'ACCESSIBILITY', 'severity': 'Minor',
          'issue': 'An empty list (a list tag with no items) is left in the code of 29 pages. Nothing shows on screen, but some screen readers announce "list with 0 items".',
          'evidence': 'Scripted scan of all 201 page sources for a list tag with nothing between its open and close tags, 2026-12-25. Reviewers found it page by page on 4.1, 6.4 and others; the scan shows the full set.',
          'fix': 'Remove the empty list tags.', 'author_call': False, 'confidence': 'high', 'tolerant': True, 'edits': eds})
eds = []
for n, pid in enumerate(range(597039, 597054), 1):
    for i, x in enumerate('abc', 1):
        o = f'<strong>Your Route Through Chapter {n} ({x})</strong>'
        if pages[str(pid)].count(o) == 1:
            eds.append({'file': f'pages/live/{pid}.html', 'old': o, 'new': f'<strong>Your Route Through Chapter {n}, question {i}</strong>'})
T.append({'page': 'global', 'section': '', 'where': 'Print answer key on all 15 chapter opening pages', 'category': 'EDITORIAL', 'severity': 'Minor',
          'issue': 'The three readiness questions are numbered 1, 2, 3 on the page, but the print answer key labels their answers (a), (b), (c). Fifteen chapter reviewers raised it with several wordings.',
          'evidence': 'Scripted read of all 15 pages: every key has the labels (a), (b), (c). They come from tools/answerkey.js line 51, which adds letters when a box title repeats.',
          'fix': 'One label on all 15 pages: "Your Route Through Chapter N, question 1" (2, 3). If tools/answerkey.js is run again it will bring the letters back.', 'author_call': False, 'confidence': 'high', 'tolerant': True, 'edits': eds})
old = 'listed under its number'
T.append({'page': 'global', 'section': '', 'where': 'Cumulative Review introduction on 14 Practice Problems pages', 'category': 'EDITORIAL', 'severity': 'Minor',
          'issue': 'The introduction says the chapters a problem draws on are "listed under its number". They are printed after the number, on the same line, for example "Cumulative Problem 2.1 (Chapters 1 and 2)".',
          'evidence': 'Scripted read of the 14 pages that carry the sentence.', 'fix': 'Change "under" to "after" on all 14 pages.', 'author_call': False, 'confidence': 'high', 'tolerant': True,
          'edits': per_page(old, 'listed after its number')})
ed = "The text was edited for CHEM 3B by Daniel Kwasniewski, Fresno City College (corrections, course conventions and scope, and wording);"
T.append({'page': 'global', 'section': '', 'where': 'Source notes of 2.4 (597068) and 5.2 (597103)', 'category': 'LICENSE', 'severity': 'Minor',
          'issue': 'The source note says the text is "reproduced unchanged". Corrections in this batch change the text of these two pages, so the note would become false. (The same note was already false on eight other pages; see back-b-F011 to F017 and ch06-b-F004.)',
          'evidence': 'Scripted comparison of the page text before and after the batch.', 'fix': 'Use the standard sentence already on 92 other pages.', 'author_call': False, 'confidence': 'high', 'tolerant': True,
          'edits': [{'file': 'pages/live/597068.html', 'old': 'The text is reproduced unchanged;', 'new': ed},
                    {'file': 'pages/live/597103.html', 'old': 'The text is reproduced unchanged except for one added source citation;', 'new': ed}]})
T.append({'page': 'global', 'section': '', 'where': 'Key Terms in the Chapter 8 and Chapter 15 Guides', 'category': 'EDITORIAL', 'severity': 'Minor',
          'issue': 'The Glossary entries for "reducing sugar" and "urea" are corrected in this batch. The same definitions in the Chapter Guides must match.',
          'evidence': 'Scripted comparison of 324 definitions that are word for word the same in the Glossary and a Chapter Guide.', 'fix': 'Copy the corrected Glossary wording.', 'author_call': False, 'confidence': 'high', 'tolerant': True,
          'edits': [{'file': 'pages/live/597141.html', 'old': 'Glucose, maltose and lactose are reducing; sucrose is not.</td>', 'new': 'Glucose, maltose and lactose are reducing, and so is the ketose fructose (it rearranges to an aldose in the basic test solution); sucrose is not.</td>'},
                    {'file': 'pages/live/597218.html', 'old': 'the water-soluble, nontoxic compound in which the body excretes nitrogen', 'new': 'the water-soluble, relatively nontoxic compound in which the body excretes nitrogen'}]})
json.dump(T, open(f'{W}/findings/lead-templates.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('second-check new findings:', len(sec), '| template findings:', len(T), [len(t['edits']) for t in T])
