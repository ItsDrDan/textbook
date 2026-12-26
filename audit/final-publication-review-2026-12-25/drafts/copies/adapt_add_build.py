"""Build the 61 newer bank questions (fb-3B-2316 to 2376) in the ADAPT multiple-choice format. Writes adapt_add_payloads.json.
Same shuffle, wording and shape as tools/adapt_export.py. {IMG} is replaced with the uploaded picture's address."""
import json, glob, random, html, os, re
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..'))
B = {q['id']: q for f in glob.glob(R + '/bank/*.json') for q in json.load(open(f))}
ALT = {2316: 'Skeletal structure, C₇H₁₆: a zigzag chain of 6 carbon atoms; counting from the left, a methyl group (CH₃) on the third carbon.',
2317: 'Skeletal structure, C₇H₁₆: a zigzag chain of 5 carbon atoms; counting from the left, a methyl group (CH₃) on the second carbon and another on the third carbon.',
2318: 'Skeletal structure, C₉H₂₀: a zigzag chain of 6 carbon atoms; counting from the left, a methyl group (CH₃) on the second carbon and a two-carbon branch on the fourth carbon.',
2319: 'Skeletal structure, C₅H₁₁Br: a zigzag chain of 4 carbon atoms; counting from the left, a Br atom on the second carbon and a methyl group (CH₃) on the third carbon.',
2320: 'Skeletal structure, C₇H₁₃Br: a six-membered ring of carbon atoms with single bonds only; a Br atom on the top carbon; going clockwise, a methyl group (CH₃) two carbons away.',
2321: 'Skeletal structure, C₈H₁₆: a five-membered ring of carbon atoms with single bonds only; a two-carbon branch on the top carbon; a methyl group (CH₃) on the next carbon clockwise.',
2322: 'Skeletal structure, C₈H₁₅Cl: a six-membered ring of carbon atoms with single bonds only; a Cl atom on the top carbon; a two-carbon branch on the bottom carbon, directly across the ring.',
2323: 'Skeletal structure, C₉H₁₈: a six-membered ring of carbon atoms with single bonds only; methyl groups (CH₃) on the top carbon, on the next carbon clockwise, and on the bottom carbon.'}
ent = lambda s: s.encode('ascii', 'xmlcharrefreplace').decode()
out = []
for n in range(2316, 2377):
    i = f'fb-3B-{n}'; q = B[i]; o = list(range(4)); random.Random(i).shuffle(o); idn = 'ifb3B%d_' % n
    p = f"<p>{q['q']}</p>\n" + (f'<p style="text-align:center"><img alt="{html.escape(ALT[n])}" src="{{IMG}}" style="max-width:100%" /></p>\n' if q.get('s') else '')
    k = idn + str(o.index(0))
    qti = dict(prompt=ent(p), simpleChoice=[dict(identifier=idn + str(j), value=ent(f'<p>{q["c"][c]}</p>\n'), correctResponse=c == 0) for j, c in enumerate(o)],
               feedback={k: ent(f"<p>Correct! {q['w']}</p>\n"), 'incorrect': ent(f"<p>Not quite. Hint: {q['h']}</p>\n")}, questionType='multiple_choice', jsonType='question_json')
    assert not q.get('f') and not q.get('cs') and len(set(q['c'])) == 4 and q['k'] == 0
    out.append(dict(id=i, ch=int(q['sec'].split('.')[0]), img=f'{i}_s.png' if q.get('s') else None, qti=qti, hint=ent(f"<p>{q['h']}</p>")))
json.dump(out, open(os.path.dirname(os.path.abspath(__file__)) + '/adapt_add_payloads.json', 'w'), indent=0)
from collections import Counter
print(len(out), sorted(Counter(x['ch'] for x in out).items()), 'key spots', Counter([c['correctResponse'] for c in x['qti']['simpleChoice']].index(True) for x in out), os.path.getsize(os.path.dirname(os.path.abspath(__file__)) + '/adapt_add_payloads.json'))
