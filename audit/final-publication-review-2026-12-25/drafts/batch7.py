"""Batch 7 (draft, not live): print fixes found in the version 1.5 PDF. Edits touch figure tags, one print rule and one report line."""
import json, lib
from lib import ed, src, D
lib.BATCH[0] = 7
ROW = '<figure>\n<div class="row">'
WHY = 'Puts back the mark that makes the PDF maker print side-by-side pictures. Batch GU took it off on December 25, and this PDF then dropped 35 pictures on 8 of these pages. The PDF of December 25, made with the mark in place, printed them all. The web page looks the same.'
for p, n in (('597060', 3), ('597096', 1), ('597106', 4), ('597146', 3), ('597147', 1), ('597148', 1), ('597160', 1), ('597163', 1), ('597178', 1), ('597203', 1)):
    ed(p, 'pdf-row', ROW, ROW.replace('<figure>', '<figure role="group">'), WHY, n, 'code')
ed('597203', 'pdf-row-2', '<figure>\n<figure><style', '<figure role="group">\n<figure><style', WHY, 1, 'code')
p = '597138'; s = src(p); cap = s.index('<figcaption>Four sugars to test.'); a = s.rindex('<figure class="figure" style="text-align:center;">', 0, cap)
old = s[a:a + 170]; assert s.count(s[a:cap]) == 1
CSS = '<style type="text/css">/*<![CDATA[*/@media print { figure.dd-pair > div > div { width: 46% !important; margin: 2px 6px !important; } }/*]]>*/</style>'
full = s[a:s.index('</figure>', cap) + 9]
ed(p, 'pdf-four', full, CSS + full.replace('<figure class="figure"', '<figure class="figure dd-pair"', 1), 'Print only: sets the four sugars of Example 1 two by two, so the example fits on the page before it. That page (801) is two-thirds empty now. The web page looks the same.', 1, 'code')
ed('598376', 'pdf-acr', 'and a second scan of the 185 changed pages found none.', 'and a second scan of the 185 changed pages found none. On December 26, 2026, 18 figures on 10 pages got a &ldquo;group&rdquo; role back, because the PDF maker leaves out their side-by-side pictures without it. An automated scan may report that role on a figure with a caption. Every picture keeps its own description.', 'The accessibility report should say this openly.')
lib.finish(7)
json.dump({'title': 'Print fixes for the version 1.5 PDF', 'look': [
 '<b>Why:</b> the new full PDF leaves out 35 pictures on 8 pages: Sections 1.7, 4.7, 9.3, 9.4, 9.5, 10.7, 10.10 and 12.4. An accessibility change I made on December 25 caused it.',
 '<b>What changes online:</b> nothing you can see. The figure code gets one mark back, and 8.5 gets a print-only rule.',
 '<b>One line to read:</b> the accessibility report now says why the mark is there.'], 'held': []}, open(D + '/batch7_meta.json', 'w'), indent=1, ensure_ascii=False)
