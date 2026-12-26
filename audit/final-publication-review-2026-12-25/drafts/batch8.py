"""Batch 8 (draft, not live): fixes from the LibreTexts Accessibility Checker run of 2026-12-26. 11 links that showed a bare web address, 3 tables with row and column labels."""
import json, re, lib
from lib import ed, src, D
lib.BATCH[0] = 8
M, V, F = 'itsdrdan.github.io/chem3b-lab-manual', 'itsdrdan.github.io/chem3blabs', 'itsdrdan.github.io/finalexam/'
G = 'github.com/ItsDrDan/textbook/issues'; T = ' target="_blank" rel="noopener">'; U = '<a style="text-decoration:underline" href="https://' + G + '"' + T
WHY = 'The link now has a name, so a screen reader says where it goes instead of spelling out an address. The address stays beside it as plain text, so the printed book still shows it.'
man = lambda t: f'<a href="https://{M}/"{T}{t}</a>'
old = man(M)
ed('488223', 'link-manual', 'as PDF and Word files, at ' + old + '.', f'as PDF and Word files, at the {man("lab manual website")} ({M}).', WHY)
ed('597270', 'link-manual', 'as PDF or Word, at ' + old + '.', f'as PDF or Word, at the {man("lab manual website")} ({M}).', WHY)
ed('597272', 'link-manual', 'free at ' + old + '.', f'free at the {man("lab manual website")} ({M}).', WHY)
ed('597396', 'link-manual', 'is free at ' + old + ': 15', f'is free at the {man("lab manual website")} ({M}): 15', WHY)
ed('597396', 'link-hub', f'<li>The <strong>CHEM 3B Virtual Lab Hub</strong> at <a href="https://{V}/"{T}{V}</a> (Daniel', f'<li>The <a href="https://{V}/"{T}<strong>CHEM 3B Virtual Lab Hub</strong></a> at {V} (Daniel', WHY)
ed('597396', 'link-boss', f'<li><strong>Final Boss!</strong> at <a href="https://{F}?course=3B"{T}{F}?course=3B</a> is', f'<li><a href="https://{F}?course=3B"{T}<strong>Final Boss!</strong></a> ({F}?course=3B) is', WHY)
ed('597396', 'link-class', f'Its Class Game (<a href="https://{F}class/?course=3B"{T}{F}class/?course=3B</a>) runs', f'Its <a href="https://{F}class/?course=3B"{T}Class Game</a> ({F}class/?course=3B) runs', WHY)
iss = lambda t: U + t + '</a>'
ed('597396', 'link-issues', 'Open an issue at ' + iss(G) + ' or contact', f'Open an issue on the {iss("book&rsquo;s issues page")} ({G}) or contact', WHY)
ed('597270', 'link-issues-1', 'or report it at ' + iss(G) + ',', f'or report it on the {iss("book&rsquo;s issues page")} ({G}),', WHY)
ed('597270', 'link-issues-2', 'or open an issue at ' + iss(G) + '.', f'or open an issue on the {iss("book&rsquo;s issues page")} ({G}).', WHY)
ed('598376', 'link-issues', 'or open an issue at ' + iss(G) + '.', f'or open an issue on the {iss("book&rsquo;s issues page")} ({G}).', WHY)
TW = 'Nothing looks different. Each heading in the table is now marked as a column or row label, so a screen reader can say which row and column a cell belongs to.'
for p, cap in (('597176', 'DNA and RNA compared'), ('597183', 'The three main types of RNA compared'), ('597185', 'Base composition of three nucleic acid samples (for the questions below)')):
    s = src(p); c = s.index('<caption>' + cap + '</caption>'); a = s.rindex('<table', 0, c); t = s[a:s.index('</table>', c) + 8]; h, b = t.split('</thead>')
    ed(p, 'table-scope', t, h.replace('<th>', '<th scope="col">') + '</thead>' + b.replace('<th>', '<th scope="row">'), TW, 1, 'code')
lib.finish(8)
json.dump({'title': 'Fixes from the LibreTexts Accessibility Checker', 'look': [
 '<b>What this is:</b> 11 links and 3 tables. No chemistry changes.',
 '<b>Links:</b> each link gets a name. The address stays beside it for print.',
 '<b>Tables:</b> 12.2, 12.5 and the Chapter 12 practice problems get row and column labels. They look the same.',
 '<b>Left alone on purpose:</b> the OpenStax credits in 1.3, 1.8 and 7.9. OpenStax asks for that address to be shown in the credit line.'], 'held': []}, open(D + '/batch8_meta.json', 'w'), indent=1, ensure_ascii=False)
