#!/usr/bin/env python3
"""Batch BQ (2026-12-12): virtual-lab wording. Make-up links for printed reports, the three new labs, 20 tested simulations.
Builds tools/batchBQ_2026-12-12.json ({page: [[old, new], ...]}) and the SHA-256 of each page before and after.
Builds from pages/live as it was before BQ, so it stops if an anchor is missing. Do not rerun after the save."""
import json, hashlib, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
HUB = 'https://itsdrdan.github.io/chem3blabs/'
L = lambda p, t: f'<a href="{HUB}labs/{p}/" target="_blank" rel="noopener">{t}</a>'
E = {
 '597396': [
  ['simulated-urine analysis is not yet in the manual.</li>',
   'simulated-urine analysis is not yet in the manual. Both topics have a virtual lab (next item).</li>'],
  ['has an interactive simulation of every experiment and workshop in the manual. Students run',
   f'has 20 interactive simulations: every experiment and workshop in the manual, plus three new labs that are not in the manual yet ({L("soap","Making and Testing Soap")}, {L("digest","Digestion of Foods")} and {L("urine","Urinalysis")}, which uses simulated urine). Students run'],
  ['answer the manual&rsquo;s questions and print the report sheet. Use it for',
   'and answer the lab&rsquo;s questions. Every station is open for practice, but the report PDFs open only with a <strong>make-up link</strong>, a signed link that names the student, the lab and the last day it works. Dr. Dan makes these links for FCC CHEM 3B students; the instructor guide explains what instructors at other schools can do. A virtual lab does not count as one of the hands-on experiments. Use it for'],
 ],
 '598377': [
  ['answer the manual&rsquo;s questions. Use it to prepare before lab, to review for a lab practical, or for a make-up your instructor approves.',
   'answer the lab&rsquo;s questions. Every station is open for practice, so use it to prepare before lab or to review for a lab practical. You can also use it for a make-up your instructor approves: to print the report for credit, you need a make-up link from your instructor, and you can get it before or after you do the lab.'],
 ],
 '597272': [
  ['describe it for courses that run it).</p>',
   f'describe it for courses that run it). The Virtual Lab Hub has a simulation for each of these topics: {L("digest","Digestion of Foods")} and {L("urine","Urinalysis")}, which uses simulated urine.</p>'],
 ],
 '598376': [
  ['each of its 17 simulations passes', 'each of its 20 simulations passes'],
  ['375-pixel phone screen. (last full run of all 17: November 29, 2026).', '375-pixel phone screen (last full run of all 20: December 12, 2026).'],
 ],
}
sha = lambda s: hashlib.sha256(s.encode()).hexdigest()
out = {}
for p, ed in E.items():
    f = R/'pages/live'/f'{p}.html'; h = f.read_text(); n = h
    for a, b in ed:
        assert n.count(a) == 1, (p, n.count(a), a[:60]); n = n.replace(a, b)
    out[p] = {'before': sha(h), 'after': sha(n), 'edits': ed}; print(p, len(ed), sha(h)[:8], '->', sha(n)[:8])
(R/'tools/batchBQ_2026-12-12.json').write_text(json.dumps(out, ensure_ascii=False, indent=1)+'\n')
