/* Batch GA: seven older pictures redrawn (13.1, 13.3, 14.4, 15.4, 15.10) in the style of batch FZ.
   node tools/batchGA_draw.js [outdir] -> figures/batchGA/*.svg. Alt text: batchGA_alts.json. The coenzyme drawings are checked by atom count. */
const fs = require('fs'), path = require('path');
const Z = require('./batchFZ_draw.js'), G = require('./glycolysis.js'), PF = require('./printfix.js'), ALT = require('./batchGA_alts.json');
const { label, line, dbl, head, chain, textW, firstW, hlRect, r1, sideColor, svgWrap, INK, RED, MUTED, HL, HL_ST, GREEN } = G.H, { M, t, deg, curve, sweep, bilayer, vessel, fig, sw } = Z;
const PURPLE = '#5b4790', NAVY = '#3b4a63', BLUE = '#2c5f9c', OUT = {};
Object.assign(Z.ALT, ALT);
const save = (n, W, H, s) => { OUT[n] = PF.fixSvg(svgWrap(W, H, s, ALT[n])); };
const L = (x, y, s, f = 15, o = {}) => t(x, y, s, f, Object.assign({ anchor: 'start' }, o)), it = (x, y, s, o = {}) => t(x, y, s, 14, Object.assign({ color: MUTED, weight: 700, italic: true }, o));
const title = s => t(18, 26, s, 19, { anchor: 'start', weight: 900, color: PURPLE });
const rect = (x, y, w, h, rx, fill, st, sw_ = 2) => `<rect x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" rx="${rx}" fill="${fill}" stroke="${st}" stroke-width="${sw_}"/>`;
const box = (x, y, w, h, rows, k = 'mol', f = 15.5) => { const c = { mol: ['#fff', '#8fa6b8', INK], en: ['#fff6e2', '#d9b75c', '#6f5210'], gr: ['#e2f3ea', '#86c4a7', '#1c6344'], pu: ['#f2e8f7', '#b48cc8', '#5b3a72'] }[k]; return rect(x - w / 2, y - h / 2, w, h, k === 'en' ? Math.min(h / 2, 26) : 11, c[0], c[1]) + rows.map((q, i) => t(x, y + (i - (rows.length - 1) / 2) * 20, q, f, { color: c[2] })).join(''); };
const arrow = (x1, y1, x2, y2, o = {}) => { const a = Math.atan2(y2 - y1, x2 - x1); return line(x1, y1, x2 - Math.cos(a) * 6, y2 - Math.sin(a) * 6, o.w || 3.4, INK).replace('/>', o.dash ? ' stroke-dasharray="7 6"/>' : '/>') + head(x2, y2, deg(x2 - x1, y2 - y1), INK, 14); };
const bend = (a, c, d, b, o = '') => { const g = Math.atan2(b[1] - d[1], b[0] - d[0]); return curve(a, c, d, [b[0] - Math.cos(g) * 5, b[1] - Math.sin(g) * 5], o) + head(...b, g * 180 / Math.PI, MUTED, 11); };
const place = (m, hl, x, y, s = .8) => { const q = M[m].draw(hl), xs = [...q.svg.matchAll(/<(?:rect x|text x|line x1|circle cx)="([-\d.]+)"/g)].map(z => +z[1]), c = (Math.min(...xs) + Math.max(...xs) + 22) / 2; return `<g transform="translate(${r1(x - c * s)} ${r1(y - q.h * s / 2)}) scale(${s})">${q.svg}</g>`; };
/* mitochondrion: smooth outer membrane, inner membrane folded into cristae */
function mito(X0, Y0, X1, Y1, top, bot, dt = 30, db = 34) {
  const x0 = X0 + 15, y0 = Y0 + 15, x1 = X1 - 15, y1 = Y1 - 15, r = 46; let p = `M${x0 + r} ${y0}`;
  const fold = (x, d, y, s) => `H${x - s * 9}V${y + d - Math.sign(d) * 9}Q${x - s * 9} ${y + d} ${x} ${y + d}Q${x + s * 9} ${y + d} ${x + s * 9} ${y + d - Math.sign(d) * 9}V${y}`;
  for (const x of top) p += fold(x, dt, y0, 1); p += `H${x1 - r}Q${x1} ${y0} ${x1} ${y0 + r}V${y1 - r}Q${x1} ${y1} ${x1 - r} ${y1}`; for (const x of bot.slice().reverse()) p += fold(x, -db, y1, -1); p += `H${x0 + r}Q${x0} ${y1} ${x0} ${y1 - r}V${y0 + r}Q${x0} ${y0} ${x0 + r} ${y0}z`;
  return rect(X0, Y0, X1 - X0, Y1 - Y0, 58, '#f9dcc4', '#b9672f', 3.4) + `<path d="${p}" fill="#eef8f3" stroke="#b9672f" stroke-width="3"/>`;
}
/* a ring with an arrowhead: one cycle */
function cycle(cx, cy, r, gaps) { let s = ''; for (const [a, b] of gaps) { const P = d => [cx + r * Math.cos(d * Math.PI / 180), cy + r * Math.sin(d * Math.PI / 180)], p = P(a), q = P(b - 5); s += `<path d="M${r1(p[0])} ${r1(p[1])}A${r} ${r} 0 ${b - a > 180 ? 1 : 0} 1 ${r1(q[0])} ${r1(q[1])}" fill="none" stroke="${INK}" stroke-width="3.4"/>` + head(...P(b), b + 90 - 3, INK, 14); } return s; }

/* ---------- 1. the three stages, in a body and a cell (13.1) ---------- */
const hex = (x, y, r = 13, f = '#ffe3a3', s = '#c79428') => `<path d="M${[0, 1, 2, 3, 4, 5].map(i => r1(x + r * Math.cos(i * Math.PI / 3)) + ' ' + r1(y + r * Math.sin(i * Math.PI / 3))).join('L')}z" fill="${f}" stroke="${s}" stroke-width="1.8"/>`;
const bead = (x, y, i) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="10.5" fill="${['#bcd6f2', '#d8c6ee', '#c5e6d2', '#f6cfd6'][i % 4]}" stroke="#5f7893" stroke-width="1.7"/>`;
const tail = (x, y, n = 5, c = '#b98d4a') => `<path d="M${r1(x)} ${r1(y)}` + [...Array(n)].map((_, i) => `l11 ${i % 2 ? 6 : -6}`).join('') + `" fill="none" stroke="${c}" stroke-width="2.6" stroke-linejoin="round"/>`;
const acid = (x, y, n) => tail(x, y, n) + `<circle cx="${x}" cy="${y}" r="6" fill="#f0a94a" stroke="#a9691a" stroke-width="1.5"/>`;
{ const W = 900, H = 1110, P = 170, S = 450, F_ = 735; let s = title('The three stages of catabolism');
  s += rect(10, 46, 880, 262, 18, '#fdf0ee', '#e6c7c1', 1.5) + L(26, 68, 'Stage 1: digestion', 16.5, { weight: 900, color: PURPLE }) + it(26, 90, 'in the digestive tract', { anchor: 'start' });
  // polymers
  s += t(P, 118, 'Proteins') + t(S, 118, 'Polysaccharides') + t(F_, 118, 'Fats');
  let pts = [...Array(8)].map((_, i) => [P - 73 + i * 21, 148 + 8 * Math.sin(i * 1.25)]); s += pts.slice(1).map((p, i) => line(...pts[i], ...p, 3, '#5f7893')).join('') + pts.map((p, i) => bead(...p, i)).join('');
  s += line(S - 80, 148, S + 80, 148, 3, '#c79428') + [...Array(6)].map((_, i) => hex(S - 80 + i * 32, 148)).join('');
  s += rect(F_ - 48, 132, 12, 40, 5, '#d9b98a', '#a9691a', 1.6) + [138, 152, 166].map(y => tail(F_ - 36, y, 7)).join('');
  for (const x of [P, S, F_]) s += arrow(x, 180, x, 228); s += sweep([S, 204], [0, 1], [1, 0], { in: 'H_2O' }) + sweep([P, 204], [0, 1], [1, 0], { in: 'H_2O' }) + sweep([F_, 204], [0, 1], [1, 0], { in: 'H_2O' });
  s += [0, 1, 2, 3].map(i => bead(P - 48 + i * 32, 250, i)).join('') + t(P, 282, 'Amino acids') + [0, 1, 2].map(i => hex(S - 40 + i * 40, 250)).join('') + t(S, 282, 'Monosaccharides (glucose)');
  s += acid(F_ - 84, 246, 5) + acid(F_ - 14, 246, 5) + rect(F_ + 60, 230, 12, 32, 5, '#d9b98a', '#a9691a', 1.6) + t(F_, 282, 'Fatty acids + glycerol');
  // blood
  s += `<g transform="translate(0 402) rotate(-90)">${vessel(0, 10, 84, 880, [[90, 495], [672, 780]])}</g>` + rect(214, 347, 160, 28, 9, '#fff', '#eba79f', 1.4) + t(294, 361, 'carried in the blood', 14.5, { color: '#7c2f2a' });
  // cell
  s += `<path d="M10 456H890V1018Q890 1058 850 1058H50Q10 1058 10 1018z" fill="#fff9ec" stroke="#d9c9a0" stroke-width="2"/>` + `<g transform="translate(0 442) rotate(-90)">${bilayer(0, 12, 888, [P, S, F_])}</g>`;
  s += L(196, 497, 'Stage 2: small molecules', 16.5, { weight: 900, color: PURPLE }) + L(196, 518, 'to acetyl CoA', 16.5, { weight: 900, color: PURPLE }) + it(196, 540, 'starts in the cytosol,', { anchor: 'start' }) + it(196, 558, 'ends in the mitochondrion', { anchor: 'start' });
  s += mito(24, 618, 876, 1044, [110, 340, 590, 810], [90, 210, 330, 470, 600, 730, 820], 26, 26);
  s += arrow(S, 298, S, 530) + box(S, 550, 116, 34, ['Pyruvate']) + it(S + 14, 500, 'glycolysis', { anchor: 'start' }) + box(S + 150, 540, 130, 50, ['a little ATP', 'and NADH'], 'en', 15) + bend([S + 4, 516], [S + 30, 520], [S + 50, 530], [S + 83, 536]);
  s += arrow(S, 568, S, 690) + sweep([S, 646], [0, 1], [-1, 0], { out: 'CO_2' });
  s += line(F_, 298, F_, 710, 3.4) + arrow(F_, 710, S + 82, 710) + it(F_ - 16, 686, 'β-oxidation', { anchor: 'end' });
  s += line(P, 298, P, 590, 3.4) + arrow(P, 590, S - 82, 700);
  s += box(S, 710, 156, 38, ['Acetyl CoA (2 C)'], 'pu', 16);
  // stage 3
  s += L(56, 690, 'Stage 3', 16.5, { weight: 900, color: PURPLE }) + it(56, 711, 'in the', { anchor: 'start' }) + it(56, 729, 'mitochondrion', { anchor: 'start' });
  s += cycle(230, 872, 78, [[-52, 38], [38, 128], [128, 218], [218, 308]]) + t(230, 854, '3i', 16, { color: PURPLE, weight: 900 }) + t(230, 876, 'Citric acid') + t(230, 896, 'cycle');
  s += bend([S - 60, 731], [S - 90, 760], [320, 770], [286, 806]) + bend([165, 830], [130, 815], [118, 800], [112, 780]) + t(112, 764, 'CO_2', 15.5, { color: RED });
  s += curve([P, 600], [P - 10, 680], [P + 20, 740], [P + 40, 782], ' stroke-dasharray="6 5"') + head(P + 42, 788, 70, MUTED, 11);
  s += box(490, 872, 176, 104, ['3ii', 'Electron transport'], 'gr', 15.5) + bend([311, 872], [340, 872], [370, 872], [399, 872]) + t(354, 840, 'NADH', 15.5, { color: BLUE }) + t(354, 858, 'FADH_2', 15.5, { color: GREEN });
  s += sweep([490, 928], [1, 0], [0, 1], { in: 'O_2', out: 'H_2O', d: 40, h: 34 });
  s += box(734, 872, 176, 104, ['3iii', 'Oxidative', 'phosphorylation'], 'gr', 15.5) + arrow(580, 872, 643, 872) + it(612, 850, 'energy') + sweep([734, 928], [1, 0], [0, 1], { in: 'ADP + Ⓟ_i', out: 'most ATP', d: 54, h: 34 });
  s += L(30, 1082, 'Dashed arrow: some amino acids enter the cycle directly.', 14, { color: MUTED, weight: 700 }) + L(480, 1082, 'Ⓟ_i = phosphate ion', 14, { color: MUTED, weight: 700 });
  save('stages-in-the-cell', W, H, s); }

/* ---------- 2. the three stages with structures (13.3) ---------- */
M.aaR = { name: 'Amino acid', draw: () => chain([{ lab: 'COO^−' }, { c: 'C', l: '^+H_3N', r: 'H' }, { lab: 'R' }]) }; M.fa1 = { name: 'Fatty acid', draw: () => chain([{ lab: 'COO^−' }, { lab: 'CH_2' }, { lab: 'CH_2' }, { lab: 'R' }]) };
fig('stages-structures', 900, 1134, 'Food to ATP in three stages', { aa: { m: 'aaR', x: 150, y: 235, name: 'Amino acids' }, g: { m: 'glc', x: 450, y: 235, name: 'Simple sugars (glucose)' }, fa: { m: 'fa1', x: 750, y: 235, name: 'Fatty acids + glycerol' }, p: { m: 'pyr2', x: 450, y: 545, name: '2 Pyruvate' }, ac: { m: 'acoa', x: 450, y: 795, name: 'Acetyl CoA' } }, [
  { a: [150, 104], b: 'aa', x: 150, sw: [{ in: 'H_2O', side: 'r' }] }, { a: [450, 104], b: 'g', x: 450, sw: [{ in: 'H_2O', side: 'r' }] }, { a: [750, 104], b: 'fa', x: 750, sw: [{ in: 'H_2O', side: 'r' }] },
  { a: 'g', b: 'p', x: 450, enz: 'glycolysis', at: [-18, 0], sw: [sw('NAD^+', 'NADH', 'r', { at: -40 }), sw('ADP', 'ATP', 'r', { at: 40 })] }, { a: 'p', b: 'ac', x: 450, sw: [sw('NAD^+', 'NADH', 'r'), sw('CoA–SH', 'CO_2', 'l')] }, { a: 'ac', b: [450, 912], x: 450 }],
  { regions: [[10, 46, 880, 304, '#fdf0ee', ''], [10, 358, 880, 516, '#fff9ec', ''], [10, 882, 880, 240, '#eef8f3', '']],
    back: L(24, 66, 'Stage 1: digestion', 16, { weight: 900, color: PURPLE }) + L(24, 380, 'Stage 2: to', 16, { weight: 900, color: PURPLE }) + L(24, 401, 'acetyl CoA', 16, { weight: 900, color: PURPLE }) + L(24, 904, 'Stage 3: to CO_2, H_2O', 16, { weight: 900, color: PURPLE }) + L(24, 925, 'and most of the ATP', 16, { weight: 900, color: PURPLE }),
    extra: t(150, 92, 'Proteins') + t(450, 92, 'Carbohydrates') + t(750, 92, 'Fats') + arrow(150, 330, 356, 770) + it(212, 560, 'nitrogen comes off', { anchor: 'end' }) + it(212, 578, 'first', { anchor: 'end' }) + arrow(750, 330, 552, 770) + it(692, 560, 'β-oxidation', { anchor: 'start' })
      + cycle(450, 1006, 88, [[-90, 0], [0, 90], [90, 180], [180, 270]]) + t(450, 996, 'Citric acid') + t(450, 1018, 'cycle') + bend([376, 962], [340, 945], [320, 950], [300, 962]) + t(278, 964, 'CO_2', 15.5, { color: RED })
      + bend([540, 1006], [570, 1006], [590, 1006], [628, 1006]) + t(584, 974, 'NADH', 15.5, { color: BLUE }) + t(584, 992, 'FADH_2', 15.5, { color: GREEN }) + box(742, 1006, 224, 74, ['Electron transport', '+ ATP synthase'], 'gr') + sweep([680, 1044], [1, 0], [0, 1], { in: 'O_2', out: 'H_2O', d: 28, h: 34 }) + sweep([806, 1044], [1, 0], [0, 1], { in: 'ADP', out: 'ATP', d: 28, h: 34 }) });
OUT['stages-structures'] = Z.out['stages-structures'];

/* ---------- 3, 4. NAD+ and FAD: whole molecule, and the ring that changes ---------- */
/* atoms: id: [element, x, y, label, hydrogens, charge]; bonds: [a, b, order, ring centre for the inner line, bold] */
const VAL = { C: 4, N: 3, O: 2, P: 5 };
function molecule(name, at, bo, want) { const n = {}; let ch = 0; for (const [k, a] of Object.entries(at)) { const v = bo.filter(b => b[0] === k || b[1] === k).reduce((q, b) => q + b[2], 0); let h = a[4]; ch += a[5] || 0; if (a[0] === 'R') continue; const need = VAL[a[0]] + (a[0] === 'N' && a[5] === 1 ? 1 : a[0] === 'O' && a[5] === -1 ? -1 : 0); if (h === undefined) h = need - v; if (h < 0 || v + h !== need) throw Error(`${name} valence ${k} ${v}+${h} != ${need}`); n[a[0]] = (n[a[0]] || 0) + 1; n.H = (n.H || 0) + h; }
  const f = ['C', 'H', 'N', 'O', 'P'].map(e => n[e] ? e + n[e] : '').join('') + ' ' + ch; if (want && f !== want) throw Error(`${name} is ${f}, want ${want}`); console.log(name, f);
  let s = ''; const cut = (a, b) => { const p = at[a], q = at[b], d = Math.hypot(q[1] - p[1], q[2] - p[2]), g = p[3] ? (Math.abs(q[2] - p[2]) < 8 && /^CH/.test(p[3]) ? 22 : 10.5) : 0; return [p[1] + (q[1] - p[1]) / d * g, p[2] + (q[2] - p[2]) / d * g]; };
  for (const [a, b, o, c, w] of bo) { const p = cut(a, b), q = cut(b, a), W = w || 2.3; if (o === 1) s += line(...p, ...q, W); else if (!c) s += dbl(...p, ...q, 3); else { s += line(...p, ...q, W); const dx = q[0] - p[0], dy = q[1] - p[1], l = Math.hypot(dx, dy); let nx = -dy / l, ny = dx / l; if ((c[0] - p[0]) * nx + (c[1] - p[1]) * ny < 0) { nx = -nx; ny = -ny; } s += line(p[0] + nx * 6 + dx * .13, p[1] + ny * 6 + dy * .13, q[0] + nx * 6 - dx * .13, q[1] + ny * 6 - dy * .13, 2.1); } }
  for (const a of Object.values(at)) if (a[3]) { const e = a[0], left = a[6] === 'l'; s += label(left ? a[1] + firstW(e, 15.5) / 2 : a[1] - firstW(a[3], 15.5) / 2, a[2], a[3], 15.5, { anchor: left ? 'end' : 'start', color: e === 'O' ? RED : e === 'N' ? BLUE : e === 'P' ? '#8a4a0e' : INK }).svg; }
  return s; }
const add = (at, bo, P, x, y, A, B) => { for (const [k, a] of Object.entries(A)) at[P + k] = [a[0], a[1] + x, a[2] + y, ...a.slice(3)]; for (const b of B) bo.push([P + b[0], P + b[1], b[2], b[3] && [b[3][0] + x, b[3][1] + y], b[4]]); };
const RIB = [{ C1: ['C', 0, 0], C2: ['C', -20, 40], C3: ['C', -70, 40], C4: ['C', -90, 0], O4: ['O', -45, -24, 'O'], C5: ['C', -90, -38], O2: ['O', -20, 76, 'OH', 1], O3: ['O', -70, 76, 'HO', 1, 0, 'l'] }, [['C1', 'O4', 1], ['O4', 'C4', 1], ['C4', 'C3', 1, 0, 3.8], ['C3', 'C2', 1, 0, 5], ['C2', 'C1', 1, 0, 3.8], ['C4', 'C5', 1], ['C2', 'O2', 1], ['C3', 'O3', 1]]];
const ADE = [{ C4: ['C', 0, 17], C5: ['C', 0, -17], N9: ['N', -32.3, 27.5, 'N'], N7: ['N', -32.3, -27.5, 'N'], C8: ['C', -52.3, 0], C6: ['C', 29.4, -34], N1: ['N', 58.9, -17, 'N'], C2: ['C', 58.9, 17], N3: ['N', 29.4, 34, 'N'], N6: ['N', 29.4, -70, 'NH_2', 2] }, [['N7', 'C8', 2, [-24, 0]], ['C4', 'C5', 2, [30, 0]], ['C6', 'N1', 2, [30, 0]], ['C2', 'N3', 2, [30, 0]], ['C8', 'N9', 1], ['N9', 'C4', 1], ['C5', 'N7', 1], ['C5', 'C6', 1], ['N1', 'C2', 1], ['N3', 'C4', 1], ['C6', 'N6', 1]]];
const adenosine = (at, bo, P, x, y) => { add(at, bo, P + 'r', x, y, ...RIB); add(at, bo, P + 'a', x + 32.3, y - 67.5, ...ADE); bo.push([P + 'rC1', P + 'aN9', 1]); };
const NIC = red => [{ N1: ['N', 0, 34, red ? 'N' : 'N^+', 0, red ? 0 : 1], C2: ['C', 29.4, 17], C3: ['C', 29.4, -17], C4: ['C', 0, -34], C5: ['C', -29.4, -17], C6: ['C', -29.4, 17], C7: ['C', 60, -34], O7: ['O', 60, -70, 'O'], N7: ['N', 91, -16, 'NH_2', 2] }, [...(red ? [['N1', 'C2', 1], ['C2', 'C3', 2, [0, 0]], ['C3', 'C4', 1]] : [['N1', 'C2', 2, [0, 0]], ['C2', 'C3', 1], ['C3', 'C4', 2, [0, 0]]]), ['C4', 'C5', 1], ['C5', 'C6', 2, [0, 0]], ['C6', 'N1', 1], ['C3', 'C7', 1], ['C7', 'O7', 2], ['C7', 'N7', 1]]];
const FLA = red => [{ N5: ['N', 0, -34, red ? 'NH' : 'N', red ? 1 : 0], C4a: ['C', 29.4, -17], C10a: ['C', 29.4, 17], N10: ['N', 0, 34, 'N'], C9a: ['C', -29.4, 17], C5a: ['C', -29.4, -17], C4: ['C', 58.9, -34], N3: ['N', 88.3, -17, 'NH', 1], C2: ['C', 88.3, 17], N1: ['N', 58.9, 34, red ? 'NH' : 'N', red ? 1 : 0], O4: ['O', 58.9, -70, 'O'], O2: ['O', 119, 35, 'O'], C6: ['C', -58.9, -34], C7: ['C', -88.3, -17], C8: ['C', -88.3, 17], C9: ['C', -58.9, 34], M7: ['C', -119, -35, 'H_3C', 3, 0, 'l'], M8: ['C', -119, 35, 'H_3C', 3, 0, 'l'] },
  [...(red ? [['C4a', 'N5', 1], ['C10a', 'N1', 1], ['C4a', 'C10a', 2, [0, 0]]] : [['C4a', 'N5', 2, [0, 0]], ['C10a', 'N1', 2, [58.9, 0]], ['C4a', 'C10a', 1]]), ['N5', 'C5a', 1], ['C10a', 'N10', 1], ['N10', 'C9a', 1], ['C9a', 'C5a', 1], ['C4a', 'C4', 1], ['C4', 'N3', 1], ['N3', 'C2', 1], ['C2', 'N1', 1], ['C4', 'O4', 2], ['C2', 'O2', 2], ['C5a', 'C6', 2, [-58.9, 0]], ['C6', 'C7', 1], ['C7', 'C8', 2, [-58.9, 0]], ['C8', 'C9', 1], ['C9', 'C9a', 2, [-58.9, 0]], ['C7', 'M7', 1], ['C8', 'M8', 1]]];
const HP = (d) => `<path d="${d}" fill="#fff6c9" stroke="${HL_ST}" stroke-width="1.6"/>`, oct = (x, y, w, h, f = '#fff6c9', st = HL_ST) => rect(x, y, w, h, 18, f, st, 1.6), g = (x, y, s, b) => `<g transform="translate(${x} ${y}) scale(${s})">${b}</g>`;
const shade = (x, y) => `<circle cx="${x}" cy="${y}" r="15" fill="${HL}" stroke="${HL_ST}" stroke-width="1.6"/>`;
{ const W = 900, H = 650, at2 = {}, bo2 = []; add(at2, bo2, 'n', 0, -74, ...NIC(false)); add(at2, bo2, 's', 0, 0, ...RIB); bo2.push(['nN1', 'sC1', 1]); adenosine(at2, bo2, '', 0, 262);
  const X = -165; Object.assign(at2, { p1: ['O', X, -38, 'O'], P1: ['P', X, 27, 'P', 0], a1: ['O', X - 42, 27, '^−O', 0, -1, 'l'], b1: ['O', X + 42, 27, 'O'], p2: ['O', X, 93, 'O'], P2: ['P', X, 159, 'P', 0], a2: ['O', X - 42, 159, '^−O', 0, -1, 'l'], b2: ['O', X + 42, 159, 'O'], p3: ['O', X, 224, 'O'] });
  bo2.push(['sC5', 'p1', 1], ['p1', 'P1', 1], ['P1', 'a1', 1], ['P1', 'b1', 2], ['P1', 'p2', 1], ['p2', 'P2', 1], ['P2', 'a2', 1], ['P2', 'b2', 2], ['P2', 'p3', 1], ['p3', 'rC5', 1]);
  let s = title('NAD^+ and NADH') + L(18, 62, 'The whole molecule: NAD^+', 16, { weight: 900 }) + rect(556, 46, 334, 590, 18, '#f6f8fc', '#d6dde8', 1.5) + t(723, 70, 'The part that changes', 16, { weight: 900 });
  s += g(292, 236, 1, HP('M-42 -162H112Q124 -162 124 -150V-60Q124 -48 112 -48H40Q34 -22 18 -22H-18Q-34 -22 -46 -48Q-54 -60 -54 -80V-150Q-54 -162 -42 -162z') + molecule('NAD+', at2, bo2, 'C21H26N7O14P2 -1'));
  s += L(424, 122, 'nicotinamide', 15, { color: PURPLE }) + L(424, 141, '(from niacin)', 14, { color: MUTED }) + L(322, 262, 'ribose') + t(62, 324, 'two', 15) + t(62, 343, 'phosphates', 15) + L(400, 420, 'adenine') + L(322, 530, 'ribose');
  const ring = (x, y, red) => { const A = {}, B = []; add(A, B, '', 0, 0, ...NIC(red)); A.R = ['R', 0, 76, 'R']; B.push(['N1', 'R', 1]); let q = ''; if (red) { q += shade(-17, -62) + shade(17, -62) + line(0, -34, -11, -53, 2.3) + line(0, -34, 11, -53, 2.3) + t(-17, -62, 'H', 15.5, { color: INK }) + t(17, -62, 'H', 15.5, { color: INK }); } else q += shade(2, 34) + shade(0, -34); return g(x, y, 1.12, q + molecule(red ? 'NADH ring' : 'NAD+ ring', A, B)); };
  s += ring(700, 202, false) + L(748, 266, 'NAD^+', 17, { color: BLUE, weight: 900 }) + L(748, 287, 'oxidized form', 14, { color: MUTED });
  s += arrow(700, 306, 700, 432) + sweep([700, 366], [0, 1], [1, 0], { in: '2 H^+ + 2 e^−', out: 'H^+', d: 30, h: 34 });
  s += ring(700, 520, true) + L(748, 584, 'NADH', 17, { color: BLUE, weight: 900 }) + L(748, 605, 'reduced form', 14, { color: MUTED }) + L(18, 632, 'R = the rest of the molecule. It does not change.', 14, { color: MUTED, weight: 700 });
  save('nad-nadh', W, H, s); }
{ const W = 960, H = 620, at = {}, bo = []; add(at, bo, 'f', 0, 0, ...FLA(false)); const y0 = 34, st = 38; ['C5', 'C4', 'C3', 'C2', 'C1'].forEach((k, i) => { at['b' + i] = ['C', 0, y0 + st * (i + 1), i === 0 || i === 4 ? 'CH_2' : 'CH']; bo.push([i ? 'b' + (i - 1) : 'fN10', 'b' + i, 1]); if (i && i < 4) { at['o' + i] = ['O', 38, y0 + st * (i + 1), 'OH', 1]; bo.push(['b' + i, 'o' + i, 1]); } });
  const Y = y0 + st * 6; Object.assign(at, { q1: ['O', 0, Y, 'O'], P1: ['P', 54, Y, 'P', 0], u1: ['O', 54, Y - 40, 'O'], d1: ['O', 54, Y + 40, 'O^−', 0, -1], q2: ['O', 106, Y, 'O'], P2: ['P', 158, Y, 'P', 0], u2: ['O', 158, Y - 40, 'O'], d2: ['O', 158, Y + 40, 'O^−', 0, -1], q3: ['O', 210, Y, 'O'] }); adenosine(at, bo, '', 342, Y + 38);
  bo.push(['b4', 'q1', 1], ['q1', 'P1', 1], ['P1', 'u1', 2], ['P1', 'd1', 1], ['P1', 'q2', 1], ['q2', 'P2', 1], ['P2', 'u2', 2], ['P2', 'd2', 1], ['P2', 'q3', 1], ['q3', 'rC5', 1]);
  let s = title('FAD and FADH_2') + L(18, 62, 'The whole molecule: FAD', 16, { weight: 900 }) + rect(604, 46, 346, 560, 18, '#f6f8fc', '#d6dde8', 1.5) + t(777, 70, 'The part that changes', 16, { weight: 900 });
  s += g(160, 178, .98, rect(-150, -88, 290, 142, 22, '#fff6c9', HL_ST, 1.6) + molecule('FAD', at, bo, 'C27H31N9O15P2 -2'));
  s += L(308, 132, 'flavin', 15, { color: PURPLE }) + L(308, 151, '(from riboflavin)', 14, { color: MUTED }) + t(82, 316, 'ribitol') + t(262, 498, 'two phosphates') + t(562, 312, 'adenine') + L(512, 480, 'ribose');
  const ring = (x, y, red) => { const A = {}, B = []; add(A, B, '', 0, 0, ...FLA(red)); A.R = ['R', 0, 74, 'R']; B.push(['N10', 'R', 1]); const R = v => v; if (red) { A.N5[3] = 'N'; A.N1[3] = 'N'; }
    let q = red ? rect(-14, -80, 28, 62, 14, HL, HL_ST, 1.6) + rect(45, 20, 28, 62, 14, HL, HL_ST, 1.6) + line(0, -44, 0, -56, 2.3) + t(0, -66, 'H', 15.5, { color: INK }) + line(58.9, 44, 58.9, 56, 2.3) + t(58.9, 67, 'H', 15.5, { color: INK }) : shade(0, -34) + shade(58.9, 34); return g(x, y, 1.08, q + molecule(red ? 'FADH2 ring' : 'FAD ring', A, B)); };
  s += ring(778, 170, false) + L(870, 254, 'FAD', 17, { color: GREEN, weight: 900 }) + t(884, 275, 'oxidized', 14, { color: MUTED });
  s += arrow(778, 270, 778, 386) + sweep([778, 326], [0, 1], [1, 0], { in: '2 H^+ + 2 e^−', d: 24, h: 34 }); s += ring(778, 482, true) + t(886, 576, 'FADH_2', 17, { color: GREEN, weight: 900 }) + t(886, 596, 'reduced', 14, { color: MUTED }) + L(18, 604, 'R = the rest of the molecule. It does not change.', 14, { color: MUTED, weight: 700 });
  save('fad-fadh2', W, H, s); }

/* ---------- 5. stearic acid, 18 carbons to 9 acetyl CoA (15.4) ---------- */
{ const W = 900, row = 92, y0 = 188, H = y0 + 8 * row + 128, x0 = 96, dx = 25, dy = 6.5; let s = title('Stearic acid (18 C) becomes 9 acetyl CoA');
  const xy = (i, y) => [x0 + i * dx, y + (i % 2 ? -dy : dy)];
  const chainZ = (n, y, coa) => { let q = '', e = xy(n - 1, y); if (coa) { const a = xy(n - 2, y); q += rect(a[0] - 13, y - 41, e[0] - a[0] + 100, 58, 13, HL, HL_ST, 1.5); } const up = e[1] < y;
    for (let i = 1; i < n; i++) q += line(...xy(i - 1, y), ...xy(i, y), 2.5); q += dbl(e[0], e[1] - 2, e[0], e[1] - 17, 2.8) + label(e[0], e[1] - 26, 'O', 15, { anchor: 'middle', color: RED }).svg + line(...e, e[0] + 18, e[1] + 6, 2.4) + label(e[0] + 22, e[1] + 9, coa ? 'S–CoA' : 'O^−', 15).svg; return q; };
  s += chainZ(18, 84, false) + t(46, 84, '18 C', 16, { weight: 900 }) + L(x0 + 17 * dx + 62, 76, 'stearic acid', 15) + it(x0 + 17 * dx + 62, 95, '(as its ion, stearate)', { anchor: 'start' }) + arrow(46, 102, 46, y0 - 24) + it(66, 128, 'activation (once): CoA is attached; costs the equivalent of 2 ATP', { anchor: 'start' });
  for (let k = 0; k < 8; k++) { const n = 18 - 2 * k, y = y0 + k * row, e = xy(n - 1, y); s += chainZ(n, y, true) + t(46, y, n + ' C', 16, { weight: 900 });
    s += arrow(46, y + 18, 46, y + row - 20) + `<circle cx="22" cy="${y + row / 2}" r="13" fill="#eef2f8" stroke="#9fb0c8" stroke-width="1.6"/>` + t(22, y + row / 2, String(k + 1), 14, { weight: 900 });
    s += bend([48, y + 24], [54, y + 35], [62, y + 34], [80, y + 34]) + L(86, y + 34, 'FADH_2', 15, { color: GREEN }) + L(141, y + 34, '+', 15) + L(156, y + 34, 'NADH', 15, { color: BLUE });
    s += bend([e[0] + 90, y - 10], [e[0] + 110, y - 10], [690, y - 10], [716, y - 10]) + box(800, y - 10, 160, 32, ['acetyl CoA ' + (k + 1)], 'pu', 15); }
  const yl = y0 + 8 * row; s += box(110, yl, 190, 32, ['acetyl CoA 9'], 'pu', 15) + t(400, yl, 'the last 2 carbons are already acetyl CoA', 14, { color: MUTED, weight: 700, italic: true });
  s += rect(18, yl + 30, 864, 78, 14, '#f6f8fc', '#d6dde8', 1.5) + L(34, yl + 54, 'Each round uses FAD, H_2O, NAD^+ and CoA–SH, and cuts off the shaded two carbons.', 15) + L(34, yl + 84, '8 rounds make 9 acetyl CoA, 8 FADH_2 and 8 NADH.', 16, { weight: 900, color: PURPLE });
  save('stearic-acid-rounds', W, H, s); }

/* ---------- 6. one glucose, all the way to CO2 (14.4) ---------- */
{ const W = 900, H = 900; let s = title('One glucose, oxidized to 6 CO_2') + rect(10, 46, 880, 690, 26, '#fff9ec', '#d9c9a0') + L(28, 70, 'Cytosol', 16, { weight: 900, color: MUTED }) + mito(30, 300, 870, 722, [120, 230, 340, 450, 560, 790], [120, 260, 400, 540, 680, 780], 24, 24);
  s += L(40, 288, 'Mitochondrion', 16, { weight: 900, color: MUTED });
  s += place('glc', [], 150, 160, .86) + t(150, 238, 'Glucose (6 C)') + place('pyr2', [], 720, 150, .8) + t(720, 222, '2 Pyruvate (3 C each)');
  s += arrow(236, 160, 634, 160) + it(560, 184, 'glycolysis') + sweep([360, 160], [1, 0], [0, -1], { in: '2 NAD^+', out: '2 NADH', d: 44, h: 34 }) + sweep([420, 160], [1, 0], [0, 1], { in: '2 ADP + 2 Ⓟ_i', out: '2 ATP', d: 56, h: 34 });
  s += arrow(720, 238, 720, 436) + sweep([720, 384], [0, 1], [1, 0], { in: '2 NAD^+', out: '2 NADH', d: 24, h: 24 }) + sweep([720, 384], [0, 1], [-1, 0], { in: '2 CoA–SH', out: '2 CO_2', d: 24, h: 28 }) + it(706, 262, 'pyruvate oxidation', { anchor: 'end' });
  s += place('acoa', [], 720, 505, .8) + t(720, 572, '2 Acetyl CoA (2 C each)');
  s += cycle(300, 530, 88, [[-90, 0], [0, 90], [90, 180], [180, 270]]) + t(300, 510, 'Citric acid') + t(300, 531, 'cycle') + t(300, 554, '2 turns', 15, { color: PURPLE, weight: 900 });
  s += arrow(640, 505, 398, 505) + sweep([500, 505], [-1, 0], [0, -1], { out: '2 CoA–SH' })  + sweep([540, 505], [-1, 0], [0, 1], { in: '4 H_2O' });
  s += sweep([300, 442], [1, 0], [0, -1], { in: '6 NAD^+', out: '6 NADH', d: 46, h: 36 }) + sweep([212, 530], [0, -1], [-1, 0], { in: '2 FAD', out: '2 FADH_2', d: 28, h: 34 }) + sweep([300, 618], [-1, 0], [0, 1], { in: '2 GDP + 2 Ⓟ_i', out: '2 GTP', d: 58, h: 34 });
  s += bend([368, 588], [400, 612], [420, 616], [446, 616]) + L(452, 616, '4 CO_2', 15.5, { color: RED });
  s += rect(10, 750, 880, 136, 18, '#f2e8f7', '#b48cc8') + t(450, 776, 'Total for one glucose', 16.5, { weight: 900, color: PURPLE }) + t(130, 834, 'C_6H_12O_6', 17) + arrow(200, 834, 268, 834) + t(316, 834, '6 CO_2', 17, { color: RED });
  [['10 NADH', BLUE, 444], ['2 FADH_2', GREEN, 564], ['2 ATP', '#6f5210', 684], ['2 GTP', '#6f5210', 804]].forEach(([q, c, x]) => s += rect(x - 54, 814, 108, 40, 18, '#fff', c) + t(x, 834, q, 16, { color: c })); s += t(368, 834, '+', 20);
  save('glucose-totals', W, H, s); }

/* ---------- 7. where amino acid carbon skeletons enter (15.10) ---------- */
{ const tag = (x, y, k) => (k !== 'K' ? rect(x, y - 9, 18, 18, 9, '#fbe3e0', '#b5493f', 1.5) + t(x + 9, y, 'G', 14, { color: '#8f2f27', weight: 900 }) : '') + (k !== 'G' ? rect(x + (k === 'B' ? 21 : 0), y - 9, 18, 18, 2, '#dcefe4', '#2f7d58', 1.5) + t(x + (k === 'B' ? 30 : 9), y, 'K', 14, { color: '#1c6344', weight: 900 }) : '');
  const list = (x, y, rows) => { const h = rows.length * 23 + 14, y0 = y - h / 2; return rect(x - 88, y0, 176, h, 12, '#fff', '#b9c5d6', 1.6) + rows.map(([n, k], i) => tag(x - 78, y0 + 18 + i * 23, k) + L(x - 32, y0 + 18 + i * 23, n, 15)).join(''); };
  const LX = 100, RX = 800;
  fig('amino-acid-entry', 900, 1100, 'Where amino acid carbons enter metabolism', { p: { m: 'pyr2', x: 300, y: 190, name: 'Pyruvate' }, a: { m: 'acoa', x: 600, y: 190, name: 'Acetyl CoA|(or acetoacetyl CoA)' }, o: { m: 'oaa', x: 300, y: 520, name: 'Oxaloacetate' }, k: { m: 'akg2', x: 600, y: 520, name: 'α-Ketoglutarate' }, s: { m: 'scoa', x: 600, y: 860, name: 'Succinyl CoA' }, f: { m: 'fum', x: 300, y: 860, name: 'Fumarate' } }, [
    { a: 'p', b: 'a', y: 190 }, { a: 'p', b: 'o', x: 300 }, { a: 'o', b: 'k', y: 530, enz: 'by way of|citrate', at: [0, 30] }, { a: 'k', b: 's', x: 600 }, { a: 's', b: 'f', y: 860, enz: 'by way of|succinate', at: [0, 30] }, { a: 'f', b: 'o', x: 300, enz: 'by way|of malate', at: [16, 0] },
    { a: [190, 190], b: 'p', y: 190 }, { a: [710, 190], b: 'a', y: 190 }, { a: [190, 520], b: 'o', y: 520 }, { a: [710, 520], b: 'k', y: 520 }, { a: [710, 860], b: 's', y: 860 }, { a: [190, 860], b: 'f', y: 860 }],
    { s: .82, extra: list(LX, 190, [['alanine', 'G'], ['cysteine', 'G'], ['glycine', 'G'], ['serine', 'G'], ['threonine', 'B'], ['tryptophan', 'B']]) + list(RX, 190, [['leucine', 'K'], ['lysine', 'K'], ['isoleucine', 'B'], ['phenylalanine', 'B'], ['threonine', 'B'], ['tryptophan', 'B'], ['tyrosine', 'B']])
      + list(LX, 520, [['asparagine', 'G'], ['aspartate', 'G']]) + list(RX, 520, [['glutamate', 'G'], ['glutamine', 'G'], ['arginine', 'G'], ['histidine', 'G'], ['proline', 'G']]) + list(RX, 860, [['methionine', 'G'], ['valine', 'G'], ['isoleucine', 'B'], ['threonine', 'B']]) + list(LX, 860, [['aspartate', 'G'], ['phenylalanine', 'B'], ['tyrosine', 'B']])
      + bend([596, 280], [590, 350], [520, 420], [462, 516]) + box(100, 400, 150, 34, ['Glucose'], 'en') + bend([228, 470], [200, 440], [180, 425], [168, 422], ' stroke-dasharray="7 5"') + box(800, 330, 160, 34, ['Ketone bodies'], 'gr') + bend([684, 262], [696, 296], [702, 325], [714, 329], ' stroke-dasharray="7 5"') + t(450, 690, 'Citric acid', 18, { weight: 900, color: PURPLE }) + t(450, 714, 'cycle', 18, { weight: 900, color: PURPLE })
      + rect(18, 1012, 864, 74, 14, '#f6f8fc', '#d6dde8', 1.5) + tag(34, 1034, 'G') + L(60, 1034, 'glucogenic: can become glucose', 15) + tag(330, 1034, 'K') + L(356, 1034, 'ketogenic: can become ketone bodies', 15) + tag(666, 1034, 'B') + L(712, 1034, 'both', 15) + L(34, 1064, 'An amino acid listed twice splits into two pieces that enter at different places, or has two routes.', 14, { color: MUTED, weight: 700 }) });
  OUT['amino-acid-entry'] = Z.out['amino-acid-entry']; }

const dir = process.argv[2] || path.join(__dirname, '..', 'figures', 'batchGA'); fs.mkdirSync(dir, { recursive: true });
for (const [k, v] of Object.entries(OUT)) fs.writeFileSync(path.join(dir, k + '.svg'), v); console.log(Object.keys(OUT).length, 'figures');
