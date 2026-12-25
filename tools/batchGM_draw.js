/* Batch GM: redrawn pictures for 1.3 (dot pairing), 1.5 (ball-and-stick models, shape table, CO2/H2O dipoles) and 13.4 (sulfonylureas).
   node tools/batchGM_draw.js [outdir]  -> <outdir>/*.svg and <outdir>/graphs.json (atoms and bonds of the drug structures) */
const fs = require('fs'), path = require('path'), E = require('./batchGG_engine.js'), PF = require('./printfix.js');
const { Mol, row, rows, text, line, dot, width, r1, COL, INK, FONT } = E, dir = process.argv[2] || path.join(__dirname, '..', 'figures', 'batchGM'); fs.mkdirSync(dir, { recursive: true });
const G = {}, rad = d => d * Math.PI / 180;
const save = (n, bb, s, k = 1) => { const p = 5, [a, b, c, d] = bb, w = c - a + 2 * p, h = d - b + 2 * p; fs.writeFileSync(path.join(dir, n + '.svg'), PF.fixSvg(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${r1(a - p)} ${r1(b - p)} ${r1(w)} ${r1(h)}" width="${Math.round(w * k)}" height="${Math.round(h * k)}" role="img">${s}</svg>`)); };
const mid = (x, y, s, f = 16, c = 'k') => text(x - width(s, f) / 2, y, s, f, c);

/* 1.3: unpaired electrons pair up */
{ const P = { t: '+' }, A = { ar: '', w: 74 };
  const h2s = (() => { const m = new Mol(), c = m.chain('H:!RS{: ur}{d :H}', 0, 0), b = m.b.find(q => q.dots === 'k'), s = c.last; m.deco.push(q => { const lo = q.n[b.b], my = (s.y + lo.y) / 2; return dot(s.x - 3.2, my, 'r') + dot(s.x + 3.2, my, 'r'); }); return m; })();
  const f = rows([['H{. r!r}', P, 'Br{: udr}{. l!r}', A, 'H:!RBr{: udr}'], [{ row: [{ t: '2' }, 'H{. r!r}'], g: 5 }, P, 'S{: ur}{. ld!r}', A, h2s], ['N{: l}{. udr!r}', P, 'N{: r}{. udl!r}', A, 'N{: l}:::!RN{: r}']], { cols: ['c', 'c', 'c', 'c', 'c'], g: 24, v: 30 });
  save('dot-pairing', f.bb, f.s, .95); }

/* 1.5: ball-and-stick models */
const EL = { Be: ['#d8efb8', '#7fae4a', INK], Cl: ['#b9ecc0', '#3d9a55', INK], B: ['#ffdcd6', '#e08f86', INK], F: ['#eef7b6', '#a9bf3f', INK], C: ['#8b949c', '#2f363c', '#ffffff'], O: ['#ff9a8c', '#b3261e', '#ffffff'], H: ['#ffffff', '#c3c9d1', INK], N: ['#9db9ff', '#2447b2', '#ffffff'] };
const model = (n, A, B) => { const u = [...new Set(A.map(a => a[0]))]; let s = '<defs>' + u.map(e => `<radialGradient id="g${e}" cx=".36" cy=".32" r=".75"><stop offset="0" stop-color="${EL[e][0]}"/><stop offset="1" stop-color="${EL[e][1]}"/></radialGradient>`).join('') + '</defs>';
  const st = (a, b, o) => { const dx = b[1] - a[1], dy = b[2] - a[2], L = Math.hypot(dx, dy), px = -dy / L * o, py = dx / L * o; return ['#6f7a86', '#c9d0d8'].map((c, i) => `<line x1="${r1(a[1] + px)}" y1="${r1(a[2] + py)}" x2="${r1(b[1] + px)}" y2="${r1(b[2] + py)}" stroke="${c}" stroke-width="${i ? 5 : 8}"/>`).join(''); };
  for (const [i, j, o] of B) s += o === 2 ? st(A[i], A[j], -7) + st(A[i], A[j], 7) : st(A[i], A[j], 0);
  for (const [e, x, y, r] of A) s += `<circle cx="${x}" cy="${y}" r="${r}" fill="url(#g${e})" stroke="${EL[e][1]}" stroke-width="1.2"/>` + `<text x="${x}" y="${r1(y + 5.8)}" text-anchor="middle" font-family="${FONT}" font-size="16" font-weight="700" fill="${EL[e][2]}">${e}</text>`;
  save(n, [Math.min(...A.map(a => a[1] - a[3])), Math.min(...A.map(a => a[2] - a[3])), Math.max(...A.map(a => a[1] + a[3])), Math.max(...A.map(a => a[2] + a[3]))], s); };
const at = (e, L, d, r) => [e, r1(L * Math.cos(rad(d))), r1(L * Math.sin(rad(d))), r];
model('model-becl2', [['Be', 0, 0, 17], at('Cl', 62, 180, 21), at('Cl', 62, 0, 21)], [[0, 1], [0, 2]]);
model('model-bf3', [['B', 0, 0, 18], at('F', 56, -90, 18), at('F', 56, 30, 18), at('F', 56, 150, 18)], [[0, 1], [0, 2], [0, 3]]);
model('model-ch2o', [['C', 0, 0, 20], at('O', 58, -90, 19), at('H', 52, 30, 14), at('H', 52, 150, 14)], [[0, 1, 2], [0, 2], [0, 3]]);
model('model-nh3', [at('H', 50, 158, 14), at('H', 50, 22, 14), ['N', 0, 0, 22], at('H', 50, 78, 15)], [[2, 0], [2, 1], [2, 3]]);
model('model-h2o', [['O', 0, 0, 23], at('H', 52, 37.5, 14), at('H', 52, 142.5, 14)], [[0, 1], [0, 2]]);

/* 1.5: general shapes; A = central atom, X = atom bonded to it, yellow lobe = lone pair */
const SH = { linear: { x: [[180], [0]], ang: [-178, -2, 26], t: '180°', at: [0, -38], name: ['Linear'] },
  planar: { x: [[-90], [30], [150]], ang: [-78, 18, 25], t: '120°', at: [44, -20], name: ['Trigonal planar'] },
  bent3: { x: [[30], [150]], lp: [-90], ang: [42, 138, 24], t: '<120°', at: [0, 39], name: ['Bent or angular'] },
  tetra: { x: [[-90], [22], [168, 'hash'], [112, 'wedge']], ang: [-78, 10, 25], t: '109.5°', at: [48, -22], name: ['Tetrahedral'] },
  pyramid: { x: [[22], [160, 'hash'], [98, 'wedge']], lp: [-90], ang: [33, 86, 24], t: '<109.5°', at: [52, 42], name: ['Trigonal pyramidal'] },
  bent4: { x: [[37], [143]], lp: [-125, -55], ang: [49, 131, 24], t: '<109.5°', at: [0, 41], name: ['Bent or angular'] } };
const shape = (k, X, Y) => { const q = SH[k], m = new Mol(), L = 44, A = m.node('A', X, Y); let s = '';
  for (const a of q.lp || []) { const c = rad(a), at2 = d => [X + d * Math.cos(c), Y + d * Math.sin(c)], [ex, ey] = at2(27); s += `<g transform="translate(${r1(ex)} ${r1(ey)}) rotate(${a + 90})"><path d="M0 16C-7 7 -13 0 -13 -7A13 13 0 0 1 13 -7C13 0 7 7 0 16Z" fill="#ffe680" stroke="#b58a00" stroke-width="1.4"/><circle cx="-4" cy="-6" r="2.1" fill="${INK}"/><circle cx="4" cy="-6" r="2.1" fill="${INK}"/></g>`; }
  for (const [a, st] of q.x) m.bond(A, m.node('X', X + L * Math.cos(rad(a)), Y + L * Math.sin(rad(a))), 1, { style: st });
  const [a0, a1, R] = q.ang, p = (a, r = R) => [r1(X + r * Math.cos(rad(a))), r1(Y + r * Math.sin(rad(a)))];
  s += `<path d="M${p(a0)}A${R} ${R} 0 0 1 ${p(a1)}" fill="none" stroke="${COL.r}" stroke-width="1.8"/>`;
  return s + m.svg() + mid(X + q.at[0], Y + q.at[1], q.t, 14, 'r'); };
const ext = { tetra: [-52, -54, 76, 82], pyramid: [-52, -48, 82, 82], bent3: [-58, -48, 58, 82] };
for (const [k, n] of [['tetra', 'shape-tetrahedral'], ['pyramid', 'shape-trigonal-pyramid'], ['bent3', 'shape-bent']]) save(n, ext[k], shape(k, 0, 0) + mid((ext[k][0] + ext[k][2]) / 2, 72, SH[k].name[0], 15, 'g'));
{ const X = [0, 104, 278, 452, 626], Y = [0, 62, 160, 316, 472], C = (i, j) => [(X[i] + X[i + 1]) / 2, Y[j]]; let s = `<rect x="0" y="0" width="626" height="62" fill="#e6ebf6"/><rect x="0" y="62" width="104" height="410" fill="#fff4cc"/>`;
  for (const x of X) s += line(x, 0, x, 472, 1.4, '#9aa7ba'); for (const y of Y) s += line(0, y, 626, y, 1.4, '#9aa7ba');
  s += mid(52, 14, 'Bonds +', 14) + mid(52, 31, 'lone pairs', 14) + mid(52, 48, 'around A', 14) + ['0 lone pairs', '1 lone pair', '2 lone pairs'].map((t, i) => mid(C(i + 1, 0)[0], 31, t, 16)).join('') + ['2', '3', '4'].map((t, i) => mid(52, (Y[i + 1] + Y[i + 2]) / 2, t, 22)).join('');
  const cell = (k, i, j, dy) => { const [x, y] = C(i, j); s += shape(k, x + (k === 'tetra' ? -8 : k === 'pyramid' ? -10 : 0), y + dy) + mid(x, Y[j + 1] - 15, SH[k].name[0], 15, 'g'); };
  cell('linear', 1, 1, 54); cell('planar', 1, 2, 68); cell('bent3', 2, 2, 58); cell('tetra', 1, 3, 66); cell('pyramid', 2, 3, 60); cell('bent4', 3, 3, 60);
  save('shape-table', [0, 0, 626, 472], s); }

/* 1.5: CO2 is nonpolar, H2O is polar */
{ const arr = (x1, y1, x2, y2, c, w) => { const a = Math.atan2(y2 - y1, x2 - x1), k = Math.cos(a), n = Math.sin(a), h = 6 + w * 2.2, X = x1 + 6 * k, Y = y1 + 6 * n; return line(x1, y1, x2 - h * k, y2 - h * n, w, c) + line(X - 5 * n, Y + 5 * k, X + 5 * n, Y - 5 * k, w, c) + `<polygon points="${r1(x2)},${r1(y2)} ${r1(x2 - h * k - h * .45 * n)},${r1(y2 - h * n + h * .45 * k)} ${r1(x2 - h * k + h * .45 * n)},${r1(y2 - h * n - h * .45 * k)}" fill="${c}"/>`; };
  const RED = '#b3261e', BLUE = '#1f4e9e', m = new Mol(), a = m.node('O!r', 66, 74), b = m.node('C', 130, 74), c = m.node('O!r', 194, 74); m.bond(a, b, 2); m.bond(b, c, 2); a.lp = [['u', 'k'], ['d', 'k']]; c.lp = [['u', 'k'], ['d', 'k']];
  const o = m.node('O!r', 380, 56), q = 60, d = 52.5, h1 = m.node('H', 380 - q * Math.sin(rad(d)), 56 + q * Math.cos(rad(d))), h2 = m.node('H', 380 + q * Math.sin(rad(d)), 56 + q * Math.cos(rad(d))); m.bond(o, h1); m.bond(o, h2); m.bond(a, a, 1, { hidden: 1 }); m.b.pop();
  o.lp = [['l', 'k'], ['r', 'k']];
  let s = m.svg() + mid(130, 10, 'Nonpolar: CO2', 17, 'g') + mid(390, 10, 'Polar: H2O', 17, 'r');
  s += arr(119, 50, 79, 50, RED, 2) + arr(141, 50, 181, 50, RED, 2);
  const u = [Math.sin(rad(d)), -Math.cos(rad(d))], pt = (t, off, sg) => [380 + sg * (-(q - t) * u[0] - off * -u[1]), 56 + (q - t) * -u[1] + off * -u[0]];
  for (const sg of [1, -1]) { const p = (t) => { const bx = 380 - sg * (q - t) * u[0], by = 56 + (q - t) * Math.cos(rad(d)); return [bx + sg * 15 * Math.cos(rad(d)) * 1, by + 15 * Math.sin(rad(d))]; }; const [x1, y1] = p(10), [x2, y2] = p(44); s += arr(x1, y1, x2, y2, RED, 2); }
  s += arr(478, 100, 478, 42, BLUE, 3) + mid(478, 118, 'net dipole', 14, 'b') + mid(130, 128, 'linear', 15, 'm') + mid(130, 147, 'dipoles cancel: no net dipole', 15, 'm') + mid(380, 128, 'bent', 15, 'm') + mid(390, 147, 'dipoles do not cancel', 15, 'm');
  save('co2-h2o-dipoles', [-12, 0, 516, 156], s); }

/* 13.4: three sulfonylureas; the shaded part is the same in all three */
{ const drug = (n, f) => { const m = new Mol(); f(m); G[n] = m.graph(); return m; };
  const benz = (m, x, y) => m.ring(x, y, 28, 6, { start: 0, dbl: [1, 3, 5] });
  const urea = (m, r, tail) => { const c = m.chain('S{u =O}{d =O}-NH-C{u =O}-NH' + tail, r[0].x + 26, r[0].y); m.bond(r[0], c.first); m.hl.push(m.n.filter(v => v.id >= c.first.id && v.id <= c.all[3].id)); return c; };
  const left = (m, r, s) => { const v = m.chain(s, r[3].x - 30, r[3].y, { last: 1 }); m.bond(v.last, r[3]); };
  const tol = drug('tolbutamide', m => { const r = benz(m, 0, 0); left(m, r, 'H3C'); urea(m, r, '-(CH2)3-CH3'); }), chl = drug('chlorpropamide', m => { const r = benz(m, 0, 0); left(m, r, 'Cl'); urea(m, r, '-(CH2)2-CH3'); });
  const gly = drug('glyburide', m => { const r = benz(m, 0, 0), c = m.chain('C{u =O}-NH-CH2-CH2', r[3].x - 52, 0, { last: 1 }); m.bond(c.last, r[3]); const k = c.first, q = m.ring(k.x - 54, 14, 28, 6, { start: -30, dbl: [0, 2, 4] }); m.bond(k, q[0]); const o = m.chain('O-CH3', q[1].x + 24, q[1].y + 15); m.bond(q[1], o.first); /* Cl on C5: C1 = q[0] (C=O), C2 = q[1] (OCH3) */ m.bond(q[4], m.node('Cl', q[4].x - 25, q[4].y - 14));
    const u = urea(m, r, ''), z = m.ring(u.last.x + 72, 0, 28, 6, { start: 0 }); m.bond(u.last, z[3]); });
  const f = rows([[{ m: tol, cap: 'Tolbutamide (first generation)' }], [{ m: chl, cap: 'Chlorpropamide (first generation)' }], [{ m: gly, cap: 'Glyburide (second generation)' }]], { v: 16 });
  save('sulfonylureas', f.bb, f.s);
  for (const [n, m] of [['tol', tol], ['chl', chl], ['gly', gly]]) { const k = m.clash(); if (k.length) console.log(n, k.join('; ')); } }
fs.writeFileSync(path.join(process.env.GRAPHS || dir, 'graphs.json'), JSON.stringify(G));
