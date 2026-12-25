/* Batch GF: older pictures of Chapters 8 and 9 redrawn (8.3, 8.7, 9.1, 9.2, 9.3, 9.5) in the style of batches FZ and GA.
   node tools/batchGF_draw.js [outdir] -> figures/batchGF/*.svg. Alt text: batchGF_alts.json.
   Every structure is built from an atom list; `node tools/batchGF_draw.js --mols file.json` writes the lists for batchGF_check.py. */
const fs = require('fs'), path = require('path');
const Z = require('./batchFZ_draw.js'), G = require('./glycolysis.js'), PF = require('./printfix.js'), ALT = require('./batchGF_alts.json');
const { label, line, dbl, head, textW, firstW, hlRect, r1, svgWrap, INK, RED, MUTED, HL, HL_ST, GREEN } = G.H, { deg, curve, sweep, bilayer } = Z;
/* plain words are anchored by the browser itself, so centered and right-aligned lines sit exactly; text with sub- or superscripts goes through label() */
const t = (x, y, s, f = 15, o = {}) => /[_^Ⓟ&<]/.test(s) ? Z.t(x, y, s, f, o) : `<text x="${G.H.r1(x)}" y="${G.H.r1(y + f * .35)}" text-anchor="${o.anchor || 'middle'}" font-family="Nunito,Helvetica,Arial,sans-serif" font-size="${f}" font-weight="${o.weight || 800}" fill="${o.color || '#3b4a63'}"${o.italic ? ' font-style="italic"' : ''}>${s}</text>`;
const PURPLE = '#5b4790', BLUE = '#2c5f9c', ORANGE = '#8a4a0e', OUT = {}, MOLS = {};
const save = (n, W, H, s) => { OUT[n] = PF.fixSvg(svgWrap(W, H, s, ALT[n])); };
const L = (x, y, s, f = 15, o = {}) => t(x, y, s, f, Object.assign({ anchor: 'start' }, o)), title = s => t(18, 26, s, 19, { anchor: 'start', weight: 900, color: PURPLE });
const nm = (x, y, s, o = {}) => t(x, y, s, 15.5, Object.assign({ weight: 900 }, o)), it = (x, y, s, o = {}) => t(x, y, s, 14, Object.assign({ color: MUTED, weight: 700, italic: true }, o));
const rect = (x, y, w, h, rx, fill, st, sw = 1.5) => `<rect x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" rx="${rx}" fill="${fill}" stroke="${st}" stroke-width="${sw}"/>`;
const circ = (x, y, r, fill, st, sw = 1.5) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${fill}" stroke="${st}" stroke-width="${sw}"/>`;
const ell = (x, y, rx, ry, fill, st, sw = 1.5, a = 0) => `<ellipse cx="${r1(x)}" cy="${r1(y)}" rx="${rx}" ry="${ry}" fill="${fill}"${st ? ` stroke="${st}" stroke-width="${sw}"` : ''}${a ? ` transform="rotate(${a} ${r1(x)} ${r1(y)})"` : ''}/>`;
const arrow = (x1, y1, x2, y2, c = INK, w = 3.4, h = 14) => { const a = Math.atan2(y2 - y1, x2 - x1); return line(x1, y1, x2 - Math.cos(a) * 6, y2 - Math.sin(a) * 6, w, c) + head(x2, y2, deg(x2 - x1, y2 - y1), c, h); };
const lead = (...p) => { let s = ''; for (let i = 0; i + 3 < p.length; i += 2) s += line(p[i], p[i + 1], p[i + 2], p[i + 3], 1.6, MUTED); return s + circ(p[p.length - 2], p[p.length - 1], 2.6, MUTED, MUTED, 1); };

/* ---------- structures from atom lists ----------
   atoms: id: [element, x, y, label, H, charge, 'l' = label runs to the left]; x, y in bond lengths. bonds: [a, b, order, ring centre | 'w' | 'h' (wedge or hash, narrow end at a)] */
const VAL = { C: 4, N: 3, O: 2, S: 6, Cl: 1, H: 1 };
function mol(name, at, bo, U, want) {
  const n = {}; let ch = 0; const rec = { atoms: [], bonds: [] }, ids = Object.keys(at);
  for (const k of ids) { const a = at[k], v = bo.filter(b => b[0] === k || b[1] === k).reduce((q, b) => q + b[2], 0), c = a[5] || 0, need = VAL[a[0]] + (a[0] === 'N' && c === 1 ? 1 : c === -1 ? -1 : 0), h = a[4] === undefined ? need - v : a[4]; if (h < 0 || v + h !== need) throw Error(`${name}: valence of ${k} is ${v} + ${h} H, needs ${need}`); ch += c; n[a[0]] = (n[a[0]] || 0) + 1; n.H = (n.H || 0) + h; rec.atoms.push([a[0], a[1], -a[2], h, c]); }
  for (const b of bo) rec.bonds.push([ids.indexOf(b[0]), ids.indexOf(b[1]), b[2], typeof b[3] === 'string' ? b[3] : '']);
  const f = ['C', 'H', 'Cl', 'N', 'O', 'S'].map(e => n[e] ? e + (n[e] > 1 ? n[e] : '') : '').join('') + ' ' + ch; if (f !== want) throw Error(`${name} is ${f}, want ${want}`); MOLS[name] = rec;
  const P = k => [at[k][1] * U, at[k][2] * U]; let s = '';
  const cut = (a, b) => { const p = P(a), q = P(b), d = Math.hypot(q[0] - p[0], q[1] - p[1]), lab = at[a][3]; let g = 0; if (lab) { const run = (q[0] - p[0]) / d * (at[a][6] === 'l' ? -1 : 1); g = Math.abs(q[1] - p[1]) < 5 && run > 0 ? textW(lab, 16) - firstW(lab, 16) / 2 + 3 : 11.5; } return [p[0] + (q[0] - p[0]) / d * g, p[1] + (q[1] - p[1]) / d * g]; };
  for (const [a, b, o, c] of bo) { const p = cut(a, b), q = cut(b, a), dx = q[0] - p[0], dy = q[1] - p[1], l = Math.hypot(dx, dy), nx = -dy / l, ny = dx / l;
    if (c === 'w') s += `<path d="M${r1(p[0])} ${r1(p[1])}L${r1(q[0] + nx * 4.6)} ${r1(q[1] + ny * 4.6)}L${r1(q[0] - nx * 4.6)} ${r1(q[1] - ny * 4.6)}z" fill="${INK}"/>`;
    else if (c === 'h') { const m = Math.max(5, Math.round(l / 5)); for (let i = 1; i <= m; i++) { const f = i / m, w = 1 + 3.8 * f; s += line(p[0] + dx * f + nx * w, p[1] + dy * f + ny * w, p[0] + dx * f - nx * w, p[1] + dy * f - ny * w, 1.7); } }
    else if (o === 1) s += line(...p, ...q, 2.3);
    else if (!c) s += dbl(...p, ...q, 3);
    else { let [ux, uy] = [nx, ny]; if ((c[0] * U - p[0]) * ux + (c[1] * U - p[1]) * uy < 0) { ux = -ux; uy = -uy; } const k = c[2] === undefined ? .13 : c[2]; s += line(...p, ...q, 2.3) + line(p[0] + ux * 6 + dx * k, p[1] + uy * 6 + dy * k, q[0] + ux * 6 - dx * k, q[1] + uy * 6 - dy * k, 2.1); } }
  for (const k of ids) { const a = at[k]; if (!a[3]) continue; const [x, y] = P(k), e = a[0], left = a[6] === 'l'; s += label(left ? x + firstW(e, 16) / 2 : x - firstW(e, 16) / 2, y, a[3], 16, { anchor: left ? 'end' : 'start', color: e === 'O' ? RED : e === 'N' ? BLUE : e === 'S' ? ORANGE : e === 'Cl' ? GREEN : INK }).svg; }
  return s;
}
const g = (x, y, s) => `<g transform="translate(${r1(x)} ${r1(y)})">${s}</g>`;
const HEX = (cx = 0, cy = 0) => ['a', 'b', 'c', 'd', 'e', 'f'].map((k, i) => { const w = (i * 60 - 90) * Math.PI / 180; return [k, ['C', cx + Math.cos(w), cy + Math.sin(w)]]; }); // a top, then clockwise

/* ---------- Haworth rings. up/down come from the data, so the check script can rebuild the 3-D shape ---------- */
const V6 = { C5: [30, 0], O: [92, 0], C1: [120, 24], C2: [92, 48], C3: [30, 48], C4: [2, 24] }, V5 = { C2: [0, 24], O: [58, -4], C5: [116, 24], C4: [94, 70], C3: [22, 70] };
function haworth(x, y, V, subs, hl = []) { // subs: C: [dir, label, 'end'?]; dir 1 = up
  let s = '', bg = ''; const K = Object.keys(V), six = K.length === 6;
  K.forEach((a, i) => { const b = K[(i + 1) % K.length], p = V[a], q = V[b], d = Math.hypot(q[0] - p[0], q[1] - p[1]), e = k => k === 'O' ? 10 : 0, ux = (q[0] - p[0]) / d, uy = (q[1] - p[1]) / d, front = (p[1] + q[1]) / 2 > 30 && a !== 'O' && b !== 'O'; s += line(x + p[0] + ux * e(a), y + p[1] + uy * e(a), x + q[0] - ux * e(b), y + q[1] - uy * e(b), front ? 5 : 2.3); });
  s += t(x + V.O[0], y + V.O[1], 'O', 16, { color: RED, weight: 700 });
  for (const [k, [dir, lab, end]] of Object.entries(subs)) { const [px, py] = [x + V[k][0], y + V[k][1]], ly = py - dir * 35, first = lab[0] === 'C' && lab[1] === 'l' ? 'Cl' : lab[0]; s += line(px, py - dir * 2, px, py - dir * 25);
    const w = textW(lab, 15.5), fw = firstW(lab, 15.5), q = label(end ? px + fw / 2 : px - fw / 2, ly, lab, 15.5, { anchor: end ? 'end' : 'start', color: first === 'Cl' ? GREEN : INK }); if (hl.includes(k)) bg += hlRect(q.x0 - 5, ly - 13, w + 10, 26); s += q.svg; }
  return bg + s;
}
const GLC = { C5: [1, 'CH_2OH'], C2: [-1, 'OH'], C3: [1, 'OH'] };
const link = (x1, y1, x2, y2, dy = 38) => { const xm = (x1 + x2) / 2, ym = y1 + dy, d = Math.hypot(xm - x1, dy), k = 11 / d; return line(x1, y1, xm - (xm - x1) * k, ym - dy * k, 2.3) + line(x2, y2, xm + (x2 - xm) * k, ym - dy * k, 2.3) + t(xm, ym, 'O', 16, { color: RED, weight: 700 }); };

/* ---------- 1. artificial sweeteners (8.3) ---------- */
{ const W = 900, H = 884, h6 = HEX(), A = o => Object.fromEntries(o); let s = title('Five artificial sweeteners');
  const card = (x, y, w, h, n) => rect(x, y, w, h, 16, '#f8fafd', '#d6dde8') + L(x + 16, y + 22, n, 16.5, { weight: 900, color: PURPLE });
  s += card(10, 46, 286, 212, 'Saccharin') + card(307, 46, 286, 212, 'Cyclamate') + card(604, 46, 286, 212, 'Acesulfame K') + card(10, 270, 880, 362, 'Aspartame') + card(10, 644, 880, 228, 'Sucralose, made from sucrose');
  const at = A(h6); Object.assign(at, { C7: ['C', 1.817, -.809], O7: ['O', 2.13, -1.76, 'O'], N: ['N', 2.405, 0, 'N^−', 0, -1], S: ['S', 1.817, .809, 'S'], O1: ['O', 2.62, 1.41, 'O'], O2: ['O', 1.6, 1.79, 'O'] });
  s += g(88, 158, mol('saccharin', at, [['a', 'b', 1], ['b', 'c', 2, [0, 0]], ['c', 'd', 1], ['d', 'e', 2, [0, 0]], ['e', 'f', 1], ['f', 'a', 2, [0, 0]], ['b', 'C7', 1], ['C7', 'O7', 2], ['C7', 'N', 1], ['N', 'S', 1], ['S', 'c', 1], ['S', 'O1', 2], ['S', 'O2', 2]], 41, 'C7H4NO3S -1') + L(127, 0, 'Na^+', 16, { color: PURPLE }));
  const cy = A(h6); Object.assign(cy, { N: ['N', 1.75, -1, 'N', 0], H: ['H', 1.75, -1.85, 'H', 0], S: ['S', 2.75, -1, 'S'], O1: ['O', 2.75, -2, 'O'], O2: ['O', 2.75, 0, 'O'], O3: ['O', 3.75, -1, 'O^−', 0, -1] });
  s += g(366, 190, mol('cyclamate', cy, [['a', 'b', 1], ['b', 'c', 1], ['c', 'd', 1], ['d', 'e', 1], ['e', 'f', 1], ['f', 'a', 1], ['b', 'N', 1], ['N', 'H', 1], ['N', 'S', 1], ['S', 'O1', 2], ['S', 'O2', 2], ['S', 'O3', 1]], 40, 'C6H12NO3S -1') + L(172, -40, 'Na^+', 16, { color: PURPLE }));
  const ac = { C4: ['C', 0, -1], O4: ['O', 0, -2, 'O'], N: ['N', .866, -.5, 'N^−', 0, -1], S: ['S', .866, .5, 'S'], O1: ['O', 0, 1, 'O'], C6: ['C', -.866, .5], C5: ['C', -.866, -.5], M: ['C', -1.73, 1, 'H_3C', 3, 0, 'l'], Oa: ['O', 1.84, .3, 'O'], Ob: ['O', 1.3, 1.4, 'O'] };
  s += g(728, 174, mol('acesulfame', ac, [['C4', 'O4', 2], ['C4', 'N', 1], ['N', 'S', 1], ['S', 'O1', 1], ['O1', 'C6', 1], ['C6', 'C5', 2, [0, 0]], ['C5', 'C4', 1], ['C6', 'M', 1], ['S', 'Oa', 2], ['S', 'Ob', 2]], 41, 'C4H4NO4S -1') + L(64, -22, 'K^+', 16, { color: PURPLE }));
  // aspartame: the three pieces that hydrolysis gives
  const X = 220, Y = 450, U = 40, ph = HEX(3.46, 2.73), as = Object.fromEntries(ph); Object.assign(as, { N1: ['N', 0, 0, '^+H_3N', 3, 1, 'l'], Ca: ['C', .866, -.5], C1: ['C', 1.73, 0], O1: ['O', 1.73, 1, 'O'], N2: ['N', 2.6, -.5, 'N', 0], Hn: ['H', 2.6, -1.4, 'H', 0], Cb: ['C', 3.46, 0], C2: ['C', 4.33, -.5], O2: ['O', 4.33, -1.5, 'O'], O3: ['O', 5.2, 0, 'O'], M: ['C', 6.1, -.5, 'CH_3', 3], B1: ['C', .866, -1.5], G1: ['C', 0, -2], Oa: ['O', 0, -3, 'O'], Ob: ['O', -.866, -1.5, '^−O', 0, -1, 'l'], B2: ['C', 2.96, .866] });
  const zone = (a, b, y0, y1, f, st) => rect(X + a * U, y0, (b - a) * U, y1 - y0, 14, f, st, 1.6);
  s += zone(-1.95, 2.08, 316, 620, '#fdeee6', '#e2ac8c') + zone(2.24, 4.7, 316, 620, '#e8f0fb', '#9db9de') + zone(4.86, 7.2, 316, 620, '#e6f4ec', '#8fc4a8');
  s += [2.16, 4.78].map(q => `<line x1="${r1(X + q * U)}" y1="310" x2="${r1(X + q * U)}" y2="626" stroke="${INK}" stroke-width="2" stroke-dasharray="7 5"/>`).join('');
  s += g(X, Y, mol('aspartame', as, [['a', 'b', 1], ['b', 'c', 2, [3.46, 2.73]], ['c', 'd', 1], ['d', 'e', 2, [3.46, 2.73]], ['e', 'f', 1], ['f', 'a', 2, [3.46, 2.73]], ['N1', 'Ca', 1], ['Ca', 'C1', 1], ['C1', 'O1', 2], ['C1', 'N2', 1], ['N2', 'Hn', 1], ['N2', 'Cb', 1], ['Cb', 'C2', 1], ['C2', 'O2', 2], ['C2', 'O3', 1], ['O3', 'M', 1], ['Ca', 'B1', 1], ['B1', 'G1', 1], ['G1', 'Oa', 2], ['G1', 'Ob', 1], ['Cb', 'B2', 1], ['B2', 'a', 1]], U, 'C14H18N2O5 0'));
  s += nm(X + .06 * U, 299, 'aspartic acid') + nm(X + 3.47 * U, 299, 'phenylalanine') + nm(X + 6.03 * U, 299, 'methanol');
  ['The body breaks aspartame apart', 'at the two dashed lines. Each', 'shaded part becomes the', 'molecule named above it.', '', 'People with PKU cannot break', 'down the phenylalanine.'].forEach((q, i) => { if (q) s += L(560, 400 + i * 22, q, 15.5); });
  // sucrose and sucralose
  const sug = (x, y, cl) => { const a = haworth(x, y, V6, { C5: [1, 'CH_2OH'], C2: [-1, 'OH'], C3: [1, 'OH'], C4: cl ? [1, 'Cl', 'end'] : [-1, 'OH', 'end'] }, ['C4']), b = haworth(x + 184, y, V5, { C2: [1, cl ? 'ClCH_2' : 'HOCH_2', 'end'], C3: [-1, 'OH'], C4: [1, 'HO', 'end'], C5: [-1, cl ? 'CH_2Cl' : 'CH_2OH'] }, ['C2', 'C5']); return a + b + link(x + 120, y + 24, x + 184, y + 24); };
  s += sug(42, 734, false) + sug(516, 734, true) + nm(196, 853, 'Sucrose') + nm(670, 853, 'Sucralose') + arrow(412, 766, 488, 766) + it(450, 732, '3 OH become') + it(450, 750, '3 Cl');
  save('artificial-sweeteners', W, H, s); }

/* ---------- 2. branch point of amylopectin and glycogen (8.7) ---------- */
{ const W = 900, H = 780, y = 322, D = 190, X = i => 66 + i * D, yb = y - 188, xb = X(2) + 30 - 120; let s = title('A branch point in amylopectin or glycogen'), bg = '', o = '';
  const stub = (x, y0, dir) => line(x, y0, x + dir * 24, y0 - 0, 2.3).replace('/>', ' stroke-dasharray="4 5"/>');
  for (let i = 0; i < 4; i++) { const subs = Object.assign({}, GLC); if (i === 2) delete subs.C5; o += haworth(X(i), y, V6, subs); if (i < 3) { bg += circ((X(i) + 120 + X(i + 1) + 2) / 2, y + 62, 15, '#dbe8fa', '#8fb0dc'); o += link(X(i) + 120, y + 24, X(i + 1) + 2, y + 24); } }
  for (const i of [0, 1]) o += haworth(xb - D * i, yb, V6, GLC); bg += circ(xb - D + 156, yb + 62, 15, '#dbe8fa', '#8fb0dc'); o += link(xb - D + 120, yb + 24, xb + 2, yb + 24);
  const end4 = (x, q) => line(x + 2, q + 24, x - 18, q + 48, 2.3) + t(x - 27, q + 58, 'O', 16, { color: RED, weight: 700 }) + line(x - 37, q + 53, x - 54, q + 42, 2.3).replace('/>', ' stroke-dasharray="4 5"/>'), end1 = (x, q) => line(x + 120, q + 24, x + 142, q + 50, 2.3) + t(x + 151, q + 60, 'O', 16, { color: RED, weight: 700 }) + line(x + 161, q + 55, x + 180, q + 42, 2.3).replace('/>', ' stroke-dasharray="4 5"/>');
  o += end4(X(0), y) + end4(xb - D, yb) + end1(X(3), y);
  const bx = X(2) + 30, yO = y - 82, yC = y - 38; bg += rect(bx - 15, yO - 13, 58, 75, 16, HL, HL_ST, 1.6);
  o += line(bx, yb + 26, bx, yO - 11, 2.3) + t(bx, yO, 'O', 16, { color: RED, weight: 700 }) + line(bx, yO + 11, bx, yC - 11, 2.3) + label(bx - firstW('CH_2', 15.5) / 2, yC, 'CH_2', 15.5).svg + line(bx, yC + 11, bx, y - 2, 2.3);
  const num = (x, q, n) => t(x, q, n, 14, { color: PURPLE, weight: 900 }); o += num(X(0) + 130, y + 14, '1') + num(X(1) - 8, y + 14, '4') + num(bx + 11, yb + 28, '1') + num(bx + 34, yC - 14, '6');
  s += bg + o + L(570, 196, 'Branch point: α-1,6 link', 16, { weight: 900, color: ORANGE }) + L(570, 217, 'Carbon 1 of the branch joins', 15) + L(570, 237, 'carbon 6 of the main chain.', 15) + lead(564, 208, 524, 238);
  s += L(28, 444, 'α-1,4 link: carbon 1 of one glucose joins carbon 4 of the next (blue circles).', 15, { color: BLUE }) + lead(222, 434, 222, 403) + it(X(3) + 124, y - 12, 'main chain', { anchor: 'start' }) + it(xb - D - 46, yb - 40, 'branch', { anchor: 'start' });
  // trees: about 100 glucose units each
  s += rect(10, 474, 434, 296, 16, '#fffaf0', '#e4d3a6') + rect(456, 474, 434, 296, 16, '#fffaf0', '#e4d3a6') + nm(227, 498, 'Amylopectin (starch)', { color: PURPLE }) + nm(673, 498, 'Glycogen', { color: PURPLE });
  const R = 3.7, st = 7.3; const tree = (x0, y0, main, spec) => { const P = [], B = [], ends = []; const run = (x, q, a, n, kids = []) => { let px, py; for (let i = 0; i < n; i++) { px = x + Math.cos(a) * st * i; py = q + Math.sin(a) * st * i; P.push([px, py]); } ends.push([px, py]); for (const [k, da, m, kk] of kids) { const jx = x + Math.cos(a) * st * k, jy = q + Math.sin(a) * st * k, b = a + da; B.push([jx, jy]); run(jx + Math.cos(b) * (st + 3), jy + Math.sin(b) * (st + 3), b, m, kk); } }; run(x0, y0, 0, main, spec);
    let clash = 0; P.forEach((p, i) => P.forEach((q, j) => { if (j > i && Math.hypot(p[0] - q[0], p[1] - q[1]) < R * 1.75) clash++; })); if (clash) throw Error('beads overlap ' + clash);
    console.log('tree:', P.length, 'glucose,', B.length, 'branches'); return P.map(p => circ(p[0], p[1], R, '#f6d98a', '#b8860b', 1.1)).join('') + B.map(p => circ(p[0], p[1], 5.2, HL, PURPLE, 2.4)).join(''); };
  const u = Math.PI / 3, v = u * .67; s += tree(26, 616, 54, [[8, -v, 20, []], [35, v, 20, []]]);
  s += tree(474, 612, 34, [[4, -u, 13, [[8, u, 11, []]]], [14, u, 14, [[8, -u, 11, []]]], [24, -u, 13, [[8, u, 7, []]]]]);
  s += t(227, 728, 'a branch about every 25 to 30 units', 15) + t(673, 728, 'a branch about every 8 to 12 units,', 15) + t(673, 749, 'shorter branches, more ends', 15);
  s += circ(90, 750, R, '#f6d98a', '#b8860b', 1.1) + L(100, 750, '= one glucose', 14, { color: MUTED }) + circ(236, 750, 5.2, HL, PURPLE, 2.4) + L(248, 750, '= branch point', 14, { color: MUTED });
  save('branch-point', W, H, s); }

/* ---------- 3. arachidonic acid to prostaglandins (9.1) ---------- */
{ const W = 900, H = 880, U = 35; let s = title('Prostaglandins are made from arachidonic acid');
  const AA = {}, aa = []; [[7.63, -1], [6.76, -.5], [5.9, -1], [5.03, -.5], [4.17, -1], [3.17, -1], [2.3, -.5], [1.45, -1], [.45, -1], [-.3, 0], [.45, 1], [1.45, 1], [2.3, .5], [3.17, 1], [4.17, 1], [5.03, .5], [5.9, 1], [6.76, .5], [7.63, 1], [8.5, .5]].forEach((p, i) => { AA['C' + (i + 1)] = ['C', ...p]; if (i) aa.push(['C' + i, 'C' + (i + 1), [5, 8, 11, 14].includes(i) ? 2 : 1, [5, 8, 11, 14].includes(i) ? [p[0] - .5, i < 10 ? 5 : -5, .05] : 0]); });
  const acid = (A, b, x, y) => { A.Oa = ['O', x + .5, y - .87, 'O']; A.Ob = ['O', x + .95, y + .3, 'OH', 1]; b.push(['C1', 'Oa', 2], ['C1', 'Ob', 1]); }; acid(AA, aa, 7.63, -1); AA.C20 = ['C', 8.5, .5, 'CH_3', 3];
  const xA = 300, yA = 122, band = `<path d="M${r1(xA + 1.45 * U)} ${yA - U}L${r1(xA + .45 * U)} ${yA - U}L${r1(xA - .3 * U)} ${yA}L${r1(xA + .45 * U)} ${yA + U}L${r1(xA + 1.45 * U)} ${yA + U}" fill="none" stroke="${HL_ST}" stroke-width="25" stroke-linejoin="round" stroke-linecap="round"/><path d="M${r1(xA + 1.45 * U)} ${yA - U}L${r1(xA + .45 * U)} ${yA - U}L${r1(xA - .3 * U)} ${yA}L${r1(xA + .45 * U)} ${yA + U}L${r1(xA + 1.45 * U)} ${yA + U}" fill="none" stroke="${HL}" stroke-width="22" stroke-linejoin="round" stroke-linecap="round"/>`;
  s += band + g(xA, yA, mol('arachidonic acid', AA, aa, U, 'C20H32O2 0')) + nm(450, 190, 'Arachidonic acid (20 C)') + t(170, 112, 'These five carbons', 15, { color: ORANGE }) + t(170, 132, 'become the ring.', 15, { color: ORANGE });
  s += arrow(450, 212, 450, 318) + it(434, 256, 'cyclooxygenase', { anchor: 'end' }) + it(434, 274, '(COX)', { anchor: 'end' }) + sweep([450, 262], [0, 1], [1, 0], { in: '2 O_2 + 2 [H]', out: 'H_2O', d: 28, h: 34 });
  const pg = (x, y, name, kind) => { const A = { C8: ['C', .688, -.5], C9: ['C', -.263, -.809], C10: ['C', -.85, 0], C11: ['C', -.263, .809], C12: ['C', .688, .5], C7: ['C', 1.55, -1], C6: ['C', 2.42, -.5], C5: ['C', 3.42, -.5], C4: ['C', 4.28, -1], C3: ['C', 5.15, -.5], C2: ['C', 6.02, -1], C1: ['C', 6.88, -.5], C13: ['C', 1.55, 1], C14: ['C', 2.42, .5], C15: ['C', 3.28, 1], C16: ['C', 4.15, .5], C17: ['C', 5.02, 1], C18: ['C', 5.88, .5], C19: ['C', 6.75, 1], C20: ['C', 7.62, .5, 'CH_3', 3], O15: ['O', 3.28, 2, 'OH', 1] };
    const b = [['C8', 'C9', 1], ['C9', 'C10', 1], ['C10', 'C11', 1], ['C11', 'C12', 1], ['C12', 'C8', 1], ['C8', 'C7', 1, 'h'], ['C7', 'C6', 1], ['C6', 'C5', 2, [2.9, -5, .05]], ['C5', 'C4', 1], ['C4', 'C3', 1], ['C3', 'C2', 1], ['C2', 'C1', 1], ['C12', 'C13', 1, 'w'], ['C13', 'C14', 2, [2.2, 5, .1]], ['C14', 'C15', 1], ['C15', 'O15', 1, 'h'], ['C15', 'C16', 1], ['C16', 'C17', 1], ['C17', 'C18', 1], ['C18', 'C19', 1], ['C19', 'C20', 1]]; acid(A, b, 6.88, -.5);
    let q = ''; const up = [-.6, -1.75], dn = [-.6, 1.75], sh = p => circ(p[0] * U, p[1] * U, 17, HL, HL_ST);
    if (kind === 'H') { A.O9 = ['O', -1.75, -1, 'O', 0]; A.O11 = ['O', -1.75, 1, 'O', 0]; b.push(['C9', 'O9', 1, 'h'], ['C11', 'O11', 1, 'h'], ['O9', 'O11', 1]); q = rect(-1.75 * U - 17, -U - 17, 34, 2 * U + 34, 17, HL, HL_ST); }
    else { const [ko, ho] = kind === 'D' ? ['C11', 'C9'] : ['C9', 'C11'], P = { C9: up, C11: dn }; A.K = ['O', ...P[ko], 'O', 0]; A.Q = ['O', ...P[ho], 'HO', 1, 0, 'l']; b.push([ko, 'K', 2], [ho, 'Q', 1, 'h']); q = sh(P[ko]) + rect(P[ho][0] * U - 28, P[ho][1] * U - 15, 43, 30, 14, HL, HL_ST); }
    return g(x, y, q + mol(name, A, b, U, 'C20H32O5 0')); };
  s += pg(340, 408, 'PGH2', 'H') + nm(450, 508, 'PGH_2') + t(160, 398, 'New: a ring, and two O', 15, { color: ORANGE }) + t(160, 418, 'atoms bridging it', 15, { color: ORANGE });
  s += arrow(390, 528, 270, 602) + arrow(510, 528, 630, 602) + it(302, 548, 'one enzyme', { anchor: 'end' }) + it(598, 548, 'another enzyme', { anchor: 'start' });
  s += pg(88, 716, 'PGD2', 'D') + pg(546, 716, 'PGE2', 'E') + nm(215, 816, 'PGD_2') + t(215, 838, 'plays a part in allergic', 15) + t(215, 858, 'diseases such as asthma', 15) + nm(673, 816, 'PGE_2') + t(673, 838, 'used to induce labor', 15) + t(450, 690, 'The OH and', 15, { color: ORANGE }) + t(450, 710, 'the C=O', 15, { color: ORANGE }) + t(450, 730, 'trade places.', 15, { color: ORANGE });
  save('arachidonic-prostaglandins', W, H, s); }

/* ---------- 4. soap micelle around grease (9.2) ---------- */
const water = (x, y, a = 0, k = 1) => { const q = [-52, 52].map(d => { const w = (a + d) * Math.PI / 180; return circ(x + Math.cos(w) * 9 * k, y + Math.sin(w) * 9 * k, r1(4.8 * k), '#ffffff', '#6d8fb3', 1.2); }).join(''); return q + circ(x, y, r1(7.4 * k), '#e2726a', '#a8423b', 1.2); };
const SOAP = '#f0a94a', SOAPS = '#a9691a';
{ const W = 900, H = 760, cx = 316, cy = 306, N = 18; let s = title('A soap micelle lifts grease into water') + rect(10, 46, 612, 520, 22, '#e6f1fb', '#a9c8e4', 2);
  const pol = (r, a) => [cx + r * Math.cos(a), cy + r * Math.sin(a)]; let blob = ''; for (let i = 0; i <= 72; i++) { const a = i * Math.PI / 36, p = pol(136 + 4 * Math.sin(3 * a) + 3 * Math.sin(5 * a + 1), a); blob += (i ? 'L' : 'M') + r1(p[0]) + ' ' + r1(p[1]); }
  s += `<path d="${blob}z" fill="#ecd08a" stroke="#b08a35" stroke-width="2.4"/>` + ell(cx - 34, cy - 40, 40, 22, '#f5e2b3', '', 0, -35);
  for (let i = 0; i < N; i++) { const a = (i + .5) * 2 * Math.PI / N; let d = ''; for (let k = 0; k <= 9; k++) { const p = pol(166 - k * 10.5, a), w = (k % 2 ? 1 : -1) * (k ? 4.6 : 0); d += (k ? 'L' : 'M') + r1(p[0] - Math.sin(a) * w) + ' ' + r1(p[1] + Math.cos(a) * w); } s += `<path d="${d}" fill="none" stroke="#7d5a1c" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"/>`; const h = pol(176, a); s += circ(...h, 13, SOAP, SOAPS, 2) + line(h[0] - 5.5, h[1], h[0] + 5.5, h[1], 2.6, '#4a2c05'); }
  s += rect(cx - 36, cy - 14, 72, 28, 10, '#fdf6e0', '#b08a35') + t(cx, cy, 'Grease', 16, { color: '#6f5210', weight: 900 });
  for (let i = 1; i < N; i++) { const a = i * 2 * Math.PI / N; if (Math.abs(Math.sin(a)) * 212 + 14 > 240) continue; const p = pol(212, a); s += water(...p, a * 180 / Math.PI + 180); }
  for (const [x, y, a] of [[40, 80, 20], [96, 98, 200], [54, 150, 110], [120, 520, 40], [44, 470, 300], [70, 536, 160], [186, 540, 10], [44, 232, 60], [46, 376, 150], [574, 88, 100], [520, 76, 330], [592, 156, 240], [570, 520, 20], [520, 540, 190], [592, 448, 80], [590, 244, 10], [590, 370, 130], [440, 543, 60], [180, 74, 270]]) s += water(x, y, a);
  for (const [x, y] of [[112, 156], [518, 142], [120, 452], [528, 470]]) s += circ(x, y, 17, '#e9e0f6', '#8a6fb8', 1.8) + t(x, y, 'Na^+', 14, { color: PURPLE });
  s += lead(650, 188, 628, 188, ...pol(190, -1.5 * 2 * Math.PI / N)) + L(656, 178, 'Head: ionic, polar', 16, { weight: 900 }) + L(656, 199, 'Hydrophilic, so it stays', 15) + L(656, 219, 'in the water', 15);
  s += lead(650, 332, 626, cy, 432, cy, ...pol(103, Math.PI / N)) + L(656, 322, 'Tail: nonpolar', 16, { weight: 900 }) + L(656, 343, 'Hydrophobic, so it', 15) + L(656, 363, 'dissolves in the grease', 15);
  s += lead(650, 88, 590, 88) + L(656, 78, 'Water', 16, { weight: 900 }) + L(656, 99, 'surrounds the droplet', 15) + L(656, 460, 'The negative heads', 15) + L(656, 480, 'make droplets repel', 15) + L(656, 500, 'each other, so they', 15) + L(656, 520, 'stay apart.', 15);
  // one soap molecule
  s += rect(10, 580, 880, 168, 18, '#f8fafd', '#d6dde8') + L(28, 604, 'One soap molecule: sodium palmitate', 16, { weight: 900, color: PURPLE });
  const x0 = 80, dx = 1.0, S16 = {}, b16 = []; for (let i = 0; i < 16; i++) { S16['C' + i] = ['C', i * dx, i % 2 ? -.26 : .26]; if (i) b16.push(['C' + (i - 1), 'C' + i, 1]); } S16.C0 = ['C', 0, .26, 'H_3C', 3, 0, 'l']; S16.Oa = ['O', 15.0, -1.2, 'O']; S16.Ob = ['O', 15.95, .26, 'O^−', 0, -1]; b16.push(['C15', 'Oa', 2], ['C15', 'Ob', 1]);
  s += rect(40, 648, 602, 54, 20, '#fbf1d8', '#d9b75c') + rect(652, 620, 122, 80, 18, HL, HL_ST) + g(x0, 676, mol('palmitate', S16, b16, 40, 'C16H31O2 -1')) + t(804, 684, 'Na^+', 16, { color: PURPLE }) + t(341, 720, 'tail (hydrocarbon chain)', 15) + t(713, 720, 'head', 15);
  save('soap-micelle', W, H, s); }

/* ---------- 5. bilayer in cross-section, with sizes (9.3; prints small, so few and large labels) ---------- */
{ const W = 420, H = 560, nmm = 72, x0 = 168, x1 = 408, y0 = 52, a = .85 * nmm, b = 24, c = 3 * nmm, Y = [y0, y0 + a, y0 + a + b, y0 + a + b + c, y0 + a + 2 * b + c, y0 + 2 * a + 2 * b + c], x2 = x1 - x0; let s = '';
  const z = (q0, q1, f) => `<rect x="${x0}" y="${r1(q0)}" width="${x2}" height="${r1(q1 - q0)}" fill="${f}"/>`;
  s += z(14, Y[1], '#d3e6f8') + z(Y[1], Y[2], '#e6f0ea') + z(Y[2], Y[3], '#fdf3dc') + z(Y[3], Y[4], '#e6f0ea') + z(Y[4], Y[5] + 38, '#d3e6f8') + `<rect x="${x0}" y="14" width="${x2}" height="${r1(Y[5] + 24)}" fill="none" stroke="#a9b8c8" stroke-width="1.6"/>`;
  for (let i = 0; i < 5; i++) for (const k of [1, -1]) { const x = x0 + 27 + i * 46.5, q = v => k > 0 ? Y[0] + v : Y[5] - v, j = (i * 7 % 3) - 1; let d = ''; for (const e of [-8, 8]) for (let m = 0; m <= 9; m++) d += (m ? 'L' : 'M') + r1(x + e + (m % 2 ? 3.4 : -3.4)) + ' ' + r1(q(a + b + m * (c / 2 - 9) / 9));
    s += `<path d="${d}" fill="none" stroke="#8d6a2b" stroke-width="2.4" stroke-linejoin="round"/>` + line(x, q(14 + j * 2), x, q(a), 3, SOAPS) + `<path d="M${r1(x - 11)} ${r1(q(a + b))}L${r1(x - 8)} ${r1(q(a - 6))}H${r1(x + 8)}L${r1(x + 11)} ${r1(q(a + b))}z" fill="#f7cf94" stroke="${SOAPS}" stroke-width="1.6"/>`;
    s += circ(x, q(42), 12.5, SOAP, SOAPS, 1.8) + line(x - 5, q(42), x + 5, q(42), 2.4, '#4a2c05') + circ(x + j * 3, q(13 + j * 2), 12.5, '#c9d8f4', '#4f6fa8', 1.8) + line(x + j * 3 - 5, q(13 + j * 2), x + j * 3 + 5, q(13 + j * 2), 2.4, '#1f3d70') + line(x + j * 3, q(13 + j * 2) - 5, x + j * 3, q(13 + j * 2) + 5, 2.4, '#1f3d70'); }
  for (let i = 0; i < 4; i++) for (const k of [1, -1]) { const q = v => k > 0 ? Y[0] + v : Y[5] - v; s += water(x0 + 50 + i * 46.5, q(28), k > 0 ? 90 : 270, .85); } for (let i = 0; i < 5; i++) for (const k of [1, -1]) s += water(x0 + 24 + i * 48, k > 0 ? 28 : Y[5] + 24, i * 70, .85);
  const br = (q0, q1) => line(158, q0, 158, q1, 2.2) + line(152, q0, 164, q0, 2.2) + line(152, q1, 164, q1, 2.2), T = (y, r, o = {}) => r.map((v, i) => t(146, y + (i - (r.length - 1) / 2) * 20, v, 16.5, Object.assign({ anchor: 'end', color: i ? MUTED : INK }, o))).join('');
  s += br(Y[0], Y[1] - 1.5) + br(Y[1] + 1.5, Y[2] - 1.5) + br(Y[2] + 1.5, Y[3] - 1.5) + br(Y[3] + 1.5, Y[4] - 1.5) + br(Y[4] + 1.5, Y[5]) + T(74, ['0.7–1.0 nm', 'polar heads,', 'in water']) + T(135, ['about 0.3 nm', 'a little water']) + T((Y[2] + Y[3]) / 2, ['2.5–3.5 nm', 'nonpolar tails,', 'no water']) + T(Y[5] - 82, ['about 0.3 nm', 'a little water']) + T(Y[5] - 22, ['0.7–1.0 nm', 'polar heads,', 'in water']);
  save('bilayer-sizes', W, r1(Y[5] + 52), s); }

/* ---------- 6. red blood cells in three solutions (9.5), wide and phone ---------- */
const RBC = '#d2453f', RBS = '#9c2b27', RBL = '#ea8a82', WB = '#2f5fc4';
function cell(x, y, k) {
  if (k === 'swell') return circ(x, y, 60, '#dc5a52', RBS, 2.4) + circ(x - 4, y - 5, 48, '#e26a61', '#e26a61', 1) + circ(x - 9, y - 11, 34, '#e87d74', '#e87d74', 1) + ell(x - 22, y - 27, 14, 8, '#f6bdb6', '', 0, -40);
  if (k === 'normal') return circ(x, y, 50, RBC, RBS, 2.4) + circ(x, y, 32, '#da5c55', '#da5c55', 1) + circ(x, y, 25, '#e2736b', '#e2736b', 1) + circ(x, y, 18, RBL, RBL, 1) + `<path d="M${x - 36} ${y - 16}A40 40 0 0 1 ${x - 10} ${y - 38}" fill="none" stroke="#f0a39b" stroke-width="5" stroke-linecap="round"/>`;
  let s = ''; const P = (r, a) => [x + r * Math.cos(a), y + r * Math.sin(a)]; for (let i = 0; i < 13; i++) s += circ(...P(35, i * 2 * Math.PI / 13), 7.6, '#b8332e', '#7f1f1c', 2.2); s += circ(x, y, 34, '#b8332e', '#b8332e', 1);
  for (const [r, a] of [[21, .3], [22, 1.4], [20, 2.5], [22, 3.6], [21, 4.7], [22, 5.6], [2, 0]]) { const p = P(r, a); s += circ(p[0], p[1] + 1.5, 6.4, '#8f2521', '#8f2521', 1) + circ(p[0] - 1, p[1] - 1, 5.6, '#cf4c45', '#cf4c45', 1); } return s;
}
function cutCell(x, y, k) { // the same cell cut in half
  if (k === 'swell') return circ(x, y, 27, RBL, RBS, 2.4);
  if (k === 'normal') return `<g transform="translate(${x} ${y}) scale(1.45)"><path d="M-18 0C-18 -10 -9 -9 0 -3.6C9 -9 18 -10 18 0C18 10 9 9 0 3.6C-9 9 -18 10 -18 0z" fill="${RBL}" stroke="${RBS}" stroke-width="1.7"/></g>`;
  let d = ''; for (let i = 0; i <= 90; i++) { const a = i * Math.PI / 45, r = 1 + .17 * Math.cos(9 * a); d += (i ? 'L' : 'M') + r1(x + 19 * r * Math.cos(a)) + ' ' + r1(y + 12.5 * r * Math.sin(a)); } return `<path d="${d}z" fill="${RBL}" stroke="${RBS}" stroke-width="2.2" stroke-linejoin="round"/>`;
}
const TON = [['Hypotonic', '0.45% NaCl', 'swell', 'Water moves in', 'The cell swells and may burst', 8], ['Isotonic', '0.9% NaCl (normal saline)', 'normal', 'Water in = water out', 'Normal biconcave shape', 16], ['Hypertonic', '3% NaCl', 'shrink', 'Water moves out', 'The cell shrinks (crenates)', 53]];
function tonPanel(x, y, w, [a, b, k, c, d, n], seed) {
  const cx = x + w / 2, bx = y + 50, bh = 208, cy = bx + bh / 2; let s = t(cx, y + 12, a, 18, { weight: 900 }) + t(cx, y + 34, b, 15, { color: MUTED }) + rect(x, bx, w, bh, 18, '#e6f1fb', '#a9c8e4', 2);
  const D = Math.SQRT1_2, ar = [], W2 = []; const go = (p, q) => { ar.push([...p, ...q]); return arrow(...p, ...q, WB, 3.4, 13); }; let q = '';
  if (k === 'normal') for (const e of [-1, 1]) { q += go([cx + e * 116, cy - 11], [cx + e * 60, cy - 11]) + go([cx + e * 60, cy + 11], [cx + e * 116, cy + 11]); W2.push([cx + e * 88, cy - 32]); }
  else for (const ex of [-1, 1]) for (const ey of [-1, 1]) { const p = [cx + ex * 104, cy + ey * 74], r = k === 'swell' ? 68 : 52, an = Math.atan2(74 * ey, 104 * ex), z = [cx + Math.cos(an) * r, cy + Math.sin(an) * r]; q += k === 'swell' ? go(p, z) : go(z, p); if (ex * ey > 0) W2.push([cx + ex * 82, cy + ey * 88]); }
  // dots stand for dissolved particles, in proportion to 0.45 : 0.9 : 3 %
  let rnd = seed; const R = () => (rnd = rnd * 16807 % 2147483647) / 2147483647, pts = []; let guard = 0; while (pts.length < n && guard++ < 90000) { const p = [x + 11 + R() * (w - 22), bx + 11 + R() * (bh - 22)]; if (Math.hypot(p[0] - cx, p[1] - cy) < (k === 'swell' ? 70 : k === 'normal' ? 60 : 53)) continue; if (W2.some(o => Math.abs(o[0] - p[0]) < 24 && Math.abs(o[1] - p[1]) < 17)) continue;
    if (ar.some(o => { const l = Math.hypot(o[2] - o[0], o[3] - o[1]), f = Math.max(0, Math.min(1, ((p[0] - o[0]) * (o[2] - o[0]) + (p[1] - o[1]) * (o[3] - o[1])) / l / l)); return Math.hypot(p[0] - o[0] - f * (o[2] - o[0]), p[1] - o[1] - f * (o[3] - o[1])) < 11; })) continue; if (pts.some(o => Math.hypot(o[0] - p[0], o[1] - p[1]) < (n > 30 ? 13 : 28))) continue; pts.push(p); } if (pts.length < n) console.log('dots placed', pts.length, 'of', n);
  s += pts.map(p => circ(p[0], p[1], 3.1, '#5f7893', '#5f7893', .5)).join('') + q + cell(cx, cy, k) + W2.map(p => t(...p, 'H_2O', 15.5, { color: WB })).join('');
  s += t(cx, bx + bh + 22, c, 16, { weight: 900 }) + t(cx, bx + bh + 43, d, 15, { color: MUTED }) + cutCell(cx + 44, bx + bh + 84, k) + t(cx - 44, bx + bh + 84, 'cut in half:', 14, { color: MUTED, italic: true, weight: 700 }); return s;
}
{ const key = (x, y) => circ(x, y, 3.6, '#5f7893', '#5f7893', .5); let s = TON.map((p, i) => tonPanel(14 + i * 296, 14, 280, p, 11 + i * 7)).join('');
  s += t(450, 420, 'Blue arrows: water crossing the cell membrane (osmosis)', 15, { color: WB }) + key(250, 443) + L(260, 443, '= dissolved particles. More dots, a more concentrated solution.', 14, { color: MUTED });
  save('rbc-tonicity', 900, 458, s);
  let p = TON.map((q, i) => tonPanel(20, 14 + i * 392, 300, q, 11 + i * 7) + (i < 2 ? line(20, 392 * (i + 1) + 0, 320, 392 * (i + 1) + 0, 1.5, '#d6dde8') : '')).join(''); const y = 1196; p += t(170, y, 'Blue arrows: water crossing the', 15, { color: WB }) + t(170, y + 20, 'cell membrane (osmosis)', 15, { color: WB }) + key(58, y + 44) + L(68, y + 44, '= dissolved particles', 14.5, { color: MUTED });
  ALT['rbc-tonicity-phone'] = ALT['rbc-tonicity']; save('rbc-tonicity-phone', 340, y + 62, p); }

/* ---------- 7. three ways across a membrane (9.5) ---------- */
{ const W = 900, H = 520, cy = 232, K = 1.5; let s = `<path d="M10 28Q10 10 28 10H872Q890 10 890 28V${cy - 40}H10z" fill="#e6f1fb"/><path d="M10 ${cy + 40}H890V394Q890 412 872 412H28Q10 412 10 394z" fill="#fff5e6"/>`;
  s += `<g transform="translate(0 ${cy}) rotate(-90) scale(${K})">` + bilayer(0, 10 / K, 890 / K, [450 / K, 750 / K - 17, 750 / K + 17]).replace(/<path d="M[^"]*z" fill="#b4c8ee"[^>]*\/>/g, '') + '</g>';
  const lobes = (x, gap, f, st) => [-1, 1].map(e => { const q = v => r1(x + e * (gap + v)); return `<path d="M${q(2)} ${cy - 54}Q${q(-3)} ${cy} ${q(2)} ${cy + 54}Q${q(24)} ${cy + 68} ${q(40)} ${cy + 46}Q${q(32)} ${cy} ${q(40)} ${cy - 46}Q${q(24)} ${cy - 68} ${q(2)} ${cy - 54}z" fill="${f}" stroke="${st}" stroke-width="2.2"/>`; }).join('');
  s += `<rect x="434" y="${cy - 40}" width="32" height="80" fill="#f4f7fb"/>` + lobes(450, 16, '#b4c8ee', '#4f6fa8') + `<rect x="716" y="${cy - 40}" width="68" height="80" fill="#f4f0fa"/>` + lobes(750, 34, '#d6c4ec', '#7a5bab');
  s += L(26, 32, 'Outside the cell', 16.5, { weight: 900, color: PURPLE }) + L(26, 392, 'Inside the cell', 16.5, { weight: 900, color: PURPLE });
  const o2 = (x, y) => circ(x - 5.5, y, 6.5, '#e2726a', '#a8423b', 1.3) + circ(x + 5.5, y, 6.5, '#e2726a', '#a8423b', 1.3), co2 = (x, y) => circ(x - 10, y, 6, '#e2726a', '#a8423b', 1.3) + circ(x + 10, y, 6, '#e2726a', '#a8423b', 1.3) + circ(x, y, 6.5, '#5a6478', '#2d3f4b', 1.3), hx = (x, y) => `<path d="M${[0, 1, 2, 3, 4, 5].map(i => r1(x + 11 * Math.cos(i * Math.PI / 3)) + ' ' + r1(y + 11 * Math.sin(i * Math.PI / 3))).join('L')}z" fill="#ffe3a3" stroke="#c79428" stroke-width="1.8"/>`, na = (x, y) => circ(x, y, 14.5, '#fff0d9', '#c27a1d', 1.8) + t(x, y, 'Na^+', 14, { color: ORANGE }), kk = (x, y) => rect(x - 14, y - 13, 28, 26, 6, '#e2f3ea', '#3d8f69', 1.8) + t(x, y, 'K^+', 14, { color: '#1c6344' });
  const put = (f, l) => l.map(p => f(...p)).join('');
  s += put(o2, [[40, 84], [72, 64], [114, 78], [38, 120], [72, 106], [62, 146], [124, 116], [134, 152]]) + put(o2, [[52, 320], [128, 344]]) + put(co2, [[226, 92], [270, 130]]) + put(co2, [[176, 306], [184, 338], [240, 336], [276, 310], [220, 364], [270, 362], [160, 370]]);
  s += arrow(94, 140, 94, 310) + arrow(210, 322, 210, 150) + label(96, 50, 'O_2', 15.5, { anchor: 'middle', color: RED }).svg + label(248, 66, 'CO_2', 15.5, { anchor: 'middle', color: RED }).svg;
  s += put(hx, [[366, 96], [398, 70], [420, 108], [388, 134], [482, 72], [512, 100], [486, 128], [536, 66], [540, 136], [352, 140]]) + put(hx, [[404, 364], [506, 330]]) + arrow(450, 130, 450, 316) + t(450, 50, 'glucose', 15.5) + t(362, 314, 'carrier protein', 15, { color: BLUE }) + t(362, 333, '(GLUT)', 15, { color: BLUE });
  s += put(na, [[630, 72], [664, 104], [624, 130], [698, 66], [676, 148]]) + put(na, [[690, 380]]) + put(kk, [[846, 100]]) + put(kk, [[826, 336], [862, 310], [866, 352], [832, 376], [796, 366]]);
  s += arrow(733, 314, 733, 142, ORANGE) + arrow(767, 142, 767, 314, '#1c6344') + t(728, 124, '3 Na^+', 15.5, { color: ORANGE }) + t(778, 124, '2 K^+', 15.5, { color: '#1c6344' });
  s += line(300, 24, 300, 400, 1.6, '#c3cedd').replace('/>', ' stroke-dasharray="3 6"/>') + line(600, 24, 600, 400, 1.6, '#c3cedd').replace('/>', ' stroke-dasharray="3 6"/>');
  s += sweep([716, 324], [0, 1], [-1, 0], { in: 'ATP', out: 'ADP + Ⓟ_i', d: 17, h: 25 });
  const cap = (x, a, b, c) => t(x, 436, a, 16.5, { weight: 900, color: PURPLE }) + t(x, 460, b, 15) + t(x, 481, c, 15);
  s += cap(150, 'Simple diffusion', 'straight through the bilayer', 'high to low; no ATP') + cap(450, 'Facilitated diffusion', 'through a carrier or channel', 'high to low; no ATP') + cap(750, 'Active transport', 'through a pump (Na^+/K^+ ATPase)', 'low to high; uses ATP') + t(450, 508, 'More symbols on one side = higher concentration there.   Ⓟ_i = phosphate ion', 14, { color: MUTED });
  save('membrane-transport', W, H, s); }

if (process.argv[2] === '--mols') { fs.writeFileSync(process.argv[3], JSON.stringify(MOLS)); console.log(Object.keys(MOLS).length, 'structures'); }
else { const dir = process.argv[2] || path.join(__dirname, '..', 'figures', 'batchGF'); fs.mkdirSync(dir, { recursive: true }); for (const [k, v] of Object.entries(OUT)) fs.writeFileSync(path.join(dir, k + '.svg'), v); console.log(Object.keys(OUT).length, 'figures'); }
