"""Batch 13 DRAFT: About This Book (597270) version history after Section 3.9 was added. Prints the edited page to the path given."""
import sys
s=open('pages/live/597270.html',encoding='utf-8').read()
R=[('the bromine test with benzocaine (3.10)','the bromine test with benzocaine (now 3.11)'),
('<div class="mt-section" id="section_10"><h3 class="editable">Version history and errata</h3>\n<ul>\n','<div class="mt-section" id="section_10"><h3 class="editable">Version history and errata</h3>\n<ul>\n<li><strong>Update (December 26, 2026).</strong> New <a style="text-decoration:underline" href="/@go/page/600397">Section 3.9: Resonance</a>, with a recording and two new Glossary terms. The Chapter 3 guide, practice problems and practice games are now 3.10, 3.11 and 3.12. No other section numbers changed.</li>\n')]
for a,b in R:
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
open(sys.argv[1],'w',encoding='utf-8').write(s); print('ok')
