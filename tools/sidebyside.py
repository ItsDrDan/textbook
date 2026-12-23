"""Put the drawings of a multi-drawing example figure side by side.

LibreTexts makes every <img> display:block, so drawings stack even when they fit in one row.
Each drawing goes in its own fixed-width inline-block box: they sit side by side when there is
room (screen and PDF) and stack on a phone. Running it twice changes nothing.
Usage: sidebyside.fix(html, ['batchFI', 'batchFH'])
"""
import re

FIG = re.compile(r'(<figure class="figure" style="text-align:center;">)((?:<img [^>]*/>\s*){2,})(<figcaption)')
IMG = re.compile(r'<img [^>]*/>')
OLD = 'style="display:inline-block;max-width:100%;height:auto;margin:4px 8px;"'
NEW = 'style="display:block;max-width:100%;height:auto;margin:0 auto;"'
BOX = '<div style="display:inline-block;vertical-align:bottom;width:%spx;max-width:100%%;margin:4px 8px;">%s</div>'


def fix(html, batches):
    n = [0]

    def one(m):
        imgs = IMG.findall(m.group(2))
        if not all(any('/figures/%s/' % b in i for b in batches) for i in imgs):
            return m.group(0)
        n[0] += 1
        out = ''
        for i in imgs:
            assert OLD in i, i[:200]
            out += BOX % (re.search(r' width="(\d+)"', i).group(1), i.replace(OLD, NEW))
        return m.group(1) + out + m.group(3)
    return FIG.sub(one, html), n[0]
