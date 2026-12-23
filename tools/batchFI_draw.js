/* Batch FI: structures for the Chapter 1-3 examples. Line structures use the textbook engine's own layout
   (js/engine.js) plus carbon numbers, degree labels and shading; Lewis structures use hand coordinates.
   node fi/draw.js   -> fi/figs/*.svg + fi/figs.json {name:[w,h,alt]} */
const fs = require('fs'), path = require('path');
const R = '/private/tmp/claude-501/s/182245962834/scratchpad/', OUT = R + 'fi/figs/';
global.window = {};
let src = fs.readFileSync(R + 'pub/js/engine.js', 'utf8');
src = src.replace('window.ENGINE={', 'window.ENGINE={layoutGraph,adjOf,comps,atomLabel,bondsSVG,hCount,');
(0, eval)(src);
const E = window.ENGINE, PF = require(R + 'pub/tools/printfix.js');
fs.rmSync(OUT, { recursive: true, force: true }); fs.mkdirSync(OUT, { recursive: true });
const INK = '#2d3f4b', COL = { O: '#c0392b', N: '#2f5fc4', Cl: '#2e8b57', Br: '#8a5a1c', C: INK, H: '#55687a' };
const FF = 'font-family="Inter,Helvetica,Arial,sans-serif"', META = {};
const esc = s => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');
function tx(x, y, s, o = {}) { // text, digits after a letter as subscripts when o.sub
  const at = `x="${x.toFixed(1)}" y="${(y + (o.size || 18) * 0.35).toFixed(1)}" text-anchor="${o.anchor || 'middle'}" font-size="${o.size || 18}" font-weight="${o.w || 800}" ${FF}`;
  let b = o.sub ? s.replace(/(\d+)/g, '<tspan dy="5" font-size="13">$1</tspan><tspan dy="-5">&#8203;</tspan>') : esc(s);
  return (o.halo === false ? '' : `<text ${at} fill="#fff" stroke="#fff" stroke-width="5" stroke-linejoin="round" aria-hidden="true">${b}</text>`) + `<text ${at} fill="${o.col || INK}">${b}</text>`;
}
const line = (x1, y1, x2, y2, w = 2.4, extra = '') => `<line x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}" stroke="${INK}" stroke-width="${w}" stroke-linecap="round" ${extra}/>`;
const blob = (x, y, r = 15) => `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r}" fill="#ffe08a" stroke="#b7791f" stroke-width="1.6"/>`;
const wide = (x1, x2, y) => `<rect x="${x1.toFixed(1)}" y="${(y - 15).toFixed(1)}" width="${(x2 - x1).toFixed(1)}" height="30" rx="14" fill="#ffe08a" stroke="#b7791f" stroke-width="1.6"/>`;
const pill = (x1, y1, x2, y2, r = 15) => { // capsule around a bond
  const a = Math.atan2(y2 - y1, x2 - x1) * 180 / Math.PI, L = Math.hypot(x2 - x1, y2 - y1);
  return `<rect x="${(-r)}" y="${-r}" width="${(L + 2 * r).toFixed(1)}" height="${2 * r}" rx="${r}" fill="#ffe08a" transform="translate(${x1.toFixed(1)} ${y1.toFixed(1)}) rotate(${a.toFixed(1)})"/>`;
};
function save(n, box, body, alt, title, sc = 1) {
  let [x0, y0, x1, y1] = box; const minW = title ? title.length * 9.4 + 16 : 0;
  if (x1 - x0 < minW) { const d = (minW - (x1 - x0)) / 2; x0 -= d; x1 += d; }
  if (title) { body += tx((x0 + x1) / 2, y1 + 12, title, { size: 16, w: 700, halo: false }); y1 += 26; }
  const w = Math.round((x1 - x0) * sc), h = Math.round((y1 - y0) * sc);
  const s = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${x0.toFixed(0)} ${y0.toFixed(0)} ${(x1 - x0).toFixed(0)} ${(y1 - y0).toFixed(0)}" width="${w}" height="${h}" role="img" aria-label="${esc(alt)}"><rect x="${x0.toFixed(0)}" y="${y0.toFixed(0)}" width="100%" height="100%" fill="#fff"/>${body}</svg>`;
  if (META[n]) throw Error('duplicate ' + n);
  fs.writeFileSync(OUT + n + '.svg', PF.fixSvg(s)); META[n] = [w, h, alt];
}
/* line structure. o: num {atom:'1'}, shade [[a],[a,b]...], pos {atom:[x,y]} (bond units), flip, H {atom:[dx,dy]...} explicit H, title */
function mol(n, smi, alt, o = {}) {
  const BL = o.bl || 40, g = E.parseSmi(smi); let p = E.layoutGraph(g).map(q => ({ x: q.x * BL, y: q.y * BL }));
  if (o.pos) p = o.pos.map(q => ({ x: q[0] * BL, y: q[1] * BL }));
  if (o.flip) p = p.map(q => ({ x: -q.x, y: q.y })); if (o.vflip) p = p.map(q => ({ x: q.x, y: -q.y }));
  const T = o.txt || {}, adj = E.adjOf(g), lab = g.atoms.map((a, i) => a.el !== 'C' || T[i] || (o.show || []).includes(i));
  let under = '', over = ''; const ext = p.map(q => [q.x, q.y]);
  (o.shade || []).forEach(s => { if (s.length === 1) { const i = s[0], h = E.hCount(g, adj, i), L = adj[i].length === 1 && p[adj[i][0].n].x > p[i].x + .1, q = p[i], e = h ? (h > 1 ? 34 : 27) : 0; under += h ? (L ? wide(q.x - e, q.x + 14, q.y) : wide(q.x - 14, q.x + e, q.y)) : blob(q.x, q.y, o.r || 15); } else under += pill(p[s[0]].x, p[s[0]].y, p[s[1]].x, p[s[1]].y, o.r || 13); });
  (o.H || []).forEach(([i, dx, dy]) => { const x = p[i].x + dx * BL, y = p[i].y + dy * BL, l = Math.hypot(dx, dy); over += line(p[i].x, p[i].y, x - dx / l * 11, y - dy / l * 11) + tx(x, y, 'H', { col: COL.H }); ext.push([x, y]); });
  Object.entries(o.num || {}).forEach(([i, t]) => { // number sits in the widest gap between bonds
    i = +i; const q = p[i], an = adj[i].map(e => Math.atan2(p[e.n].y - q.y, p[e.n].x - q.x)).concat((o.H || []).filter(h => h[0] === i).map(h => Math.atan2(h[2], h[1]))).sort((a, b) => a - b);
    let best = -1, th = 0; an.forEach((a, k) => { const nx = k + 1 < an.length ? an[k + 1] : an[0] + 2 * Math.PI; const gap = nx - a; if (gap > best + 1e-6) { best = gap; th = a + gap / 2; } });
    if (o.ring && o.ring.includes(i)) { const cx = o.ring.reduce((s, k) => s + p[k].x, 0) / o.ring.length, cy = o.ring.reduce((s, k) => s + p[k].y, 0) / o.ring.length; th = Math.atan2(cy - q.y, cx - q.x); }
    if (o.numdir && o.numdir[i] !== undefined) th = o.numdir[i] * Math.PI / 180;
    const d = (o.nd || 15) + (t.length > 2 ? 4 : 0), x = q.x + Math.cos(th) * d, y = q.y + Math.sin(th) * d;
    over += tx(x, y, t, { size: o.ns || 15, w: 700, col: '#8a2b0e' }); ext.push([x - 6 * t.length + 2, y], [x + 6 * t.length - 2, y]);
  });
  const col = {}; const body = under + E.bondsSVG(g, p, lab) + g.atoms.map((_, i) => T[i] ? tx(p[i].x + 7, p[i].y, T[i], { size: 19, sub: true, anchor: 'end', col: COL[T[i][0]] || INK }) : lab[i] ? E.atomLabel(g, adj, p, i, (o.show || []).includes(i)) : '').join('') + over + (o.extra ? o.extra(p) : '');
  g.atoms.forEach((a, i) => { if (!lab[i]) return; const h = E.hCount(g, adj, i), w = T[i] ? 38 : h ? (h > 1 ? 34 : 26) : 10; ext.push([p[i].x + w, p[i].y], [p[i].x - w, p[i].y]); });
  (o.ext || []).forEach(q => ext.push(q));
  const X = ext.map(q => q[0]), Y = ext.map(q => q[1]);
  save(n, [Math.min(...X) - 16, Math.min(...Y) - 20, Math.max(...X) + 16, Math.max(...Y) + 20], body, alt, o.title, o.sc || 1);
}
/* Lewis / expanded structure. A: [[el,x,y,{lp:[angles],q:'+',d:'δ−',dd:[dx,dy]}]] in units; B: [[i,j,order]]; wedge via order 'w' (toward) / 'h' (away) */
function lewis(n, A, B, alt, o = {}) {
  const U = o.u || 46, P = A.map(a => [a[1] * U, a[2] * U]); let under = '', b = ''; const ext = P.map(q => [q[0], q[1]]);
  (o.shade || []).forEach(s => { const [i, j] = s; const la = A[i][0], gw = 13.5 * la.replace(/\d/g, '').length + 8 * (la.match(/\d/g) || []).length, an = (A[i][3] || {}).an; under += s.length === 1 && an ? (an === 'start' ? wide(P[i][0] - 13, P[i][0] + gw - 2, P[i][1]) : wide(P[i][0] - gw + 2, P[i][0] + 13, P[i][1])) : s.length === 1 ? blob(P[i][0], P[i][1], 17) : pill(P[i][0], P[i][1], P[j][0], P[j][1], 16); });
  B.forEach(([i, j, ord = 1]) => {
    let [x1, y1] = P[i], [x2, y2] = P[j]; const l = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / l, uy = (y2 - y1) / l, px = -uy, py = ux;
    const wd = k => !A[k][0] ? 0 : A[k][0].length > 1 && !(A[k][3] || {}).an ? 14 : 11.5; x1 += ux * wd(i); y1 += uy * wd(i); x2 -= ux * wd(j); y2 -= uy * wd(j);
    if (ord === 'w') { b += `<polygon points="${x1.toFixed(1)},${y1.toFixed(1)} ${(x2 + px * 5).toFixed(1)},${(y2 + py * 5).toFixed(1)} ${(x2 - px * 5).toFixed(1)},${(y2 - py * 5).toFixed(1)}" fill="${INK}"/>`; return; }
    if (ord === 'h') { const N = 6; for (let k = 0; k <= N; k++) { const f = k / N, w = 1 + 4 * f, x = x1 + (x2 - x1) * f, y = y1 + (y2 - y1) * f; b += line(x + px * w, y + py * w, x - px * w, y - py * w, 2); } return; }
    (ord === 1 ? [0] : ord === 2 ? [-3.4, 3.4] : [-5, 0, 5]).forEach(f => b += line(x1 + px * f, y1 + py * f, x2 + px * f, y2 + py * f));
  });
  A.forEach((a, i) => {
    const [x, y] = P[i], m = a[3] || {}; if (a[0]) { const g = a[0].replace(/\d/g, ''), w = 13.5 * g.length + 8 * (a[0].length - g.length), an = m.an; b += tx(an === 'start' ? x - 7 : an === 'end' ? x + 7 : x, y, a[0], { size: 20, sub: /\d/.test(a[0]), anchor: an || 'middle', col: COL[a[0]] || INK, halo: false }); ext.push(an === 'start' ? [x + w - 7, y] : an === 'end' ? [x - w + 7, y] : [x + w / 2 - 6, y], an ? [x, y] : [x - w / 2 + 6, y]); }
    (m.lp || []).forEach(t => { const r = t * Math.PI / 180, cx = x + Math.cos(r) * 17, cy = y + Math.sin(r) * 17, px = -Math.sin(r) * 4.6, py = Math.cos(r) * 4.6; b += `<circle cx="${(cx + px).toFixed(1)}" cy="${(cy + py).toFixed(1)}" r="2.5" fill="${INK}"/><circle cx="${(cx - px).toFixed(1)}" cy="${(cy - py).toFixed(1)}" r="2.5" fill="${INK}"/>`; ext.push([cx, cy]); });
    if (m.q) { const c = m.qd || [22, -20]; b += `<circle cx="${(x + c[0]).toFixed(1)}" cy="${(y + c[1]).toFixed(1)}" r="9.5" fill="#ffe08a" stroke="#b7791f" stroke-width="1.6"/>` + tx(x + c[0], y + c[1] - 0.5, m.q, { size: 17, w: 900, halo: false }); ext.push([x + c[0], y + c[1]]); }
    if (m.d) { const c = m.dd || [0, -22]; b += tx(x + c[0], y + c[1], m.d, { size: 16, w: 800, col: '#8a2b0e', halo: false }); ext.push([x + c[0], y + c[1]]); }
  });
  (o.notes || []).forEach(([x, y, t, anc]) => { b += tx(x * U, y * U, t, { size: 16, w: 700, anchor: anc || 'middle', col: '#8a2b0e', halo: false }); const w = t.length * 8.6; ext.push(anc === 'start' ? [x * U + w, y * U] : anc === 'end' ? [x * U - w, y * U] : [x * U + w / 2, y * U], anc ? [x * U, y * U] : [x * U - w / 2, y * U]); });
  (o.dash || []).forEach(([i, j, dx = 0]) => { let [x1, y1] = P[i], [x2, y2] = P[j]; x2 += dx; const l = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / l, uy = (y2 - y1) / l; b += `<line x1="${(x1 + ux * 14).toFixed(1)}" y1="${(y1 + uy * 14).toFixed(1)}" x2="${(x2 - ux * 16).toFixed(1)}" y2="${(y2 - uy * 16).toFixed(1)}" stroke="#b03a2e" stroke-width="3" stroke-dasharray="3 6" stroke-linecap="round"/>`; });
  (o.arrow || []).forEach(([x1, y1, x2, y2]) => { // dipole arrow with the plus tail
    [x1, y1, x2, y2] = [x1 * U, y1 * U, x2 * U, y2 * U]; const l = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / l, uy = (y2 - y1) / l, px = -uy, py = ux, c = '#8a2b0e';
    b += `<line x1="${x1}" y1="${y1}" x2="${(x2 - ux * 8).toFixed(1)}" y2="${(y2 - uy * 8).toFixed(1)}" stroke="${c}" stroke-width="2.6"/><line x1="${(x1 + ux * 6 + px * 6).toFixed(1)}" y1="${(y1 + uy * 6 + py * 6).toFixed(1)}" x2="${(x1 + ux * 6 - px * 6).toFixed(1)}" y2="${(y1 + uy * 6 - py * 6).toFixed(1)}" stroke="${c}" stroke-width="2.6"/><polygon points="${x2.toFixed(1)},${y2.toFixed(1)} ${(x2 - ux * 11 + px * 6).toFixed(1)},${(y2 - uy * 11 + py * 6).toFixed(1)} ${(x2 - ux * 11 - px * 6).toFixed(1)},${(y2 - uy * 11 - py * 6).toFixed(1)}" fill="${c}"/>`; ext.push([x1, y1], [x2, y2]);
  });
  const X = ext.map(q => q[0]), Y = ext.map(q => q[1]);
  save(n, [Math.min(...X) - 18, Math.min(...Y) - 18, Math.max(...X) + 18, Math.max(...Y) + 18], under + b, alt, o.title, o.sc || 1);
}
module.exports = { mol, lewis, META };
module.exports.done = () => { fs.writeFileSync(R + 'fi/figs.json', JSON.stringify(META, null, 1)); console.log(Object.keys(META).length, 'figures'); };
