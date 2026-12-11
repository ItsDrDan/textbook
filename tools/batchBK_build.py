"""Batch BK (2026-12-11): sources opened in the browser for claims left open in the minor-fix round.
- CLM-7-18 (7.3, 597123): cartridge pH 3.5-6.5 -> 3.3-6.8 (DailyMed labels: Carbocaine 2% with levonordefrin 3.3-5.5,
  3% plain 4.5-6.8; Citanest Forte with epinephrine 3.3-5.5). Text, figure alt and the SVG (re-uploaded, same name).
- CLM-7-38 (7.11, 597131): source added (DPR SprayDays "Community Health Tips": clothing, washing work clothes apart,
  showering before family contact, keeping windows closed during nearby applications). Wording unchanged.
- CLM-10-34 (10.10, 597163): sourced heat line added (NWS Hanford: fewest 100 F days in a year at Fresno 15 (1956), most 69 (2021));
  the box's sources are renumbered 1-5.
- Confirmed with no change: CLM-8-38 (Textile Exchange MMR 2025: MMCF 6% in 2024), CLM-9-21 (Fresno County 2024 report:
  almonds $1,458,370,000 = about $1.46 billion).
uploads: PUT /@api/deki/pages/597123/files/=fig-p597123-lidocaine-neutral.svg from figures/pages/batchBK (same name, keeps file id 512790).
Run from the repo root: python3 tools/batchBK_build.py"""
import hashlib, json, os, re, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
A = 'style="text-decoration:underline"'
L = lambda href, text: '<a %s href="%s" rel="noopener" target="_blank">%s</a>' % (A, href, text)
DM = 'https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid='
pages, order, E = {}, [], {}
def e(p, old, new, n=1, note=''):
    if p not in pages:
        t = open('pages/live/%s.html' % p, encoding='utf-8').read(); pages[p] = [t, t]; order.append(p)
    t = pages[p][1]; assert t.count(old) == n, (p, note, t.count(old)); pages[p][1] = t.replace(old, new)
    E.setdefault(p, []).append({'old': old, 'new': new, 'count': n, 'note': 'BK ' + note})

e('597123', 'The cartridge solution is acidic (about pH 3.5&ndash;6.5, lowest in cartridges that contain epinephrine) so the drug',
  'The cartridge solution is acidic (about pH 3.3&ndash;6.8, lowest in cartridges that contain a vasoconstrictor such as epinephrine; Source: U.S. product labels on DailyMed, '
  + L(DM + '1f2f9e40-e437-4124-97b7-df67dbafd154', 'Carbocaine (mepivacaine)') + ' and ' + L(DM + '801a4f80-397b-46c5-ad3e-a80594e7bda2', 'Citanest Forte Dental (prilocaine with epinephrine)')
  + ') so the drug', note='CLM-7-18 text')
e('597123', 'which is acidic at about pH 3.5 to 6.5,', 'which is acidic at about pH 3.3 to 6.8,', note='CLM-7-18 figure alt')

e('597131', 'or by residue carried home on clothing.</p>',
  'or by residue carried home on clothing (Source: California Department of Pesticide Regulation, '
  + L('https://spraydays.cdpr.ca.gov/Home/CommunityHealth', 'SprayDays California: Community Health Tips') + ').</p>', note='CLM-7-38 source')

# 10.10: new source 1, old 1-4 become 2-5 (only inside the Valley Connection box)
t = open('pages/live/597163.html', encoding='utf-8').read()
i = t.find('Valley Connection: When Summer Heat'); j = t.find('</p>', t.find('<strong>Sources:</strong>', i)) + 4
box = t[i:j]
nb = re.sub(r'<sup>(\d)</sup>', lambda m: '<sup>%d</sup>' % (int(m.group(1)) + 1), box)
for k in (4, 3, 2, 1):
    nb = nb.replace(' %d. ' % k if k > 1 else '<strong>Sources:</strong> 1. ', (' %d. ' % (k + 1)) if k > 1 else '<strong>Sources:</strong> 2. ', 1)
nb = nb.replace('<strong>Sources:</strong> 2. ', '<strong>Sources:</strong> 1. National Weather Service Hanford, '
    + L('https://www.weather.gov/media/hnx/Number%20of%20Days%20at%20FresnoTemps.pdf', 'Number of Days (Temperature) at Fresno') + '. 2. ', 1)
nb = nb.replace('<p>Valley summers are long and hot, and many families work outside',
    '<p>Valley summers are long and hot: in Fresno&rsquo;s weather records, every year has had at least 15 days of 100&nbsp;&deg;F or hotter, and 2021 had 69.<sup>1</sup> Many families work outside', 1)
assert nb.count('<sup>1</sup>') == 1 and re.findall(r'<sup>(\d)</sup>', nb) == ['1', '2', '3', '3', '4', '5'], re.findall(r'<sup>(\d)</sup>', nb)
assert all(' %d. ' % k in nb for k in (2, 3, 4, 5)) and 'Sources:</strong> 1. National' in nb
e('597163', box, nb, note='CLM-10-34 heat days + renumbered sources')

h = lambda x: hashlib.sha256(x.encode()).hexdigest()
sha = {p: {'before': h(pages[p][0]), 'after': h(pages[p][1])} for p in order}
for p in order: open('audit/preview/%s.html' % p, 'w', encoding='utf-8').write(pages[p][1])
up = [{'page': '597123', 'name': 'fig-p597123-lidocaine-neutral.svg', 'path': 'figures/pages/batchBK/fig-p597123-lidocaine-neutral.svg', 'fileid': '512790'}]
json.dump({'batch': 'BK', 'date': '2026-12-11', 'uploads': up, 'edits': E}, open('tools/batchBK_2026-12-11.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(sha, open('tools/batchBK_sha_2026-12-11.json', 'w'))
print(sum(len(v) for v in E.values()), 'edits on', len(E), 'pages')
