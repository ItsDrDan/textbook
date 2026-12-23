"""Put the drawings of a multi-drawing example figure side by side.

LibreTexts makes every <img> display:block, so drawings stack even when they fit in one row.
It also makes every <figure> a flex column, so the figure's direct children stack too.
Each drawing goes in its own fixed-width inline-block box, and all the boxes go in ONE wrapper div:
they sit side by side when there is room (screen and PDF) and stack on a phone. Running it twice changes nothing.
Usage: sidebyside.fix(html, ['batchFI', 'batchFH'])
"""
import re

FIG = re.compile(r'(<figure class="figure" style="text-align:center;">)((?:(?:<img [^>]*/>|<span style="[^"]*vertical-align:middle;">[^<]*</span>)\s*){2,})(<figcaption)')
IMG = re.compile(r'<img [^>]*/>')
OLD = re.compile(r'style="display:inline-block;[^"]*"')
NEW = 'style="display:block;max-width:100%;height:auto;margin:0 auto;"'
BOX = '<div style="display:inline-block;vertical-align:%s;width:%spx;max-width:100%%;margin:4px 8px;">%s</div>'

ROW = '<div style="width:100%;text-align:center;">'
UNWRAPPED = re.compile(r'(<figure class="figure" style="text-align:center;">)((?:<div style="display:inline-block;vertical-align:\w+;[^"]*"><img [^>]*/></div>){2,})(<figcaption)')


def fix(html, batches):
    n = [0]

    def one(m):
        imgs = IMG.findall(m.group(2))
        if len(imgs) < 2 or not all(any('/figures/%s/' % b in i for b in batches) for i in imgs):
            return m.group(0)
        n[0] += 1
        out = ''
        for i in re.findall(r'<img [^>]*/>|<span .*?</span>', m.group(2)):  # a "+" or arrow stays in the row
            if i.startswith('<span'):
                out += i
                continue
            assert OLD.search(i), i[:400]
            out += BOX % ('middle' if 'vertical-align:middle' in i else 'bottom', re.search(r' width="(\d+)"', i).group(1), OLD.sub(NEW, i))
        return m.group(1) + ROW + out + '</div>' + m.group(3)
    html = FIG.sub(one, html)
    html, k = UNWRAPPED.subn(lambda m: m.group(1) + ROW + m.group(2) + '</div>' + m.group(3), html)  # first version had no wrapper
    return html, n[0] + k
