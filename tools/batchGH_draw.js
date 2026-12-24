/* Batch GH: how pathways are switched on and off (11.6, 13.5, 13.7, 13.8, 14.3, 14.4, 15.6). One code in every drawing:
   green + with an arrowhead turns an enzyme on; red minus with a flat bar turns it off.
   node tools/batchGH_draw.js [outdir] -> figures/batchGH/*.svg. Alt text: batchGH_alts.json. */
const fs = require('fs'), path = require('path');
const Z = require('./batchFZ_draw.js'), G = require('./glycolysis.js'), PF = require('./printfix.js'), B = require('./batchGB_draw.js'), ALT = require('./batchGH_alts.json');
const { line, head, textW, r1, svgWrap, INK, RED, MUTED, HL, HL_ST } = G.H, { t, curve, sweep, vessel } = Z;
const { L, title, rect, arrow, bend, place, mito, hmem, prot, el, ov, pill, Hp } = B;
const PURPLE = '#5b4790', ON = '#2f7d58', OFF = '#b3262b', OUT = {};
const save = (n, W, H, s) => { OUT[n] = PF.fixSvg(svgWrap(W, H, s, ALT[n])); };
const it = (x, y, s, o = {}) => t(x, y, s, 14, Object.assign({ color: MUTED, weight: 700, italic: true }, o));
const sym = (x, y, on) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="11" fill="${on ? ON : OFF}"/>` + line(x - 5.5, y, x + 5.5, y, 2.8, '#fff') + (on ? line(x, y - 5.5, x, y + 5.5, 2.8, '#fff') : '');
/* a control line: pts = polyline, last point is the enzyme edge */
function wire(on, pts) { const c = on ? ON : OFF, n = pts.length, [ax, ay] = pts[n - 2], [x, y] = pts[n - 1], l = Math.hypot(x - ax, y - ay), ux = (x - ax) / l, uy = (y - ay) / l, e = on ? [x - ux * 7, y - uy * 7] : [x - ux * 3, y - uy * 3];
  return `<path d="M${pts.slice(0, -1).map(p => p.map(r1).join(' ')).join('L')}L${e.map(r1).join(' ')}" fill="none" stroke="${c}" stroke-width="3.2" stroke-linejoin="round"/>` + (on ? head(x, y, Math.atan2(uy, ux) * 180 / Math.PI, c, 13) : (Math.abs(uy) > .5 ? line(x - 13, y - Math.sign(uy) * 2, x + 13, y - Math.sign(uy) * 2, 5, c) : line(x - Math.sign(ux) * 2, y - 13, x - Math.sign(ux) * 2, y + 13, 5, c))); }
/* a control box: the regulators that switch an enzyme on (or off), wired to it */
function ctl(on, cx, cy, rows, pts, w0) { const w = w0 || Math.max(...rows.map(q => textW(q, 15))) + 52, h = rows.length * 20 + 14, x = cx - w / 2; return (pts ? wire(on, pts) : '') + rect(x, cy - h / 2, w, h, 10, on ? '#e6f5ec' : '#fdecea', on ? ON : OFF, 1.8) + sym(x + 19, cy, on) + rows.map((q, i) => L(x + 37, cy + (i - (rows.length - 1) / 2) * 20, q, 15, { color: on ? '#1c5c3c' : '#8a1d21' })).join(''); }
const enz = (x, y, rows, w0, n) => { const w = w0 || Math.max(...rows.map(q => textW(q, 15.5))) + 34, h = rows.length * 20 + 16; return rect(x - w / 2, y - h / 2, w, h, 16, '#cfdcf5', '#4f6fa8', 2.2) + rows.map((q, i) => t(x, y + (i - (rows.length - 1) / 2) * 20, q, 15.5, { weight: 900 })).join('') + (n ? `<circle cx="${x - w / 2}" cy="${y - h / 2}" r="13" fill="#eef2f8" stroke="#9fb0c8" stroke-width="1.6"/>` + t(x - w / 2, y - h / 2, String(n), 14, { weight: 900 }) : ''); };
const nm = (x, y, s) => s.split('|').map((q, i) => t(x, y + i * 18, q, 15.5, { weight: 900 })).join('');
const key = (x, y) => sym(x, y, 1) + wire(1, [[x + 16, y], [x + 52, y]]) + L(x + 62, y, 'turns the enzyme on', 15) + sym(x + 236, y, 0) + wire(0, [[x + 252, y], [x + 288, y]]) + L(x + 298, y, 'turns the enzyme off', 15);
const dash = s => s.replace('/>', ' stroke-dasharray="7 6"/>');

/* 1. allosteric control (11.6) */
{ const W = 900, H = 520; let s = title('A regulator changes the shape of the active site');
  const E = (x, y, open, reg) => { const a = open ? `h24a26 26 0 0 0 52 0h24` : `h40l10 9l10 -9h40`; return `<path d="M${x - 50} ${y - 50}${a}a16 16 0 0 1 16 16v68a16 16 0 0 1 -16 16h-32v-20h-36v20h-32a16 16 0 0 1 -16 -16v-68a16 16 0 0 1 16 -16z" fill="#cfdcf5" stroke="#4f6fa8" stroke-width="2.4"/>` + (reg !== undefined ? rect(x - 17, y + 31, 34, 28, 4, reg ? '#bfe6cf' : '#f6c1bd', reg ? ON : OFF, 2.2) + `<path d="M${x - 7} ${y + 45}h14${reg ? `M${x} ${y + 38}v14` : ''}" stroke="${reg ? ON : OFF}" stroke-width="2.8"/>` : ''); };
  const sub = (x, y) => `<circle cx="${x}" cy="${y}" r="24" fill="${HL}" stroke="${HL_ST}" stroke-width="2"/>`;
  s += rect(10, 46, 435, 420, 16, '#fdf1ef', '#e6c7c1', 1.5) + rect(455, 46, 435, 420, 16, '#eef8f3', '#bfdccb', 1.5) + L(26, 70, 'Negative regulator (inhibitor)', 16.5, { weight: 900, color: '#8a1d21' }) + L(471, 70, 'Positive regulator (activator)', 16.5, { weight: 900, color: '#1c5c3c' });
  const P = (x, on) => { const A = !on; let q = E(x + 110, 210, A) + E(x + 325, 210, on, on) + arrow(x + 186, 210, x + 250, 210) + (A ? sub(x + 110, 160) : sub(x + 110, 112)) + (on ? sub(x + 325, 160) : sub(x + 325, 112));
    q += t(x + 110, 300, A ? 'Active site fits.' : 'Active site is closed.', 15) + t(x + 110, 320, A ? 'Substrate binds.' : 'Substrate cannot bind.', 15) + t(x + 325, 300, on ? 'Active site opens.' : 'Active site closes.', 15) + t(x + 325, 320, on ? 'Substrate binds.' : 'Substrate cannot bind.', 15);
    q += ctl(on, x + 217, 392, [on ? 'activator in the allosteric site' : 'inhibitor in the allosteric site']) + t(x + 217, 438, on ? 'The reaction speeds up.' : 'The reaction slows down.', 16, { weight: 900 }); return q; };
  s += P(10, false) + P(455, true) + sub(34, 494).replace('r="24"', 'r="10"') + L(50, 494, 'substrate', 15) + L(150, 494, 'The regulator leaves again, so this control is reversible.', 15, { color: MUTED });
  save('allosteric-control', W, H, s); }

/* 2. glycolysis (13.5) */
{ const W = 900, H = 960; let s = title('Three switches in glycolysis');
  const row = (y, a, b, na, nb, e, n, inn, out) => place(a, [], 130, y, .84) + place(b, [], 770, y, .84) + nm(130, y + 82, na) + nm(770, y + 82, nb) + arrow(226, y, 672, y) + sweep([286, y], [1, 0], [0, -1], { in: inn, out, d: 24, h: 30 }) + enz(450, y, e, 0, n);
  s += row(150, 'glc', 'g6p', 'Glucose', 'Glucose 6-phosphate', ['hexokinase'], 1, 'ATP', 'ADP') + row(460, 'f6p', 'fbp', 'Fructose 6-phosphate', 'Fructose 1,6-|bisphosphate', ['phosphofructokinase'], 3, 'ATP', 'ADP') + row(758, 'pep', 'pyr2', 'Phosphoenol-|pyruvate (PEP)', 'Pyruvate', ['pyruvate kinase'], 10, 'ADP', 'ATP');
  s += ctl(0, 450, 246, ['glucose 6-phosphate piles up'], [[450, 226], [450, 170]]);
  s += ctl(1, 450, 376, ['ADP, AMP: energy is low'], [[450, 394], [450, 440]]) + ctl(0, 450, 552, ['ATP: energy is plentiful'], [[450, 534], [450, 480]]) + it(450, 594, 'the main control point', { weight: 800 });
  s += ctl(0, 450, 856, ['ATP, acetyl CoA: fuel is plentiful'], [[450, 838], [450, 778]]);
  s += dash(line(690, 262, 690, 304, 2.8)) + dash(line(690, 304, 130, 304, 2.8)) + arrow(130, 304, 130, 366, { dash: 1 }) + it(160, 330, 'step 2', { anchor: 'start' }) + dash(line(690, 584, 690, 630, 2.8)) + dash(line(690, 630, 130, 630, 2.8)) + arrow(130, 630, 130, 678, { dash: 1 }) + it(160, 654, 'steps 4 to 9', { anchor: 'start' });
  save('glycolysis-control', W, H, s + key(28, 930)); }

/* 3. glycolysis against gluconeogenesis (13.8) */
{ const W = 900, H = 960; let s = title('One signal, opposite effects');
  s += rect(10, 46, 880, 446, 16, '#f6f8fc', '#d6dde8', 1.5) + rect(10, 502, 880, 400, 16, '#f6f8fc', '#d6dde8', 1.5);
  
  s += place('f6p', [], 122, 268, .84) + nm(122, 346, 'Fructose|6-phosphate') + place('fbp', [], 778, 268, .84) + nm(778, 346, 'Fructose 1,6-|bisphosphate') + arrow(222, 232, 680, 232) + arrow(680, 306, 222, 306) + it(232, 214, 'glycolysis', { anchor: 'start' }) + it(668, 326, 'gluconeogenesis', { anchor: 'end' }) + enz(450, 232, ['PFK-1'], 200) + enz(450, 306, ['fructose 1,6-', 'bisphosphatase'], 200);
  s += ctl(1, 260, 112, ['AMP', 'fructose 2,6-bisphosphate'], [[380, 139], [400, 214]]) + ctl(0, 640, 112, ['ATP', 'citrate'], [[600, 139], [510, 214]]) + ctl(0, 260, 440, ['AMP', 'fructose 2,6-bisphosphate'], [[340, 413], [390, 334]]) + ctl(1, 640, 440, ['citrate'], [[600, 423], [510, 334]]);
  s += place('pep', [], 122, 690, .84) + nm(122, 772, 'PEP') + place('pyr2', [], 778, 690, .84) + nm(778, 772, 'Pyruvate') + place('oaa2', [], 470, 762, .78) + nm(560, 806, 'Oxaloacetate');
  s += arrow(196, 640, 720, 640) + enz(450, 640, ['pyruvate kinase (liver)']) + it(206, 622, 'glycolysis', { anchor: 'start' }) + arrow(720, 752, 532, 752) + arrow(410, 752, 196, 752) + enz(640, 720, ['pyruvate', 'carboxylase'], 116) + enz(302, 752, ['PEP carboxykinase'], 172) + it(302, 718, 'gluconeogenesis');
  s += ctl(1, 330, 562, ['insulin'], [[360, 579], [400, 622]]) + ctl(0, 590, 562, ['glucagon'], [[560, 579], [510, 622]]) + ctl(1, 740, 868, ['acetyl CoA'], [[690, 851], [660, 748]]) + ctl(1, 190, 868, ['glucagon, cortisol'], [[230, 851], [262, 770]]) + ctl(0, 420, 868, ['insulin'], [[400, 851], [350, 770]]);
  save('glycolysis-gluconeogenesis-control', W, H, s + key(28, 932)); }

/* 4. the citric acid cycle (14.3) */
{ const W = 900, H = 900; let s = title('Three switches around the citric acid cycle') + rect(10, 46, 880, 806, 18, '#eef8f3', '#bfdccb', 1.5);
  s += place('pyr2', [], 90, 140, .84) + nm(90, 218, 'Pyruvate') + place('acoa', [], 600, 140, .84) + nm(600, 218, 'Acetyl CoA') + arrow(142, 140, 536, 140) + enz(330, 140, ['pyruvate dehydrogenase']) + ctl(0, 330, 226, ['acetyl CoA, NADH pile up'], [[330, 208], [330, 160]]);
  s += place('oaa2', [], 120, 390, .84) + nm(120, 480, 'Oxaloacetate') + place('cit', [], 760, 390, .84) + nm(760, 492, 'Citrate') + arrow(180, 390, 676, 390) + enz(470, 390, ['citrate synthase'], 0, 1) + bend([592, 236], [580, 320], [360, 310], [300, 384]);
  s += place('icit', [], 760, 690, .84) + nm(760, 792, 'Isocitrate') + arrow(760, 508, 760, 592) + it(776, 548, 'step 2', { anchor: 'start' }) + place('akg2', [], 120, 690, .84) + nm(120, 792, 'α-Ketoglutarate') + arrow(664, 690, 190, 690) + enz(470, 690, ['isocitrate dehydrogenase'], 0, 3) + sweep([286, 690], [-1, 0], [0, 1], { in: 'NAD^+', out: 'NADH', d: 26, h: 32 }) + sweep([220, 690], [-1, 0], [0, 1], { out: 'CO_2', d: 4, h: 32 });
  s += arrow(120, 590, 120, 500, { dash: 1 }) + it(138, 548, 'steps 4 to 8', { anchor: 'start' });
  s += ctl(1, 380, 476, ['ADP'], [[400, 459], [420, 408]]) + ctl(0, 560, 476, ['ATP'], [[540, 459], [520, 408]]) + ctl(1, 380, 604, ['ADP'], [[400, 621], [420, 672]]) + ctl(0, 560, 604, ['NADH'], [[540, 621], [520, 672]]) + t(470, 540, 'Low energy speeds the cycle. High energy slows it.', 15, { color: PURPLE });
  save('citric-acid-cycle-control', W, H, s + key(28, 876)); }

/* 5. electron transport: what speeds it, blocks it, or uncouples it (14.4) */
{ const W = 1000, H = 620, c = 220; let s = rect(4, 40, 992, 180, 14, '#fdeee8', '#fdeee8') + rect(4, 220, 992, 354, 14, '#eef8f3', '#eef8f3') + title('What speeds, blocks or uncouples electron transport');
  s += hmem(4, 996, c, [[52, 170], [348, 432], [534, 626], [694, 786], [884, 936]]) + prot('I', 110, c) + prot('II', 262, c) + prot('III', 390, c) + prot('IV', 580, c) + prot('V', 740, c);
  s += [-1, 1].map(k => `<path d="M${910 + k * 9} ${c - 42}Q${910 + k * 15} ${c} ${910 + k * 9} ${c + 42}Q${910 + k * 26} ${c + 46} ${910 + k * 28} ${c + 30}Q${910 + k * 22} ${c} ${910 + k * 28} ${c - 30}Q${910 + k * 26} ${c - 46} ${910 + k * 9} ${c - 42}z" fill="#f7c9b0" stroke="#b9672f" stroke-width="2"/>`).join('');
  s += L(16, 62, 'Intermembrane space: high H^+', 15.5, { weight: 900, color: '#8f3b2c' }) + L(16, 556, 'Matrix: low H^+', 15.5, { weight: 900, color: '#1c6344' });
  s += el('M72 336V250Q72 200 122 200H300') + el('M280 276C280 240 292 218 302 214') + el('M346 208H366C406 208 412 170 450 170') + el('M518 170C560 170 580 190 580 226V286', [580, 294, 90]) + ov(324, 206, 24, 15, 'Q', '#fff', '#5b6b80') + ov(484, 170, 34, 17, 'cyt c', '#f9cfc6', '#a8433a');
  for (const [x, y0] of [[152, 292], [368, 334], [612, 306]]) s += arrow(x, y0, x, 142, { w: 3.6 }) + t(x, 130, 'H^+', 15.5); s += [[152, 306], [368, 348]].map(q => t(...q, 'H^+', 15.5)).join('');
  s += `<path d="M770 142V250Q770 272 790 276L812 279" fill="none" stroke="${INK}" stroke-width="3.6"/>` + head(820, 280, 7, INK, 14) + t(770, 130, 'H^+', 15.5) + t(838, 282, 'H^+', 15.5) + arrow(910, 142, 910, 306, { w: 3.6, dash: 1 }) + t(910, 130, 'H^+', 15.5);
  s += t(100, 294, 'I', 18, { weight: 900 }) + t(246, 246, 'II', 18, { weight: 900 }) + t(262, 304, 'FADH_2', 14.5, { color: '#1c6344' }) + t(410, 280, 'III', 18, { weight: 900 }) + t(556, 246, 'IV', 18, { weight: 900 }) + t(740, 332, 'ATP', 15.5, { weight: 900 }) + t(740, 352, 'synthase', 15.5, { weight: 900 });
  s += sweep([72, 348], [1, 0], [0, 1], { in: 'NADH', out: 'NAD^+', d: 40, h: 34 }) + sweep([580, 318], [1, 0], [0, 1], { in: 'O_2 + 4 H^+', out: '2 H_2O', d: 46, h: 30 }) + sweep([740, 394], [1, 0], [0, 1], { in: 'ADP + Ⓟ_i', out: 'ATP', d: 44, h: 30 });
  s += ctl(0, 470, 432, ['cyanide (CN^−), CO', 'block Complex IV'], [[470, 404], [470, 262], [531, 262]]) + ctl(0, 692, 82, ['oligomycin', 'blocks the H^+ channel'], [[718, 109], [718, 176]]) + ctl(1, 846, 480, ['more ADP', 'speeds it up'], [[846, 453], [846, 366], [808, 366]]);
  s += t(910, 330, 'DNP, thermogenin', 14.5, { color: '#8a4a1a' }) + t(910, 348, 'H^+ leaks: heat, no ATP', 14, { color: '#8a4a1a' });
  save('electron-transport-control', W, H, s + key(28, 598)); }

/* 6. the glycogen switch (13.7) */
{ const W = 900, H = 1010; let s = title('The glycogen switch') + rect(10, 46, 435, 870, 16, '#fdf1ef', '#e6c7c1', 1.5) + rect(455, 46, 435, 870, 16, '#eef8f3', '#bfdccb', 1.5) + L(26, 70, 'Fasting or stress', 17, { weight: 900, color: '#8f3b2c' }) + L(471, 70, 'After a meal', 17, { weight: 900, color: '#1c6344' });
  s += hmem(12, 443, 186) + hmem(457, 888, 186) + it(26, 238, 'inside the cell', { anchor: 'start' }) + it(471, 238, 'inside the cell', { anchor: 'start' });
  const rec = (x, f, st) => `<path d="M${x - 24} 138Q${x - 10} 152 ${x} 152Q${x + 10} 152 ${x + 24} 138V222Q${x + 24} 234 ${x + 12} 234H${x - 12}Q${x - 24} 234 ${x - 24} 222z" fill="${f}" stroke="${st}" stroke-width="2.2"/>`;
  s += rec(227, '#d8c6ee', '#7a5ba8') + rec(672, '#d8c6ee', '#7a5ba8') + ov(227, 128, 122, 19, 'glucagon or epinephrine', '#fff', '#7a5ba8', 15) + ov(672, 128, 50, 19, 'insulin', '#fff', '#7a5ba8', 15) + it(262, 238, 'receptor', { anchor: 'start' });
  s += arrow(227, 240, 227, 270) + t(227, 286, 'cAMP rises', 16) + arrow(227, 302, 227, 330) + enz(227, 352, ['protein kinase A is on']) + arrow(672, 240, 672, 330) + enz(672, 352, ['a phosphatase is on']);
  const P = (x, y) => `<circle cx="${x}" cy="${y}" r="14" fill="#fbe0b8" stroke="#c97b22" stroke-width="2"/>` + t(x, y, 'P', 14.5, { color: '#8a4a0e', weight: 900 });
  const en = (x, y, name, on, p) => rect(x - 86, y - 40, 172, 80, 24, on ? '#cfead9' : '#e9ebef', on ? ON : '#8b93a0', on ? 3 : 2) + t(x, y - 12, 'glycogen', 15.5, { weight: 900 }) + t(x, y + 8, name, 15.5, { weight: 900 }) + (p ? P(x + 80, y - 36) : '') + rect(x - 28, y + 24, 56, 28, 14, on ? ON : '#6b7482', '#fff', 2) + t(x, y + 38, on ? 'ON' : 'OFF', 15, { color: '#fff', weight: 900 });
  s += bend([170, 374], [150, 400], [130, 420], [122, 452]) + bend([284, 374], [304, 400], [324, 420], [332, 452]) + t(227, 420, 'adds P', 15, { color: '#8a4a0e' }) + bend([615, 374], [595, 400], [575, 420], [567, 452]) + bend([729, 374], [749, 400], [769, 420], [777, 452]) + t(672, 420, 'removes P', 15, { color: '#8a4a0e' });
  s += en(118, 504, 'phosphorylase', 1, 1) + en(336, 504, 'synthase', 0, 1) + en(563, 504, 'phosphorylase', 0, 0) + en(781, 504, 'synthase', 1, 0);
  const hx = (x, y, f = '#ffe3a3') => `<path d="M${[0, 1, 2, 3, 4, 5].map(i => r1(x + 12 * Math.cos(i * Math.PI / 3)) + ' ' + r1(y + 12 * Math.sin(i * Math.PI / 3))).join('L')}z" fill="${f}" stroke="#c79428" stroke-width="1.8"/>`;
  const gly = (x, y) => line(x - 90, y, x + 90, y, 3, '#c79428') + line(x - 30, y, x + 0, y - 34, 3, '#c79428') + line(x, y - 34, x + 60, y - 34, 3, '#c79428') + [0, 30, 60].map(d => hx(x + d, y - 34)).join('') + [...Array(7)].map((_, i) => hx(x - 90 + i * 30, y)).join('');
  s += gly(227, 650) + gly(672, 650) + t(227, 682, 'glycogen') + t(672, 682, 'glycogen');
  s += arrow(227, 696, 227, 748) + hx(197, 772) + hx(227, 772) + hx(257, 772) + t(227, 802, 'glucose units come off') + arrow(672, 748, 672, 696) + hx(642, 772) + hx(672, 772) + hx(702, 772) + t(672, 802, 'glucose units are added') + bend([118, 562], [118, 700], [140, 722], [212, 722]) + bend([781, 562], [781, 700], [760, 722], [688, 722]);
  s += t(227, 842, 'Glycogen is broken down.', 16.5, { weight: 900, color: '#8f3b2c' }) + t(672, 842, 'Glycogen is built.', 16.5, { weight: 900, color: '#1c6344' }) + t(227, 876, 'The same P turns one on', 15, { color: MUTED }) + t(227, 896, 'and the other off.', 15, { color: MUTED }) + t(672, 876, 'Taking P off flips', 15, { color: MUTED }) + t(672, 896, 'both enzymes back.', 15, { color: MUTED });
  s += L(18, 958, 'In muscle, glycogen phosphorylase also answers to:', 15) + ctl(1, 474, 958, ['AMP']) + ctl(0, 660, 958, ['ATP, glucose 6-phosphate']) + L(18, 994, 'P = phosphate group. The enzymes keep it until a phosphatase takes it off.', 14, { color: MUTED });
  save('glycogen-switch', W, H, s); }

/* 7. build fat or burn it (15.6) */
{ const W = 900, H = 1080; let s = title('Build fat or burn it') + rect(10, 46, 880, 288, 18, '#fffbe9', '#e0c98a', 1.5) + L(26, 70, 'Fat cell', 16.5, { weight: 900, color: PURPLE }) + rect(10, 372, 880, 664, 18, '#fff4ee', '#e3bfae', 1.5) + L(26, 396, 'Liver cell', 16.5, { weight: 900, color: PURPLE });
  s += place('tag', [], 130, 184, .78) + nm(130, 280, 'Stored fat') + arrow(226, 190, 640, 190) + enz(430, 190, ['hormone-sensitive lipase']) + nm(740, 172, 'Fatty acids|+ glycerol') + ctl(1, 320, 104, ['glucagon, epinephrine'], [[360, 121], [390, 172]]) + ctl(0, 570, 104, ['insulin'], [[540, 121], [476, 172]]);
  s += arrow(800, 222, 800, 640, { w: 3.4 }) + rect(744, 341, 112, 26, 9, '#fde9e4', '#eba79f', 1.5) + t(800, 354, 'in the blood', 14.5, { color: '#7c2f2a' });
  s += place('acoa', [], 100, 520, .84) + nm(100, 592, 'Acetyl CoA') + arrow(166, 520, 446, 520) + enz(300, 520, ['acetyl CoA', 'carboxylase']) + place('malcoa', [], 520, 520, .84) + nm(520, 604, 'Malonyl CoA') + arrow(592, 520, 640, 520) + rect(644, 494, 104, 52, 11, '#fff', '#8fa6b8') + t(696, 510, 'new fatty', 15) + t(696, 530, 'acids', 15);
  s += ctl(1, 172, 434, ['insulin, citrate'], [[232, 451], [262, 492]]) + ctl(0, 380, 434, ['glucagon, epinephrine', 'palmitoyl CoA'], [[345, 461], [338, 492]]);
  s += mito(26, 750, 874, 1020, [130, 260, 390], [150, 300, 450, 600, 750], 26, 30) + L(60, 850, 'Mitochondrion', 16, { weight: 900, color: '#8a4a1a' });
  s += nm(800, 660, 'Fatty acyl CoA') + rect(746, 722, 108, 62, 18, '#cfdcf5', '#4f6fa8', 2.2) + arrow(800, 678, 800, 822) + t(734, 712, 'carnitine shuttle', 15.5, { weight: 900, anchor: 'end' }) + wire(0, [[520, 620], [520, 735], [742, 735]]) + sym(520, 676, 0) + L(540, 676, 'blocks the shuttle', 14.5, { color: '#8a1d21' });
  s += nm(790, 844, 'β-oxidation') + arrow(730, 872, 560, 896) + place('acoa', [], 470, 890, .8) + nm(470, 958, 'Acetyl CoA') + arrow(400, 890, 300, 890) + nm(210, 882, 'ATP, or|ketone bodies');
  save('fat-build-or-burn', W, H, s + key(28, 1060)); }

module.exports = { it, sym, wire, ctl, enz, nm, key, dash, ON, OFF };
if (require.main !== module) return;
const dir = process.argv[2] || path.join(__dirname, '..', 'figures', 'batchGH'); fs.mkdirSync(dir, { recursive: true });
for (const [k, v] of Object.entries(OUT)) fs.writeFileSync(path.join(dir, k + '.svg'), v); console.log(Object.keys(OUT).length, 'figures');
