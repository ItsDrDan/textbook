/* Batch GI: two tall 15.4 pictures cut into strips so their labels print at a readable size (the PDF maker caps each picture at 216 pt tall).
   node tools/batchGI_draw.js [outdir] -> figures/batchGI/*.svg. Same chemistry as batchFZ/beta-oxidation.svg and batchGA/stearic-acid-rounds.svg.
   Strips are 900 px wide and 371 px tall or less; arrows run off one strip and onto the next. */
const fs = require('fs'), path = require('path');
const Z = require('./batchFZ_draw.js'), G = require('./glycolysis.js'), PF = require('./printfix.js'), ALT = require('./batchGI_alts.json');
const { label, line, dbl, head, r1, svgWrap, INK, RED, MUTED } = G.H, { t, deg, curve, sweep } = Z;
const PURPLE = '#5b4790', BLUE = '#2c5f9c', GREEN = '#1f6b4f', W = 900, S = 371, OUT = {}; Object.assign(Z.ALT, ALT);
const save = (n, H, s) => { if (H > S) throw Error(n + ' too tall'); if (!ALT[n]) throw Error('no alt ' + n); OUT[n] = PF.fixSvg(svgWrap(W, H, s, ALT[n])); };
const L = (x, y, s, f = 15, o = {}) => t(x, y, s, f, Object.assign({ anchor: 'start' }, o)), it = (x, y, s, o = {}) => t(x, y, s, 14, Object.assign({ color: MUTED, weight: 700, italic: true }, o));
const rect = (x, y, w, h, rx, fill, st, sw = 1.5) => `<rect x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" rx="${rx}" fill="${fill}" stroke="${st}" stroke-width="${sw}"/>`;
const num = (x, y, n) => `<circle cx="${x}" cy="${y}" r="13" fill="#eef2f8" stroke="#9fb0c8" stroke-width="1.6"/>` + t(x, y, String(n), 14, { weight: 900 });
const stem = (x, y1, y2) => line(x, y1, x, y2, 3.4, INK), tip = (x, y1, y2) => { const u = Math.sign(y2 - y1); return stem(x, y1, y2 - u * 6) + head(x, y2, deg(0, u), INK, 14); };
const bend = (a, c, d, b) => { const g = Math.atan2(b[1] - d[1], b[0] - d[0]); return curve(a, c, d, [b[0] - Math.cos(g) * 5, b[1] - Math.sin(g) * 5]) + head(...b, g * 180 / Math.PI, MUTED, 11); };

/* ---------- one turn of beta-oxidation: top half, bottom half ---------- */
{ const xl = 170, xr = 700;
  let s = stem(xr, 272, S + 3) + num(xr - 32, 318, 2) + it(xr - 52, 309, 'enoyl CoA', { anchor: 'end' }) + it(xr - 52, 327, 'hydratase', { anchor: 'end' }) + sweep([xr, 330], [0, 1], [1, 0], { in: 'H_2O' });
  s += tip(xl, S + 3, 272) + num(xl - 32, 318, 4) + it(xl - 52, 318, 'thiolase', { anchor: 'end' });
  Z.fig('beta-turn-1', W, S, 'One turn of β-oxidation', { a: { m: 'bcoa', x: xl, y: 150, hl: [0] }, b: { m: 'enoyl', x: xr, y: 150, hl: [1, 2] } }, [{ a: 'a', b: 'b', y: 150, n: 1, enz: 'acyl CoA dehydrogenase', at: [0, 28], sw: [Z.sw('FAD', 'FADH_2', 'u', { d: 32 })] }], { extra: s });
  s = tip(xr, -3, 112) + stem(xl, 112, -3) + sweep([xl, 66], [0, -1], [-1, 0], { in: 'CoA–SH' }) + bend([xl, 52], [xl + 30, 28], [xl + 110, 50], [xl + 192, 56]);
  Z.fig('beta-turn-2', W, S, '', { d: { m: 'keto', x: xl, y: 212, hl: [2] }, c: { m: 'hyd', x: xr, y: 212, hl: [1, 2] }, e: { m: 'acoa', x: 408, y: 62, hl: [0], name: 'Acetyl CoA (2 C)' } }, [{ a: 'c', b: 'd', y: 232, n: 3, enz: 'β-hydroxyacyl CoA dehydrogenase', at: [0, 28], sw: [Z.sw('NAD^+', 'NADH', 'u')] }], { extra: s, key: 'R = the rest of the carbon chain. After step 4 the chain is 2 carbons shorter and goes around again.' });
  for (const k of ['beta-turn-1', 'beta-turn-2']) OUT[k] = Z.out[k]; }

/* ---------- stearic acid, 18 carbons to 9 acetyl CoA: rounds 1-3, 4-7, 8 ---------- */
{ const row = 80, x0 = 96, dx = 25, dy = 6.5, HL = '#fff0a8', HL_ST = '#e8c64a'; let carbons = 0;
  const xy = (i, y) => [x0 + i * dx, y + (i % 2 ? -dy : dy)];
  const chainZ = (n, y, coa) => { let q = '', e = xy(n - 1, y); if (coa) { const a = xy(n - 2, y); q += rect(a[0] - 13, y - 41, e[0] - a[0] + 100, 58, 13, HL, HL_ST); }
    for (let i = 1; i < n; i++) q += line(...xy(i - 1, y), ...xy(i, y), 2.5); return q + dbl(e[0], e[1] - 2, e[0], e[1] - 17, 2.8) + label(e[0], e[1] - 26, 'O', 15, { anchor: 'middle', color: RED }).svg + line(...e, e[0] + 18, e[1] + 6, 2.4) + label(e[0] + 22, e[1] + 9, coa ? 'S–CoA' : 'O^−', 15).svg; };
  const ac = (x, y, n) => rect(x - 80, y - 16, 160, 32, 10, '#f1eafb', '#8f7cc4') + t(x, y, 'acetyl CoA ' + n, 15, { color: '#4a3a73', weight: 900 });
  const round = (k, y, off) => { const v = k === 8 ? 34 : 28, n = 20 - 2 * k, e = xy(n - 1, y); carbons += 2; return chainZ(n, y, true) + t(46, y, n + ' C', 16, { weight: 900 }) + (off ? stem(46, y + 16, S + 3) : tip(46, y + 16, y + row - 16)) + num(20, y + v, k) + bend([48, y + 20], [54, y + v], [62, y + v], [80, y + v]) + L(86, y + v, 'FADH_2', 15, { color: GREEN }) + L(141, y + v, '+', 15) + L(156, y + v, 'NADH', 15, { color: BLUE }) + bend([e[0] + 90, y - 10], [e[0] + 110, y - 10], [690, y - 10], [716, y - 10]) + ac(800, y - 10, k); };
  let s = t(18, 24, 'Stearic acid (18 C) becomes 9 acetyl CoA', 19, { anchor: 'start', weight: 900, color: PURPLE }) + chainZ(18, 76, false) + t(46, 76, '18 C', 16, { weight: 900 }) + L(x0 + 17 * dx + 62, 68, 'stearic acid', 15) + it(x0 + 17 * dx + 62, 87, '(as its ion, stearate)', { anchor: 'start' }) + tip(46, 92, 140) + it(66, 112, 'activation (once): adds CoA; costs the energy of 2 ATP', { anchor: 'start' });
  save('stearic-1', 360, s + round(1, 156) + round(2, 236) + round(3, 316, 1));
  save('stearic-2', 332, tip(46, -3, 32) + [4, 5, 6, 7].map((k, i) => round(k, 48 + i * row, i === 3)).join(''));
  s = tip(46, -3, 32) + round(8, 48) + ac(110, 128, 9) + it(204, 128, 'the last 2 carbons are already acetyl CoA', { anchor: 'start' }); if (carbons + 2 !== 18) throw Error('carbon count');
  save('stearic-3', 244, s + rect(18, 158, 864, 78, 14, '#f6f8fc', '#d6dde8') + L(34, 182, 'Each round uses FAD, H_2O, NAD^+ and CoA–SH, and cuts off the shaded two carbons.', 15) + L(34, 212, '8 rounds make 9 acetyl CoA, 8 FADH_2 and 8 NADH.', 16, { weight: 900, color: PURPLE })); }

const dir = process.argv[2] || path.join(__dirname, '..', 'figures', 'batchGI'); fs.mkdirSync(dir, { recursive: true });
for (const [k, v] of Object.entries(OUT)) fs.writeFileSync(path.join(dir, k + '.svg'), v); console.log(Object.keys(OUT).length, 'pictures');
