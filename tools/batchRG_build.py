"""Batch RG (2026-12-15; links made bigger and bold, and each card kept on one printed page, in later saves the same day; the intro line and the first card are wrapped in div.rg-keep so the heading never prints alone at the bottom of a page (the PDF printer ignores break-after:avoid)): a "Review Games" section on each chapter's Practice Games page, with cards for
Carbon Cosmos! (a planet of that chapter) and Trail Mixture! (the CHEM 3B Day Hike of that chapter).
Link cards, not frames (the pages already hold 4 to 7 game frames). Each card prints as a QR block (same as batch AK/BA).
Carbon Cosmos! numbers its planets by the 17 course units (games/data/chapters.js), Trail Mixture! by the 15 book chapters.
Writes t/rgNNc.html, t/rgNNt.html, qr/rgNNc.svg, qr/rgNNt.svg and tools/batchRG_2026-12-15.json ({page id: section html}).
The section goes in right before the "Quick Checks from This Chapter" section (checked once per page at save time).
Run from the repo root with segno (a venv)."""
import json, segno

T = 'itsdrdan.github.io/textbook/t/'
CC = 'https://itsdrdan.github.io/carboncosmos/'
TM = 'https://itsdrdan.github.io/trailmixture/'
ICON = 'https://itsdrdan.github.io/textbook/figures/cards/'
# book chapter: (Practice Games page id, chapter title, [(planet, name, what) ...] first = QR target, Trail Mixture! stop)
PLANET = {1: 'Functiona', 2: 'Alkara', 3: 'Benzara', 4: 'Hydroxa', 5: 'Carbonyla', 6: 'Chiralis', 7: 'Estera', 8: 'Aminara',
          9: 'Saccharon', 10: 'Lipidia', 11: 'Peptida', 12: 'Enzymos', 13: 'Helixa', 14: 'Glycolys', 15: 'Mitochon', 16: 'Ketona', 17: 'Ureon'}
CH = {
 1: ('597232', 'Bonding Review', [1], 'Hybrid Orchards'),
 2: ('597231', 'Alkanes and Cycloalkanes', [2], 'Methane Meadows'),
 3: ('597233', 'Alkenes, Alkynes, and Aromatic Compounds', [2, 3], 'Benzene Grove'),
 4: ('597234', 'Alcohols, Phenols, Ethers, and Thiols', [4], 'Hydroxyl Falls'),
 5: ('597235', 'Aldehydes and Ketones', [5, 6], 'Carbonyl Cave'),
 6: ('597236', 'Carboxylic Acids and Esters', [7], 'Ester Landing'),
 7: ('597237', 'Amines and Amides', [8], 'Amide Ridge'),
 8: ('597238', 'Carbohydrates', [9], 'Glucose Canyon'),
 9: ('597239', 'Lipids', [10], 'Lipid Lake'),
 10: ('597240', 'Amino Acids and Proteins', [11], 'Peptide Pass'),
 11: ('597241', 'Enzymes and Vitamins', [12], 'Lock-and-Key Rock'),
 12: ('597242', 'Nucleic Acids and Protein Synthesis', [13], 'Helix Overlook'),
 13: ('597243', 'Carbohydrate Metabolism', [14], 'Glycolysis Glacier'),
 14: ('597244', 'Metabolism and Energy Production', [15], 'Krebs Cycle Dome'),
 15: ('597245', 'Metabolism of Lipids and Proteins', [16, 17], 'Beta-Oxidation Peak'),
}
WHAT = {2: 'alkanes, alkenes and alkynes', 3: 'aromatic compounds', 5: 'aldehydes and ketones', 6: 'chirality',
        16: 'lipid metabolism', 17: 'amino acid metabolism'}
A = lambda href, text: f'<a style="text-decoration:underline;font-weight:bold;" href="{href}" target="_blank" rel="noopener">{text}</a>'
def qrblock(code, lead):
    return (f'<div class="showprint" style="font-size:0.9em;overflow:hidden;"><img src="https://itsdrdan.github.io/textbook/qr/{code}.svg" '
            f'alt="QR code for {T}{code}" width="96" height="96" style="float:right;width:96px;height:96px;margin:0 0 6px 12px;" />'
            f'<p>{lead} Scan the QR code or go to <strong>{T}{code}</strong>.</p></div>')
def card(icon, color, title, about, forch, links, code, lead):
    return (f'<div class="box-note" style="border-left:6px solid {color};overflow:hidden;page-break-inside:avoid;break-inside:avoid;">\n'
            f'<img src="{ICON}{icon}.svg" alt="" width="56" height="56" style="float:left;width:56px;height:56px;margin:2px 12px 6px 0;" />\n'
            f'<p class="boxtitle">{title}</p>\n<p>{about}</p>\n<p><strong>For this chapter:</strong> {forch}</p>\n'
            f'<div class="hideprint dd-noprint">\n<p style="font-size:1.05em;">{links}</p>\n</div>\n{qrblock(code, lead)}\n</div>\n')
OUT, FWD = {}, {}
for n, (page, title, planets, stop) in CH.items():
    nn = f'{n:02d}'
    pl = [(p, PLANET[p], CC + f'?planet={p}&amp;cine=0') for p in planets]
    qr_p = pl[-1] if n == 3 else pl[0]          # Ch 3: Benzara (aromatics) is the planet only this chapter has
    if len(pl) == 1:
        forch = f'planet {pl[0][1]} (Unit {pl[0][0]}).'
        links = A(pl[0][2], f'Fly to planet {pl[0][1]} in a new tab')
        lead = f'This game runs online (planet {pl[0][1]}).'
    else:
        forch = ' and '.join(f'planet {nm} (Unit {p}, {WHAT[p]})' for p, nm, _ in pl) + '.'
        links = ' &middot; '.join(A(u, f'Fly to planet {nm}') for p, nm, u in pl) + ' (each opens in a new tab)'
        other = [nm for p, nm, _ in pl if p != qr_p[0]][0]
        lead = f'This game runs online (planet {qr_p[1]}; planet {other} is next to it on the map).'
    c1 = card('carboncosmos', '#1f2a44', 'Carbon Cosmos!',
              'A space review game: fly from planet to planet, answer questions to clear each one, and beat Madame Isomer. Your score is saved in this browser.',
              forch, links, f'rg{nn}c', lead)
    tmu = TM + f'?course=3B&amp;ch={n}'
    c2 = card('trailmixture', '#5c8a6e', 'Trail Mixture!',
              'A hiking review game in the Sierra Nevada: answer questions to cover 100 miles to the next stop, and keep your crew&rsquo;s food and health up. Your trail is saved in this browser.',
              f'the Day Hike to {stop} (Chapter {n}, {title}).', A(tmu, f'Start the {stop} Day Hike in a new tab'),
              f'rg{nn}t', f'This game runs online (the {stop} Day Hike).')
    OUT[page] = ('<div class="mt-section"><h2 class="editable">Review Games</h2>\n'
                 '<div class="rg-keep" style="page-break-inside:avoid;break-inside:avoid;"><p>Two story games that review this chapter. Each link opens this chapter&rsquo;s part of the game in a new tab. '
                 'Play them after the games above, or when you review for an exam.</p>\n' + c1 + '</div>' + c2 + '</div>')
    FWD[f'rg{nn}c'] = qr_p[2].replace('&amp;', '&'); FWD[f'rg{nn}t'] = tmu.replace('&amp;', '&')
tpl = '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Open the game</title><meta http-equiv="refresh" content="0; url={a}"><script>location.replace("{u}")</script></head><body style="font-family:system-ui,sans-serif;padding:24px"><p><a href="{a}">Open the game</a></p></body></html>\n'
for code, u in FWD.items():
    open(f't/{code}.html', 'w').write(tpl.format(a=u.replace('&', '&amp;'), u=u))
    segno.make('https://' + T + code, micro=False, error='m').save(f'qr/{code}.svg', kind='svg', scale=4, border=2,
        dark='#1f2a44', xmldecl=False, svgclass='segno', lineclass='qrline', omitsize=True)
json.dump(OUT, open('tools/batchRG_2026-12-15.json', 'w'), ensure_ascii=False, indent=1)
print(len(OUT), 'pages,', len(FWD), 'forwarding pages and QR codes')
