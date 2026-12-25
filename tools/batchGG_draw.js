/* Batch GG: the small structures of Chapters 1 to 7, redrawn from data, plus the alcohol map (4.5) and the coenzyme (5.4).
   node tools/batchGG_draw.js [outdir]  -> <outdir>/figures/batchGG/*.svg and <outdir>/batchGG_graphs.json (atoms and bonds, for batchGG_verify.py) */
const fs = require('fs'), path = require('path'), E = require('./batchGG_engine.js'), { Mol, mol, row, rows, text, line, dot, width, r1, COL, INK, SC, FS } = E;
const OUT = process.argv[2] || '.', D = {}, G = {};
const PLUS = { t: '+' }, ar = (top, bot, w) => ({ ar: top || '', bot, w }), eq = (top, bot) => ({ ar: top || '', bot, eq: 1, w: 50 }), T = (t, f) => ({ t, f }), C = (m, cap) => ({ m, cap }), NR = T('no reaction');
const fig = (n, x, o = {}) => { D[n] = { x: typeof x === 'string' ? E.item(x) : x instanceof Mol || x.m || x.t ? E.item(x) : x, o }; };
const R = (n, L, o) => fig(n, row(L, o), o), RR = (n, L, o) => fig(n, rows(L, o), o), free = f => mol(f);
const rad = d => d * Math.PI / 180;
/* atoms: [label, x, y, options]; bonds: [i, j, order, options]; U = 34 px */
const F = (A, B, o = {}) => free(m => { const U = o.u || 34; for (const [l, x, y, q] of A) { if (/ /.test(l) || /[{]/.test(l)) { const c = m.chain(l, x * U, y * U, q); m.n._ = m.n._ || []; m.n._.push(q && q.last ? c.last : c.first); } else { const v = m.node(l, x * U, y * U, q); m.n._ = m.n._ || []; m.n._.push(v); } } for (const [i, j, r, q] of B) m.bond(m.n._[i], m.n._[j], r || 1, q); if (o.f) o.f(m, m.n._, U); });
const dash = (x, y, rx, ry, c = 'r') => m => { (m.pad = m.pad || []); return `<ellipse cx="${r1(x)}" cy="${r1(y)}" rx="${rx}" ry="${ry}" fill="none" stroke="${COL[c]}" stroke-width="1.6" stroke-dasharray="5 4"/>`; };
const oval = (m, x, y, rx, ry, c) => { m.deco.push(dash(x, y, rx, ry, c)); (m.pad = m.pad || []).push([x - rx - 1, y - ry - 1, x + rx + 1, y + ry + 1]); };
const tip = (x, y, ang, s = 8, c = INK) => { const a = rad(ang), q = (d, w) => `${r1(x - Math.cos(a) * d - Math.sin(a) * w)},${r1(y - Math.sin(a) * d + Math.cos(a) * w)}`; return `<polygon points="${r1(x)},${r1(y)} ${q(s, s * .48)} ${q(s, -s * .48)}" fill="${c}"/>`; };
const arr = (x1, y1, x2, y2, c = INK, w = 1.9, cross) => { const a = Math.atan2(y2 - y1, x2 - x1), k = 6; let s = line(x1, y1, x2 - k * Math.cos(a), y2 - k * Math.sin(a), w, c) + tip(x2, y2, a * 180 / Math.PI, 9, c); if (cross) { const X = x1 + 5 * Math.cos(a), Y = y1 + 5 * Math.sin(a); s += line(X - 5 * Math.sin(a), Y + 5 * Math.cos(a), X + 5 * Math.sin(a), Y - 5 * Math.cos(a), w, c); } return s; };
const quad = (x1, y1, cx, cy, x2, y2, c = INK) => { const a = Math.atan2(y2 - cy, x2 - cx); return `<path d="M${r1(x1)} ${r1(y1)}Q${r1(cx)} ${r1(cy)} ${r1(x2 - 5 * Math.cos(a))} ${r1(y2 - 5 * Math.sin(a))}" fill="none" stroke="${c}" stroke-width="1.9"/>` + tip(x2, y2, a * 180 / Math.PI, 8.5, c); };
const deco = (m, s, bb) => { m.deco.push(() => s); (m.pad = m.pad || []).push(bb); return m; };

/* ---------- 1.2 ---------- */
const FL = 'F{: udl}', FR = 'F{: udr}', P2 = 'p597054-', P4 = 'p597056-';
R(P2 + 17, ['H{. r}', { gap: 90 }, 'H{. l}']); fig(P2 + 18, 'H:H'); fig(P2 + 19, 'H-H');
R(P2 + 20, [FL + '{. r}', { gap: 70 }, FR + '{. l}']);
const DG = { dg: [36, 36, 36] };
fig(P2 + 21, free(m => { const c = m.chain(FL + ':' + FR, 0, 0, DG), [a, b] = c.all; oval(m, a.x, 0, 31, 29); oval(m, b.x, 0, 31, 29); })); fig(P2 + 22, FL + '-' + FR);
R(P2 + 23, ['H{. r}', { gap: 70 }, FR + '{. l}']);
R(P2 + 24, [free(m => { const c = m.chain('H:' + FR, 0, 0, DG), [a, b] = c.all; oval(m, a.x, 0, 31, 29); oval(m, b.x, 0, 31, 29); }), T('or'), 'H-' + FR], { g: 26 });
R(P2 + 25, [{ row: ['Cl{: udl}{. r}', PLUS, 'Cl{: udr!r}{. l!r}'], cap: ['chlorine', 'atoms'] }, ar('', '', 60), C('Cl{: udl}:!rCl{: udr!r}', ['chlorine', 'molecule'])]);
R(P2 + 26, ['H{. r!r}', PLUS, 'Br{: udr}{. l!r}', ar('', '', 60), 'H:!RBr{: udr}']);
fig(P2 + 27, 'Cl{: udl}:' + FR); fig(P2 + 28, 'H:I{: udr}');
R(P2 + 29, ['H{. r}', PLUS, 'O{: ud}{. lr}', PLUS, 'H{. l}', ar('', '', 50), 'H:O{: ud}:H']); fig(P2 + 30, row([C('H-O{: ud}-H', 'Water')]));
fig(P2 + 31, 'H:C{u :H}{d :H}:H'); fig(P2 + 32, 'H-C{u H}{d H}-H');
RR(P2 + 33, [[C('H-C{u H}{d H}-H', 'Group 14'), C('H-N{: u}{d H}-H', 'Group 15')], [C('H-O{: ud}-H', 'Group 16'), C('H-' + FR, 'Group 17')]], { cols: 'cc', g: 50, v: 26 });
fig(P2 + 35, FL + '-O{: ud}-' + FR); fig(P2 + 36, 'Cl{: udl}-N{: u}{d Cl{: dlr}}-Cl{: udr}');
/* ---------- 1.3 ---------- */
fig(P4 + 40, 'F-O-F'); fig(P4 + 41, 'H-C-N'); fig(P4 + 42, FL + '-O-' + FR); fig(P4 + 43, 'H-C-N{: udr}'); fig(P4 + 44, FL + '-O{: ud}-' + FR); fig(P4 + 45, 'H-C-N{: udr}');
RR(P4 + 46, [[free(m => { const c = m.chain('H-C-N{: udr}', 0, 0), [, a, b] = c.all, X = (a.x + b.x) / 2; deco(m, quad(b.x - 2, -17, X + 1, -29, X - 2, -5) + quad(b.x - 2, 17, X + 1, 29, X - 2, 5), [0, -28, 0, 28]); })], [T('gives', 14)], ['H-C#N{: r}']], { v: 12 });
const CO2 = 'O{: udl}:C:O{: udr}', ring3 = (m, c) => c.all.forEach((v, i) => oval(m, v.x, 0, 31, 29, i === 1 ? 'b' : 'r'));
fig(P4 + 47, free(m => { const c = m.chain(CO2, 0, 0, DG), x = c.all[1].x; ring3(m, c); m.extra.push({ x: x - width('only 4 e^-', 15) / 2, y: -72, s: 'only 4 e^-', f: 15 }); deco(m, arr(x, -62, x, -31), [x, -80, x, 0]); }));
fig(P4 + 48, free(m => { const c = m.chain(CO2, 0, 0, DG), [a, b, d] = c.all; ring3(m, c); deco(m, quad(a.x + 4, -17, a.x + 22, -48, a.x + 24, -9) + quad(d.x - 4, 17, d.x - 22, 48, d.x - 24, 9), [0, -36, 0, 36]); }));
fig(P4 + 49, free(m => { const c = m.chain('O{: ul}::C::O{: ur}', 0, 0, DG), [a, b, d] = c.all; c.all.forEach((v, i) => oval(m, v.x, 0, 32, 29, i === 1 ? 'b' : 'r')); m.extra.push({ x: b.x - width('8 e^-', 15) / 2, y: 80, s: '8 e^-', f: 15 }); deco(m, arr(b.x - 14, 70, a.x + 4, 33) + arr(b.x, 68, b.x, 33) + arr(b.x + 14, 70, d.x - 4, 33), [b.x, 0, b.x, 88]); }));
const CO2L = 'O{: ul}=C=O{: ur}'; fig(P4 + 50, CO2L);
R(P4 + 52, ['N{: l}:::N{: r}', T('or'), 'N{: l}#N{: r}'], { g: 40 });
fig(P4 + 54, free(m => { const c = m.chain('O{: ul}::O{: ur}', 0, 0, DG), [a, b] = c.all; oval(m, a.x, 0, 32, 29, 'g'); oval(m, b.x, 0, 32, 29, 'r'); })); fig(P4 + 55, 'O{: ul}=O{: ur}');
fig(P4 + 56, free(m => { const c = m.chain('H:C{d :H}::C{d :H}:H', 0, 0, DG), a = c.all[1], b = c.all[2]; oval(m, a.x, 0, 32, 18.5, 'r'); oval(m, b.x, 0, 32, 18.5, 'g'); }));
fig(P4 + 57, 'H:C{d :H}=C{d :H}:H'); fig(P4 + 58, 'H-C{d H}=C{d H}-H'); fig(P4 + 59, 'H-N{: u}=N{: u}-H'); fig(P4 + 60, 'H-N#N-H'); fig(P4 + 61, 'H-N{: u}#N{: u}-H');
fig(P4 + 62, 'O{: udl}-N{: u}-Cl{: udr}'); fig(P4 + 63, 'O{: udl}-N{: u}=Cl{: udr}'); const NOCl = 'O{: ud}=N{: u}-Cl{: udr}'; fig(P4 + 64, NOCl);
/* ---------- 1.4 polarity ---------- */
R('p597057-68', [C('H{^ δ^+}-Cl{^ δ^-}', '(a)'), C(free(m => { const a = m.node('H', 0, 0), b = m.node('Cl', 46, 0); m.free2 = 1; deco(m, arr(-5, -20, 53, -20, INK, 1.9, 1), [0, -27, 50, 0]); }), '(b)')], { g: 70 });
const RD = COL.r;
R('p597057-74', [C(free(m => { const o = m.node('O', 0, 0), h = m.node('H', -32, 34), i = m.node('H', 32, 34); m.bond(o, h); m.bond(o, i); deco(m, dot(-8.6, -9.6) + dot(-13, -5) + dot(8.6, -9.6) + dot(13, -5) + arr(-44, 20, -23, -3, RD, 1.9, 1) + arr(44, 20, 23, -3, RD, 1.9, 1), [-48, -16, 48, 0]); o.lpn = 2; }), ['Polar molecule? yes', '(a)']), C(free(m => { const c = m.chain(CO2L, 0, 0), [a, b, d] = c.all; deco(m, arr(b.x - 5, -25, a.x - 5, -25, RD, 1.9, 1) + arr(b.x + 5, -25, d.x + 5, -25, RD, 1.9, 1), [a.x, -32, d.x, 0]); }), ['Polar molecule? no', '(b)'])], { g: 60 });
/* ---------- 1.5 shapes ---------- */
const P5 = 'p597058-';
fig(P5 + 75, free(m => { const c = m.chain('Cl-Be-Cl', 0, 0), [a, b, d] = c.all; m.extra.push({ x: b.x - width('180°', 14) / 2, y: -50, s: '180°', f: 14 }); deco(m, `<path d="M${r1(a.x)} -13A${r1((d.x - a.x) / 2)} 26 0 0 1 ${r1(d.x)} -13" fill="none" stroke="${INK}" stroke-width="1.6"/>`, [0, -40, 0, 0]); }));
const tri = (c, l, U = 1) => F([[c, 0, 0], [l, 0, -1.15], [l, -1.05, .62], [l, 1.05, .62]], [[0, 1], [0, 2], [0, 3]]);
fig(P5 + 77, deco(tri('B', 'F'), `<path d="M-14 -42A44 44 0 0 0 -45 4" fill="none" stroke="${INK}" stroke-width="1.6"/>` + tip(-12, -42.5, -8, 7) + tip(-44, 8, 80, 7) + text(-76, -34, '120°', 14), [-76, -40, 0, 0]));
fig(P5 + 79, F([['C', 0, 0], ['O', 0, -1.15], ['H', -1, .66], ['H', 1, .66]], [[0, 1, 2], [0, 2], [0, 3]]));
fig(P5 + 86, free(m => { const c = m.chain('H-N{u H}{d H}-H', 0, 0), x = c.all[0].x - 14, y = c.all[2].x + 14, br = (X, d) => `<path d="M${r1(X + d * 6)} -48H${r1(X)}V48H${r1(X + d * 6)}" fill="none" stroke="${INK}" stroke-width="1.9"/>`; m.charge = 1; deco(m, br(x, 1) + br(y, -1) + text(y + 5, -44, '+', 14), [x, -50, y + 14, 50]); }));
fig(P5 + 88, 'H-N{: u}{d H}-H'); fig(P5 + 90, NOCl); fig(P5 + 96, 'Cl{: udl}-P{: u}{d Cl{: dlr}}-Cl{: udr}'); fig(P5 + 97, CO2L); fig(P5 + 100, tri('B', 'Cl'));
/* ---------- 1.6 functional groups ---------- */
const P6 = 'p597059-', CX = 'H-C{u H}{d H}-';
RR(P6 + 102, [[T('ethene, C2H4'), 'H-C{d H}=C{d H}-H'], [T('propene, C3H6'), 'H-C{d H}=C{d H}-C{u H}{d H}-H']], { cols: 'lc', g: 40 }); fig(P6 + 103, 'H-C#C-H');
RR(P6 + 104, [[T('methanol'), CX + 'OH'], [T('ethanol'), CX + 'C{u H}{d H}-OH']], { cols: 'lc', g: 40 });
const acid = (pre) => free(m => { const c = m.chain(pre + 'C{u =O}', 0, 0), v = c.last, o = m.node('OH', v.x + 30, 28); m.bond(v, o); });
RR(P6 + 105, [[T('methanoic acid'), acid('H-')], [T('ethanoic acid'), acid(CX)]], { cols: 'lc', g: 40 });
fig(P6 + 106, F([['C', 0, 0], ['C', 1.1, .7], ['H', 0, -1.1], ['H3C', -1.1, .7], ['COOH', 2.2, 0], ['H', 1.1, 1.8]], [[0, 1, 2], [0, 2], [0, 3], [1, 4], [1, 5]]));
fig(P6 + 107, F([['N', 0, 0], ['H3C', -1.05, .8], ['H', 1.1, .35], ['CH2 CH2 CH2 OH', .45, 1.25]], [[0, 1], [0, 2], [0, 3]]));
fig(P6 + 108, F([['C', 0, 0], ['C', 1.35, 0], ['H3C', -.95, -.95], ['Cl', -.95, .95], ['CH3', 2.3, -.95], ['COOH', 2.3, .95]], [[0, 1, 2], [0, 2], [0, 3], [1, 4], [1, 5]]));
fig(P6 + 110, acid('H-')); fig(P6 + 111, F([['CH3', 0, .85], ['CH2', 1.35, 0], ['CH2', 2.7, .85], ['CH{u OH}', 4.05, 0], ['CH2', 5.4, .85], ['CH3', 6.75, 0]], [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], { u: 38 })); fig(P6 + 112, 'CH2=CH-COOH');
/* ---------- 1.7 line structures ---------- */
const L30 = (P, B) => F(P.map(p => ['', p[0], p[1]]), B, { u: 30 });
fig('p597060-157', L30([[0, 0], [1.1, 0], [2.2, 0]], [[0, 1, 3], [1, 2]])); fig('p597060-159', L30([[0, 0], [1, 0], [2.1, 0], [3.1, 0], [3.6, -.87]], [[0, 1], [1, 2, 3], [2, 3], [3, 4]]));
const zz = (x, y, d, n, up = 1) => [...Array(n)].map((_, i) => [x + (i + 1) * .87 * d, y + (i % 2 ? 0 : -.5 * up)]);
fig('p597060-161', free(m => { const U = 30, a = rad(28), q = (k, x = 0, y = 0) => [x + k * Math.cos(a), y + k * Math.sin(a)], p = [[-.87, .5], [0, 0], q(1), q(2.05), q(3.05)]; const e = p[4]; p.push(...[1, 2, 3, 4].map(i => [e[0] + .87 * i, e[1] - (i % 2 ? .5 : 0)])); const v = p.map(([x, y]) => m.node('', x * U, y * U)); for (let i = 0; i < 8; i++) m.bond(v[i], v[i + 1], i === 2 ? 3 : 1); }));
/* ---------- 1.8 methanol hydrogen bonds ---------- */
fig('p597061-190', (() => { const m = F([['O', 0, 0], ['H3C', -1.05, .75], ['H', .95, .75], ['O!r', 2.1, 1.75], ['CH3', 3.1, 2.6], ['H!r', 1.2, 2.6], ['O!r', .15, 3.7], ['H', -.85, 4.55], ['CH3', 1.1, 4.55]], [[0, 1], [0, 2], [2, 3, 1, { style: 'hb' }], [3, 4], [3, 5], [5, 6, 1, { style: 'hb' }], [6, 7], [6, 8]], { u: 36 });
  const lp = (x, y, c) => dot(x - 8.6, y - 9.6, c) + dot(x - 13, y - 5, c) + dot(x + 8.6, y - 9.6, c) + dot(x + 13, y - 5, c); m.n[0].lpn = 2; m.n[3].lpn = 2; m.n[6].lpn = 2;
  m.extra.push({ x: 62, y: -30, s: 'Lone pair', f: 14 }, { x: 96, y: 18, s: 'Hydrogen bond', f: 14 }, { x: -40, y: 200, s: 'Hydrogen bonding in methanol', f: 14 });
  deco(m, lp(0, 0, 'k') + lp(75.6, 63, 'r') + lp(5.4, 133.2, 'r') + arr(58, -26, 20, -11, INK, 1.5) + arr(92, 23, 60, 40, INK, 1.5), [-20, -36, 100, 206]); return m; })());
/* ---------- 2.5 naming alkanes ---------- */
const P9 = 'p597069-', H2 = 'C{u H}{d H}', OG = 'C{u H}{d H}-*!g', Op = '*';
fig(P9 + 218, CX + 'H'); fig(P9 + 219, 'H-' + OG); fig(P9 + 220, `H-${H2}-${H2}-H`); fig(P9 + 221, `H-${H2}-${OG}`); fig(P9 + 222, `H-${H2}-${H2}-${H2}-H`); fig(P9 + 223, `H-${H2}-${H2}-${OG}`); fig(P9 + 224, `H-${H2}-C{u H}{d *!g}-${H2}-H`); fig(P9 + 225, `H-${H2}-${H2}-${H2}-${H2}-H`); fig(P9 + 226, `H-${H2}-${H2}-${H2}-${OG}`);
fig(P9 + 228, 'CH3 CH{d CH3} CH2 CH2 CH3'); fig(P9 + 229, 'CH3 CH{d CH3} CH2 CH2 CH{d CH3} CH3'); fig(P9 + 230, 'CH3 CH2 CH2 C{u CH2 CH3}{d CH3} CH2 CH2 CH2 CH3'); fig(P9 + 231, 'CH3 CH2 CH{d CH3} CH2 CH3'); fig(P9 + 232, 'CH3 C{u CH3}{d CH3} CH2 CH2 CH3');
const N = (a, k = '^') => a.map(s => { const [q, n] = s.split('@'); return n ? q.replace(/^(\S+?)(?=\{|$)/, `$1{${k} ${n}!r}`) : q; });
fig(P9 + 234, '*-C{^ 1!r}-C{^ 2!r}-C{^ 3!r}-C{^ 4!r}-*'); fig(P9 + 235, '*-C{^ 1!r}-C{^ 2!r}{d CH3}-C{^ 3!r}{d CH3}-C{^ 4!r}-*'); fig(P9 + 236, 'H3C-CH{d CH3}-CH{d CH3}-CH3');
fig(P9 + 237, '*-C{_ 1!r}-C{_ 2!r}{u C}-C{_ 3!r}-C{_ 4!r}{u C-C}-C{_ 5!r}-C{_ 6!r}-C{_ 7!r}-*');
RR(P9 + 238, [['H3C-HC{d CH3}-H2C-CH{u CH2{u CH3}}-CH2-CH2-CH3'], [T('or'), 'CH3 CH{d CH3} CH2 CH{u CH2{u CH3}} CH2 CH2 CH3']], { v: 26, g: 30, x: (Q, i) => i ? 60 : 0 });
/* ---------- 2.6, 2.7, 2.8, 2.9 ---------- */
fig('p597070-241', (() => { const tail = ' CH2'.repeat(13) + ' CH3', m = new Mol(), y = i => i * 62, c = ['H2C', 'HC', 'H2C'].map((g, i) => m.chain(`${g}-O-C{u =O}-CH2${tail}`, 0, y(i))); m.bond(c[0].first, c[1].first); m.bond(c[1].first, c[2].first);
  m.extra.push({ x: -28, y: -44, s: '(a)', f: 14 }, { x: -28, y: 168, s: '(b)', f: 14 }); const h = m.chain('CH3' + ' CH2'.repeat(14) + ' CH3', 0, 196); return m; })());
RR('p597071-242', [[C('CH3 CH2 CH2 CH3', 'butane'), PLUS, T('OH^-'), ar(), NR], [T(''), PLUS, T('H^+'), ar(), NR], [T(''), PLUS, T('MnO4^-'), ar(), NR]], { cols: 'ccccl', g: 14, v: 18 });
R('p597072-243', ['CH3 CH2 Cl!g', 'CH3 CH|Br!o CH2 Br', 'CH3 CH|I!p CH2 Cl!g'], { g: 70 });
fig('p597072-244', 'CH3 CH{d Br} CH2 CH2 CH3'); fig('p597072-245', 'CH3 CH{d CH3} CH2 CH{d Br} CH2 CH3'); fig('p597072-246', 'CH3 CH{d Cl} CH{d CH3} CH3'); fig('p597072-247', 'CH3 CH{d CH3} CH2 CH{d Cl} CH2 Br');
const ringF = (n, r, o, f) => free(m => { const g = m.ring(0, 0, r, n, o); if (f) f(m, g); });
fig('p597073-253', ringF(5, 28, { start: 0 })); fig('p597073-254', ringF(4, 25, { start: 0 }, (m, g) => m.sub(g, 2, 'CH3')));
/* ---------- 3.1 to 3.7 ---------- */
const P31 = 'p597078-';
fig(P31 + 267, free(m => { const c = m.chain('CH3{^ 6!r} CH{^ 5!r}{d CH3} CH2{^ 4!r} CH{^ 3!r}=CH{^ 2!r} CH3{^ 1!r}', 0, 0), x = c.all[1].x, w = width('Methyl group', 14) + 16; m.extra.push({ x: x - w / 2 + 8, y: 76, s: 'Methyl group', f: 14 }); deco(m, line(x, 48, x, 64, 1.5) + `<rect x="${r1(x - w / 2)}" y="64" width="${r1(w)}" height="24" rx="4" fill="none" stroke="${INK}" stroke-width="1.5"/>`, [x - w / 2 - 1, 0, x + w / 2 + 1, 89]); }));
fig(P31 + 268, 'CH3 CH=CH CH{d CH3} CH3'); fig(P31 + 269, 'CH3 CH=C{d CH3} CH2 CH3'); fig(P31 + 270, 'CH3 CH2 CH{d CH3} CH=CH CH2 CH3'); fig(P31 + 271, 'C{^ 1!r}-C{^ 2!r}=C{^ 3!r}-C{^ 4!r}-C{^ 5!r}'); fig(P31 + 272, ringF(6, 28, { dbl: [1] }));
fig('p597079-281', 'CH2=C{d CH3} CH2 CH3'); fig('p597079-282', 'CH3 C{d CH3}=CH CH3');
const add = (n, re, a, b) => RR(n, [['CH3 CH=CH CH3', PLUS, T(re), ar(), a], [T('or'), b]], { v: 16, x: (Q, i) => i ? Q[0].slots[4][0] - Q[1].slots[1][0] : 0 });
add('p597081-290', 'H2!r', 'CH3 CH{d H!r}-CH{d H!r} CH3', 'CH3 C|H2!r C|H2!r CH3'); add('p597081-291', 'Br2!o', 'CH3 CH{d Br!o}-CH{d Br!o} CH3', 'CH3 CH|Br!o CH|Br!o CH3'); add('p597081-292', 'H2O!b', 'CH3 CH{d H!b}-CH{d OH!b} CH3', 'CH3 C|H2!b CH|OH!b CH3');
fig('p597082-295', '~ CH2 CH{d CH3} CH2 CH{d CH3} CH2 CH{d CH3} ~'); fig('p597082-296', '~ CH2 CH{d Cl} CH2 CH{d Cl} CH2 CH{d Cl} ~');
R('p597085-324', [{ row: ['C6H5-*', T('or'), ringF(6, 24, { circle: 1 }, (m, g) => m.sub(g, 1, '*', { len: 20 }))], cap: 'Phenyl group', g: 20 }, C('CH3 CH{d C6H5} CH2 CH2 CH2 CH2 CH3', '2-Phenylheptane')], { g: 60 });
/* ---------- 4.1 to 4.8 ---------- */
const P1 = 'p597091-';
R(P1 + 357, [C('CH3!g OH', 'Methyl!g| alcohol'), C('CH3!g CH2!g OH', 'Ethyl!g| alcohol'), C('CH3!g CH2!g CH2!g OH', 'Propyl!g| alcohol'), C('CH3!g CH!g{d CH3!g} OH', 'Isopropyl!g| alcohol')], { g: 34 });
fig(P1 + 358, 'CH3 CH2 CH{d CH3} CH2 CH{d CH3} CH2 CH2 CH{d OH} CH2 CH3'); fig(P1 + 359, 'CH3{^ 10!r} CH2{^ 9!r} CH{^ 8!r}{d CH3} CH2{^ 7!r} CH{^ 6!r}{d CH3} CH2{^ 5!r} CH2{^ 4!r} CH{^ 3!r}{d OH} CH2{^ 2!r} CH3{^ 1!r}'); fig(P1 + 360, 'HO CH2{^ 1!r} CH2{^ 2!r} CH2{^ 3!r} CH2{^ 4!r} CH2{^ 5!r} OH');
fig(P1 + 361, 'CH3 CH{d OH} CH2 OH'); fig(P1 + 362, ringF(5, 27, { start: 0 }, (m, g) => { m.sub(g, 0, 'OH', { ang: -45, len: 27 }); m.sub(g, 0, 'CH3', { ang: 45, len: 27 }); })); fig(P1 + 363, '*-C-C{d OH}-C-C-C-C-*'); fig(P1 + 364, 'CH3 CH{d OH} CH2 CH2 CH2 CH3'); fig(P1 + 365, 'CH3 CH{d OH}-CH{d CH3} CH2 CH3');
R(P1 + 369, [C('CH3 CH{d CH3} CH2-*', 'Isobutyl group'), C('CH3 CH{d *} CH2 CH3', '/Sec/-butyl group'), C('CH3 C{u CH3}{d CH3}-*', '/Tert/-butyl group')], { g: 40 });
R('p597093-379', ['CH3 CH=CH CH3', PLUS, T('H2O!b'), ar('H2SO4'), 'CH3 CH{d OH!b} C|H2!b CH3']);
const ENE = (a, b, c, d, o = {}) => F([['C', 0, 0], ['C', 1.25, 0], [a, -.85, -.85], [b, -.85, .85], [c, 2.1, -.85], [d, 2.1, .85]], [[0, 1, 2], [0, 2], [0, 3], [1, 4], [1, 5]], o), P45 = 'p597094-';
R(P45 + 385, [C('H-C{u H}{d H!b}-C{u H}{d OH!b}-H', 'Ethanol'), ar('concd H2SO4, 180 °C', 'excess acid'), C(ENE('H', 'H', 'H', 'H'), 'Ethylene'), PLUS, T('HOH!b')]);
R(P45 + 386, [C('H-C{u OH!b}{d H}-C{u H!b}{d OPO3^2-}-COO^-', '2-Phosphoglycerate'), ar('enzyme', '', 60), C(ENE('H', 'H', 'COO^-', 'OPO3^2-'), 'Phosphoenolpyruvate'), PLUS, T('HOH!b')]);
R(P45 + 387, [C('CH3 CH2!g OH!g', ['Ethanol', '(a primary alcohol)']), ar('[O]'), C('CH3 CH!g=O!g', ['Acetaldehyde', '(an aldehyde)'])], { g: 24 });
R(P45 + 388, [C('CH3 CH!b{u OH!b} CH3', ['Isopropyl alcohol', '(a secondary alcohol)']), ar('K2Cr2O7', 'H^+'), C('CH3-C!b{u =O!b}-CH3', ['Acetone', '(a ketone)'])], { g: 24 });
const TERT = 'CH3 C{u CH3}{d OH} CH2 CH3', PENT = 'CH3 CH2 CH2 CH2 C{u =O}-'; fig(P45 + 390, TERT); fig(P45 + 391, 'CH3 CH{d OH} CH2 CH2 CH2 CH3');
RR(P45 + 392, [['CH3 CH2 CH2 CH2 CH2 OH', ar('[O]'), PENT + 'H'], [ar('[O]'), PENT + 'OH']], { x: (Q, i) => i ? Q[0].slots[1][0] : 0 }); R(P45 + 393, [TERT, ar('[O]'), NR]); R(P45 + 394, ['CH3 CH{u OH} CH2 CH2 CH2 CH3', ar('[O]'), 'CH3 C{u =O} CH2 CH2 CH2 CH3']);
fig(P45 + 395, 'CH3 CH2 C{u OH}{d CH3} CH2 CH2 CH3'); fig(P45 + 397, 'CH3 CH{u OH} CH{d CH3} CH2 CH2 CH3');
const P46 = 'p597095-', EG = 'HO CH2 CH2 OH', PG = 'CH3 CH{d OH} CH2 OH'; fig(P46 + 400, row([C(EG, 'Ethylene glycol')])); fig(P46 + 401, row([C(PG, 'Propylene glycol')])); fig(P46 + 402, row([C('HO CH2 CH{d OH} CH2 OH', 'Glycerol')]));
R(P46 + 403, [C(EG, 'Ethylene glycol'), ar('[O]'), C('^-O-C{u =O}-C{u =O}-O^-', 'Oxalate ion')], { g: 22 }); R(P46 + 404, [C(PG, 'Propylene glycol'), ar('[O]'), C('CH3-C{u =O}-C{u =O}-O^-', 'Pyruvate ion')], { g: 22 });
fig('p597097-411', 'CH3 CH{d CH3} O CH3'); fig('p597097-412', ringF(4, 25, { start: 0 }, (m, g) => m.sub(g, 0, 'O CH2 CH3')));
/* ---------- 5.1, 5.2 ---------- */
const P51 = 'p597102-', CO = '-C{u =O}-'; for (const [i, s] of Object.entries({ 437: 'CH3 CH2 CH2' + CO + 'H', 438: 'CH3 CH2 CH2' + CO + 'CH2 CH2 CH3', 439: 'CH3' + CO + 'CH{u CH3} CH3', 440: 'CH3 CH2 CH2' + CO + 'CH2 CH3', 441: 'CH3 CH2 CH{u CH3}' + CO + 'H', 443: 'CH3 CH2 CH2 CH{u CH3}' + CO + 'H', 444: 'CH3 CH{u CH3}' + CO + 'CH{u CH3} CH3', 446: 'CH3 C{u CH3}{d CH3} CH2' + CO + 'H', 447: 'CH3 CH{u CH3}' + CO + 'CH2 CH2 CH3', 449: 'CH3 CH{d Cl} CH2 CH2 CH2 CH2 CH2 CHO', 450: 'CH3 CH2' + CO + 'CH{u CH3} CH2 CH3' })) fig(P51 + i, s);
fig(P51 + 442, ringF(4, 25, { start: 0 }, (m, g) => m.sub(g, 0, 'C{u =O}-CH3'))); fig(P51 + 445, ringF(6, 28, { start: 0 }, (m, g) => m.sub(g, 0, 'O', { o: 2 }))); fig(P51 + 448, ringF(4, 25, { start: 0 }, (m, g) => m.sub(g, 0, 'O', { o: 2 })));
const ion = free(m => { const s = 28, g = m.ring(0, 0, s, 6, { start: -150, dbl: [2] }); /* vertices: 0 left-up, 1 top, 2 right-up, 3 right-down, 4 bottom, 5 left-down */
  m.bond(g[1], m.node('H3C', -20, -52)); m.bond(g[1], m.node('CH3', 19, -52)); m.bond(g[3], m.node('CH3', g[3].x + 27, g[3].y + 17));
  const a = m.node('C', g[2].x + 32, g[2].y - 16), b = m.node('C', a.x + 32, a.y + 18), c = m.node('C', b.x + 32, b.y - 18); m.bond(g[2], a); m.bond(a, b, 2); m.bond(b, c); m.bond(a, m.node('H', a.x, a.y - 34)); m.bond(b, m.node('H', b.x, b.y + 34)); m.bond(c, m.node('O', c.x, c.y - 36), 2); m.bond(c, m.node('CH3', c.x + 32, c.y + 18)); });
const musc = free(m => { const u = 22, P = [[0, 0], [1, .5], [2, 0], [3, .5], [4, 0], [5, .5], [5.8, -.35], [5.2, -1.35], [4.1, -1], [3.1, -1.5], [3.1, -2.6], [2.1, -3.1], [1.1, -2.6], [1.1, -1.5], [0, -1]].map(([x, y]) => [x * u * .95, y * u * 1.05]), v = P.map(p => m.node('', ...p)); v.forEach((a, i) => m.bond(a, v[(i + 1) % 15])); m.bond(v[7], m.node('O', v[7].x + 8, v[7].y - 27), 2); m.bond(v[5], m.node('CH3', v[5].x + 9, v[5].y + 28)); });
const camph = free(m => { const q = (x, y, l = '') => m.node(l, x, y), c1 = q(30, -22), c2 = q(64, -12), c3 = q(48, 20), c4 = q(14, 12), c5 = q(-20, 20), c6 = q(-4, -16), c7 = q(14, -50); [[c1, c2], [c2, c3], [c3, c4], [c4, c5], [c5, c6], [c6, c1], [c1, c7], [c7, c4]].forEach(b => m.bond(...b)); m.bond(c2, q(92, -22, 'O'), 2); m.bond(c1, q(54, -50, 'CH3')); m.bond(c7, q(-12, -66, 'H3C')); m.bond(c7, q(34, -78, 'CH3')); });
RR('p597103-457', [[C('CH3' + CO + 'C{u =O}-CH3', '(a)'), C(ion, '(b)')], [C(musc, '(c)'), C(camph, '(d)')]], { cols: 'cc', g: 44, v: 24 });
/* ---------- 5.3, 5.4 ---------- */
const V = (top, o, mid, l, r) => F([[mid, 0, 0], [top, 0, -1.1], [l, -.95, .62], ...(r ? [[r, .95, .62]] : [])], [[0, 1, o], [0, 2], ...(r ? [[0, 3]] : [])]), ACE = V('O', 2, 'C', 'H3C', 'CH3');
R('p597104-459', [C(ACE, 'Acetone'), PLUS, 'HO-CH3', T('(limited supply)', 14), eq('H3O^+'), C('H3C-C{u OH}{d OCH3}-CH3', 'A hemiacetal')], { g: 12 }); R('p597104-461', [C(ACE, 'Acetone'), PLUS, { row: [T('2'), C('HO-CH3', 'Excess')], g: 5 }, eq('H3O^+'), C('H3C-C{u OCH3}{d OCH3}-CH3', 'An acetal'), PLUS, C(T('H2O').t ? mol('H2O') : 0, 'Water')], { g: 12 });
const W = { style: 'wedge' }, HS = { style: 'hash' }, eth = () => F([['', 0, 0], ['', 1.25, 0], ['H', -.7, -.85], ['H', -.7, .85], ['H', 1.95, -.85], ['H', 1.95, .85]], [[0, 1, 2], [0, 2, 1, HS], [0, 3, 1, W], [1, 4, 1, HS], [1, 5, 1, W]]);
R('p597105-468', [eth(), PLUS, 'H-H', ar('', '', 60), T('No reaction')]);
R('p597105-469', [eth(), PLUS, 'H!r-H!r', ar('Ni'), F([['', 0, 0], ['', 1.25, 0], ['H', -.85, -.75], ['H', -.05, -1.1], ['H!r', -.55, .95], ['H', 1.3, -1.1], ['H', 2.1, -.75], ['H!r', 1.8, .95]], [[0, 1], [0, 2, 1, HS], [0, 3, 1, W], [0, 4], [1, 5, 1, HS], [1, 6, 1, W], [1, 7]])]);
/* zigzag "expanded" chain: each entry [label, H label above or below]; the H count goes on the carbon */
const ZZ = (m, L, B = {}, o = {}) => { const U = 34, up0 = o.up ? 1 : 0, v = L.map((l, i) => { const hi = (i + up0) % 2, [a, h] = l.split('/'), q = m.node(a, i * 1.02 * U, hi ? 0 : .72 * U); if (h) { m.extra.push({ x: q.x - width(h, FS) / 2, y: q.y + (hi ? -19 : 19), s: h, f: FS }); q.hs = +(h[1] || 1); } return q; }); for (let i = 1; i < v.length; i++) m.bond(v[i - 1], v[i], B[i] || 1); return v; };
const Z = (L, B, o, f) => free(m => { const v = ZZ(m, L, B, o); if (f) f(m, v); });
R('p597105-476', [Z(['H3C', 'C/H', 'C/H', 'C/H2', 'C/H', 'O'], { 2: 2, 5: 2 }), PLUS, { row: [T('2'), 'H-H'], g: 5 }, ar('Ni'), Z(['H3C', 'C/H2', 'C/H2', 'C/H2', 'C/H2', 'OH'])], { g: 11 });
const NH = T('NADH'), NP = T('NAD^+'), HP = T('H^+'), adh = ['alcohol', 'dehydrogenase'], ldh = ['lactate', 'dehydrogenase'], P54 = 'p597105-';
R(P54 + 478, [V('O', 2, 'CH', 'H3C'), PLUS, NH, PLUS, HP, ar(adh), V('OH', 1, 'CH2', 'H3C'), PLUS, NP], { g: 11 }); const PYR = V('O', 2, 'C', 'H3C', 'COO^-'), LAC = V('OH', 1, 'CH', 'H3C', 'COO^-'); R(P54 + 479, [PYR, PLUS, NH, PLUS, HP, ar(ldh), LAC, PLUS, NP], { g: 11 });
R(P54 + 480, [V('OH', 1, 'CH', 'H3C', 'CH3'), ar('[O]', '', 70), ACE], { g: 22 }); R(P54 + 483, [V('OH', 1, 'CH', 'H3C', 'H'), PLUS, NP, ar(adh), V('O', 2, 'C', 'H3C', 'H'), PLUS, NH, PLUS, HP], { g: 11 }); R(P54 + 484, [V('OH', 1, 'CH', 'H', 'H'), PLUS, NP, ar(adh), V('O', 2, 'C', 'H', 'H'), PLUS, NH, PLUS, HP], { g: 11 }); R(P54 + 485, [LAC, PLUS, NP, ar(ldh), PYR, PLUS, NH, PLUS, HP], { g: 11 });
/* ---------- 5.5 isomers ---------- */
const P55 = 'p597106-'; fig(P55 + 489, Z(['H3C', 'C/H2', 'C/H2', 'C/H2', 'C/H2', 'CH3'])); fig(P55 + 490, Z(['H3C', 'HC', 'C/H2', 'C/H2', 'CH3'], 0, 0, (m, v) => m.bond(v[1], m.node('H3C', v[1].x, v[1].y - 36)))); fig(P55 + 491, Z(['H3C', 'C/H2', 'C', 'C/H2', 'CH3'], 0, 0, (m, v) => { m.bond(v[2], m.node('CH3', v[2].x, v[2].y + 36)); m.extra.push({ x: v[2].x - 5.8, y: v[2].y - 19, s: 'H', f: FS }); v[2].hs = 1; }));
fig(P55 + 492, F([['HC', 0, 0], ['CH', 1.6, 0], ['H3C', -.75, -1], ['H3C', -.75, 1], ['CH3', 2.35, -1], ['CH3', 2.35, 1]], [[0, 1], [0, 2], [0, 3], [1, 4], [1, 5]])); fig(P55 + 493, free(m => { const v = ZZ(m, ['H3C', 'C', 'C/H2', 'CH3']); m.bond(v[1], m.node('H3C', v[1].x - 4, v[1].y - 36)); m.bond(v[1], m.node('H3C', v[1].x - 40, v[1].y - 14)); }));
fig(P55 + 494, Z(['H3C', 'C/H2', 'C/H2', 'OH'])); fig(P55 + 495, Z(['H3C', 'C/H2', 'O', 'CH3'])); fig(P55 + 496, (() => { const m = V('OH', 1, 'C', 'H3C', 'CH3'); m.extra.push({ x: -5.8, y: 19, s: 'H', f: FS }); m.n[0].hs = 1; return m; })());
fig(P55 + 497, F([['C', 0, 0], ['C', 1.25, 0], ['H', -.7, -.95], ['H3C', -.7, .95], ['H', 1.95, -.95], ['CH3', 1.95, .95]], [[0, 1, 2], [0, 2], [0, 3], [1, 4], [1, 5]])); fig(P55 + 498, F([['C', 0, 0], ['C', 1.25, 0], ['H', -.7, -.95], ['H3C', -.7, .95], ['CH3', 1.95, -.95], ['H', 1.95, .95]], [[0, 1, 2], [0, 2], [0, 3], [1, 4], [1, 5]]));
/* ---------- 6.1 to 6.9 ---------- */
const box = (s, lab) => free(m => { const c = m.chain(s, 0, 0), x = c.all[1].x, w = width(lab, 14) + 16; m.extra.push({ x: x - w / 2 + 8, y: -46, s: lab, f: 14 }); deco(m, line(x, -34, x, -11, 1.5) + `<rect x="${r1(x - w / 2)}" y="-58" width="${r1(w)}" height="24" rx="4" fill="none" stroke="${INK}" stroke-width="1.5"/>`, [x - w / 2 - 1, -59, x + w / 2 + 1, 0]); }), P61 = 'p597109-';
RR(P61 + 524, [['C{^ δ!g}-C{^ γ!g}-C{^ β!g}-C{^ α!g}-COOH'], [C(box('CH3 CH{d CH3} COOH!r', 'The α carbon'), 'α-Methylpropionic acid'), C(box('CH3 CH{d OH} CH2 COOH!r', 'The β carbon'), 'β-Hydroxybutyric acid')]], { g: 50, v: 26 });
fig(P61 + 525, 'CH3 CH2 CH{d Br} COOH'); const GK = 'C{^ γ!g}{^^ 4!r}-C{^ β!g}{^^ 3!r}-C{^ α!g}{^^ 2!r}'; fig(P61 + 526, 'Cl-' + GK + '-COOH{^^ 1!r}'); fig(P61 + 527, GK + '{d Br}-COOH{^^ 1!r}');
R('p597112-541', [C('CH3 COO^- &Li^+', ['Lithium acetate', '(lithium ethanoate)']), C('CH3 CH2 CH2 COO^- &K^+', ['Potassium butyrate', '(potassium butanoate)']), C('C6H5 COO^- &Na^+', 'Sodium benzoate')], { g: 34 }); fig('p597112-542', row([C('CH3 (CH2)13 CH2 COO^- &Na^+', 'Sodium palmitate (a soap)')]));
R('p597112-543', [C('(CH3CH2COO^-)2 &Ca^2+', 'Calcium propionate'), C('CH3 CH=CH CH=CH COO^- &K^+', 'Potassium sorbate')], { g: 50 });
const P65 = 'p597113-', bz = (s, col, o = {}) => ringF(6, 27, { circle: 1, start: 0, col }, (m, g) => m.sub(g, 0, s)); fig(P65 + 547, 'CH3 CH2 C{u =O} O CH2 CH2 CH2 CH3'); fig(P65 + 548, bz('C{u =O}-O CH{d CH3} CH3'));
fig(P65 + 549, 'CH3!r CH2!r C!r{u =O!r} O!r CH2!g CH2!g CH2!g CH3!g'); fig(P65 + 550, bz('C!r{u =O!r}-O!r CH!g{d CH3!g} CH3!g', 'r')); fig(P65 + 551, 'CH3 CH2 CH2 CH2 C{u =O}-O CH2 CH3'); fig(P65 + 552, 'CH3 CH2 C{u =O} O CH2 CH2 CH3'); fig(P65 + 553, 'CH3 CH2 CH2 CH2 C{u =O}-O-*'); fig(P65 + 554, 'CH3 CH2 CH2 CH2 C{u =O}-O CH2 CH3');
R('p597115-557', [C('CH3-C{u =O}-OH!b', 'Acetic acid'), PLUS, C('CH3!g CH2!g CH2!g CH2!g O|H!b', '1-Butanol'), eq('H^+'), C('CH3 C{u =O} O!g CH2!g CH2!g CH2!g CH3!g', 'Butyl acetate'), PLUS, T('H2O!b')], { g: 11 });
RR('p597116-564', [['CH3 CH2 CH2 C{u =O} O!g CH2!g CH3!g', PLUS, T('H2O!b'), eq('H^+')], ['CH3 CH2 CH2-C{u =O}-O|H!b', PLUS, 'CH3!g CH2!g O|H!b']], { g: 12, x: (Q, i) => i ? 60 : 0 });
RR('p597116-567', [[bz('C{u =O}-O CH3!g'), PLUS, T('KOH!b| (aq)'), ar()], [bz('C{u =O}-O|K!b'), PLUS, 'CH3!g O|H!b']], { g: 14, x: (Q, i) => i ? 60 : 0 });
R('p597117-577', [C('CHOH{u CH2OH}{d CH2OH}', 'Glycerol'), PLUS, T('3 HONO2'), ar(), C('CHONO2{u CH2ONO2}{d CH2ONO2}', ['Glycerol trinitrate', '(nitroglycerin)']), PLUS, T('3 H2O')]);
/* ---------- 7.1 to 7.6 ---------- */
const P71 = 'p597121-'; { const am = (a, b, c) => `${a}-N{: u}{d ${c}}-${b}`; RR(P71 + 586, [[C('H-O{d H}', 'Water'), C('R-O{d H}', 'An alcohol'), C("R-O{d R′}", 'An ether')], [C(am('H', 'H', 'H'), 'Ammonia'), C(am('R', 'H', 'H'), 'A 1° amine'), C(am('R', 'R', 'H'), 'A 2° amine'), C(am('R', 'R', 'R'), 'A 3° amine')]], { g: 40, v: 30 }); }
R(P71 + 587, [C('CH3 CH{d NH2!b} CH3', ['Isopropylamine', '(a primary amine)']), C('CH3 CH{d OH!g} CH3', ['Isopropyl alcohol', '(a secondary alcohol)'])], { g: 60 });
fig(P71 + 588, 'CH3 CH2 N{d CH3} CH3'); fig(P71 + 589, 'CH3 CH{d CH3} NH CH3'); fig(P71 + 590, 'CH3 CH2 N{d CH3} CH2 CH3'); fig(P71 + 591, 'CH3!r CH!r{d CH3!r} N{u CH3!g} CH3!g');
fig(P71 + 593, ringF(6, 27, { circle: 1 }, (m, g) => { m.sub(g, 1, 'NH2'); m.sub(g, 3, 'Br'); })); fig(P71 + 594, ringF(6, 27, { circle: 1 }, (m, g) => { m.sub(g, 1, 'NH2'); m.sub(g, 2, 'Cl'); })); fig(P71 + 595, ringF(6, 27, { circle: 1, start: 0 }, (m, g) => { m.sub(g, 3, 'H2N'); m.sub(g, 0, 'CH2 CH3'); })); fig(P71 + 596, 'CH3 CH{d NH2}-CH{d CH3} CH2 CH3');
const P73 = 'p597123-';
fig(P73 + 611, row([C(free(m => { const r = 34, g = m.ring(0, 0, r, 6, { start: -90, at: { 5: 'N', 3: 'N' } }); /* 0 top C=O, 1 C, 2 C, 3 N bottom, 4 C=O, 5 N */ m.b[1].o = 2; m.b[1].inner = [0, 0]; const [, a, b] = g, s = r * 1.0, h = 1.539 * s / 2 * 1, n7 = m.node('N', a.x + .951 * s, a.y - .309 * s), n9 = m.node('N', b.x + .951 * s, b.y + .309 * s), c8 = m.node('', a.x + 1.539 * s, 0); m.bond(a, n7); m.bond(n7, c8); m.bond(c8, n9, 2, { inner: [a.x + .7 * s, 0] }); m.bond(n9, b);
  m.sub(g, 0, 'O', { o: 2, len: 32 }); m.sub(g, 4, 'O', { o: 2, len: 32 }); m.sub(g, 5, 'H3C', { len: 34 }); m.sub(g, 3, 'CH3', { len: 34 }); m.bond(n7, m.node('CH3', n7.x + 14, n7.y - 34)); }), 'Caffeine')]));
fig(P73 + 612, row([C(free(m => { const g = m.ring(0, 0, 30, 6, { start: -90, at: { 3: 'N' }, dbl: [1, 3, 5] }), r = 26, cx = g[1].x + 44, cy = g[1].y - 24, h = m.ring(cx, cy, r, 5, { start: 126, at: { 4: 'N' } }); m.bond(g[1], h[0]); m.bond(h[4], m.node('CH3', h[4].x + 14, h[4].y + 34)); }), 'Nicotine')]));
fig(P73 + 613, row([C(free(m => { const q = (x, y, l = '') => m.node(l, x, y), c1 = q(0, -40), c2 = q(34, -26), c3 = q(42, 8), c4 = q(20, 38), c5 = q(-18, 38), c6 = q(-44, 8), c7 = q(-34, -26), n = q(6, 2, 'N'); [[c1, c2], [c2, c3], [c3, c4], [c4, c5], [c5, c6], [c6, c7], [c7, c1], [c1, n], [n, c5]].forEach(b => m.bond(...b)); { const me = q(-78, -10, 'CH3'), cut = m.b[5]; m.bond(n, me); cut.gap = [n, me]; }
  const e = q(64, -44), o1 = q(64, -78, 'O'), o2 = q(94, -28, 'O'), me = q(122, -46, 'CH3'); m.bond(c2, e); m.bond(e, o1, 2); m.bond(e, o2); m.bond(o2, me); const o3 = q(74, 26, 'O'), k = q(74, 62), o4 = q(46, 80, 'O'); m.bond(c3, o3); m.bond(o3, k); m.bond(k, o4, 2); const g = m.ring(130, 94, 30, 6, { dbl: [0, 2, 4] }); m.bond(k, g[5]); }), 'Cocaine')]));
fig('p597124-618', 'CH3-C{u =O}-NH2'); fig('p597124-619', bz('C{u =O}-NH2')); fig('p597124-620', 'CH3 CH2 CH2-C{u =O}-NH2');
R('p597126-629', [C('CH3 COOH', 'Acetic acid'), PLUS, T('NH3'), ar(), C('CH3 CO NH2', 'Acetamide'), PLUS, T('H2O')]);
RR('p597126-630', [[{ row: [T('/n/'), C('H2N CH2 CH2 CH2 CH2 CH2 CH2 NH2', '1,6-Hexanediamine')], g: 5 }, PLUS, { row: [T('/n/'), C('HOOC CH2 CH2 CH2 CH2 COOH', 'Adipic acid')], g: 5 }, ar()], [C('*-HN [ CO CH2 CH2 CH2 CH2 CO NH CH2 CH2 CH2 CH2 CH2 CH2 NH ]_n CO-*', 'Nylon 66 (a polyamide)'), PLUS, { row: [T('2'), T('/n/'), T('H2O')], g: 5 }]], { v: 24 });
R('p597127-634', ['CH3 CH2 CH2-C{u =O}-NH2', PLUS, T('H2O'), ar(), 'CH3 CH2 CH2-C{u =O}-OH', PLUS, T('NH3')], { g: 11 }); R('p597127-635', [bz('C{u =O}-NH2'), PLUS, T('H2O'), ar(), bz('C{u =O}-OH'), PLUS, T('NH3')], { g: 12 });

/* ---------- 4.5 the alcohol map ---------- */
const MAP = (() => { const Wd = 780, S = [], M = [], at = (x, y, it) => { const q = E.item(it); S.push(E.mv(q.s, x - (q.bb[0] + q.bb[2]) / 2, y)); M.push(...q.mols); return q; };
  const H = (str, f) => free(m => { const c = m.chain(str, 0, 0); m.hl = f(m.n, c); }), cap = (x, y, L, col = 'm', f = 14) => [].concat(L).forEach((t, i) => S.push(text(x - width(t, f) / 2, y + i * 17, t, f, col)));
  const cut = []; const panel = (y, h, col, bg, t, sub) => { cut.push([S.length, M.length, y, h]); S.push(`<rect x="1.5" y="${y}" width="${Wd - 3}" height="${h}" rx="14" fill="${bg}" stroke="${COL[col]}" stroke-width="2"/>`); S.push(text(18, y + 20, t, 18, col, 800)); S.push(text(18 + width(t, 18) + 14, y + 20.5, sub, 14, 'm')); };
  const go = (x1, x2, y, top, bot, e) => { const q = E.item({ ar: top, bot, w: x2 - x1, eq: e }); S.push(E.mv(q.s, x1, y)); };
  /* oxidation */ panel(2, 446, 'b', '#eef5fc', 'Oxidation', '[O], such as K2Cr2O7 in acid, takes away the two shaded H atoms');
  const y1 = 92, y2 = 224, y3 = 362;
  at(110, y1, H('R-C{u H}{d H}-O-H', n => [n[4], n[3]])); cap(110, y1 + 58, 'Primary (1°) alcohol', 'k'); go(212, 274, y1, '[O]'); at(346, y1, H('R-C{u =O}-H', n => [[n[1], n[3]]])); cap(346, y1 + 58, 'Aldehyde', 'k'); go(416, 478, y1, '[O]'); at(552, y1, H('R-C{u =O}-OH', n => [n[2]])); cap(552, y1 + 58, 'Carboxylic acid', 'k'); cap(690, y1 - 8, ['an aldehyde', 'oxidizes again']);
  at(110, y2, H('R-C{u H}{d R′}-O-H', n => [n[4], n[3]])); cap(110, y2 + 58, 'Secondary (2°) alcohol', 'k'); go(212, 274, y2, '[O]'); at(346, y2, H('R-C{u =O}-R′', n => [[n[1], n[3]]])); cap(346, y2 + 58, 'Ketone', 'k'); cap(480, y2 - 8, ['stops here']);
  at(110, y3, 'R-C{u R″}{d R′}-O-H'); cap(110, y3 + 58, 'Tertiary (3°) alcohol', 'k'); go(212, 274, y3, '[O]'); S.push(text(292, y3, 'no reaction', 16)); cap(500, y3 - 8, ['no H on the carbon', 'that holds the OH group']);
  /* dehydration */ const d0 = 460; panel(d0, 268, 'g', '#eef8f2', 'Dehydration', 'concentrated H2SO4 and heat; the shaded H and OH leave as water');
  const a = d0 + 78, b = d0 + 188; at(74, a, H('CH3 CH2-OH', n => [n[2]])); S.push(text(139, a, '+', 16)); at(219, a, H('H-O CH2 CH3', n => [n[0]])); go(300, 404, a, '140 °C', 'excess alcohol'); at(508, a, 'CH3 CH2-O-CH2 CH3'); S.push(text(620, a, '+', 16), text(648, a, 'H2O', 16)); cap(147, a + 27, 'two alcohol molecules', 'k'); cap(508, a + 27, 'Ether', 'k');
  at(147, b, H('H-C{u H}{d H}-C{u H}{d OH}-H', n => [n[5], n[7]])); go(300, 404, b, '180 °C', 'excess acid'); at(508, b, ENE('H', 'H', 'H', 'H', { u: 29 })); S.push(text(620, b, '+', 16), text(648, b, 'H2O', 16)); cap(147, b + 62, 'one alcohol molecule', 'k'); cap(508, b + 50, 'Alkene', 'k');
  /* ester */ const e0 = 740; panel(e0, 142, 'p', '#f5f0fa', 'Ester formation', 'with a carboxylic acid and an acid catalyst; the shaded OH and H leave as water');
  const c = e0 + 86; at(84, c, H('R-C{u =O}-OH', n => [n[2]])); S.push(text(146, c, '+', 16)); at(220, c, H('H-O-R′', n => [n[0]])); go(300, 404, c, 'H^+', '', 1); at(508, c, 'R-C{u =O}-O-R′'); S.push(text(620, c, '+', 16), text(648, c, 'H2O', 16)); cap(84, c + 30, 'Carboxylic acid', 'k'); cap(220, c + 30, 'Alcohol', 'k'); cap(508, c + 30, 'Ester', 'k');
  return cut.map(([i, j, y, h], k) => { const e = cut[k + 1] || [S.length, M.length]; return { bb: [4, y + 2, Wd - 4, y + h - 2], s: S.slice(i, e[0]).join(''), mols: M.slice(j, e[1]) }; }); })();
/* three strips: the book PDF holds a picture to 216 pt tall */
['alcohol-oxidation', 'alcohol-dehydration', 'alcohol-ester'].forEach((n, i) => D[n] = { x: MAP[i], o: {} });

/* ---------- write ---------- */
const PF = require(path.resolve(process.env.TEXTBOOK || path.join(__dirname, '..'), 'tools/printfix.js')), SIZE = {}, dir = path.join(OUT, 'figures/batchGG'); fs.mkdirSync(dir, { recursive: true });
let bad = 0; for (const [n, { x, o }] of Object.entries(D)) { const p = 4, [a, b, c, d] = x.bb, W0 = c - a + 2 * p, H0 = d - b + 2 * p; SIZE[n] = [Math.round(W0 * SC), Math.round(H0 * SC)];
  fs.writeFileSync(path.join(dir, n + '.svg'), PF.fixSvg(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${r1(a - p)} ${r1(b - p)} ${r1(W0)} ${r1(H0)}" width="${Math.round(W0 * SC)}" height="${Math.round(H0 * SC)}" role="img">${x.s}</svg>`));
  G[n] = x.mols.map(m => m.graph()); for (const m of x.mols) { const k = m.clash(); if (k.length) { bad++; console.log(n, k.join('; ')); } } }
fs.writeFileSync(path.join(OUT, 'batchGG_graphs.json'), JSON.stringify(G)); fs.writeFileSync(path.join(OUT, 'batchGG_sizes.json'), JSON.stringify(SIZE)); console.log(Object.keys(D).length, 'drawings;', bad, 'with a label or bond clash');
