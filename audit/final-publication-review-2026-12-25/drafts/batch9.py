"""Batch 9 (draft, not live): Chapter 1, one picture description over 600 characters (Section 1.3), for the wide and phone copies of the same drawing."""
import json, re, lib
from lib import ed, src, D
lib.BATCH[0] = 9
s = src('597056')
old = re.search(r'alt="(Four Lewis structures that students drew[^"]*)"', s)[1]
new = 'Four student Lewis structures, each with its correction. (a) Methanol: O has three lone pairs; corrected to two. (b) Formaldehyde, H2C=O, with two lone pairs on O: correct as drawn. (c) Ethanethiol, CH3CH2SH: S has one lone pair; corrected to two. (d) Methylamine: N is bonded to C and three H, with no lone pair; corrected to N bonded to C and two H, with one lone pair.'
ed('597056', 'alt-errors', f'alt="{old}"', f'alt="{new}"', 'The description now says what the drawing shows. The electron counts and reasons were repeated from the Solution list just above the picture, so they are cut here and stay there.', 2)
lib.finish(9)
json.dump({'title': 'Chapter 1: one shorter picture description', 'look': [
 f'<b>What this is:</b> one drawing in Section 1.3 (two copies, for wide screens and phones). Its description goes from {len(old)} to {len(new)} characters.',
 '<b>Nothing is lost:</b> the Solution list above the picture already gives every electron count and reason.',
 '<b>No headings changed:</b> the flagged &ldquo;Problem 1.1&rdquo; labels are in the answer key that only prints. On the web page, the Chapter 1 problems already have headings.'], 'held': []}, open(D + '/batch9_meta.json', 'w'), indent=1, ensure_ascii=False)
print(len(old), len(new))
