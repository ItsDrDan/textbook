"""Batch BA (2026-11-29): bring the front matter up to date with the CHEM 3B Virtual Lab Hub before faculty review,
and make the batch AZ "Virtual lab:" lines usable in print.
Part A: every "Virtual lab:" line (28 In the Lab boxes) gets a print-only QR block, one QR per simulation, with a short
        address itsdrdan.github.io/textbook/t/vl<lab> that forwards to chem3blabs/labs/<lab>/ (17 short links, reused
        across pages). Same markup and QR settings as batches AK/AV. Course Outline Alignment prints the hub address.
Part B: For Instructors (597396): Supplements gain the Virtual Lab Hub and Final Boss / Class Game.
Part C: About This Book (597270): last-updated date, version-history entry (version stays 1.3, his call 2026-11-29),
        AI-use list names the simulations, Licensing says the simulations are CC BY 4.0 (his call 2026-11-29).
Output: tools/batchBA_2026-11-29.json, tools/batchBA_sha_2026-11-29.json, audit/preview/<id>.html, t/vl*.html, qr/vl*.svg
Run from the repo root with segno available: <venv>/bin/python tools/batchBA_build.py"""
import json, hashlib, re, glob, os, sys

V = 'https://itsdrdan.github.io/chem3blabs/labs/'
T = 'itsdrdan.github.io/textbook/t/'
pages, E, order, LINKS = {}, {}, [], {}


def e(p, old, new, note):
    if p not in pages:
        pages[p] = [open('pages/live/%s.html' % p, encoding='utf-8').read()] * 2
        order.append(p)
    t = pages[p][1]
    assert t.count(old) == 1, (p, note, t.count(old))
    pages[p][1] = t.replace(old, new)
    E.setdefault(p, []).append({'old': old, 'new': new, 'count': 1, 'note': note})


# ---------- Part A: print QR for every Virtual lab line ----------
P = re.compile(r'<p style="font-size:0\.95em;"><strong>Virtual lab:</strong> .*?</p>')
A = re.compile(r'<a href="https://itsdrdan\.github\.io/chem3blabs/labs/([a-z0-9]+)/" target="_blank" rel="noopener">(.*?) \(simulation\)</a>')
QR = ('<img src="https://itsdrdan.github.io/textbook/qr/%s.svg" alt="QR code for %s%s" width="96" height="96" '
      'style="float:right;width:96px;height:96px;margin:0 0 6px 12px;" />')
for f in sorted(glob.glob('pages/live/*.html')):
    pid = os.path.basename(f)[:-5]
    t = open(f, encoding='utf-8').read()
    for m in P.finditer(t):
        labs = A.findall(m.group(0))
        assert labs, (pid, m.group(0))
        codes = []
        for lab, _ in labs:
            code = 'vl' + lab
            LINKS[code] = V + lab + '/'
            codes.append(code)
        blocks = []
        for c, (lab, n) in zip(codes, labs):
            lead = 'This simulation runs online.' if len(codes) == 1 else 'The %s simulation runs online.' % re.sub(r'\s*&ndash;.*', '', n)
            blocks.append('\n<div class="showprint" style="font-size:0.9em;overflow:hidden;">%s<p>%s Scan the QR code or go to <strong>%s%s</strong>.</p></div>'
                          % (QR % (c, T, c), lead, T, c))
        block = ''.join(blocks)
        e(pid, m.group(0), m.group(0) + block, 'Virtual lab print QR: ' + ', '.join(codes))

e('597272', 'interactive simulation in the <a href="https://itsdrdan.github.io/chem3blabs/" target="_blank" rel="noopener">CHEM 3B Virtual Lab Hub</a>, for practice',
  'interactive simulation in the <a href="https://itsdrdan.github.io/chem3blabs/" target="_blank" rel="noopener">CHEM 3B Virtual Lab Hub</a> (itsdrdan.github.io/chem3blabs), for practice',
  'Alignment: hub address in the text so it prints')

# ---------- Part B: For Instructors ----------
FI = '597396'
LM_END = ('simulated-urine analysis is not yet in the manual.</li>\n</ul>\n</div><div class="mt-section" id="section_4">')
e(FI, LM_END,
  'simulated-urine analysis is not yet in the manual.</li>\n'
  '<li>The <strong>CHEM 3B Virtual Lab Hub</strong> at <a href="https://itsdrdan.github.io/chem3blabs/" target="_blank" rel="noopener">itsdrdan.github.io/chem3blabs</a> '
  '(Daniel Kwasniewski, CC BY 4.0) has an interactive simulation of every experiment and workshop in the manual. Students run each test, '
  'write their own observations, call the results (an answer is shown only after three tries), sort their waste, answer the manual&rsquo;s '
  'questions and print the report sheet. Use it for pre-lab practice, excused make-ups, remote or hybrid sections, or review before a lab '
  'practical. Each &ldquo;In the Lab&rdquo; box has a &ldquo;Virtual lab:&rdquo; link under its lab-manual link, and the '
  '<a href="/@go/page/597272">Course Outline Alignment</a> table has a Virtual lab column. The hub&rsquo;s '
  '<a href="https://itsdrdan.github.io/chem3blabs/faculty.html" target="_blank" rel="noopener">instructor guide</a> explains how to assign a '
  'lab and, if you want, collect copies of finished reports in your own Google Sheet. Simulated results are modeled on typical class data '
  'and published values, so real results in your lab will vary.</li>\n'
  '<li><strong>Final Boss!</strong> at <a href="https://itsdrdan.github.io/finalexam/?course=3B" target="_blank" rel="noopener">itsdrdan.github.io/finalexam/?course=3B</a> '
  'is a review game built on the book&rsquo;s question bank: topic practice, an Organic Midterm and a Biochem Final practice exam. Its '
  'Class Game (<a href="https://itsdrdan.github.io/finalexam/class/?course=3B" target="_blank" rel="noopener">itsdrdan.github.io/finalexam/class/?course=3B</a>) '
  'runs a team review from the classroom projector. Like the other study games it is free to use but not openly licensed; '
  '<a href="https://github.com/ItsDrDan/finalexam/blob/main/INSTRUCTORS.md" target="_blank" rel="noopener">notes for instructors</a> list its links and options.</li>\n'
  '</ul>\n</div><div class="mt-section" id="section_4">',
  'For Instructors: Virtual Lab Hub and Final Boss bullets')

# ---------- Part C: About This Book ----------
AB = '597270'
e(AB, '(last updated November 20, 2026)', '(last updated November 29, 2026)', 'About: last-updated date')
e(AB, '<li><strong>1.3 (November 20, 2026).</strong>',
  '<li><strong>Update (November 29, 2026).</strong> Every experiment and workshop in the CHEM 3B Laboratory Manual is now also an '
  'interactive simulation in the free <a style="text-decoration:underline" href="https://itsdrdan.github.io/chem3blabs/" target="_blank" rel="noopener">CHEM 3B Virtual Lab Hub</a> '
  '(CC BY 4.0). Each &ldquo;In the Lab&rdquo; box has a &ldquo;Virtual lab:&rdquo; link under its lab-manual link (a QR code in print), '
  'and the Course Outline Alignment table has a Virtual lab column. For Instructors describes the hub and the Final Boss! review game.</li>\n'
  '<li><strong>1.3 (November 20, 2026).</strong>',
  'About: version-history entry')
e(AB, '<li>code the Try It boxes and study games, and format the web and PDF versions.</li>',
  '<li>code the Try It boxes, the study games and the virtual lab simulations, and format the web and PDF versions.</li>',
  'About: AI-use list names the simulations')
e(AB, 'They are linked, not part of the licensed text, and may be replaced or removed without affecting the book.</li>',
  'They are linked, not part of the licensed text, and may be replaced or removed without affecting the book. The simulations in the '
  '<a style="text-decoration:underline" href="https://itsdrdan.github.io/chem3blabs/" target="_blank" rel="noopener">CHEM 3B Virtual Lab Hub</a> '
  'are different: like the lab manual they follow, they are openly licensed (Daniel Kwasniewski, CC BY 4.0), except the Fresno City College name and logos.</li>',
  'About: Licensing names the simulations as CC BY 4.0')

# ---------- short links and QR codes ----------
try:
    import segno
except ImportError:
    sys.exit('needs segno (use a venv with segno)')
RED = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" '
       'content="width=device-width,initial-scale=1"><title>Open the lab</title><meta http-equiv="refresh" content="0; url=%s">'
       '<script>location.replace("%s")</script></head><body style="font-family:system-ui,sans-serif;padding:24px"><p><a href="%s">'
       'Open the lab</a></p></body></html>')
for code, url in sorted(LINKS.items()):
    open('t/%s.html' % code, 'w').write(RED % (url, url, url))
    segno.make('https://itsdrdan.github.io/textbook/t/' + code, micro=False, error='m').save(
        'qr/%s.svg' % code, kind='svg', scale=4, border=2, dark='#1f2a44', xmldecl=False, svgclass='segno', lineclass='qrline', omitsize=True)

h = lambda x: hashlib.sha256(x.encode()).hexdigest()
sha = {p: {'before': h(pages[p][0]), 'after': h(pages[p][1])} for p in order}
os.makedirs('audit/preview', exist_ok=True)
for p in order:
    open('audit/preview/%s.html' % p, 'w', encoding='utf-8').write(pages[p][1])
json.dump({'batch': 'BA', 'date': '2026-11-29', 'uploads': [], 'edits': E}, open('tools/batchBA_2026-11-29.json', 'w'), ensure_ascii=False, indent=1)
json.dump(sha, open('tools/batchBA_sha_2026-11-29.json', 'w'))
print(sum(len(v) for v in E.values()), 'edits on', len(E), 'pages;', len(LINKS), 'short links')
