"""Batch 12 (published 2026-12-26): say plainly that the recordings are a shorter spoken version, not a word-for-word reading. Three pages, plus the player (drafts/listen.html)."""
import lib
from lib import ed, D, ROOT
lib.BATCH[0] = 12
W = 'The recordings are spoken scripts, shorter than the page, so they do not match it word for word.'
ed('598377', 'listen-line', 'plays a recording of the page&rsquo;s text in a computer voice. On the website, the player is near the top of every section page, after the learning objectives.',
   'plays a shorter spoken version of the section in a computer voice. It does not match the page word for word; to follow along, open <strong>Read the words</strong> in the player. On the website, the player is near the top of every section page, after the learning objectives. Use it to preview or review, and read the page for the full text, tables and figures.', W)
ed('597270', 'listen-ai', 'which is a computer (text-to-speech) voice reading the section text.', 'which is a computer (text-to-speech) voice reading a shorter spoken version of the section.', W)
ed('598376', 'listen-acr-1', 'a recording of the section in a computer voice.', 'a shorter spoken version of the section in a computer voice.', W)
ed('598376', 'listen-acr-2', 'They read the page&rsquo;s own text aloud, so the page is the text alternative, and the player links to the words it reads.',
   'Each one is a shorter spoken version of its page, not a word-for-word reading. The text alternative is the &ldquo;Read the words&rdquo; link in the player, which opens the exact words of the recording.', W)
lib.finish(12)
s = open(ROOT + '/listen.html', encoding='utf-8').read()
old = "n.textContent=Math.round(d.dur/60)+' minutes, computer voice. ';"
assert s.count(old) == 1
s = s.replace(old, "const m=Math.round(d.dur/60)+' min, computer voice. ';n.textContent=q.get('words')?'These are the words of the recording. '+m:m+'Shorter than the page, not word for word. Follow along: ';")
for a, b in [('gap:8px 12px;margin-top:10px', 'gap:8px;margin-top:8px'), ('.jump{flex:1 1 190px', '.jump{flex:1 1 100px'), ('.speed{flex:0 0 96px}', '.speed{flex:0 0 84px}'), ('#player{padding:10px 12px}', '#player{padding:8px 12px}'), ('#note{margin:10px 0 0', '#note{margin:6px 0 0')]:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open(D + '/listen.html', 'w', encoding='utf-8').write(s)
