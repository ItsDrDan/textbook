"""Batch GG: the book PDF holds a picture to 216 pt tall (and about 510 pt wide). Smallest word label on every drawing in print; 6 pt is the floor.
python3 tools/batchGG_printsize.py <folder with figures/batchGG>    (small digits and signs, set below 12 px, are not word labels)"""
import re, glob, sys, os, json
low = []; tall = 0; n = 0; worst = (99, '')
SZ = json.load(open(sys.argv[1] + '/batchGG_sizes.json'))
for f in sorted(glob.glob(sys.argv[1] + '/figures/batchGG/*.svg')):
    s = open(f).read(); w, h = map(float, re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"', s).groups()); k = os.path.basename(f)[:-4]
    F = [float(m[0]) for m in re.findall(r'<text[^>]*font-size="([\d.]+)"[^>]*>(.*?)</text>', s, re.S) if re.search(r'[A-Za-z\u0391-\u03c9]', re.sub('<[^>]+>', '', m[1]))]
    F = [x for x in F if x >= 12]
    if not F: continue
    n += 1; show = {'nadh-whole': 480}.get(k, 680 if k[0] != 'p' else SZ[k][0])
    pt = min(F) * min(216 / h, 510 / w, show * .75 / w); tall += 216 / h < min(510 / w, show * .75 / w); worst = min(worst, (pt, k))
    if pt < 6: low.append((k, round(pt, 1), round(h)))
print(n, 'drawings with letters;', tall, 'held by the 216 pt height; smallest', worst[1], round(worst[0], 1), 'pt; below 6 pt:', low)
