"""Batch 4: about 350 smaller items, the Chapter 1 heading test and the award sentence. Writes drafts only."""
import os
import b4_ch1_8, b4_ch9_12, b4_ch13_15, b4_front_back, bank4, b4_heads
from b4 import *
s = src('597209'); T = 'title=%CE%B2-Oxidation+and+ketone+bodies'
if T in s: lib.ed('597209', 'bank-metabolism-1-F004', T, 'title=Fatty+acid+oxidation', 'The set no longer has ketone bodies.', n=s.count(T), kind='link'); lib.ed('597209', 'bank-metabolism-1-F004', 'title="Try It: &beta;-Oxidation and ketone bodies"', 'title="Try It: Fatty acid oxidation"', 'Frame title.', n=src('597209').count('title="Try It: &beta;-Oxidation and ketone bodies"'), kind='link')
TF = dict(b4_ch13_15.TFILES); TF.update({k: v.replace(T, 'title=Fatty+acid+oxidation') for k, v in bank4.TF.items()})
b4_heads.run()
miss = sorted(set(OPEN) - set(OUT)); extra = sorted(set(OUT) - set(OPEN)); assert not miss and not extra, (miss, extra)
json.dump({i: OUT[i] for i in sorted(OUT)}, open(D + '/batch4_outcomes.json', 'w'), indent=1, ensure_ascii=False)
for name, t in list(b4_front_back.FILES.items()) + list(bank4.FILES.items()) + [('t/' + k, v) for k, v in TF.items()]:
    os.makedirs(os.path.dirname(f'{D}/{name}') or D, exist_ok=True); open(f'{D}/{name}', 'w', encoding='utf-8').write(t); print('file', name)
lib.finish(4); bank4.finish_bank(4)
from collections import Counter
print(len(OUT), Counter(v if isinstance(v, str) else v[0] if isinstance(v, (list, tuple)) else v.get('state') for v in OUT.values()))
