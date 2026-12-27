"""Batch 11 (published 2026-12-26): How to Use This Book, one new list item about the section recordings."""
import json, glob, re, lib
from lib import ed, D, ROOT
lib.BATCH[0] = 11
n = sum('listen.html?s=' in open(f, encoding='utf-8').read() for f in glob.glob(ROOT + '/pages/live/*.html'))
assert n == 125, n
anchor = '<li><strong>Lecture Connection.</strong>'
line = '<li><strong>Listen to this section</strong> plays a recording of the page&rsquo;s text in a computer voice. On the website, the player is near the top of every section page, after the learning objectives.</li>\n'
ed('598377', 'listen-line', anchor, line + anchor, 'The book has recordings on all 125 section pages, but this page did not mention them.')
lib.finish(11)
