"""Batch 6 (draft, not live): version 1.5 on the title page, About This Book and the Accessibility Conformance Report."""
import json, lib
from lib import ed, D
lib.BATCH[0] = 6
ed('488226', 'v15-title', 'Version 1.4, December 2026', 'Version 1.5, December 2026', 'New version number on the title page.')
ed('597270', 'v15-about-top', '<strong>Version 1.4, December 2026</strong> (last updated December 23, 2026).', '<strong>Version 1.5, December 2026</strong> (last updated December 26, 2026).', 'The version line at the top of About This Book.')
ed('597270', 'v15-about-review', 'This is version 1.4.', 'This is version 1.5.', 'The same number in the peer review note.')
ed('597270', 'v15-history', '<li><strong>1.4 (December 23, 2026).</strong>', '<li><strong>1.5 (December 26, 2026).</strong> A final publication review of the whole book. <em>Corrections:</em> science, wording and answer key errors were fixed, including the bromine test with benzocaine (3.10), and Section 7.10 was rewritten. <em>Practice:</em> 25 new practice problems and boxes, and more than 200 practice questions corrected or made clearer. <em>Objectives:</em> the learning objectives in 103 sections were revised to match what each section teaches. <em>Figures:</em> many drawings were corrected or redrawn, and the metabolic cycles and pathways now show structures. <em>Audio:</em> every chapter now has &ldquo;Listen to this section&rdquo; recordings. <em>Sources and credits:</em> health statements have more and newer sources, and text and figures from OpenStax are now credited to OpenStax. <em>Accessibility:</em> picture descriptions no longer give away answers, and table headers are marked for screen readers. Section numbers did not change.</li>\n<li><strong>1.4 (December 23, 2026).</strong>', 'New entry in the version history. It covers everything since December 23, the cycle drawings and recordings of December 24 included.')
ed('598376', 'v15-acr-changed', 'and the updates of December 24 and 25 changed most pages.', 'and the updates of December 24 and 25, now part of version 1.5, changed most pages.', 'The report names the version its checks apply to.')
ed('598376', 'v15-acr-test', 'has not been repeated on version 1.4.</p>', 'has not been repeated on version 1.5.</p>', 'Still true: the full test has not been repeated.')
ed('598376', 'v15-acr-todo', 'The full live-page scan has to be repeated on version 1.4.', 'The full live-page scan has to be repeated on version 1.5.', 'Same, in the to-do list.')
lib.finish(6)
json.dump({'title': 'Version 1.5', 'look': [
 '<b>Nothing here is live.</b> Three pages change: the title page, About This Book and the Accessibility Conformance Report.',
 '<b>The version history entry</b> is the one to read. It lists what readers will notice since version 1.4.',
 '<b>Order:</b> these pages have to be saved before the PDF is made, because the PDF prints the version number.'], 'held': []}, open(D + '/batch6_meta.json', 'w'), indent=1, ensure_ascii=False)
