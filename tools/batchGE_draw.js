/* Batch GE: older pictures redrawn in 10.5, 10.6, 10.8, 11.3, 11.4 and 11.6, in the style of batches FZ and GA.
   node tools/batchGE_draw.js [outdir] -> figures/batchGE/*.svg. Alt text: batchGE_alts.json.
   mol() reads the H atoms and charges out of the labels it draws, then checks every valence and the formula. */
const fs = require('fs'), path = require('path');
const Z = require('./batchFZ_draw.js'), G = require('./glycolysis.js'), PF = require('./printfix.js'), ALT = require('./batchGE_alts.json');
const { label, line, dbl, head, textW, r1, svgWrap, INK, RED, MUTED, HL, HL_ST } = G.H, { t, deg, curve, sweep } = Z;
const PURPLE = '#5b4790', BLUE = '#2c5f9c', SULF = '#7a5200', OUT = {};
const save = (n, W, H, s) => { if (!ALT[n]) throw Error('alt ' + n); OUT[n] = PF.fixSvg(svgWrap(W, H, s, ALT[n])); };
const L = (x, y, s, f = 15, o = {}) => t(x, y, s, f, Object.assign({ anchor: 'start' }, o)), it = (x, y, s, o = {}) => t(x, y, s, 14, Object.assign({ color: MUTED, weight: 700, italic: true }, o));
const note = (x, y, s, o = {}) => t(x, y, s, 14, Object.assign({ color: MUTED, weight: 700 }, o)), title = s => t(18, 26, s, 19, { anchor: 'start', weight: 900, color: PURPLE });
const rect = (x, y, w, h, rx, fill, st, k = 2, o = '') => `<rect x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" rx="${rx}" fill="${fill}" stroke="${st}" stroke-width="${k}"${o}/>`;
const P = (d, fill, st, k = 2, o = '') => `<path d="${d}" fill="${fill}" stroke="${st}" stroke-width="${k}"${o}/>`;
const shade = (x0, y0, x1, y1) => rect(x0, y0, x1 - x0, y1 - y0, 13, HL, HL_ST, 1.6), leave = (x, y, r = 15) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#e2f1f8" stroke="#2f7d9c" stroke-width="1.7" stroke-dasharray="4 3"/>`;
const arrow = (x1, y1, x2, y2) => { const a = Math.atan2(y2 - y1, x2 - x1); return line(x1, y1, x2 - Math.cos(a) * 6, y2 - Math.sin(a) * 6, 3.4) + head(x2, y2, deg(x2 - x1, y2 - y1), INK, 14); };
const dots = (x1, y1, x2, y2, c = '#1f6f8b', d = '0.1 7', w = 3.6) => line(x1, y1, x2, y2, w, c).replace('/>', ` stroke-dasharray="${d}"/>`);
const brace = (x0, x1, y, s) => P(`M${x0} ${y + 9}V${y}H${x1}V${y + 9}`, 'none', PURPLE, 2) + t((x0 + x1) / 2, y - 14, s, 15, { color: PURPLE });

/* atoms: id: [x, y, label]; '' = a carbon corner; '*' goes before the bonding atom when it is not the first letter. bonds: [a, b, order, ring centre] */
const NEED = { C: 4, N: 3, O: 2, S: 2, H: 1 }, GROUP = { 'COO^−': { n: { C: 1, O: 2 }, v: 1, q: -1 }, '(CH_2)_4': { n: { C: 4, H: 8 }, v: 2, q: 0 } };
function mol(name, at, bo, want) {
  const n = {}, B = {}; let q = 0, s = '';
  for (const [k, [x, y, raw]] of Object.entries(at)) {
    const lab = raw.replace('*', ''), i = raw.indexOf('*'), pre = i > 0 ? textW(raw.slice(0, i), 15.5) : 0, el = raw === '' ? 'C' : raw[i + 1], v = bo.filter(b => b[0] === k || b[1] === k).reduce((a, b) => a + b[2], 0);
    const cw = el === '(' ? textW('(C', 15.5) : textW(el, 15.5), x0 = x - pre - (el === '(' ? cw - 5.6 : cw / 2); B[k] = raw === '' ? null : [x0 - 3.5, y - 10.5, x0 + textW(lab, 15.5) + 3, y + 11.5];
    if (el === 'R') { B[k] = null; continue; }
    if (GROUP[lab]) { const g = GROUP[lab]; if (v !== g.v) throw Error(`${name} ${k} group valence ${v}`); q += g.q; for (const e in g.n) n[e] = (n[e] || 0) + g.n[e]; }
    else { const c = /\^\+/.test(lab) ? 1 : /\^−/.test(lab) ? -1 : 0, need = NEED[el] + (el === 'N' ? c : -Math.abs(c)), m = lab.match(/H(?:_(\d))?/), h = raw === '' ? need - v : el === 'H' ? 0 : m ? +(m[1] || 1) : 0; if (h < 0 || v + h !== need) throw Error(`${name} valence ${k} "${raw}" ${v}+${h}, needs ${need}`); q += c; n[el] = (n[el] || 0) + 1; n.H = (n.H || 0) + h; }
    if (raw) s += label(x0, y, lab, 15.5, { color: el === 'O' ? RED : el === 'N' ? BLUE : el === 'S' ? SULF : INK }).svg;
  }
  const f = ['C', 'H', 'N', 'O', 'S'].map(e => n[e] ? e + (n[e] > 1 ? n[e] : '') : '').join('') + ' ' + q; if (f !== want) throw Error(`${name} is ${f}, want ${want}`); console.log('ok', name, f);
  const cut = (a, b) => { const p = at[a], z = at[b], dx = z[0] - p[0], dy = z[1] - p[1], D = Math.hypot(dx, dy), ux = dx / D, uy = dy / D, k = B[a]; if (!k) return [p[0], p[1]]; const e = Math.min(ux > 1e-6 ? (k[2] - p[0]) / ux : ux < -1e-6 ? (k[0] - p[0]) / ux : 1e9, uy > 1e-6 ? (k[3] - p[1]) / uy : uy < -1e-6 ? (k[1] - p[1]) / uy : 1e9); return [p[0] + ux * e, p[1] + uy * e]; };
  let l = ''; for (const [a, b, o, c, w] of bo) { const p = cut(a, b), z = cut(b, a), dx = z[0] - p[0], dy = z[1] - p[1], D = Math.hypot(dx, dy); if (dx * (at[b][0] - at[a][0]) + dy * (at[b][1] - at[a][1]) <= 0 || D < 6) throw Error(`${name} bond ${a}-${b} too short (${r1(D)})`);
    if (o === 1) l += line(...p, ...z, w || 2.3); else if (!c) l += dbl(...p, ...z, 3); else { l += line(...p, ...z, 2.3); let nx = -dy / D, ny = dx / D; if ((c[0] - p[0]) * nx + (c[1] - p[1]) * ny < 0) { nx = -nx; ny = -ny; } l += line(p[0] + nx * 5.5 + dx * .14, p[1] + ny * 5.5 + dy * .14, z[0] + nx * 5.5 - dx * .14, z[1] + ny * 5.5 - dy * .14, 2.1); } }
  return l + s;
}
/* a peptide drawn left to right: residues [side chain atoms, side chain bonds]; each alpha carbon is a<i>. */
function peptide(x, y, d, side, end = 'O^−') {
  const at = { n0: [x, y, 'H_3*N^+'] }, bo = [];
  side.forEach(([sa, sb], i) => { const X = x + d * 3 * i; at['a' + i] = [X + d, y, sa ? 'CH' : 'CH_2']; at['c' + i] = [X + 2 * d, y, 'C']; at['o' + i] = [X + 2 * d, y - 44, 'O']; bo.push(['n' + i, 'a' + i, 1], ['a' + i, 'c' + i, 1], ['c' + i, 'o' + i, 2]);
    if (i < side.length - 1) { at['n' + (i + 1)] = [X + 3 * d, y, 'N']; at['h' + (i + 1)] = [X + 3 * d, y + 40, 'H']; bo.push(['c' + i, 'n' + (i + 1), 1, 0, 5], ['n' + (i + 1), 'h' + (i + 1), 1]); } else { at.e = [X + 3 * d - 6, y, end[0] === 'O' && end.length > 2 && end !== 'O^−' ? 'O' : 'O^−']; bo.push(['c' + i, 'e', 1]); if (end === 'OCH_3') { at.m = [X + 4 * d - 12, y, 'CH_3']; bo.push(['e', 'm', 1]); } }
    if (sa) { for (const [k, a] of Object.entries(sa)) at['s' + i + k] = [X + d + a[0], y + a[1], a[2]]; for (const b of sb) bo.push([b[0] === 'a' ? 'a' + i : 's' + i + b[0], 's' + i + b[1], b[2], b[3] && [X + d + b[3][0], y + b[3][1]]]); } });
  return [at, bo];
}
const hexa = (cy, r = 29) => [0, 1, 2, 3, 4, 5].map(i => [r * Math.sin(i * Math.PI / 3), cy - r * Math.cos(i * Math.PI / 3), '']);
const PHE = (() => { const h = hexa(112), a = { b: [0, 46, 'CH_2'] }, b = [['a', 'b', 1], ['b', 'r0', 1]]; h.forEach((p, i) => { a['r' + i] = p; b.push(['r' + i, 'r' + (i + 1) % 6, i % 2 ? 1 : 2, [0, 112]]); }); return [a, b]; })();
const ALA = [{ b: [0, 46, 'CH_3'] }, [['a', 'b', 1]]], ASP = [{ b: [0, 46, 'CH_2'], g: [0, 92, 'COO^−'] }, [['a', 'b', 1], ['b', 'g', 1]]];
const HIS = [{ b: [0, 46, 'CH_2'], g: [0, 88, ''], d: [35, 113, 'CH'], e: [22, 154, 'NH'], z: [-22, 154, 'H*C'], n: [-35, 113, 'N'] }, [['a', 'b', 1], ['b', 'g', 1], ['g', 'd', 2, [0, 124]], ['d', 'e', 1], ['e', 'z', 1], ['z', 'n', 2, [0, 124]], ['n', 'g', 1]]];
const LYS = [{ b: [0, 46, 'CH_2'], g: [0, 88, 'CH_2'], d: [0, 130, 'CH_2'], e: [0, 172, 'CH_2'], z: [0, 214, 'NH_3^+'] }, [['a', 'b', 1], ['b', 'g', 1], ['g', 'd', 1], ['d', 'e', 1], ['e', 'z', 1]]];
const pep = (x, y, d, i) => shade(x + d * (3 * i + 2) - 17, y - 60, x + d * (3 * i + 3) + 17, y + 55) + t(x + d * (3 * i + 2.5), y - 82, 'peptide bond', 15);

/* ---------- 10.6, 1: alanine + glycine ---------- */
{ const W = 480, y = 118, Y = 392; let s = title('Alanine and glycine join');
  s += leave(204, y, 17) + leave(272, y) + leave(306, y - 40);
  s += mol('Ala', { n: [48, y, 'H_3*N^+'], a: [102, y, 'CH'], b: [102, y + 46, 'CH_3'], c: [156, y, 'C'], o: [156, y - 44, 'O'], e: [202, y, 'O^−'] }, [['n', 'a', 1], ['a', 'b', 1], ['a', 'c', 1], ['c', 'o', 2], ['c', 'e', 1]], 'C3H7NO2 0');
  s += mol('Gly', { n: [306, y, 'N^+'], h1: [272, y, 'H'], h2: [306, y - 40, 'H'], h3: [306, y + 40, 'H'], a: [356, y, 'CH_2'], c: [410, y, 'C'], o: [410, y - 44, 'O'], e: [452, y, 'O^−'] }, [['h1', 'n', 1], ['h2', 'n', 1], ['h3', 'n', 1], ['n', 'a', 1], ['a', 'c', 1], ['c', 'o', 2], ['c', 'e', 1]], 'C2H5NO2 0');
  s += t(239, y, '+', 22) + t(118, y + 78, 'Alanine (Ala, A)') + t(362, y + 78, 'Glycine (Gly, G)');
  s += arrow(239, 214, 239, 288) + sweep([239, 244], [0, 1], [1, 0], { out: 'H_2O', h: 40 }) + note(222, 236, 'one O and two H', { anchor: 'end' }) + note(222, 255, '(circled) leave as water', { anchor: 'end' });
  const d = 54, x = 78; s += pep(x, Y, d, 0) + brace(x - 28, x + d + 21, Y - 68, 'N-terminus') + brace(x + 4 * d - 13, x + 6 * d + 14, Y - 68, 'C-terminus') + mol('Ala-Gly', ...peptide(x, Y, d, [ALA, [0]]), 'C5H10N2O3 0') + t(W / 2, Y + 82, 'Alanylglycine (Ala-Gly, AG)');
  save('peptide-bond-ala-gly', W, Y + 102, s); }
/* ---------- 10.6, 2: Gly-His-Lys ---------- */
{ const W = 600, y = 146, x = 52, d = 55; let s = title('A tripeptide: Gly-His-Lys');
  s += pep(x, y, d, 0) + pep(x, y, d, 1) + brace(x - 28, x + d + 28, y - 68, 'N-terminus') + brace(x + 7 * d - 13, x + 9 * d + 14, y - 68, 'C-terminus') + mol('Gly-His-Lys', ...peptide(x, y, d, [[0], HIS, LYS]), 'C14H25N6O4 1');
  s += t(x + d, y + 50, 'glycine') + t(x + 4 * d, y + 190, 'histidine') + t(x + 7 * d, y + 244, 'lysine') + t(W / 2, y + 282, 'Glycylhistidyllysine (Gly-His-Lys, GHK)');
  save('gly-his-lys', W, y + 302, s); }
/* ---------- 10.6, 3: two cysteines to cystine ---------- */
{ const W = 480, y = 112, Y = 362; let s = title('Two cysteines make a disulfide bond');
  const cys = (x, k, n, h) => mol(n, { n: [x, y - 42, k < 0 ? 'H_3*N^+' : 'NH_3^+'], a: [x, y, k < 0 ? 'CH' : 'H*C'], c: [x, y + 42, 'COO^−'], b: [x + k * 54, y, 'CH_2'], s: [x + k * 108, y, 'S'], h: [x + k * 140, y, 'H'] }, [['n', 'a', 1], ['a', 'c', 1], ['a', 'b', 1], ['b', 's', 1], ['s', 'h', 1]], 'C3H7NO2S 0');
  s += leave(208, y) + leave(272, y) + cys(68, 1, 'Cys left') + cys(412, -1, 'Cys right') + t(240, y, '+', 22) + t(100, y + 76, 'Cysteine (Cys, C)') + t(380, y + 76, 'Cysteine (Cys, C)');
  s += arrow(240, 208, 240, 288) + sweep([240, 238], [0, 1], [1, 0], { out: '2 H^+ + 2 e^−', h: 34 }) + t(222, 246, 'Oxidation', 15.5, { anchor: 'end' });
  s += shade(192, Y - 20, 288, Y + 20) + t(240, Y - 38, 'disulfide bond') + mol('Cystine', { n: [68, Y - 42, 'NH_3^+'], a: [68, Y, 'H*C'], c: [68, Y + 42, 'COO^−'], b: [126, Y, 'CH_2'], s: [212, Y, 'S'], S: [268, Y, 'S'], B: [340, Y, 'CH_2'], A: [412, Y, 'CH'], N: [412, Y - 42, 'H_3*N^+'], C: [412, Y + 42, 'COO^−'] }, [['n', 'a', 1], ['a', 'c', 1], ['a', 'b', 1], ['b', 's', 1], ['s', 'S', 1, 0, 5], ['S', 'B', 1], ['B', 'A', 1], ['A', 'N', 1], ['A', 'C', 1]], 'C6H12N2O4S2 0');
  s += t(240, Y + 78, 'Cystine (the dimer)'); save('cystine', W, Y + 98, s); }
/* ---------- 10.6, 4: Asp-Phe and aspartame ---------- */
{ const W = 480, y = 146, x = 58, d = 55, Y = y + 312; let s = title('Asp-Phe and aspartame');
  s += pep(x, y, d, 0) + brace(x - 28, x + d + 21, y - 68, 'N-terminus') + brace(x + 4 * d - 13, x + 6 * d + 14, y - 68, 'C-terminus') + mol('Asp-Phe', ...peptide(x, y, d, [ASP, PHE]), 'C13H15N2O5 -1') + t(W / 2, y + 168, 'Aspartylphenylalanine (Asp-Phe, DF)');
  s += line(18, y + 194, W - 18, y + 194, 1.5, '#d6dde8');
  s += pep(x, Y, d, 0) + rect(x + 6 * d - 24, Y - 19, 104, 38, 13, '#e2f1f8', '#2f7d9c', 1.7, ' stroke-dasharray="5 4"') + t(x + 6 * d + 21, Y - 82, 'methyl ester') + line(x + 6 * d + 21, Y - 70, x + 6 * d + 21, Y - 23, 1.8, MUTED) + mol('Aspartame', ...peptide(x, Y, d, [ASP, PHE], 'OCH_3'), 'C14H18N2O5 0') + t(W / 2, Y + 168, 'Aspartame (the methyl ester of Asp-Phe)');
  save('aspartame', W, Y + 188, s); }

/* ---------- 10.5 and 10.8: what holds the fold ---------- */
function fold(name, full) {
  const W = full ? 960 : 680, y1 = 98, y2 = 358, y3 = 618, XR = W - 32, sx = full ? 170 : 0, A = 130 + sx, B = full ? 535 : 400, C = 770, H = 838; let s = title(full ? 'What holds a protein’s tertiary structure' : 'Four interactions that hold tertiary structure');
  const chainP = `M${full ? 218 : 24} ${y1}H${XR - 50}Q${XR} ${y1} ${XR} ${y1 + 50}V${y2 - 50}Q${XR} ${y2} ${XR - 50} ${y2}H82Q32 ${y2} 32 ${y2 + 50}V${y3 - 50}Q32 ${y3} 82 ${y3}H${full ? 700 : W - 24}`, rib = d => P(d, 'none', '#6f59a3', 17, ' stroke-linecap="round"') + P(d, 'none', '#d9cdf0', 12.5, ' stroke-linecap="round"');
  let bg = '';
  if (full) { // helix, then a sheet of three strands
    const hx = []; for (let u = 0; u <= 1.0001; u += .005) { const a = u * Math.PI * 10; hx.push([30 + u * 190 + 13 * (Math.cos(a) - 1), y1 - 25 * Math.sin(a)]); }
    bg += rib('M' + hx.map(q => r1(q[0]) + ' ' + r1(q[1])).join('L'));
    const st = [[y3, 1], [y3 - 72, -1], [y3 - 144, 1]], XA = 706, XB = 884;
    bg += rib(`M${XB} ${y3}H${XB + 4}Q${XB + 40} ${y3} ${XB + 40} ${y3 - 36}T${XB + 4} ${y3 - 72}H${XB}`) + rib(`M${XA} ${y3 - 72}H${XA - 4}Q${XA - 40} ${y3 - 72} ${XA - 40} ${y3 - 108}T${XA - 4} ${y3 - 144}H${XA}`);
    for (const [y, k] of st) { const a = k > 0 ? XA : XB, z = k > 0 ? XB : XA; bg += P(`M${a} ${y - 10}H${z - k * 30}V${y - 19}L${z} ${y}L${z - k * 30} ${y + 19}V${y + 10}H${a}z`, '#d9cdf0', '#6f59a3', 2.2, ' stroke-linejoin="round"'); }
    for (const y of [y3 - 36, y3 - 108]) for (const x of [752, 795, 838]) bg += dots(x, y - 19, x, y + 19);
    bg += t(124, y1 + 52, 'α-helix') + note(124, y1 + 72, 'backbone') + note(124, y1 + 90, 'hydrogen bonds') + t(795, y3 + 44, 'β-pleated sheet') + note(795, y3 + 64, 'backbone hydrogen bonds'); }
  bg = rib(chainP) + bg; const lab = (x, y, a, rows) => L(x, y, full || !a ? rows[0] : `(${a}) ${rows[0]}`, 15.5, { weight: 900 }) + rows.slice(1).map((r, i) => r[0] === '!' ? L(x, y + 20 + i * 18, r.slice(1), 15.5, { weight: 900 }) : note(x, y + 20 + i * 18, r, { anchor: 'start' })).join('');
  // salt bridge: Asp and Lys
  s += shade(A - 20, y1 + 88, A + 44, y1 + 178) + dots(A, y1 + 123, A, y1 + 146, '#1f6f8b', '7 5', 3) + mol('Asp side chain', { r: [A, y1 + 8, 'R'], b: [A, y1 + 36, 'CH_2'], c: [A, y1 + 72, 'C'], o: [A - 42, y1 + 72, 'O'], e: [A, y1 + 108, 'O^−'] }, [['r', 'b', 1], ['b', 'c', 1], ['c', 'o', 2], ['c', 'e', 1]], 'C2H2O2 -1') + mol('Lys side chain', { r: [A, y2 - 8, 'R'], b: [A, y2 - 52, '(CH_2)_4'], n: [A, y2 - 98, 'NH_3^+'] }, [['r', 'b', 1], ['b', 'n', 1]], 'C4H11N 1');
  s += lab(A + 56, y1 + 122, 'a', ['salt bridge', '(ionic bonding)', 'Asp and Lys']);
  // hydrogen bond: Ser and Asn
  s += shade(B - 18, y1 + 56, B + 18, y1 + 164) + dots(B, y1 + 119, B, y1 + 136) + mol('Ser side chain', { r: [B, y1 + 8, 'R'], b: [B, y1 + 36, 'CH_2'], o: [B, y1 + 72, 'O'], h: [B, y1 + 106, 'H'] }, [['r', 'b', 1], ['b', 'o', 1], ['o', 'h', 1]], 'CH3O 0') + mol('Asn side chain', { r: [B, y2 - 8, 'R'], b: [B, y2 - 36, 'CH_2'], c: [B, y2 - 72, 'C'], n: [B + 44, y2 - 72, 'NH_2'], o: [B, y2 - 108, 'O'] }, [['r', 'b', 1], ['b', 'c', 1], ['c', 'n', 1], ['c', 'o', 2]], 'C2H4NO 0');
  s += lab(B + 32, y1 + 116, 'b', ['hydrogen bond', 'Ser and Asn']);
  // disulfide
  const D = full ? 240 : A; s += shade(D - 18, y2 + 78, D + 18, y2 + 182) + mol('Disulfide', { r: [D, y2 + 8, 'R'], b: [D, y2 + 44, 'CH_2'], s: [D, y2 + 98, 'S'], S: [D, y2 + 162, 'S'], c: [D, y2 + 216, 'CH_2'], R: [D, y3 - 8, 'R'] }, [['r', 'b', 1], ['b', 's', 1], ['s', 'S', 1], ['S', 'c', 1], ['c', 'R', 1]], 'C2H4S2 0') + lab(D + 32, y2 + 120, 'c', ['disulfide linkage', '(covalent bond)', 'Cys and Cys']);
  // hydrophobic: Val and Phe
  const h = {}, hb = [['r', 'b', 1], ['b', 'r3', 1]]; hexa(y3 - 91, 28).forEach((p, i) => { h['r' + i] = [B + p[0], p[1], '']; hb.push(['r' + i, 'r' + (i + 1) % 6, i % 2 ? 1 : 2, [B, y3 - 91]]); });
  s += `<ellipse cx="${B}" cy="${y2 + 121}" rx="80" ry="97" fill="#e2f1f8" stroke="#9cc6d8" stroke-width="1.6"/>` + [-24, 0, 24].map(k => dots(B + k, y2 + 97, B + k, y2 + 129)).join('') + mol('Val side chain', { r: [B, y2 + 8, 'R'], b: [B, y2 + 44, 'CH'], g: [B - 34, y2 + 78, 'H_3*C'], d: [B + 34, y2 + 78, 'CH_3'] }, [['r', 'b', 1], ['b', 'g', 1], ['b', 'd', 1]], 'C3H7 0') + mol('Phe side chain', Object.assign({ r: [B, y3 - 8, 'R'], b: [B, y3 - 34, 'CH_2'] }, h), hb, 'C7H7 0');
  s += full ? lab(B + 92, y2 + 34, '', ['hydrophobic interaction', 'Val and Phe']) : lab(B + 92, y2 + 104, 'd', ['hydrophobic', '!interaction', '(dispersion forces)', 'Val and Phe']);
  // surface: Ser and water
  s += shade(B - 18, y3 + 56, B + 18, y3 + 164) + dots(B, y3 + 119, B, y3 + 136) + mol('Ser at the surface', { r: [B, y3 + 8, 'R'], b: [B, y3 + 36, 'CH_2'], o: [B, y3 + 72, 'O'], h: [B, y3 + 106, 'H'] }, [['r', 'b', 1], ['b', 'o', 1], ['o', 'h', 1]], 'CH3O 0') + mol('Water', { o: [B, y3 + 150, 'O'], h: [B - 32, y3 + 178, 'H'], H: [B + 32, y3 + 178, 'H'] }, [['o', 'h', 1], ['o', 'H', 1]], 'H2O 0') + lab(B + 42, y3 + (full ? 124 : 100), 'b', ['hydrogen bond', 'Ser and water, at', 'the outer surface']);
  if (full) { s += dots(C, y1 + 84, C, y1 + 109, '#1f6f8b', '7 5', 3) + dots(C, y1 + 151, C, y1 + 176, '#1f6f8b', '7 5', 3) + `<circle cx="${C}" cy="${y1 + 130}" r="20" fill="#e8ecf2" stroke="#7c8aa0" stroke-width="1.8"/>` + t(C + 1, y1 + 130, 'Mg^2+', 14) + mol('Asp at metal 1', { r: [C, y1 + 8, 'R'], b: [C, y1 + 36, 'CH_2'], c: [C, y1 + 72, 'COO^−'] }, [['r', 'b', 1], ['b', 'c', 1]], 'C2H2O2 -1') + mol('Asp at metal 2', { r: [C, y2 - 8, 'R'], b: [C, y2 - 36, 'CH_2'], c: [C, y2 - 72, 'COO^−'] }, [['r', 'b', 1], ['b', 'c', 1]], 'C2H2O2 -1') + lab(C + 32, y1 + 112, '', ['metal ion', '(not covered', 'in this course)']); }
  s += L(full ? 60 : 24, full ? y3 + 40 : 66, 'purple ribbon = the protein chain', 14, { color: MUTED, weight: 700 });
  save(name, W, H, bg + s);
}
fold('tertiary-interactions', false); fold('tertiary-interactions-full', true);

/* ---------- 11.3: rate graphs ---------- */
const axes = (x, y, w, h, xl, yl = 'Reaction rate') => line(x, y, x, y - h + 6, 2.8) + head(x, y - h, -90, INK, 12) + line(x, y, x + w - 6, y, 2.8) + head(x + w, y, 0, INK, 12) + t(x + w / 2, y + (xl[1] || 24), xl[0], 15) + `<g transform="translate(${x - 20} ${y - h / 2}) rotate(-90)">${t(0, 0, yl, 15)}</g>`;
const plot = (f, a, b, X, Y, n = 80) => P('M' + [...Array(n + 1)].map((_, i) => { const v = a + (b - a) * i / n; return r1(X(v)) + ' ' + r1(Y(f(v))); }).join('L'), 'none', '#a8324a', 4, ' stroke-linecap="round" stroke-linejoin="round"');
const dash = (x1, y1, x2, y2) => line(x1, y1, x2, y2, 2, BLUE).replace('/>', ' stroke-dasharray="6 5"/>');
{ const W = 600, H = 332, y = 274, h = 206; let s = title('Rate and concentration'); const xa = 46, xb = 356, w = 232;
  s += t(xa - 28, 54, '(a)', 16, { anchor: 'start', weight: 900 }) + t(xb - 28, 54, '(b)', 16, { anchor: 'start', weight: 900 }) + axes(xa, y, w, h, ['Substrate concentration']) + axes(xb, y, w, h, ['Enzyme concentration']);
  s += dash(xa + 4, y - 150, xa + w - 14, y - 150) + t(xa + 118, y - 166, 'maximum rate', 15, { color: BLUE }) + plot(v => 1 - Math.exp(-4.6 * v), 0, 1, v => xa + v * (w - 26), v => y - v * 148);
  s += note(xa + 152, y - 78, 'levels off: every') + note(xa + 152, y - 60, 'active site is full'); s += plot(v => v, 0, 1, v => xb + v * 176, v => y - v * 162) + note(xb + 158, y - 58, 'straight line: twice') + note(xb + 158, y - 40, 'the enzyme, twice the rate');
  save('rate-concentration', W, H, s); }
{ const W = 600, H = 366, y = 284, h = 214; let s = title('Rate, temperature and pH'); const xa = 46, xb = 356, w = 236, X = v => xa + v * 3.1, pk = 150;
  s += t(xa - 28, 54, '(a)', 16, { anchor: 'start', weight: 900 }) + t(xb - 28, 54, '(b)', 16, { anchor: 'start', weight: 900 }) + axes(xa, y, w, h, ['Temperature (°C)', 46]) + axes(xb, y, w, h, ['pH', 46]);
  for (const v of [10, 20, 30, 40, 50, 60, 70]) s += line(X(v), y, X(v), y + 6, 2) + t(X(v), y + 20, String(v), 14);
  s += dash(X(37), y - pk, X(37), y) + t(X(37), y - pk - 38, 'optimum') + t(X(37), y - pk - 19, 'near 37 °C');
  const g = v => v <= 37 ? Math.exp(-(((37 - v) / 17.5) ** 2)) : Math.exp(-(((v - 37) / 11.5) ** 2)); s += plot(g, 0, 62, X, v => y - v * pk) + note(X(56), y - 104, 'enzyme', { anchor: 'start' }) + note(X(56), y - 86, 'denatures', { anchor: 'start' });
  const m = xb + 108; s += dash(m, y - pk, m, y) + t(m, y - pk - 20, 'optimum pH') + plot(v => Math.exp(-((v / 32) ** 2)), -78, 78, v => m + v, v => y - v * pk) + note(xb + 34, y + 20, 'lower') + note(xb + 192, y + 20, 'higher');
  s += note(m + 48, y - 104, 'rate falls on', { anchor: 'start' }) + note(m + 48, y - 86, 'both sides', { anchor: 'start' }); save('rate-temperature-ph', W, H, s); }

/* ---------- 11.4: malonate blocks succinate ---------- */
const enz = (x, y) => P(`M${x + 138} ${y + 6}Q${x + 134} ${y - 4} ${x + 118} ${y - 2}L${x + 40} ${y}Q${x} ${y + 6} ${x} ${y + 50}V${y + 150}Q${x} ${y + 194} ${x + 40} ${y + 200}L${x + 118} ${y + 202}Q${x + 134} ${y + 204} ${x + 138} ${y + 194}Q${x + 142} ${y + 178} ${x + 122} ${y + 174}L${x + 80} ${y + 172}Q${x + 60} ${y + 170} ${x + 62} ${y + 150}L${x + 62} ${y + 122}L${x + 54} ${y + 100}L${x + 62} ${y + 78}L${x + 62} ${y + 50}Q${x + 60} ${y + 30} ${x + 80} ${y + 28}L${x + 122} ${y + 26}Q${x + 142} ${y + 22} ${x + 138} ${y + 6}z`, '#cfdff6', '#4f6fa8', 2.6);
const acidV = (n, x, y, mid, f, hl = 1) => { const at = { a: [x, y - 20 * (mid.length + 1), 'COO^−'] }, bo = []; let p = 'a'; mid.forEach((m, i) => { at['m' + i] = [x, y - 20 * (mid.length + 1) + 40 * (i + 1), m]; bo.push([p, 'm' + i, i && m === 'CH' ? 2 : 1]); p = 'm' + i; }); at.z = [x, y + 20 * (mid.length + 1), 'COO^−']; bo.push([p, 'z', 1]); return (hl ? shade(x - 15, y - 20 * mid.length + 4, x + 37, y + 20 * mid.length - 2) : '') + mol(n, at, bo, f); };
{ const W = 900, H = 640; let s = title('Malonate competes with succinate for the active site'); const SU = ['CH_2', 'CH_2'], MA = ['CH_2'];
  for (const [k, y] of [['a', 88], ['b', 368]]) { const c = y + 100; s += rect(8, y - 42, 884, 268, 16, k === 'a' ? '#f6faf7' : '#fdf6f3', '#d6dde8', 1.5) + L(20, y - 22, k === 'a' ? '(a) Succinate binds and reacts' : '(b) Malonate binds and blocks', 16, { weight: 900, color: PURPLE }) + enz(26, y) + t(96, y + 214, 'Enzyme') + t(188, c, '+', 22) + enz(350, y) + arrow(284, c, 340, c);
    if (k === 'a') { s += t(92 + 40, c, 'active', 14, { color: BLUE }) + t(132, c + 18, 'site', 14, { color: BLUE }) + acidV('Succinate', 226, c, SU, 'C4H4O4 -2') + t(240, y + 214, 'Succinate') + acidV('Succinate bound', 432, c, SU, 'C4H4O4 -2') + t(424, y + 214, 'Succinate–enzyme complex') + arrow(506, c, 604, c) + sweep([548, c], [1, 0], [0, -1], { out: '2 H' }) + acidV('Fumarate', 640, c, ['CH', 'CH'], 'C4H2O4 -2') + t(654, y + 214, 'Fumarate') + t(704, c, '+', 22) + enz(734, y) + t(804, y + 214, 'Enzyme, free again'); }
    else { s += acidV('Malonate', 226, c, MA, 'C3H2O4 -2') + t(240, y + 214, 'Malonate') + acidV('Malonate bound', 432, c, MA, 'C3H2O4 -2') + t(424, y + 214, 'Malonate–enzyme complex') + acidV('Succinate kept out', 590, c, SU, 'C4H4O4 -2') + t(604, y + 214, 'Succinate') + line(572, c, 508, c, 3.4) + line(506, c - 15, 506, c + 15, 5) + t(538, c - 32, 'cannot', 14, { color: '#8f2f27' }) + t(538, c - 16, 'get in', 14, { color: '#8f2f27' });
      s += arrow(656, c, 742, c) + line(684, c - 15, 710, c + 15, 5, '#b5493f') + line(684, c + 15, 710, c - 15, 5, '#b5493f') + t(816, c - 20, 'No product', 16, { weight: 900 }) + t(816, c + 1, 'is formed', 16, { weight: 900 }) + note(816, c + 24, 'while malonate') + note(816, c + 42, 'is bound'); } }
  s += L(18, 616, 'Shaded: the CH_2CH_2 that loses 2 H. Malonate has only one CH_2, so it cannot react.', 14, { color: MUTED, weight: 700 }); save('competitive-malonate', W, H, s); }

/* ---------- 11.6: isoleucine turns off threonine deaminase ---------- */
{ const W = 900, H = 470, y = 160; let s = title('Isoleucine turns off its own pathway');
  const aa = (n, x, y0, side, f) => { const at = { c: [x, y0, 'COO^−'], a: [x, y0 + 42, 'CH'], n: [x - 48, y0 + 42, '^+H_3*N'] }, bo = [['c', 'a', 1], ['n', 'a', 1]]; for (const [k, a] of Object.entries(side[0])) at[k] = [x + a[0], y0 + a[1], a[2]]; return mol(n, at, bo.concat(side[1]), f); };
  s += shade(78, y + 28, 168, y + 98) + aa('Threonine', 96, y - 42, [{ b: [0, 84, 'CH'], o: [44, 84, 'OH'], g: [0, 126, 'CH_3'] }, [['a', 'b', 1], ['b', 'o', 1], ['b', 'g', 1]]], 'C4H9NO3 0') + t(96, y + 118, 'Threonine', 16, { weight: 900 });
  s += shade(792, y + 28, 888, y + 140) + aa('Isoleucine', 810, y - 42, [{ b: [0, 84, 'CH'], o: [44, 84, 'CH_3'], g: [0, 126, 'CH_2'], d: [0, 168, 'CH_3'] }, [['a', 'b', 1], ['b', 'o', 1], ['b', 'g', 1], ['g', 'd', 1]]], 'C6H13NO2 0') + t(810, y + 160, 'Isoleucine', 16, { weight: 900 });
  const X = [182, 330, 432, 534, 636, 728]; for (let i = 0; i < 5; i++) { s += arrow(X[i] + (i ? 12 : 0), y - 22, X[i + 1] - (i < 4 ? 12 : 0), y - 22); if (i) s += `<circle cx="${X[i]}" cy="${y - 22}" r="7" fill="#fff" stroke="${INK}" stroke-width="2.2"/>`; }
  s += note(483, y - 62, 'circles = compounds made along the way'); const E = 254;
  s += P(`M${E - 72} ${y + 22}Q${E - 72} ${y} ${E - 50} ${y}H${E + 50}Q${E + 72} ${y} ${E + 72} ${y + 22}V${y + 76}Q${E + 72} ${y + 98} ${E + 50} ${y + 98}H${E + 26}V${y + 74}H${E - 26}V${y + 98}H${E - 50}Q${E - 72} ${y + 98} ${E - 72} ${y + 76}z`, '#cfdff6', '#4f6fa8', 2.6) + t(E, y + 18, 'E_1', 16, { weight: 900 }) + t(E, y + 38, 'threonine') + t(E, y + 57, 'deaminase');
  for (let i = 1; i < 5; i++) { const x = (X[i] + X[i + 1]) / 2; s += rect(x - 28, y, 56, 40, 15, '#cfdff6', '#4f6fa8', 2.4) + t(x, y + 20, 'E_' + (i + 1), 16, { weight: 900 }); }
  s += rect(E - 23, y + 78, 46, 26, 6, HL, HL_ST, 1.8) + t(E, y + 91, 'Ile', 15) + L(E + 40, y + 122, 'allosteric site', 15, { color: BLUE }) + line(E + 36, y + 120, E + 22, y + 108, 1.8, BLUE);
  const by = y + 252, R = '#b5493f'; s += P(`M810 ${y + 174}V${by - 16}Q810 ${by} 794 ${by}H${E + 16}Q${E} ${by} ${E} ${by - 16}V${y + 118}`, 'none', R, 4) + line(E - 24, y + 116, E + 24, y + 116, 6, R);
  const o = 31, cy = y + 186; s += P('M' + [...Array(8)].map((_, i) => r1(E + o * Math.cos((i + .5) * Math.PI / 4)) + ' ' + r1(cy + o * Math.sin((i + .5) * Math.PI / 4))).join('L') + 'z', '#a83a30', '#fff', 3) + t(E, cy, 'STOP', 15, { color: '#fff', weight: 900 });
  s += t(540, by - 40, 'Feedback inhibition', 16, { weight: 900, color: '#8f2f27' }) + t(540, by - 19, 'isoleucine inhibits threonine deaminase') + note(540, by + 24, 'When E_1 slows down, every later step slows down too.'); save('feedback-isoleucine', W, H, s); }

const dir = process.argv[2] || path.join(__dirname, '..', 'figures', 'batchGE'); fs.mkdirSync(dir, { recursive: true });
for (const [k, v] of Object.entries(OUT)) fs.writeFileSync(path.join(dir, k + '.svg'), v); console.log(Object.keys(OUT).length, 'figures');
