/* Batch GG drawing engine: small structures from data. A structure is a condensed chain string, or a list of atoms and bonds.
   The same data makes the SVG and a graph (batchGG_graphs.json) that batchGG_verify.py checks against the compound's name.
   Chain string:  tokens separated by a space are written side by side (condensed); - = # are drawn bonds; : :: ::: are dot-pair bonds.
     CH3 CH{d OH} CH2 CH3      branch: {u ...} above, {d ...} below, {u =O} double bond; branches can hold branches
     {: udl} lone pairs, {. r} single dot, {^ 2!r} {^^ 2} {_ 2} numbers over or under, *  open bond, &X  not bonded, !r color, a|b!g colors part of a token */
const FONT = 'Helvetica,Arial,sans-serif', INK = '#2d3f4b', FS = 16, SC = 0.9;
const COL = { r: '#9c3346', b: '#2c5f9c', g: '#23704f', o: '#a8500a', p: '#5b4790', k: INK, m: '#5a6478' };
const AW = { ' ': .278, '-': .333, '−': .584, '–': .556, '+': .584, '=': .584, '(': .333, ')': .333, '[': .333, ']': .333, ',': .278, '.': .278, "'": .238, '′': .24, '″': .4, '/': .278, ':': .333, '?': .611, '°': .4, '~': .584, '·': .278, '…': 1, '→': 1,
  A: .722, B: .722, C: .722, D: .722, E: .667, F: .611, G: .778, H: .722, I: .278, J: .556, K: .722, L: .611, M: .833, N: .722, O: .778, P: .667, Q: .778, R: .722, S: .667, T: .611, U: .722, V: .667, W: .944, X: .667, Y: .667, Z: .611,
  a: .556, b: .611, c: .556, d: .611, e: .556, f: .333, g: .611, h: .611, i: .278, j: .278, k: .556, l: .278, m: .889, n: .611, o: .611, p: .611, q: .611, r: .389, s: .556, t: .333, u: .611, v: .556, w: .778, x: .556, y: .556, z: .5, α: .6, β: .6, γ: .5, δ: .56 };
const r1 = n => Math.round(n * 10) / 10, esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'), cw = (s, f) => [...s].reduce((a, c) => a + (AW[c] || .556) * f, 0);
/* "CH3" -> runs with sub, sup, italic and color */
function lex(str, col) { const out = [], parts = str.split('|'); let prev = '';
  for (const q of parts) { const m = q.match(/^(.*?)(?:!([rgbopkm]))?$/s), c = m[2] || col || 'k', s = m[1]; let i = 0, it = false;
    const push = (k, v) => { const l = out[out.length - 1]; if (l && l.k === k && l.c === c && l.i === it) l.v += v; else out.push({ k, v, c, i: it }); };
    while (i < s.length) { const ch = s[i]; let u;
      if (ch === '/' ) { it = !it; i++; continue; }
      if (ch === '^' && (u = s.slice(i + 1).match(/^\d*[+-]/))) { push('sup', u[0].replace('-', '−')); i += 1 + u[0].length; prev = 'x'; continue; }
      if (ch === '_' && (u = s.slice(i + 1).match(/^[a-z0-9]/))) { push('sub', u[0]); i += 2; prev = 'x'; continue; }
      if (/\d/.test(ch) && /[A-Za-z)\]\d]/.test(prev) && !(/\d/.test(prev) && out.length && out[out.length - 1].k === 'txt')) { push('sub', ch); prev = ch; i++; continue; }
      push('txt', ch === '-' && !/[a-zA-Z0-9]/.test(s[i + 1] || '') ? '−' : ch); prev = ch; i++; } }
  return out; }
const runs = (str, f, col) => { let x = 0; return lex(str, col).map(k => { const ff = k.k === 'txt' ? f : f * .7, o = Object.assign({ x, w: cw(k.v, ff), f: ff }, k); x += o.w + (k.k === 'txt' ? 0 : .6); return o; }); };
const width = (str, f = FS) => runs(str, f).reduce((a, k) => a + k.w + (k.k === 'txt' ? 0 : .6), 0);
function text(x, y, str, f = FS, col = 'k', w = 700) { // x = left edge, y = middle of capital letters
  return runs(str, f, col).map(k => { const n = k.v.length - k.v.trimStart().length; return { ...k, v: k.v.trim(), x: k.x + n * .278 * k.f }; }).filter(k => k.v).map(k => `<text x="${r1(x + k.x)}" y="${r1(y + f * .36 + (k.k === 'sub' ? f * .2 : k.k === 'sup' ? -f * .42 : 0))}" font-family="${FONT}" font-size="${r1(k.f)}" font-weight="${w}"${k.i ? ' font-style="italic"' : ''} fill="${COL[k.c]}">${esc(k.v)}</text>`).join(''); }
const line = (a, b, c, d, w = 1.9, col = 'k', extra = '') => `<line x1="${r1(a)}" y1="${r1(b)}" x2="${r1(c)}" y2="${r1(d)}" stroke="${COL[col] || col}" stroke-width="${w}" stroke-linecap="round"${extra}/>`;
const dot = (x, y, c = 'k') => `<circle cx="${r1(x)}" cy="${r1(y)}" r="1.9" fill="${COL[c]}"/>`;
const strip = l => l.replace(/![rgbopkm]/g, '').replace(/\|/g, '');
class Mol {
  constructor() { this.n = []; this.b = []; this.extra = []; this.deco = []; this.hl = []; }
  node(label, x, y, o = {}) { const p = strip(label), bare = p === '' || p === '*'; let k = 0;
    const m = p.match(/^(\^\d*[+-])?(H\d?)?(?=[A-Z])/); let lead = m ? m[0] : ''; if (p === 'H' || /^H\^/.test(p) || /^H\d?$/.test(p)) lead = ''; if (/^HOOC/.test(p)) lead = 'HOO'; if (/^\(/.test(p)) lead = '(';
    const el = p.slice(lead.length).match(/^(Cl|Br|Be|Na|Li|Ca|Ar|[A-Za-z~\[\]])/), aw = el ? cw(el[0] === 'Ar' ? 'A' : el[0].length > 1 ? el[0] : el[0], FS) : 0;
    const lw = bare ? 0 : width(lead), w = bare ? 0 : width(p), ax = bare ? 0 : lw + aw / 2;
    const v = { id: this.n.length, label, p, x, y, w, ax, hw: aw / 2, bare, lp: [], one: [], col: (label.match(/!([rgbopkm])$/) || [, 'k'])[1], hs: 0, ...o };
    this.n.push(v); return v; }
  bond(a, b, o = 1, s = {}) { const q = { a: a.id === undefined ? a : a.id, b: b.id === undefined ? b : b.id, o, ...s }; this.b.push(q); return q; }
  /* chain at (x,y): anchor of the first token (or of the last one when o.last) */
  chain(str, x, y, o = {}) { const T = parse(str), first = T[0]; let nodes = [];
    let cx = 0, prev = null; for (const t of T) { const punct = /^(\[|\](\/n\/|_n)?|\)|\()$/.test(t.t);
        const gap = !prev ? 0 : t.b === '' ? (t.sep ? 1.2 : 0) : t.b[0] === ':' ? (o.dg ? o.dg[t.b.length - 1] : t.b.length > 2 ? 16 : t.b.length > 1 ? 15 : 9) : t.b === '=' || t.b === '#' ? 25 : 23;
        cx += t.free ? 2 : gap; const v = this.node(t.t, 0, y); v.x = cx + v.ax; cx += v.w; if (t.t === '*' || t.t.startsWith('*!')) { v.x = cx + (prev ? -3 : 0); if (!prev) cx += 0; } v.punct = punct;
        if (prev && !punct && !t.free) { if (t.b !== '') this.bond(prev, v, t.b[0] === ':' ? t.b.length : { '-': 1, '=': 2, '#': 3 }[t.b], { dots: t.b[0] === ':' ? (t.bc || 'k') : 0, h: 1 }); else this.bond(prev, v, 1, { hidden: 1 }); }
        if (!punct) prev = t.free ? prev : v; if (t.free) v.free = 1; nodes.push(v); t.v = v; }
    const real = nodes.filter(v => !v.punct), piv = o.last ? real[real.length - 1] : real[0], dx = x - piv.x; nodes.forEach(v => v.x += dx);
    for (const t of T) for (const a of t.a) { const v = t.v;
      if (a.k === ':') v.lp.push(...[...a.s].map(d => [d, a.c])); else if (a.k === '.') v.one.push(...[...a.s].map(d => [d, a.c]));
      else if (a.k === '^' || a.k === '^^' || a.k === '_' || a.k === '__') { const f = 13, yy = v.y + { '^': -21, '^^': -36, _: 21, __: 36 }[a.k]; this.extra.push({ x: v.x - width(strip(a.s), f) / 2, y: yy, s: a.s, f }); }
      else { const dir = a.k === 'u' ? -1 : 1, m = a.s.match(/^([=#:]|)(.*)$/s), dt = m[1] === ':', yy = v.y + dir * (/^\*/.test(m[2]) ? 26 : dt ? 27 : 36), c = this.chain(m[2], v.x, yy); this.bond(v, c.first, { '=': 2, '#': 3 }[m[1]] || 1, { dots: dt ? 'k' : 0 }); } }
    return { first: real[0], last: real[real.length - 1], all: real }; }
  ring(cx, cy, r, n, o = {}) { const v = []; for (let i = 0; i < n; i++) { const a = ((o.start === undefined ? -90 : o.start) + i * 360 / n) * Math.PI / 180, N = (o.at || {})[i]; v.push(this.node(N || '', cx + r * Math.cos(a), cy + r * Math.sin(a), { col: o.col || 'k' })); }
    for (let i = 0; i < n; i++) { const d = (o.dbl || []).includes(i), arom = o.circle; this.bond(v[i], v[(i + 1) % n], d ? 2 : 1, { inner: d ? [cx, cy] : 0, arom: arom ? (i % 2 ? 1 : 2) : 0, col: o.col }); }
    if (o.circle) this.deco.push(() => `<circle cx="${r1(cx)}" cy="${r1(cy)}" r="${r1(r * .6)}" fill="none" stroke="${COL[o.col || 'k']}" stroke-width="1.9"/>`); v.c = [cx, cy]; return v; }
  /* substituent on ring atom v, pointing away from the ring center */
  sub(ring, i, str, o = {}) { const v = ring[i], [cx, cy] = ring.c, L = o.len || 30, a = o.ang !== undefined ? o.ang * Math.PI / 180 : Math.atan2(v.y - cy, v.x - cx), left = o.last || (Math.cos(a) < -.3 && / /.test(str)), n0 = this.n.length, x0 = this.extra.length;
    const c = this.chain(str, v.x + L * Math.cos(a), v.y + L * Math.sin(a), { last: left }), e = left ? c.last : c.first;
    if (Math.abs(Math.sin(a)) < .05 && !e.bare) { const d = Math.cos(a) > 0 ? v.x + 24 + e.ax - e.x : v.x - 24 - (e.w - e.ax) - e.x; this.n.slice(n0).forEach(q => q.x += d); this.extra.slice(x0).forEach(q => q.x += d); }
    this.bond(v, e, o.o || 1); return c; }
  box(v) { if (v.bare) return [v.x - 1, v.y - 1, v.x + 1, v.y + 1]; const u = /\^/.test(v.p) ? 12 : 6.6, d = /\d/.test(v.p.replace(/\^\d/, '').replace(/^\d+/, '')) ? 9 : 6.4; return [v.x - v.ax, v.y - u, v.x - v.ax + v.w, v.y + d]; }
  clip(v, dx, dy, own) { if (v.bare) return 0; const L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L, p = 3; let hx = v.hw + p, hy = 6.4 + p + .6; if (Math.abs(uy) < .12) return (ux > 0 ? v.w - v.ax : v.ax) + p; if (v.lp.some(q => q[0] === (uy < 0 ? 'u' : 'd')) && Math.abs(ux) < .1) hy += 6;
    /* a bond leaving toward the side where the label goes on must clear those letters */
    const side = ux > 0 ? v.w - v.ax : v.ax; if (side > hx + 2 && Math.abs(uy) < .75) hx = side + 2; return Math.min(Math.abs(hx / (ux || 1e-6)), Math.abs(hy / (uy || 1e-6))); }
  svg() { let o = '';
    for (const g of this.hl) { const B = [].concat(g).map(v => this.box(v)), a = Math.min(...B.map(b => b[0])) - 4, b = Math.min(...B.map(q => q[1])) - 4, c = Math.max(...B.map(q => q[2])) + 4, d = Math.max(...B.map(q => q[3])) + 4; o += `<rect x="${r1(a)}" y="${r1(b)}" width="${r1(c - a)}" height="${r1(d - b)}" rx="7" fill="#fff0a8" stroke="#e8c547" stroke-width="1.4"/>`; }
    for (const b of this.b) { if (b.hidden) continue; const A = this.n[b.a], B = this.n[b.b]; let dx = B.x - A.x, dy = B.y - A.y; const L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L, px = -uy, py = ux;
      const c = b.col || (A.bare && A.p === '*' && A.col !== 'k' ? A.col : B.bare && B.p === '*' && B.col !== 'k' ? B.col : A.col === B.col ? A.col : 'k');
      if (b.dots) { const mx = (Math.abs(dy) < 1 ? (A.x - A.ax + A.w + B.x - B.ax) / 2 : A.x), my = Math.abs(dy) < 1 ? A.y : (A.y + B.y) / 2, cc = b.dots, N = b.o; for (let i = 0; i < N; i++) { const q = (i - (N - 1) / 2) * 5.6; o += Math.abs(dy) < 1 ? dot(mx + q, my - 3.2, cc === 'R' ? 'r' : 'k') + dot(mx + q, my + 3.2, cc === 'k' ? 'k' : 'r') : dot(mx - 3.2, my + q) + dot(mx + 3.2, my + q); } continue; }
      const ca = this.clip(A, dx, dy), cb = this.clip(B, -dx, -dy), x1 = A.x + ux * ca, y1 = A.y + uy * ca, x2 = B.x - ux * cb, y2 = B.y - uy * cb, off = (k, s = 0) => line(x1 + px * k + ux * s, y1 + py * k + uy * s, x2 + px * k - ux * s, y2 + py * k - uy * s, 1.9, c);
      b.vis = Math.hypot(x2 - x1, y2 - y1); b.seg = [x1, y1, x2, y2];
      if (b.style === 'wedge') o += `<polygon points="${r1(x1)},${r1(y1)} ${r1(x2 + px * 3.6)},${r1(y2 + py * 3.6)} ${r1(x2 - px * 3.6)},${r1(y2 - py * 3.6)}" fill="${COL[c]}"/>`;
      else if (b.style === 'hash') { for (let i = 1; i <= 6; i++) { const f = i / 6, w = .8 + 2.8 * f, X = x1 + (x2 - x1) * f, Y = y1 + (y2 - y1) * f; o += line(X + px * w, Y + py * w, X - px * w, Y - py * w, 1.5, c); } }
      else if (b.style === 'hb') { const N = Math.round((b.vis - 5) / 5.4), q = (b.vis - 5) / b.vis; /* stops short of the lone pair on the second atom */ for (let i = 0; i <= N; i++) o += `<circle cx="${r1(x1 + (x2 - x1) * q * i / N)}" cy="${r1(y1 + (y2 - y1) * q * i / N)}" r="1.4" fill="${COL[b.col || 'r']}"/>`; }
      else if (b.gap) { /* a bond in front crosses this one: leave a break */ const [p, q] = b.gap, D = (x2 - x1) * (q.y - p.y) - (y2 - y1) * (q.x - p.x), f = ((p.x - x1) * (q.y - p.y) - (p.y - y1) * (q.x - p.x)) / D, g = 5.5 / b.vis, at = k => [x1 + (x2 - x1) * k, y1 + (y2 - y1) * k]; o += line(x1, y1, ...at(f - g), 1.9, c) + line(...at(f + g), x2, y2, 1.9, c); }
      else if (b.o === 1) o += off(0); else if (b.o === 3) o += off(0) + off(4.4, b.sh || 0) + off(-4.4, b.sh || 0);
      else if (b.inner) { const s = (b.inner[0] - A.x) * px + (b.inner[1] - A.y) * py > 0 ? 1 : -1; o += off(0) + off(s * 4.6, 4); } else if (b.side) o += off(0) + off(b.side * 4.6, b.full ? 0 : 3.5); else o += off(2.4) + off(-2.4); }
    for (const v of this.n) { if (!v.bare) o += text(v.x - v.ax, v.y, v.label); const P = { u: [0, -11.6, 3.2, 0], d: [0, 11.6, 3.2, 0], l: [-(v.ax + 4.6), 0, 0, 3.2], r: [v.w - v.ax + 4.6, 0, 0, 3.2] };
      for (const [d, c] of v.lp) { const q = P[d]; o += dot(v.x + q[0] - q[2], v.y + q[1] - q[3], c) + dot(v.x + q[0] + q[2], v.y + q[1] + q[3], c); } for (const [d, c] of v.one) { const q = P[d]; o += dot(v.x + q[0], v.y + q[1], c); } }
    for (const e of this.extra) o += text(e.x, e.y, e.s, e.f); for (const d of this.deco) o += d(this); return o; }
  bb() { const B = this.n.map(v => { const b = this.box(v); for (const [d] of [...v.lp, ...v.one]) { if (d === 'u') b[1] = Math.min(b[1], v.y - 14); if (d === 'd') b[3] = Math.max(b[3], v.y + 14); if (d === 'l') b[0] -= 7; if (d === 'r') b[2] += 7; } return b; }).concat(this.extra.map(e => [e.x, e.y - 6, e.x + width(e.s.replace(/![a-z]/g, ''), e.f), e.y + 6]), this.b.filter(b => b.o === 3).map(b => { const p = [b.a, b.b].map(i => this.n.find(v => v.id === i || v === i)); return p[0] && p[1] ? [Math.min(p[0].x, p[1].x), Math.min(p[0].y, p[1].y) - 6, Math.max(p[0].x, p[1].x), Math.max(p[0].y, p[1].y) + 6] : [0, 0, 0, 0]; }), this.pad || []); return [Math.min(...B.map(b => b[0])), Math.min(...B.map(b => b[1])), Math.max(...B.map(b => b[2])), Math.max(...B.map(b => b[3]))]; }
  graph() { return { atoms: this.n.filter(v => !v.punct).map(v => ({ id: v.id, l: v.p, hs: v.hs, lp: v.lp.length, one: v.one.length })), bonds: this.b.filter(b => b.style !== 'hb').map(b => [b.a, b.b, b.arom || b.o]) }; }
  /* overlap check: label boxes against each other and bonds against labels */
  clash() { const out = [], L = this.n.filter(v => !v.bare).map(v => [v.p, this.box(v), v.id]).concat(this.extra.map(e => ['#' + e.s, [e.x, e.y - 5, e.x + width(strip(e.s), e.f), e.y + 5], -1]));
    for (let i = 0; i < L.length; i++) for (let j = i + 1; j < L.length; j++) { const a = L[i][1], b = L[j][1], ox = Math.min(a[2], b[2]) - Math.max(a[0], b[0]), oy = Math.min(a[3], b[3]) - Math.max(a[1], b[1]); if (ox > .3 && oy > .3) out.push(`${L[i][0]} x ${L[j][0]}`); }
    for (const b of this.b) if (b.seg) { if (b.vis < 7) out.push('short bond ' + this.n[b.a].p + '-' + this.n[b.b].p + ' ' + r1(b.vis)); for (const [p, q, id] of L) { if (id === b.a || id === b.b) continue; for (let i = 0; i <= 12; i++) { const X = b.seg[0] + (b.seg[2] - b.seg[0]) * i / 12, Y = b.seg[1] + (b.seg[3] - b.seg[1]) * i / 12; if (X > q[0] - 1 && X < q[2] + 1 && Y > q[1] - 1 && Y < q[3] + 1) { out.push('bond ' + this.n[b.a].p + '-' + this.n[b.b].p + ' over ' + p); break; } } } } return out; }
}
function parse(s) { const T = []; let i = 0, b = '', sep = false, bc;
  while (i < s.length) { const c = s[i]; let m;
    if (c === ' ') { sep = true; i++; continue; }
    if (c === '{') { let d = 1, j = i + 1; while (d) { if (s[j] === '{') d++; if (s[j] === '}') d--; j++; } const q = s.slice(i + 1, j - 1), k = q.match(/^(\^\^|__|[:.^_ud]) ([\s\S]*)$/), t = T[T.length - 1]; if (k[1] === ':' || k[1] === '.') { const z = k[2].match(/^([udlr]+)(?:!(\w))?$/); t.a.push({ k: k[1], s: z[1], c: z[2] || 'k' }); } else t.a.push({ k: k[1], s: k[2] }); i = j; continue; }
    if ((m = s.slice(i).match(/^(:{1,3})(?:!([rR]))?/))) { b = m[1]; bc = m[2]; i += m[0].length; continue; }
    if (/[-=#]/.test(c)) { b = c; i++; continue; }
    m = s.slice(i).match(/^(?:\^\d*[+-]|[A-Za-z0-9'′″~*|()\[\]\/_&]|![rgbopkm])+/); if (!m) throw Error('parse ' + s + ' at ' + i); let t = m[0], free = false; if (t[0] === '&') { free = true; t = t.slice(1); }
    T.push({ t, b, sep, free, bc, a: [] }); b = ''; bc = undefined; sep = false; i += m[0].length; }
  return T; }
/* ---- laying out molecules, plus signs, arrows and words in rows ---- */
const mol = f => { const m = new Mol(); if (typeof f === 'string') m.chain(f, 0, 0); else f(m); return m; };
const isMol = x => x instanceof Mol;
function item(x) { // -> {bb, svg(dx,dy), mols, cap}
  if (typeof x === 'string') x = { m: mol(x) }; if (isMol(x)) x = { m: x };
  if (x.m && !isMol(x.m)) x.m = mol(x.m);
  if (x.m) { const s = x.m.svg(); return { bb: x.m.bb(), s, mols: [x.m], cap: x.cap }; }
  if (x.t !== undefined) { const f = x.f || FS, w = width(strip(x.t).replace(/\//g, ''), f); return { bb: [0, -7, w, 7], s: text(0, 0, x.t, f), mols: [], cap: x.cap, tx: x.t }; }
  if (x.ar !== undefined) { const f = 13, W = Math.max(x.w || 46, ...[].concat(x.ar || [], x.bot || []).map(q => width(q.replace(/\//g, ''), f) + 14)); let s = ''; const top = [].concat(x.ar || []), bot = [].concat(x.bot || []);
    const hd = (X, Y, d, half) => `<polygon points="${half ? `${r1(X)},${r1(Y + (d > 0 ? .9 : -.9))} ${r1(X - d * 9)},${r1(Y - d * 4.6)} ${r1(X - d * 9)},${r1(Y + (d > 0 ? .9 : -.9))}` : `${r1(X)},${r1(Y)} ${r1(X - d * 9)},${r1(Y - 4.4)} ${r1(X - d * 9)},${r1(Y + 4.4)}`}" fill="${INK}"/>`;
    if (x.eq) s += line(1, -3, W - 6, -3) + hd(W, -3, 1, 1) + line(6, 3, W - 1, 3) + hd(0, 3, -1, 1); else s += line(1, 0, W - 7, 0) + hd(W, 0, 1);
    const e = x.eq ? 4 : 0; top.forEach((q, i) => s += text((W - width(q.replace(/\//g, ''), f)) / 2, -13 - e - (top.length - 1 - i) * 15, q, f)); bot.forEach((q, i) => s += text((W - width(q.replace(/\//g, ''), f)) / 2, 13 + e + i * 15, q, f));
    return { bb: [0, top.length ? -20 - e - (top.length - 1) * 15 : -5, W, bot.length ? 20 + e + (bot.length - 1) * 15 : 5], s, mols: [], isAr: 1 }; }
  if (x.row) return Object.assign(row(x.row, x), { cap: x.cap });
  if (x.gap !== undefined) return { bb: [0, 0, x.gap, 0], s: '', mols: [], sp: 1 };
  throw Error('item'); }
const mv = (s, dx, dy) => `<g transform="translate(${r1(dx)} ${r1(dy)})">${s}</g>`;
function row(L, o = {}) { const I = L.map(item), g = o.g === undefined ? 14 : o.g; let x = 0, s = '', top = 0, bot = 0; const capf = 14; const capY = Math.max(...I.map(q => q.bb[3])) + 20; const mols = [], slots = [];
  I.forEach((q, i) => { const w = q.bb[2] - q.bb[0], cw_ = q.cap ? Math.max(...[].concat(q.cap).map(c => width(strip(c).replace(/\//g, ''), capf))) : 0, W = Math.max(w, cw_); if (i) x += g; const dx = x + (W - w) / 2 - q.bb[0]; s += mv(q.s, dx, 0); slots.push([x, W, dx]); top = Math.min(top, q.bb[1]); bot = Math.max(bot, q.bb[3]);
    if (q.cap) [].concat(q.cap).forEach((c, k) => { const ww = width(strip(c).replace(/\//g, ''), capf); s += text(x + (W - ww) / 2, capY + k * 18, c, capf); bot = Math.max(bot, capY + k * 18 + 8); }); x += W; mols.push(...q.mols); });
  return { bb: [0, top, x, bot], s, mols, slots }; }
/* rows under each other; o.x = left edges, or o.cols = line the items up in columns */
function rows(R, o = {}) { let y = 0, s = '', W = 0; const mols = []; let Q;
  if (o.cols) { const I = R.map(r => r.map(item)), n = Math.max(...I.map(r => r.length)), f = 14, cwid = q => q.cap ? Math.max(...[].concat(q.cap).map(c => width(strip(c), f))) : 0, w = [...Array(n)].map((_, c) => Math.max(...I.map(r => r[c] ? Math.max(r[c].bb[2] - r[c].bb[0], cwid(r[c])) : 0)));
    Q = I.map(r => { let x = 0, t = '', top = 0, bot = 0; const cy = Math.max(...r.map(q => q.bb[3])) + 20, m = []; r.forEach((q, c) => { const al = (o.cols[c] || 'c'), iw = q.bb[2] - q.bb[0], dx = x + (al === 'l' ? 0 : (w[c] - iw) / 2) - q.bb[0]; t += mv(q.s, dx, 0); top = Math.min(top, q.bb[1]); bot = Math.max(bot, q.bb[3]); if (q.cap) [].concat(q.cap).forEach((k, z) => { const ww = width(strip(k), f); t += text(x + (w[c] - ww) / 2, cy + z * 18, k, f); bot = Math.max(bot, cy + z * 18 + 8); }); x += w[c] + (o.g || 22); m.push(...q.mols); }); return { bb: [0, top, x - (o.g || 22), bot], s: t, mols: m }; }); }
  else Q = R.map(r => row(r, o));
  const full = Math.max(...Q.map(q => q.bb[2])); Q.forEach((q, i) => { if (i) y += (o.v || 22); y -= q.bb[1]; const x = o.x ? o.x(Q, i) : o.cols ? 0 : (full - q.bb[2]) / 2; s += mv(q.s, x, y); W = Math.max(W, x + q.bb[2]); y += q.bb[3]; mols.push(...q.mols); });
  return { bb: [0, 0, W, y], s, mols }; }
module.exports = { FONT, INK, FS, SC, COL, Mol, mol, item, row, rows, text, line, dot, width, strip, r1, mv, esc };
