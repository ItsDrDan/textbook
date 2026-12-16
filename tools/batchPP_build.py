"""Batch PP (2026-12-15): a Periodic Pursuit! card in the "Review Games" section (batch RG) of 12 Practice Games pages,
linking to the game's CHEM 3B lines with ?course=3B&mode=<line> (added in Periodic Pursuit! v1.16).
Chapters 2, 11 and 15 get no card: no line fits them.
  Functional Group Pursuit (fg): Ch 1 (1.6), 4, 6, 7     Reaction Pursuit (rxn): Ch 3, 4, 5, 6, 7
  Biomolecule Pursuit (mac): Ch 8, 9, 10, 12            Molecule Pursuit (mol): Ch 13 (pyruvate, lactate), 14 (citric acid cycle)
The card goes in as the last card of the Review Games section (before the section's closing </div>, which comes right
before "Quick Checks from This Chapter"), and the section's first line changes from "Two story games" to "Three story games".
Writes t/ppNN.html, qr/ppNN.svg (first line listed) and tools/batchPP_2026-12-15.json ({page id: card html}).
Run from the repo root with segno (a venv)."""
import json, segno
# reuse the card() and qrblock() helpers without re-running batch RG's writes
src = open('tools/batchRG_build.py').read().split('OUT, FWD = {}, {}')[0]
rg = {}; exec(src, rg)
PP = 'https://itsdrdan.github.io/periodicpursuit/'
LINE = {'fg': ('Functional Group Pursuit', 'track the thief by functional group'),
        'rxn': ('Reaction Pursuit', 'name the reaction type and find the missing product'),
        'mac': ('Biomolecule Pursuit', 'carbohydrates, lipids, proteins and nucleic acids, with the Benedict&rsquo;s, Seliwanoff&rsquo;s, iodine and biuret tests'),
        'mol': ('Molecule Pursuit', 'follow pyruvate, lactate and the citric acid cycle acids through the reactions of metabolism')}
CHL = {1: ['fg'], 3: ['rxn'], 4: ['fg', 'rxn'], 5: ['rxn'], 6: ['fg', 'rxn'], 7: ['fg', 'rxn'],
       8: ['mac'], 9: ['mac'], 10: ['mac'], 12: ['mac'], 13: ['mol'], 14: ['mol']}
OUT, FWD = {}, {}
for n, lines in CHL.items():
    page = rg['CH'][n][0]; nn = f'{n:02d}'
    url = lambda m: PP + f'?course=3B&amp;mode={m}'
    forch = ' and '.join(f'{LINE[m][0]} ({LINE[m][1]})' for m in lines) + '.'
    if len(lines) == 1:
        links = rg['A'](url(lines[0]), f'Start {LINE[lines[0]][0]} in a new tab')
        lead = f'This game runs online ({LINE[lines[0]][0]}).'
    else:
        links = ' &middot; '.join(rg['A'](url(m), f'Start {LINE[m][0]}') for m in lines) + ' (each opens in a new tab)'
        lead = f'This game runs online ({LINE[lines[0]][0]}; pick {LINE[lines[1]][0]} from the line cards).'
    OUT[page] = rg['card']('periodicpursuit', '#2c4a6e', 'Periodic Pursuit!',
        'A detective chase: answer a clue at each stop to follow the thief, and catch them before the clock runs out. Your Case Book is saved in this browser.',
        forch, links, f'pp{nn}', lead)
    FWD[f'pp{nn}'] = url(lines[0]).replace('&amp;', '&')
tpl = '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Open the game</title><meta http-equiv="refresh" content="0; url={a}"><script>location.replace("{u}")</script></head><body style="font-family:system-ui,sans-serif;padding:24px"><p><a href="{a}">Open the game</a></p></body></html>\n'
for code, u in FWD.items():
    open(f't/{code}.html', 'w').write(tpl.format(a=u.replace('&', '&amp;'), u=u))
    segno.make('https://' + rg['T'] + code, micro=False, error='m').save(f'qr/{code}.svg', kind='svg', scale=4, border=2,
        dark='#1f2a44', xmldecl=False, svgclass='segno', lineclass='qrline', omitsize=True)
json.dump(OUT, open('tools/batchPP_2026-12-15.json', 'w'), ensure_ascii=False, indent=1)
print(len(OUT), 'cards,', len(FWD), 'forwarding pages and QR codes')
