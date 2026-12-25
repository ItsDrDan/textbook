/* Coenzymes and side products ride on curved arrows (sw), as in tools/glycolysis.js; membranes are lipid bilayers. Alt text: batchFZ_alts.json.
   Batch FZ: whole cycles and pathways drawn with real structures; the group that just changed is shaded.
   node tools/batchFZ_draw.js [outdir]  -> figures/batchFZ/*.svg and alts.json. Same style as tools/glycolysis.js. */
const fs = require('fs'), path = require('path');
const G = require('./glycolysis.js'), PF = require('./printfix.js');
const { label, line, dbl, head, chain, pyranose, furanose, textW, firstW, hlRect, r1, sideColor, svgWrap, INK, RED, MUTED } = G.H;
const PURPLE = '#5b4790', NAVY = '#3b4a63', X = G.X_SET.MOL, U = G.UREA_SET.MOL;
const CR = on => ({ lab: 'COO^−', on }), CH2 = on => ({ lab: 'CH_2', on }), CH3 = on => ({ lab: 'CH_3', on });
const C = (l, r, on, dn) => ({ c: 'C', l, r, on, dn }), KET = on => ({ c: 'C', rd: 'O', on }), ACY = (s, on) => ({ c: 'C', top: 'O', r: s, on });
const N3 = '^+H_3N', has = (h, k) => h.includes(k);
/* galactose ring: same as pyranose, with the C4 OH up */
function ring({ c6 = 'CH_2OH', c1 = 'OH', gal = false, hl = [] }) {
  const m = pyranose({ c6, c1, hl }); if (!gal) return m;
  const ox = 20, oy = 46, x = ox + 2, y = oy + 24, fs_ = 15, old = line(x, y + 2, x, y + 26), L = label(x - firstW('OH', fs_) / 2, y + 36, 'OH', fs_).svg;
  if (!m.svg.includes(old) || !m.svg.includes(L)) throw Error('ring');
  let s = m.svg.replace(old, line(x, y - 2, x, y - 26)); const i = s.lastIndexOf(L), N = label(x + firstW('OH', fs_) / 2, y - 36, 'HO', fs_, { anchor: 'end' });
  s = s.slice(0, i) + N.svg + s.slice(i + L.length); if (hl.includes('c4')) s = s.replace(hlRect(L ? x - firstW('OH', fs_) / 2 - 5 : 0, y + 24, textW('OH', fs_) + 10, 24), '');
  if (hl.includes('c4')) s = hlRect(N.x0 - 5, y - 48, N.w + 10, 24) + s;
  return { svg: s, w: m.w, h: m.h };
}
function ester3() { // triacylglycerol: three ester groups on a glycerol backbone
  let o = '', bg = ''; ['CH_2', 'CH', 'CH_2'].forEach((t, i) => { const y = 48 + i * 66, x = 30; if (i) o += line(x, y - 55, x, y - 11);
    bg += hlRect(x + 34, y - 14, 86, 28); o += label(x - firstW(t, 16) / 2, y, t, 16).svg + line(x + (t === 'CH' ? 19 : 27), y, x + 40, y) + label(x + 50, y, 'O', 16, { anchor: 'middle', color: RED }).svg + line(x + 60, y, x + 84, y) + label(x + 94, y, 'C', 16, { anchor: 'middle' }).svg + dbl(x + 94, y - 11, x + 94, y - 28) + label(x + 94, y - 38, 'O', 16, { anchor: 'middle', color: RED }).svg + line(x + 104, y, x + 128, y) + label(x + 133, y, 'R', 16).svg; });
  return { svg: bg + o, w: 182, h: 200 };
}
function benz(oh, on) { // phenylalanine / tyrosine
  const m = chain([CR(), C(N3, 'H'), CH2()]); let o = m.svg; const x = 70, y0 = 18 + 92 + 11, cy = y0 + 20 + 30, P = [...Array(6)].map((_, i) => [x + 30 * Math.sin(i * Math.PI / 3), cy - 30 * Math.cos(i * Math.PI / 3)]);
  o += line(x, y0, x, cy - 30); P.forEach((p, i) => { const q = P[(i + 1) % 6]; o += line(...p, ...q); if (i % 2 === 0) { const f = .78, a = [x + (p[0] - x) * f, cy + (p[1] - cy) * f], b = [x + (q[0] - x) * f, cy + (q[1] - cy) * f], t = .12; o += line(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, b[0] - (b[0] - a[0]) * t, b[1] - (b[1] - a[1]) * t); } });
  if (oh) { o = hlRect(x - 11, cy + 47, 34, 26) + o + line(x, cy + 30, x, cy + 48) + label(x - firstW('OH', 16) / 2, cy + 60, 'OH', 16).svg; }
  return { svg: o, w: 175, h: cy + (oh ? 78 : 40) };
}
const M = Object.assign({}, X, {
  cp: U.cp, ornR: U.orn, citR: U.cit, asuc: U.asuc, argR: U.arg, ureaR: U.urea,
  gal: { name: 'Galactose', draw: h => ring({ gal: true, hl: h }) }, gal1p: { name: 'Galactose 1-phosphate', draw: h => ring({ gal: true, c1: 'OⓅ', hl: h }) },
  udpg: { name: 'UDP-glucose', draw: h => ring({ c1: 'O–UDP', hl: h }) }, udpgal: { name: 'UDP-galactose', draw: h => ring({ gal: true, c1: 'O–UDP', hl: h }) },
  glgn: { name: 'Glycogen (one unit longer)', draw: h => ring({ c1: 'O–glycogen', hl: h }) },
  fru: { name: 'Fructose', draw: h => chain([{ lab: 'CH_2OH' }, KET(), C('HO', 'H'), C('H', 'OH'), C('H', 'OH'), { lab: 'CH_2OH' }]) },
  f1p: { name: 'Fructose 1-phosphate', draw: h => chain([{ lab: 'CH_2OⓅ', on: has(h, 0) }, KET(), C('HO', 'H'), C('H', 'OH'), C('H', 'OH'), { lab: 'CH_2OH' }]) },
  glyald: { name: 'Glyceraldehyde', draw: h => chain([ACY('H', has(h, 0)), C('H', 'OH'), { lab: 'CH_2OH' }]) },
  pgn: { name: '6-Phosphogluconate (6 C)', draw: h => chain([CR(has(h, 0)), C('H', 'OH'), C('HO', 'H'), C('H', 'OH'), C('H', 'OH'), { lab: 'CH_2OⓅ' }]) },
  ru5: { name: 'Ribulose 5-phosphate (5 C)', draw: h => chain([{ lab: 'CH_2OH' }, KET(has(h, 1)), C('H', 'OH'), C('H', 'OH'), { lab: 'CH_2OⓅ' }]) },
  r5: { name: 'Ribose 5-phosphate (5 C)', draw: h => chain([ACY('H', has(h, 0)), C('H', 'OH', has(h, 1)), C('H', 'OH'), C('H', 'OH'), { lab: 'CH_2OⓅ' }]) },
  hmg: { name: 'HMG-CoA', draw: h => chain([ACY('S–CoA'), CH2(), C('HO', 'CH_3', has(h, 2)), CH2(has(h, 3)), CR(has(h, 4))]) },
  tag: { name: 'Triacylglycerol (fat)', draw: ester3 }, ffa: { name: '3 Fatty acids', draw: h => chain([{ c: 'C', top: 'O', l: 'R', r: 'O^−', on: has(h, 0) }]) },
  glyc3: { name: 'Glycerol', draw: h => chain([{ lab: 'CH_2OH', on: true }, C('HO', 'H', true), { lab: 'CH_2OH', on: true }]) },
  asp: U.asp, phe: { name: 'Phenylalanine', draw: () => benz(0) }, tyr: { name: 'Tyrosine', draw: () => benz(1) },
  sacp: { name: 'Acetyl ACP', draw: h => chain([ACY('S–ACP'), CH3()]) }, macp: { name: 'Malonyl ACP', draw: h => chain([ACY('S–ACP'), CH2(), CR(has(h, 2))]) },
  bhb: { name: 'β-Hydroxybutyrate', draw: h => chain([CR(), CH2(), C('H', 'OH', has(h, 2)), CH3()]) }, hbacp: { name: 'β-Hydroxybutyryl ACP', draw: h => chain([ACY('S–ACP'), CH2(), C('H', 'OH', has(h, 2)), CH3()]) },
  akg3: { name: 'α-Ketoglutarate', draw: h => chain([CR(), CH2(), CH2(has(h, 2)), KET(has(h, 3)), CR()]) },
  bcoa: { name: 'Fatty acyl CoA', draw: h => chain([ACY('S–CoA', has(h, 0)), CH2(), CH2(), { lab: 'R' }]) }
});
const out = {}, ALT = require('./batchFZ_alts.json');
const t = (x, y, s, fs_ = 15, o = {}) => label(x, y, s, fs_, Object.assign({ anchor: 'middle', color: NAVY, weight: 800 }, o)).svg;
const deg = (x, y) => Math.atan2(y, x) * 180 / Math.PI, F = (...a) => a.map(r1).join(' ');
const curve = (a, c, d, b, o = '') => `<path d="M${F(...a)} C ${F(...c)}, ${F(...d)}, ${F(...b)}" fill="none" stroke="${MUTED}" stroke-width="2.4"${o}/>`;
/* one curved side arrow. P point on the main arrow, u its direction, n the side it sits on. q.in/q.out labels, or q.from/q.to points (a drawn molecule) */
function sweep(P, u, n, q) {
  const h = q.h || 30, vert = Math.abs(n[0]) > .5, d = q.d || (vert ? 22 : 27), at = (a, b) => [P[0] + u[0] * a + n[0] * b, P[1] + u[1] * a + n[1] * b]; let s = '';
  const lab = (p, v) => vert ? label(p[0] + n[0] * 7, p[1] + n[1] * 7, v, 15.5, { anchor: n[0] > 0 ? 'start' : 'end', color: sideColor(v), weight: 800 }).svg : label(p[0], p[1] + n[1] * 12, v, 15.5, { anchor: 'middle', color: sideColor(v), weight: 800 }).svg;
  const A = q.from || at(-d, h), B = q.to || at(d, h), I = q.in || q.from, O = q.out || q.to;
  if (I && O && !q.from && !q.to) s += curve(A, at(-d * .75, 3), at(-d * .3, 0), P) + curve(P, at(d * .3, 0), at(d * .75, 3), at(d, h - 6)) + head(...B, deg(...n), MUTED, 10);
  else {
    if (I) { const k = q.from ? Math.abs((A[0] - P[0]) * n[0] + (A[1] - P[1]) * n[1]) : h, e = at(-4, 5), c = q.from ? [A[0] - n[0] * k * .55, A[1] - n[1] * k * .55] : at(-d * .8, h * .35); s += curve(A, c, at(-Math.max(d * .7, 18), 10), e) + head(...at(0, 2), deg(u[0] * .8 - n[0] * .5, u[1] * .8 - n[1] * .5), MUTED, 10); }
    if (O) { const k = q.to ? Math.abs((B[0] - P[0]) * n[0] + (B[1] - P[1]) * n[1]) : h, c = q.to ? [B[0] - n[0] * k * .55, B[1] - n[1] * k * .55] : at(d * .8, h * .3); s += curve(P, at(d * .55, 1), c, [B[0] - n[0] * 5, B[1] - n[1] * 5]) + head(...B, deg(...n), MUTED, 10); }
  }
  if (q.in) s += lab(A, q.in); if (q.out) s += lab(B, q.out); return s;
}
/* lipid bilayer, running down the page; gaps = y positions of carrier proteins */
function bilayer(cx, y0, y1, gaps = []) {
  let tails = '', heads = ''; const w = 27; let s = `<rect x="${cx - w}" y="${y0}" width="${2 * w}" height="${y1 - y0}" fill="#fdf3dc"/>`;
  for (let y = y0 + 6; y <= y1 - 5; y += 12.2) { if (gaps.some(g => Math.abs(g - y) < 33)) continue;
    for (const k of [-1, 1]) { const x = cx + k * w; for (const e of [-2.6, 2.6]) tails += `M${F(x - k * 5, y + e)}q${F(-k * 5, 2.4)} ${F(-k * 9, 0)}t${F(-k * 9, 0)}`; heads += `<circle cx="${r1(x)}" cy="${r1(y)}" r="5.4" fill="#f0a94a" stroke="#a9691a" stroke-width="1.2"/>`; } }
  s += `<path d="${tails}" fill="none" stroke="#b98d4a" stroke-width="1.5"/>` + heads;
  for (const g of gaps) for (const k of [-1, 1]) s += `<path d="M${F(cx - 36, g + k * 9)}Q${F(cx, g + k * 15)} ${F(cx + 36, g + k * 9)}Q${F(cx + 45, g + k * 24)} ${F(cx + 30, g + k * 35)}Q${F(cx, g + k * 29)} ${F(cx - 30, g + k * 35)}Q${F(cx - 45, g + k * 24)} ${F(cx - 36, g + k * 9)}z" fill="#b4c8ee" stroke="#4f6fa8" stroke-width="1.8"/>`;
  return s;
}
/* blood vessel running down the page, with a wall of flat cells and red blood cells in the plasma; quiet = y bands kept clear for arrows */
function vessel(x, y, w, h, quiet = []) {
  let s = `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#fde9e4"/>`;
  for (const k of [0, 1]) { const X = k ? x + w - 13 : x; s += `<rect x="${X}" y="${y}" width="13" height="${h}" fill="#eba79f"/>`; for (let q = y; q < y + h - 5; q += 66) { const e = Math.min(66, y + h - q); s += `<rect x="${X + 1}" y="${r1(q + 1)}" width="11" height="${r1(e - 2)}" rx="5.5" fill="#f6c9c2" stroke="#c9766c" stroke-width="1.2"/>`; if (e > 50) s += `<ellipse cx="${X + 6.5}" cy="${r1(q + 33)}" rx="3" ry="8" fill="#a8574f"/>`; } }
  const cells = [[.30, 20], [.68, -25], [.45, 60], [.74, 10], [.27, -40], [.56, 30], [.33, 0], [.70, 50], [.48, -15], [.26, 35], [.72, -50], [.44, 15]]; let i = 0;
  for (let q = y + 30; q < y + h - 24; q += 37, i++) { if (quiet.some(b => q > b[0] && q < b[1])) continue; const [f, a] = cells[i % cells.length], cx = r1(x + w * f), side = i % 4 === 2;
    s += `<g transform="translate(${cx} ${q}) rotate(${a})">` + (side ? '<path d="M-18 0C-18 -10 -9 -9 0 -5C9 -9 18 -10 18 0C18 10 9 9 0 5C-9 9 -18 10 -18 0z" fill="#d2453f" stroke="#9c2b27" stroke-width="1.5"/>' : '<ellipse rx="18" ry="15" fill="#d2453f" stroke="#9c2b27" stroke-width="1.5"/><ellipse rx="8.5" ry="6.5" fill="#ea8a82"/>') + '</g>'; }
  return s;
}
/* nodes: id: {m, hl, x, y, s, name}; edges: {a, b, n, enz: 'x|y', at: [dx, dy] of the enzyme name from the middle, sw: [{in, out, side: u|d|l|r, at, d, h}]} */
function fig(name, W, H, title, nodes, edges, o = {}) {
  const alt = ALT[name], S = o.s || .86; let bg = (o.regions || []).map(r => `<rect x="${r[0]}" y="${r[1]}" width="${r[2]}" height="${r[3]}" rx="16" fill="${r[4]}" stroke="#d6dde8" stroke-width="1.5"/>` + label(r[0] + 14, r[1] + 19, r[5], 15, { color: MUTED, weight: 900 }).svg).join('') + (o.back || ''), mo = '', ar = '', cu = '', tx = ''; const B = {};
  for (const [id, n] of Object.entries(nodes)) {
    const s = n.s || S, m = M[n.m].draw(n.hl || []), nm = n.name === undefined ? M[n.m].name : n.name, L = nm ? nm.split('|') : [];
    const xs = [...m.svg.matchAll(/<(?:rect x|text x|line x1|circle cx)="([-\d.]+)"/g)].map(q => +q[1]), x0 = Math.min(...xs), x1 = Math.max(...xs), w = Math.max((x1 - x0 + 34) * s, 60), h = m.h * s, cxm = (x0 + x1 + 22) / 2;
    mo += `<g transform="translate(${r1(n.x - cxm * s)} ${r1(n.y - h / 2)}) scale(${s})">${m.svg}</g>`; L.forEach((q, i) => mo += t(n.x, n.y + h / 2 + 8 + i * 18, q, 15.5, { weight: 900 }));
    B[id] = { x: n.x, y: n.y + L.length * 9, hw: Math.max(w, ...L.map(q => textW(q, 15.5))) / 2 + 8, hh: (h + L.length * 18) / 2 + 6 };
  }
  for (const e of edges) {
    const p = typeof e.a === 'string' ? B[e.a] : { x: e.a[0], y: e.a[1], hw: 0, hh: 0 }, q = typeof e.b === 'string' ? B[e.b] : { x: e.b[0], y: e.b[1], hw: 0, hh: 0 }; let ax = p.x, ay = p.y, bx = q.x, by = q.y;
    if (e.y !== undefined) ay = by = e.y; if (e.x !== undefined) ax = bx = e.x;
    const dx = bx - ax, dy = by - ay, L = Math.hypot(dx, dy) || 1, ux = dx / L, uy = dy / L, cut = (b, X0, Y0, ux, uy) => { if (!b.hw) return 0; const a = Math.abs(ux) > 1e-6 ? (b.hw + (ux > 0 ? b.x - X0 : X0 - b.x)) / Math.abs(ux) : 1e9, c = Math.abs(uy) > 1e-6 ? (b.hh + (uy > 0 ? b.y - Y0 : Y0 - b.y)) / Math.abs(uy) : 1e9; return Math.min(a, c); };
    const c0 = cut(p, ax, ay, ux, uy), c1 = cut(q, bx, by, -ux, -uy), sx = ax + ux * c0, sy = ay + uy * c0, ex = bx - ux * c1, ey = by - uy * c1, len = (ex - sx) * ux + (ey - sy) * uy;
    const need = Math.max(24, ...(e.sw || []).map(q => q.in && q.out ? (q.d || 24) * 2 + 24 : 40)); if (len < need) console.log('SHORT ARROW', name, e.a, e.b, Math.round(len), 'needs', need);
    ar += line(sx + (e.both ? ux * 6 : 0), sy + (e.both ? uy * 6 : 0), ex - ux * 6, ey - uy * 6, 3.4, INK).replace('/>', e.dash ? ' stroke-dasharray="7 6"/>' : '/>') + head(ex, ey, deg(ux, uy), INK, 14); if (e.both) ar += head(sx, sy, deg(-ux, -uy), INK, 14);
    const mx = (sx + ex) / 2, my = (sy + ey) / 2;
    for (const w of e.sw || []) { let n = [-uy, ux]; const v = { u: [0, -1], d: [0, 1], l: [-1, 0], r: [1, 0] }[w.side]; if (n[0] * v[0] + n[1] * v[1] < 0) n = [uy, -ux]; cu += sweep([mx + ux * (w.at || 0), my + uy * (w.at || 0)], [ux, uy], n, w); }
    if (e.enz) { const R = e.enz.split('|'), [ox, oy] = e.at || [0, 0], an = ox > 0 && !e.mid ? 'start' : ox < 0 && !e.mid ? 'end' : 'middle', X = mx + ox, Y = my + oy, pad = e.n ? 30 : 0, w0 = textW(R[0], 14);
      R.forEach((s, i) => tx += label(X + (an === 'start' ? pad : an === 'end' ? -pad : pad / 2), Y + (i - (R.length - 1) / 2) * 18, s, 14, { anchor: an, color: MUTED, weight: 700, italic: true }).svg);
      if (e.n) { const cx = an === 'start' ? X + 13 : an === 'end' ? X - 13 : X - Math.max(...R.map(s => textW(s, 14))) / 2 - 5; tx += `<circle cx="${r1(cx)}" cy="${r1(Y)}" r="13" fill="#eef2f8" stroke="#9fb0c8" stroke-width="1.6"/>` + t(cx, Y, String(e.n), 14, { weight: 900 }); } }
  }
  let b = t(18, 26, title, 19, { anchor: 'start', weight: 900, color: PURPLE }) + (o.extra || ''), ky = H - 14; if (o.key) { b += label(18, ky, o.key, 14, { color: MUTED, weight: 700 }).svg; ky -= 21; }
  const body = bg + cu + ar + mo + tx + b, P = />P<\/text>/.test(body) ? label(18, ky, 'Ⓟ = phosphate group (–PO_3^2−)', 14, { color: MUTED, weight: 700 }).svg : '';
  out[name] = PF.fixSvg(svgWrap(W, H, body + P, alt));
}
const N1 = 'NAD^+', N2 = 'NADH', Q1 = 'NADP^+', Q2 = 'NADPH', sw = (i, o, side, x) => Object.assign({ in: i, out: o, side }, x);

fig('citric-acid-cycle', 900, 1190, 'The citric acid cycle (one turn, per acetyl CoA)', { ac: { m: 'acoa2', x: 262, y: 105, name: '' }, oaa: { m: 'oaa', hl: [1], x: 125, y: 300 }, cit: { m: 'cit', hl: [1, 2], x: 450, y: 300 }, icit: { m: 'icit', hl: [2, 3], x: 770, y: 300 }, akg: { m: 'akg3', hl: [2, 3], x: 770, y: 660 }, scoa: { m: 'scoa', hl: [4], x: 770, y: 1020 }, suc: { m: 'suc', hl: [3], x: 450, y: 1020 }, fum: { m: 'fum', hl: [1, 2], x: 125, y: 1020 }, mal: { m: 'mal', hl: [1, 2], x: 125, y: 660 } }, [
  { a: 'oaa', b: 'cit', y: 305, n: 1, enz: 'citrate synthase', at: [0, 74], sw: [{ from: [262, 160], side: 'u' }, sw('H_2O', 'CoA–SH', 'd', { d: 34 })] }, { a: [532, 305], b: 'icit', y: 305, n: 2, enz: 'aconitase', at: [0, 28] },
  { a: 'icit', b: 'akg', x: 770, n: 3, enz: 'isocitrate|dehydrogenase', at: [-18, 0], sw: [sw(N1, N2, 'r', { at: -24 }), { out: 'CO_2', side: 'r', at: 22 }] },
  { a: 'akg', b: 'scoa', x: 770, n: 4, enz: 'α-ketoglutarate|dehydrogenase', at: [-104, 0], sw: [sw(N1, N2, 'r'), sw('CoA–SH', 'CO_2', 'l')] },
  { a: 'scoa', b: 'suc', y: 1025, n: 5, enz: 'succinyl CoA|synthetase', at: [0, 80], sw: [sw('GDP + Ⓟ_i', 'GTP', 'u', { d: 38 }), { out: 'CoA–SH', side: 'd' }] },
  { a: 'suc', b: 'fum', y: 1025, n: 6, enz: 'succinate|dehydrogenase', at: [0, 34], sw: [sw('FAD', 'FADH_2', 'u', { d: 30 })] },
  { a: 'fum', b: 'mal', x: 125, n: 7, enz: 'fumarase', at: [18, 0], sw: [{ in: 'H_2O', side: 'l' }] }, { a: 'mal', b: 'oaa', x: 125, n: 8, enz: 'malate|dehydrogenase', at: [18, 0], sw: [sw(N1, N2, 'l')] }],
  { extra: t(330, 92, 'Acetyl CoA (2 C)', 15.5, { anchor: 'start', weight: 900 }) + t(450, 600, 'Citric acid cycle', 19, { weight: 900, color: PURPLE }) + t(450, 640, 'One turn makes', 15, { color: MUTED }) + t(450, 664, '3 NADH + 1 FADH_2', 15.5) + t(450, 688, '+ 1 GTP + 2 CO_2', 15.5) });

fig('beta-oxidation', 860, 760, 'One turn of β-oxidation', { a: { m: 'bcoa', x: 160, y: 180, hl: [0] }, b: { m: 'enoyl', x: 660, y: 180, hl: [1, 2] }, c: { m: 'hyd', x: 660, y: 580, hl: [1, 2] }, d: { m: 'keto', x: 160, y: 580, hl: [2] }, e: { m: 'acoa', x: 395, y: 375, hl: [0], name: 'Acetyl CoA (2 C)' } }, [
  { a: 'a', b: 'b', y: 180, n: 1, enz: 'acyl CoA dehydrogenase', at: [0, 28], sw: [sw('FAD', 'FADH_2', 'u', { d: 32 })] }, { a: 'b', b: 'c', x: 660, n: 2, enz: 'enoyl CoA|hydratase', at: [-18, 0], sw: [{ in: 'H_2O', side: 'r' }] },
  { a: 'c', b: 'd', y: 580, n: 3, enz: 'β-hydroxyacyl CoA dehydrogenase', at: [0, 28], sw: [sw(N1, N2, 'u')] }, { a: 'd', b: 'a', x: 160, n: 4, enz: 'thiolase', at: [-16, -42], sw: [{ in: 'CoA–SH', side: 'l', at: -22 }, { to: [322, 375], side: 'r', at: -34 }] }],
  { key: 'R = the rest of the carbon chain. After step 4 the chain is 2 carbons shorter and goes around again.' });

fig('fatty-acid-synthesis', 900, 790, 'Fatty acid synthesis: one turn', { s: { m: 'sacp', x: 120, y: 170 }, m: { m: 'macp', x: 330, y: 190 }, a: { m: 'aacp', x: 735, y: 200, hl: [2], name: 'Acetoacetyl ACP (4 C)' }, b: { m: 'hbacp', x: 735, y: 600, hl: [2] }, c: { m: 'cacp', x: 435, y: 600, hl: [1, 2] }, d: { m: 'bacp', x: 130, y: 600, hl: [1, 2], name: 'Butyryl ACP (4 C)' } }, [
  { a: 'm', b: 'a', y: 190, n: 1, enz: 'condensation', at: [0, 72], sw: [{ out: 'CO_2', side: 'u' }, { out: 'ACP–SH', side: 'd' }] }, { a: 'a', b: 'b', x: 735, n: 2, enz: 'reduction', at: [-18, 0], sw: [sw(Q2, Q1, 'r')] }, { a: 'b', b: 'c', y: 600, n: 3, enz: 'dehydration', at: [0, 28], sw: [{ out: 'H_2O', side: 'u' }] }, { a: 'c', b: 'd', y: 600, n: 4, enz: 'reduction', at: [0, 28], sw: [sw(Q2, Q1, 'u', { d: 32 })] },
  { a: 'd', b: 's', dash: 1, enz: 'takes the place of acetyl ACP|in the next turn: 2 more|carbons every turn', at: [20, 0], x: 125 }], { extra: t(222, 175, '+', 26), key: 'ACP = acyl carrier protein. Compare β-oxidation: the same four kinds of change, in the opposite order.' });

fig('urea-cycle', 900, 1100, 'The urea cycle', { o: { m: 'ornR', x: 140, y: 810, hl: [0] }, cp: { m: 'cp', x: 360, y: 640, hl: [2] }, ci: { m: 'citR', x: 140, y: 340, hl: [1, 2] }, as: { m: 'asp', x: 330, y: 140, hl: [1] }, su: { m: 'asuc', x: 710, y: 340, hl: [2, 3, 4] }, ar: { m: 'argR', x: 710, y: 810, hl: [0, 1] }, fu: { m: 'fum', x: 540, y: 630, hl: [1, 2] }, ur: { m: 'ureaR', x: 330, y: 970, hl: [0, 1, 2] } }, [
  { a: 'o', b: 'ci', x: 140, n: 1, enz: 'ornithine|transcarbamoylase', at: [18, -70], sw: [{ from: [285, 650], side: 'r', at: -30 }, { out: 'Ⓟ_i', side: 'l', at: -10 }] }, { a: 'ci', b: 'su', y: 350, n: 2, enz: 'argininosuccinate synthetase', at: [0, 70], sw: [{ from: [330, 245], side: 'u', at: -30 }, sw('ATP', 'AMP + PP_i', 'd', { d: 40, at: 20 })] },
  { a: 'su', b: 'ar', x: 710, n: 3, enz: 'argininosuccinate|lyase', at: [18, 0], sw: [{ to: [600, 625], side: 'l', at: -10 }] }, { a: 'ar', b: 'o', y: 810, n: 4, enz: 'arginase', at: [0, -26], sw: [{ in: 'H_2O', side: 'u', at: -70 }, { to: [330, 895], side: 'd', at: 60 }] }], { key: 'R = –CH_2CH_2CH_2–CH(NH_3^+)–COO^− (the rest of the amino acid)' });

fig('malate-aspartate-shuttle', 900, 680, 'The malate–aspartate shuttle', { o1: { m: 'oaa', x: 133, y: 200, hl: [1] }, m1: { m: 'mal', x: 342, y: 200, hl: [1] }, m2: { m: 'mal', x: 558, y: 200, hl: [1] }, o2: { m: 'oaa', x: 767, y: 200, hl: [1] }, a2: { m: 'asp', x: 767, y: 530, hl: [1] }, a1: { m: 'asp', x: 133, y: 530, hl: [1] } }, [
  { a: 'o1', b: 'm1', y: 200, sw: [sw(N2, N1, 'u', { d: 25 })] }, { a: 'm1', b: 'm2', y: 200 }, { a: 'm2', b: 'o2', y: 200, sw: [sw(N1, N2, 'u', { d: 25 })] }, { a: 'o2', b: 'a2', x: 767, enz: 'transaminase', at: [16, 0], sw: [sw('glutamate', 'α-ketoglutarate', 'l')] }, { a: 'a2', b: 'a1', y: 540 }, { a: 'a1', b: 'o1', x: 133, enz: 'transaminase', at: [-16, 0], sw: [sw('α-ketoglutarate', 'glutamate', 'r')] }],
  { s: .8, regions: [[10, 48, 407, 590, '#fff9ec', 'Cytosol'], [483, 48, 407, 590, '#eef8f3', 'Matrix (inside the mitochondrion)']], back: bilayer(450, 48, 638, [200, 540]), extra: t(450, 370, '', 14) + t(450, 660, 'inner mitochondrial membrane (blue: carrier proteins)', 14, { color: MUTED }) });

for (const [nm, ti, mid, nmMid, E1, S1, E2, S2] of [['cori-cycle', 'The Cori cycle', 'lac', '2 Lactate', ['lactate|dehydrogenase', 18], [sw('2 NADH', '2 NAD^+', 'l')], ['lactate|dehydrogenase', -18], [sw('2 NAD^+', '2 NADH', 'r')]],
  ['glucose-alanine-cycle', 'The glucose–alanine cycle', 'ala', '2 Alanine', ['transaminase', -18], [sw('2 glutamate', '2 α-ketoglutarate', 'r')], ['transaminase', 18], [sw('2 α-ketoglutarate', '2 glutamate', 'l')]]])
  fig(nm, 900, 900, ti, { g1: { m: 'glc', x: 160, y: 145, name: 'Glucose' }, p1: { m: 'pyr2', x: 160, y: 450, name: '2 Pyruvate' }, l1: { m: mid, x: 160, y: 755, hl: [1], name: nmMid }, l2: { m: mid, x: 740, y: 755, hl: [1], name: nmMid }, p2: { m: 'pyr2', x: 740, y: 450, hl: [1], name: '2 Pyruvate' }, g2: { m: 'glc', x: 740, y: 145, name: 'Glucose' } }, [
    { a: 'g1', b: 'p1', x: 160, enz: 'glycolysis', at: [18, -44], sw: [sw('2 NAD^+', '2 NADH', 'l', { at: 8 }), sw('2 ADP', '2 ATP', 'r', { at: 8 })] }, { a: 'p1', b: 'l1', x: 160, enz: E1[0], at: [E1[1], 0], sw: S1 }, { a: 'l1', b: 'l2', y: 755, enz: 'in the blood', at: [0, -18] },
    { a: 'l2', b: 'p2', x: 740, enz: E2[0], at: [E2[1], 0], sw: S2 }, { a: 'p2', b: 'g2', x: 740, enz: 'gluconeogenesis', at: [-18, -44], sw: [sw('2 NADH', '2 NAD^+', 'r', { at: -8 }), sw('4 ATP + 2 GTP', '4 ADP + 2 GDP', 'l', { at: -8 })] }, { a: 'g2', b: 'g1', y: 145, enz: 'in the blood', at: [0, -18] }],
    { regions: [[10, 46, 350, 836, '#eef8f3', 'Muscle'], [540, 46, 350, 836, '#fff5ec', 'Liver']], back: vessel(368, 46, 164, 836, [[60, 185], [700, 795]]) + t(450, 64, 'Blood vessel', 15, { color: '#7c2f2a', weight: 900 }) });

fig('pentose-phosphate', 900, 790, 'The pentose phosphate pathway', { a: { m: 'g6p', x: 130, y: 200, hl: ['c1'], name: 'Glucose 6-phosphate (6 C)' }, b: { m: 'pgn', x: 640, y: 215, hl: [0] }, c: { m: 'ru5', x: 640, y: 610, hl: [1] }, d: { m: 'r5', x: 170, y: 610, hl: [0, 1] } }, [
  { a: 'a', b: 'b', y: 200, n: 1, enz: 'G6P dehydrogenase,|then water opens the ring', at: [0, 82], sw: [sw(Q1, Q2, 'u', { d: 34, at: -20 }), { in: 'H_2O', side: 'd', at: 40 }] }, { a: 'b', b: 'c', x: 645, n: 2, enz: '6-phosphogluconate|dehydrogenase', at: [-18, 0], sw: [sw(Q1, Q2, 'r', { at: -22 }), { out: 'CO_2', side: 'r', at: 22 }] }, { a: 'c', b: 'd', n: 3, enz: 'isomerase', at: [0, -26], both: 1, y: 605 }], { s: .8 });

fig('galactose-entry', 900, 640, 'Galactose becomes glucose 6-phosphate', { a: { m: 'gal', x: 125, y: 170 }, b: { m: 'gal1p', x: 445, y: 170, hl: ['c1'] }, c: { m: 'udpgal', x: 765, y: 170, hl: ['c1'] }, d: { m: 'udpg', x: 765, y: 500, hl: ['c4'] }, e: { m: 'g1p', x: 445, y: 500, hl: ['c1'] }, f: { m: 'g6p', x: 125, y: 500, hl: ['c6'] } }, [
  { a: 'a', b: 'b', y: 175, enz: 'kinase', at: [0, 22], sw: [sw('ATP', 'ADP', 'u')] }, { a: 'b', b: 'c', y: 175, enz: 'GALT', at: [0, -20] }, { a: 'c', b: 'd', x: 765, enz: 'epimerase:|C4 OH flips', at: [16, 0] }, { a: 'd', b: 'e', y: 505, enz: 'GALT', at: [0, 22] }, { a: 'e', b: 'f', y: 505, enz: 'mutase', at: [0, -20] }],
  { extra: curve([606, 501], [560, 440], [560, 250], [597, 187], ' stroke-dasharray="7 5"') + head(602, 180, -50, MUTED, 11) + t(590, 335, 'UDP is handed', 14.5, { anchor: 'start', color: '#8a4a0e' }) + t(590, 354, 'to the next', 14.5, { anchor: 'start', color: '#8a4a0e' }) + t(590, 373, 'galactose', 14.5, { anchor: 'start', color: '#8a4a0e' }) });
fig('fructose-entry', 900, 420, 'Fructose in the liver', { a: { m: 'fru', x: 90, y: 205 }, b: { m: 'f1p', x: 365, y: 205, hl: [0] }, c: { m: 'dhap2', x: 610, y: 205, name: 'DHAP (3 C)' }, d: { m: 'glyald', x: 795, y: 197, name: 'Glyceraldehyde (3 C)' } }, [
  { a: 'a', b: 'b', y: 205, n: 1, enz: 'fructokinase', at: [0, 28], sw: [sw('ATP', 'ADP', 'u')] }, { a: 'b', b: 'c', y: 205, n: 2, enz: 'aldolase B', at: [0, 28] }], { s: .82, extra: t(690, 205, '+', 26) });

fig('glycogen', 900, 670, 'Storing and releasing glucose', { a: { m: 'glc', x: 130, y: 170 }, b: { m: 'g6p', x: 450, y: 170, hl: ['c6'] }, c: { m: 'g1p', x: 755, y: 170, hl: ['c1'] }, d: { m: 'udpg', x: 755, y: 520, hl: ['c1'] }, e: { m: 'glgn', x: 260, y: 520, hl: ['c1'] } }, [
  { a: 'a', b: 'b', y: 175, n: 1, enz: 'hexokinase', at: [0, 28], sw: [sw('ATP', 'ADP', 'u')] }, { a: 'b', b: 'c', y: 175, n: 2, enz: 'mutase', at: [0, -26], both: 1 }, { a: 'c', b: 'd', x: 755, n: 3, enz: 'UDP-glucose|pyrophosphorylase', at: [-18, 20], sw: [sw('UTP', 'PP_i', 'r')] }, { a: 'd', b: 'e', y: 525, n: 4, enz: 'glycogen synthase', at: [0, 28], sw: [sw('glycogen', 'UDP', 'u', { d: 36 })] },
  { a: 'e', b: 'c', dash: 1, enz: 'release: glycogen|phosphorylase', at: [-62, -52], sw: [{ in: 'Ⓟ_i', side: 'u' }] }]);

fig('gluconeogenesis-bypasses', 900, 890, 'The bypasses of gluconeogenesis', { a: { m: 'pyr2', x: 95, y: 175 }, b: { m: 'oaa2', x: 430, y: 175, hl: [3] }, c: { m: 'pep', x: 770, y: 175, hl: ['c2', 'c3'] }, d: { m: 'fbp', x: 170, y: 450, hl: ['c1'] }, e: { m: 'f6p', x: 700, y: 450, hl: ['c1'] }, f: { m: 'g6p', x: 170, y: 725, hl: ['c6'] }, g: { m: 'glc', x: 700, y: 725, hl: ['c6'] } }, [
  { a: 'a', b: 'b', y: 175, enz: 'pyruvate carboxylase', at: [0, 68], sw: [sw('ATP', 'ADP + Ⓟ_i', 'u', { d: 34 }), { in: 'CO_2', side: 'd' }] }, { a: 'b', b: 'c', y: 175, enz: 'PEP carboxykinase', at: [0, 68], sw: [sw('GTP', 'GDP', 'u'), { out: 'CO_2', side: 'd' }] }, { a: 'd', b: 'e', y: 450, enz: 'fructose 1,6-bisphosphatase', at: [0, 24], sw: [sw('H_2O', 'Ⓟ_i', 'u')] }, { a: 'f', b: 'g', y: 725, enz: 'glucose 6-phosphatase', at: [0, 24], sw: [sw('H_2O', 'Ⓟ_i', 'u')] }],
  { extra: [325, 595].map(y => `<line x1="18" y1="${y}" x2="882" y2="${y}" stroke="#d6dde8" stroke-width="1.6"/>`).join('') });

fig('fat-release', 860, 370, 'Releasing stored fat (lipolysis)', { a: { m: 'tag', x: 130, y: 190 }, b: { m: 'glyc3', x: 530, y: 190 }, c: { m: 'ffa', x: 730, y: 175, hl: [0] } }, [{ a: 'a', b: 'b', y: 190, enz: 'lipases', at: [0, 22], sw: [{ in: '3 H_2O', side: 'u' }] }], { s: .95, extra: t(628, 190, '+', 26), key: 'R = the fatty acid chain. Storage is the reverse: three fatty acyl groups are put back on the backbone as esters.' });

fig('ketogenesis', 900, 930, 'Making the ketone bodies', { a: { m: 'acoa2', x: 110, y: 175, name: '2 Acetyl CoA' }, b: { m: 'aacoa', x: 425, y: 195, hl: [1, 2] }, c: { m: 'hmg', x: 755, y: 215, hl: [2, 3, 4] }, d: { m: 'acac', x: 740, y: 680, hl: [2] }, e: { m: 'bhb', x: 350, y: 540, hl: [2] }, f: { m: 'acetone', x: 350, y: 810, hl: [0] } }, [
  { a: 'a', b: 'b', y: 195, n: 1, enz: 'thiolase', at: [0, 28], sw: [{ out: 'CoA–SH', side: 'u' }] }, { a: 'b', b: 'c', y: 195, n: '2a', enz: 'HMG-CoA|synthase', at: [0, 80], sw: [sw('acetyl CoA', 'CoA–SH', 'u', { d: 42 }), { in: 'H_2O', side: 'd' }] }, { a: 'c', b: 'd', x: 750, n: '2b', enz: 'HMG-CoA lyase', at: [-18, 0], sw: [{ out: 'acetyl CoA', side: 'r' }] },
  { a: 'd', b: 'e', n: 3, enz: 'β-hydroxybutyrate|dehydrogenase', at: [-34, 44], mid: 1, sw: [sw(N2, N1, 'u', { d: 30 })] }, { a: 'd', b: 'f', enz: 'on its own', at: [-34, -20], mid: 1, sw: [{ out: 'CO_2', side: 'd' }] }]);

const TA = [sw('amino acid', 'keto acid', 'u', { d: 47 })];
fig('amino-acids-from-keto-acids', 900, 690, 'Building amino acids by changing one group', { a: { m: 'pyr2', x: 80, y: 190, hl: [1] }, b: { m: 'ala', x: 370, y: 190, hl: [1] }, c: { m: 'oaa', x: 530, y: 190, hl: [1] }, d: { m: 'asp', x: 825, y: 190, hl: [1] }, e: { m: 'akg2', x: 80, y: 500, hl: [1] }, f: { m: 'glu', x: 370, y: 500, hl: [1] }, g: { m: 'phe', x: 540, y: 500 }, h: { m: 'tyr', x: 825, y: 500 } }, [
  { a: 'a', b: 'b', y: 195, enz: 'transamination', at: [0, 22], sw: TA }, { a: 'c', b: 'd', y: 195, enz: 'transamination', at: [0, 22], sw: TA }, { a: 'e', b: 'f', y: 500, enz: 'transamination', at: [0, 22], sw: TA }, { a: 'g', b: 'h', y: 500, enz: 'phenylalanine|hydroxylase', at: [0, 32], sw: [sw('O_2', 'H_2O', 'u')] }], { s: .8 });

/* 14.5.1: where the ATP comes from, inside a cell */
{ const W = 960, H = 580, box = (x, y, w, h, rx, fill, st, col, rows, f = 15.5) => `<rect x="${x - w / 2}" y="${y - h / 2}" width="${w}" height="${h}" rx="${rx}" fill="${fill}" stroke="${st}" stroke-width="2"/>` + rows.map((q, i) => t(x, y + (i - (rows.length - 1) / 2) * 20, q, f, { color: col })).join('');
  const mol = (x, y, w, q) => box(x, y, w, 36, 10, '#fff', '#8fa6b8', INK, [q]), en = (x, y, w, h, q) => box(x, y, w, h, Math.min(h / 2, 30), '#fff6e2', '#d9b75c', '#6f5210', q), gr = (x, y, w, h, q) => box(x, y, w, h, 12, '#e2f3ea', '#86c4a7', '#1c6344', q);
  // mitochondrion: smooth outer membrane, inner membrane folded into cristae
  const x0 = 366, y0 = 62, x1 = 930, y1 = 534, r = 46, top = [470, 548, 626, 704, 782, 860], bot = [430, 672, 900]; let p = `M${x0 + r} ${y0}`;
  const fold = (x, d, y, s) => `H${x - s * 9}V${y + d - Math.sign(d) * 9}Q${x - s * 9} ${y + d} ${x} ${y + d}Q${x + s * 9} ${y + d} ${x + s * 9} ${y + d - Math.sign(d) * 9}V${y}`;
  for (const x of top) p += fold(x, 30, y0, 1); p += `H${x1 - r}Q${x1} ${y0} ${x1} ${y0 + r}V${y1 - r}Q${x1} ${y1} ${x1 - r} ${y1}`; for (const x of bot.slice().reverse()) if (x < x1 - r && x > x0 + r) p += fold(x, -34, y1, -1); p += `H${x0 + r}Q${x0} ${y1} ${x0} ${y1 - r}V${y0 + r}Q${x0} ${y0} ${x0 + r} ${y0}z`;
  const A = (x1_, y1_, x2, y2, d) => line(x1_, y1_, x2 - Math.cos(Math.atan2(y2 - y1_, x2 - x1_)) * 6, y2 - Math.sin(Math.atan2(y2 - y1_, x2 - x1_)) * 6, 3.4, INK) + head(x2, y2, deg(x2 - x1_, y2 - y1_), INK, 14), D = ' stroke-dasharray="7 5"';
  let s = `<rect x="10" y="10" width="${W - 20}" height="${H - 20}" rx="26" fill="#fff9ec" stroke="#d9c9a0" stroke-width="2"/>` + t(30, 34, 'Cytosol', 16, { anchor: 'start', color: MUTED, weight: 900 }) + `<rect x="350" y="46" width="596" height="504" rx="58" fill="#f9dcc4" stroke="#b9672f" stroke-width="3.4"/><path d="${p}" fill="#eef8f3" stroke="#b9672f" stroke-width="3"/>` + t(648, 30, 'Mitochondrion (outer membrane and folded inner membrane)', 15, { color: MUTED, weight: 900 });
  s += A(105, 116, 105, 330) + A(182, 350, 478, 350) + A(636, 350, 716, 350) + curve([105, 145], [106, 172], [150, 172], [196, 172]) + head(201, 172, 0, MUTED, 10) + curve([105, 215], [106, 246], [150, 246], [196, 246]) + head(201, 246, 0, MUTED, 10)
    + curve([310, 240], [345, 236], [385, 225], [410, 190], D) + head(414, 184, -58, MUTED, 11) + curve([602, 150], [612, 150], [625, 150], [652, 150], D) + head(658, 150, 0, MUTED, 11)
    + curve([415, 350], [450, 352], [462, 450], [478, 450]) + head(483, 450, 0, MUTED, 10) + curve([800, 376], [800, 384], [800, 384], [800, 390]) + head(800, 396, 90, MUTED, 10) + curve([638, 450], [700, 440], [690, 250], [724, 192], D) + head(727, 186, -60, MUTED, 11) + curve([896, 440], [928, 400], [925, 240], [872, 192], D) + head(867, 187, -137, MUTED, 11);
  s += box(105, 96, 130, 36, 12, '#f2e8f7', '#b48cc8', '#5b3a72', ['glucose (6 C)']) + mol(105, 350, 148, '2 pyruvate (3 C)') + en(256, 172, 108, 34, ['2 ATP (net)']) + en(256, 246, 108, 54, ['2 NADH', '(cytosol)']) + en(175, 460, 262, 60, ['total: 32 ATP', '(30 with glycerol-3-P shuttle)'])
    + box(490, 146, 218, 72, 12, '#f3effd', '#c9b8ea', '#4a3a73', ['shuttle:', 'malate–aspartate → 5 ATP', 'glycerol-3-P → 3 ATP'], 15) + gr(780, 146, 238, 74, ['electron transport +', 'ATP synthase', '2.5 ATP / NADH, 1.5 / FADH_2']) + mol(558, 350, 154, '2 acetyl-CoA (2 C)') + gr(800, 350, 156, 50, ['citric acid cycle', '(2 turns)']) + en(560, 450, 150, 56, ['2 NADH → 5 ATP', '2 CO_2']) + en(800, 450, 186, 104, ['6 NADH → 15 ATP', '2 FADH_2 → 3 ATP', '2 GTP → 2 ATP', '4 CO_2'])
    + t(94, 215, 'glycolysis', 14, { anchor: 'end', color: MUTED, weight: 700, italic: true }) + t(94, 233, '(10 steps)', 14, { anchor: 'end', color: MUTED, weight: 700, italic: true }) + t(424, 314, 'pyruvate', 14, { color: MUTED, weight: 700, italic: true }) + t(424, 332, 'dehydrogenase', 14, { color: MUTED, weight: 700, italic: true });
  out['atp-yield-flow'] = PF.fixSvg(svgWrap(W, H, s, ALT['atp-yield-flow'])); }

module.exports = { M, t, deg, curve, sweep, bilayer, vessel, fig, out, ALT, sw };
if (require.main === module) {
const dir = process.argv[2] || path.join(__dirname, '..', 'figures', 'batchFZ'); fs.mkdirSync(dir, { recursive: true });
for (const [k, v] of Object.entries(out)) fs.writeFileSync(path.join(dir, k + '.svg'), v);
fs.writeFileSync(path.join(dir, 'alts.json'), JSON.stringify(ALT, null, 1)); console.log(Object.keys(out).length, 'figures');
}
