/* Stepped reaction animations, set 3 (loaded after anim-rx.js, which shares its drawing helpers as window.ddRx, and before anim.js).
   Scenes: soap (saponification, trade the positives, micelle), disulfide (link, break, perm), transamination, betaox (one turn, count the cuts),
   amine (lone pair takes H+), benzene (add or substitute), denature (unfold or cut).
   "Trade the positives" is from Dr. Dan's video on ester hydrolysis (vfSSUIcgzTY, 8:58). */
(function () {
'use strict';
var R = window.ddRx, TAU = R.TAU, INK = R.INK, BLUE = R.BLUE, RED = R.RED, KIND = R.KIND, ease = R.ease, seg = R.seg, lerp = R.lerp, text = R.text, line = R.line, alpha = R.alpha, eyes = R.eyes, atom = R.atom, mol = R.mol, place = R.place, doors = R.doors, badge = R.badge, dots = R.dots, arrow = R.arrow, glow = R.glow, flash = R.flash, face = R.face, blades = R.blades;
var BROWN = '#a85b00';
KIND.SU = ['#f2c230', INK, 21]; KIND.NA = ['#6a3d9a', '#fff', 21]; KIND.OM = [RED, '#fff', 20]; KIND.CM = ['#2e7d32', '#fff', 21]; KIND.NP = ['#1f4fa8', '#fff', 21];
function P2(o, n, m) { return Object.assign({}, o, n, m); }
function still(c, at, s, o) { return mol(c, at, s, s, 1, o); }
function label(c, s, x, y, a, col) { alpha(c, a === undefined ? 1 : a, function () { text(c, s, x, y, 18, { color: col || BLUE }); }); }
function snips(c, x, y, open, a) { // small scissors pointing down; the tips meet at (x, y)
  alpha(c, a, function () {
    c.save(); c.translate(x, y - 34); [-1, 1].forEach(function (s) { c.save(); c.rotate(s * (0.07 + open * 0.4)); line(c, 0, 0, 0, 34, 5, BLUE); line(c, 0, 0, s * 6, -12, 5, BLUE); c.beginPath(); c.arc(s * 8, -19, 8, 0, TAU); c.fillStyle = '#fff'; c.fill(); c.lineWidth = 4; c.strokeStyle = BLUE; c.stroke(); c.restore(); }); c.restore();
  });
}
function tail(c, x1, y, x2, col) { c.beginPath(); c.moveTo(x1, y); var n = 6; for (var i = 1; i <= n; i++) c.lineTo(lerp(x1, x2, i / n), y + (i % 2 ? -9 : 9)); c.lineWidth = 4.5; c.lineJoin = c.lineCap = 'round'; c.strokeStyle = col || BROWN; c.stroke(); }

/* 1. Saponification -------------------------------------------------------- */
var Y = [88, 188, 288], fatAt = {}, fat = { p: {}, b: [] }, fatCut = { p: {}, b: [] }, soapS = { p: {}, b: [] };
Y.forEach(function (y, i) {
  Object.assign(fatAt, (function () { var o = {}; o['g' + i] = ['G', i === 1 ? 'CH' : 'CH₂']; o['o' + i] = ['O', 'O']; o['c' + i] = ['C', 'C']; o['d' + i] = ['O', 'O']; o['n' + i] = ['NA', 'Na⁺']; o['q' + i] = ['O', 'O']; o['h' + i] = ['H', 'H']; return o; })());
  function put(s, cx, n, q, h) { s.p['g' + i] = [40, y]; s.p['o' + i] = [100, y]; s.p['c' + i] = [cx, y]; s.p['d' + i] = [cx, y - 52]; s.p['n' + i] = n; s.p['q' + i] = q; s.p['h' + i] = h; s.b.push('g' + i + '-o' + i, 'c' + i + '-d' + i + ':2'); if (i) s.b.push('g' + (i - 1) + '-g' + i); }
  put(fat, 164, [366, y], [414, y], [452, y]); fat.b.push('o' + i + '-c' + i, 'q' + i + '-h' + i);
  put(fatCut, 226, [366, y], [414, y], [452, y]); fatCut.b.push('q' + i + '-h' + i);
  put(soapS, 306, [202, y], [246, y], [138, y]); soapS.b.push('o' + i + '-h' + i, 'c' + i + '-q' + i);
});
function tails(P) { return function (c) { Y.forEach(function (y, i) { tail(c, P['c' + i][0], P['c' + i][1], P['c' + i][0] + 112); }); }; }
function fatDraw(c, a, b, f, o) { return mol(c, fatAt, a, b, f, Object.assign({}, o, { under: function (P) { if (o && o.under) o.under(P); tails(P)(c); } })); }
var makeSoap = { name: 'Make soap', steps: [
  { cap: 'Meet a fat: one glycerol (left) holding three long fatty acid chains. Each link is an ester. Three NaOH are ready.', secs: 0.8, draw: function (c, f) { fatDraw(c, fat, fat, f); } },
  { cap: 'Predict first. How many NaOH does it take to free all three chains?', secs: 0.8, draw: function (c, f) { fatDraw(c, fat, fat, f); }, ask: { a: ['One', 'Three'], ok: 1, right: 'Yes! There are three ester links, and each one uses up one NaOH.', wrong: 'Count the ester links. There are three, and each one uses up its own NaOH.' } },
  { cap: 'Snip, snip, snip! Each cut lands on the single bond between the C=O carbon and the linking O, the same place the water scissors cut.', secs: 3.6, draw: function (c, f) {
    var P = {}, k; Y.forEach(function (y, i) { var h = ease(seg(f, 0.2 + i * 0.27, 0.36 + i * 0.27)); for (k in fat.p) if (k.slice(1) == i) P[k] = [lerp(fat.p[k][0], fatCut.p[k][0], h), fat.p[k][1]]; });
    var b = fat.b.filter(function (s) { return !/^o/.test(s) || f < 0.2 + s[1] * 0.27; }); fatDraw(c, { p: P, b: b }, { p: P, b: b }, 1);
    Y.forEach(function (y, i) { var u = seg(f, i * 0.27, 0.2 + i * 0.27), v = seg(f, 0.2 + i * 0.27, 0.3 + i * 0.27); snips(c, 132, y + 5, 1 - ease(seg(u, 0.6, 1)), Math.min(seg(u, 0, 0.25), 1 - v)); flash(c, 132, y, seg(f, 0.19 + i * 0.27, 0.36 + i * 0.27)); }); } },
  { cap: 'Each NaOH fills the two open ends. Its H goes on glycerol’s O. Its O goes on the C=O carbon, with Na⁺ right beside it.', secs: 3, draw: function (c, f) { var at = f < 0.75 ? fatAt : soapAt; var A = {}, k; for (k in soapS.p) { var hh = k[0] === 'h', nq = k[0] === 'n' || k[0] === 'q', g = ease(hh ? seg(f, 0.08, 0.5) : seg(f, 0.4, 0.85)), a = fatCut.p[k], b = soapS.p[k]; A[k] = [lerp(a[0], b[0], g), lerp(a[1], b[1], g) + (hh || nq ? 34 * Math.sin(g * Math.PI) : 0)]; } mol(c, at, { p: A, b: fatCut.b }, { p: A, b: soapS.b }, f, { cut: [0, 0.12], join: [0.82, 1], under: function (P) { [0, 1, 2].forEach(function (i) { glow(c, P, ['q' + i, 'h' + i, 'n' + i], seg(f, 0, 0.15)); }); tails(P)(c); } }); } },
  { cap: 'One fat and three NaOH gave glycerol and three soaps. The NaOH is used up, so this does not run backward.', secs: 0.8, draw: function (c, f) { mol(c, soapAt, soapS, soapS, 1, { under: function (P) { tails(P)(c); } }); label(c, 'glycerol', 58, 20, f); label(c, '3 soaps', 380, 20, f); } }
] };
var soapAt = Object.assign({}, fatAt); [0, 1, 2].forEach(function (i) { soapAt['q' + i] = ['OM', 'O⁻']; });

var trAt = { M: ['G', 'CH₃'], C: ['C', 'C'], D: ['O', 'O'], O: ['O', 'O'], E: ['G', 'CH₂CH₃'], Q: ['G', 'OH⁻'], N: ['NA', 'Na⁺'] }, trEnd = Object.assign({}, trAt, { O: ['OM', 'O⁻'], Q: ['G', 'OH'] });
var tr0 = { M: [55, 130], C: [135, 130], D: [135, 48], O: [215, 130], E: [335, 130], Q: [215, 255], N: [335, 255] }, trB = ['M-C', 'C-D:2', 'C-O'];
function signs(c, P, a) { alpha(c, a, function () { [['O', '–', 0], ['E', '+', 1], ['Q', '–', 0], ['N', '+', 1]].forEach(function (q) { var x = P[q[0]][0], y = P[q[0]][1] - 36; c.beginPath(); c.arc(x, y, 12, 0, TAU); c.fillStyle = q[2] ? BLUE : '#fff'; c.fill(); c.lineWidth = 2.5; c.strokeStyle = BLUE; c.stroke(); text(c, q[1], x, y + 1, 20, { color: q[2] ? '#fff' : BLUE, halo: 0 }); }); }); }
function trP(f) { var g = ease(f), s = Math.sin(g * Math.PI); return P2(tr0, { E: [335 + 62 * s, lerp(130, 255, g)], N: [335 - 30 * s, lerp(255, 130, g)] }); }
var trade = { name: 'Trade the positives', steps: [
  { cap: 'Meet ethyl acetate, an ester, and NaOH below it. Here is a quick way to write the products.', secs: 0.8, draw: function (c, f) { still(c, trAt, { p: tr0, b: trB.concat('O-E') }); } },
  { cap: 'O and OH are negative. CH₂CH₃ and Na⁺ are positive. What trades?', secs: 1, draw: function (c, f) { var P = still(c, trAt, { p: tr0, b: trB.concat('O-E') }); signs(c, P, f); }, ask: { a: ['The positives', 'The C=O'], ok: 0, right: 'Yes! Trade positives, because we always like being positive around here.', wrong: 'The one C=O stays put. Trade the two plus signs!' } },
  { cap: 'Trade the positives! Na⁺ moves up to the O⁻, and the carbon group moves down to the OH.', secs: 3, draw: function (c, f) { var g = seg(f, 0.2, 0.85), p = trP(g), b = trB.concat(f < 0.15 ? 'O-E' : f > 0.88 ? 'Q-E' : []), P = still(c, f < 0.15 ? trAt : trEnd, { p: p, b: b }); signs(c, P, 1 - seg(f, 0.85, 1)); } },
  { cap: 'The products are sodium acetate, a salt, and ethanol. The trade is a shortcut for the products. In the flask, the bond that breaks is the one between the C=O carbon and the O.', secs: 0.8, draw: function (c, f) { still(c, trEnd, { p: trP(1), b: trB.concat('Q-E') }); label(c, 'sodium acetate', 270, 78, f); label(c, 'ethanol', 275, 300, f); } }
] };

function soapIon(c, x, y, a, L) { c.save(); c.translate(x, y); c.rotate(a); c.beginPath(); c.moveTo(0, 0); for (var i = 1; i <= 6; i++) c.lineTo(i * L / 6, i % 2 ? -4 : 4); c.lineWidth = 3.5; c.lineJoin = c.lineCap = 'round'; c.strokeStyle = BROWN; c.stroke(); c.restore(); c.beginPath(); c.arc(x, y, 11, 0, TAU); c.fillStyle = BLUE; c.fill(); c.lineWidth = 1.6; c.strokeStyle = INK; c.stroke(); text(c, '–', x, y, 18, { color: '#fff', halo: 0 }); }
function water(c) { c.fillStyle = '#e6f3fc'; c.fillRect(0, 0, 480, 296); } function skin(c) { c.fillStyle = '#e7bf9f'; c.fillRect(0, 296, 480, 60); text(c, 'skin', 440, 318, 17, { halo: 0 }); }
function grease(c, x, y, sq) { c.beginPath(); c.ellipse(x, y, 50 + 14 * sq, 50 - 12 * sq, 0, 0, TAU); c.fillStyle = '#f2cf63'; c.fill(); c.lineWidth = 2.5; c.strokeStyle = '#8a6a10'; c.stroke(); text(c, 'grease', x, y, 17, { halo: 0 }); }
var ions = []; for (var i0 = 0; i0 < 12; i0++) { var an = -Math.PI / 2 + (i0 - 5.5) * TAU / 12, side = i0 < 6 ? -1 : 1; var im = i0 % 6; ions.push({ t: an, x: side < 0 ? 34 + (im % 2) * 84 : 446 - (im % 2) * 84, y: 38 + Math.floor(im / 2) * 62 + (im % 2) * 18, a: side < 0 ? [0.5, -0.4, 0.1, 0.9, -0.5, 0.3][im] : Math.PI - [-0.3, 0.6, 0.5, -0.2, 0.2, -0.6][im] }); }
function wash(c, g, lift) { var x = 240 + 0 * lift, y = 258 - 100 * ease(lift); water(c); skin(c);
  ions.forEach(function (q, i) { var low = Math.sin(q.t) > 0.3 ? seg(lift, 0.35, 0.8) : seg(g, 0.02 * i, 0.72 + 0.02 * i), h = ease(low), tx = x + 88 * Math.cos(q.t), ty = y + 88 * Math.sin(q.t), da = q.t + Math.PI - q.a; da = Math.atan2(Math.sin(da), Math.cos(da)); q.now = [lerp(q.x, tx, h), lerp(q.y, ty, h), q.a + da * h]; });
  grease(c, x, y, 1 - ease(lift)); ions.forEach(function (q) { soapIon(c, q.now[0], q.now[1], q.now[2], 46); }); }
var washV = { name: 'Wash off grease', steps: [
  { cap: 'One soap ion has two ends. The head is COO⁻, an ion, so it likes water. The long tail is all C and H, so it likes grease.', secs: 0.8, draw: function (c, f) { water(c); skin(c); c.save(); c.translate(120, 140); c.scale(2.4, 2.4); soapIon(c, 0, 0, 0, 92); c.restore(); label(c, 'head: likes water', 120, 92); label(c, 'tail: likes grease', 270, 186, 1, BROWN); } },
  { cap: 'Grease is stuck to skin, and water alone cannot lift it. Soap is all around. Predict: which end goes into the grease?', secs: 0.8, draw: function (c) { wash(c, 0, 0); }, ask: { a: ['The tail', 'The head'], ok: 0, right: 'Yes! Like dissolves like. The nonpolar tail goes into the nonpolar grease.', wrong: 'Not this time. The head is an ion and stays in the water. The nonpolar tail goes into the nonpolar grease.' } },
  { cap: 'The tails dive into the grease. The heads stay outside, in the water.', secs: 2.8, draw: function (c, f) { wash(c, f, 0); } },
  { cap: 'The grease lifts off the skin, and more soap closes in underneath. This ball is a micelle: tails inside, heads outside.', secs: 2.8, draw: function (c, f) { wash(c, 1, f); } },
  { cap: 'The outside of the micelle is all heads, so water can carry the whole thing down the drain.', secs: 1, draw: function (c, f) { wash(c, 1, 1); label(c, 'micelle', 240, 34, f); } }
] };

/* 2. Disulfide bonds -------------------------------------------------------- */
var dsAt = { K: ['G', 'CH₂'], S: ['SU', 'S'], H: ['H', 'H'], K2: ['G', 'CH₂'], S2: ['SU', 'S'], H2: ['H', 'H'], A: ['OX', '[O]'] };
var dsO = Object.assign({}, dsAt, { A: ['O', 'O'] }), dsH = Object.assign({}, dsAt); delete dsH.A; var dsHX = Object.assign({}, dsH, { H: ['HX', '[H]'], H2: ['HX', '[H]'] });
var ds0 = { p: { K: [96, 205], S: [158, 205], H: [206, 205], H2: [274, 205], S2: [322, 205], K2: [384, 205], A: [240, 88] }, b: ['K-S', 'S-H', 'K2-S2', 'S2-H2'] };
var ds1 = { p: { K: [140, 205], S: [204, 205], H: [200, 40], H2: [280, 40], S2: [276, 205], K2: [340, 205], A: [240, 84] }, b: ['K-S', 'K2-S2', 'S-S2', 'A-H', 'A-H2'] };
var ds2 = { p: { K: [140, 205], S: [204, 205], H: [200, 80], H2: [280, 80], S2: [276, 205], K2: [340, 205] }, b: ['K-S', 'K2-S2', 'S-S2'] }, ds3 = { p: P2(ds0.p), b: ds0.b }; delete ds3.p.A;
function strands(P) { return function (c) { [[P.K[0] - 32, -1], [P.K2[0] + 32, 1]].forEach(function (q) { c.beginPath(); for (var y = 60; y <= 322; y += 4) { var x = q[0] + q[1] * 12 * (1 - Math.cos((y - 205) / 24)); y === 60 ? c.moveTo(x, y) : c.lineTo(x, y); } c.lineWidth = 9; c.lineCap = 'round'; c.strokeStyle = '#8fb9b1'; c.stroke(); }); }; }
function dsm(c, at, a, b, f, o) { o = o || {}; return mol(c, at, a, b, f, Object.assign({}, o, { under: function (P) { strands(P)(c); if (o.g) glow(c, P, ['H', 'H2'], o.g); } })); }
var linkV = { name: 'Link up', steps: [
  { cap: 'Meet two cysteines on two protein chains. Each side chain ends in a thiol, –SH. [O] stands for any oxidizing agent.', secs: 0.8, draw: function (c, f) { face(c, dsm(c, dsAt, ds0, ds0, f), 'A', [0, 1]); } },
  { cap: 'Predict first. What has to leave before the two S atoms can bond?', secs: 0.8, draw: function (c, f) { face(c, dsm(c, dsAt, ds0, ds0, f), 'A', [Math.sin(f * TAU), 0.8]); }, ask: { a: ['The two H atoms', 'The two CH₂'], ok: 0, right: 'Yes! Each S lets go of its H, and that opens a spot on each S.', wrong: 'The CH₂ groups hold S to the chain, so they stay. Each S lets go of its H.' } },
  { cap: 'Lose H. [O] takes both H atoms and they leave as water. The two S atoms join.', secs: 3, draw: function (c, f) { dsm(c, f < 0.3 ? dsAt : dsO, ds0, ds1, f, { cut: [0.1, 0.35], join: [0.7, 1], g: seg(f, 0, 0.12) }); flash(c, 240, 205, seg(f, 0.8, 1)); } },
  { cap: 'The S–S link is a disulfide bond. Losing H is oxidation. This is a real covalent bond, so it helps lock a protein’s shape.', secs: 0.8, draw: function (c, f) { dsm(c, dsO, ds1, ds1, f, { g: 1 }); label(c, 'disulfide bond', 240, 254, f); label(c, 'H₂O', 312, 94, f); } }
] };
var breakV = { name: 'Break it', steps: [
  { cap: 'Two protein chains are held together by a disulfide bond, S–S. [H] stands for any reducing agent.', secs: 0.8, draw: function (c, f) { var P = dsm(c, dsHX, ds2, ds2, f); face(c, P, 'H', [0.3, 1]); face(c, P, 'H2', [-0.3, 1]); } },
  { cap: 'Predict first. The S–S bond is about to break. Where do the two H atoms go?', secs: 0.8, draw: function (c, f) { var P = dsm(c, dsHX, ds2, ds2, f), k = Math.sin(f * TAU); face(c, P, 'H', [k, 0.8]); face(c, P, 'H2', [-k, 0.8]); }, ask: { a: ['One on each S', 'Both on one S'], ok: 0, right: 'Yes! When S–S breaks, each S has room for one H.', wrong: 'Each S makes two bonds. After S–S breaks, each S has room for one H.' } },
  { cap: 'Gain H. The S–S bond breaks, and each S picks up one H.', secs: 3, draw: function (c, f) { var P = dsm(c, f < 0.5 ? dsHX : dsH, ds2, ds3, f, { cut: [0.2, 0.45], join: [0.7, 1], g: seg(f, 0.5, 0.65) }); if (f < 0.5) { face(c, P, 'H', [0.3, 1]); face(c, P, 'H2', [-0.3, 1]); } } },
  { cap: 'Two thiols, –SH, are back, and the chains can move apart. Gaining H is reduction. Heat and alcohol cannot break this bond, but a reducing agent can.', secs: 0.8, draw: function (c, f) { dsm(c, dsH, ds3, ds3, f, { g: 1 }); label(c, '–SH', 182, 158, f); label(c, 'HS–', 298, 158, f); } }
] };
/* a perm: two strands with 4 S sites each; b = how curled, s = how far strand 2 has slid */
function strandPt(k, u, b) { var r = k ? 92 : 142, a = Math.PI * 1.1 - u * Math.PI * 1.2; return [lerp(60 + 360 * u, 240 + r * Math.cos(a), b), lerp(k ? 215 : 125, 205 - r * Math.sin(a), b)]; }
var SITE = [0.14, 0.38, 0.62, 0.86];
function perm(c, b, link, mode) { // mode 0 old links, 1 new links; link 0..1 how much of each S-S shows
  var s = -0.24 * b, u, q;
  alpha(c, b, function () { c.beginPath(); c.arc(240, 205, 60, 0, TAU); c.fillStyle = '#e4d9f2'; c.fill(); c.lineWidth = 3; c.strokeStyle = '#6a3d9a'; c.stroke(); text(c, 'roller', 240, 205, 17, { halo: 0 }); });
  [0, 1].forEach(function (k) { c.beginPath(); for (u = 0; u <= 1.001; u += 0.02) { q = strandPt(k, u + (k ? s : 0), b); u ? c.lineTo(q[0], q[1]) : c.moveTo(q[0], q[1]); } c.lineWidth = 13; c.lineCap = c.lineJoin = 'round'; c.strokeStyle = '#8a5a34'; c.stroke(); });
  var T = SITE.map(function (v) { return strandPt(0, v, b); }), B = SITE.map(function (v) { return strandPt(1, v + s, b); });
  alpha(c, link, function () { T.forEach(function (t, i) { var d = B[i + mode]; if (d) line(c, t[0], t[1], d[0], d[1], 6, INK); }); });
  [T, B].forEach(function (L, k) { L.forEach(function (t, i) { var bare = mode ? (k ? i === 0 : i === 3) : 0; alpha(c, bare ? 1 : 1 - link, function () { var o = L === T ? B : T, j = k ? i - mode : i + mode, e = o[j] || (k ? [240, 205] : [240, 205]), l = Math.hypot(e[0] - t[0], e[1] - t[1]) || 1, hx = t[0] + (e[0] - t[0]) / l * 25, hy = t[1] + (e[1] - t[1]) / l * 25; if (bare && !k) { hx = t[0] + 24; hy = t[1] - 8; } if (bare && k) { hx = t[0] + 14; hy = t[1] + 22; } c.beginPath(); c.arc(hx, hy, 9, 0, TAU); c.fillStyle = '#fff'; c.fill(); c.lineWidth = 1.6; c.strokeStyle = INK; c.stroke(); text(c, 'H', hx, hy + 1, 12, { halo: 0 }); }); c.beginPath(); c.arc(t[0], t[1], 14, 0, TAU); c.fillStyle = '#f2c230'; c.fill(); c.lineWidth = 1.8; c.strokeStyle = INK; c.stroke(); text(c, 'S', t[0], t[1] + 1, 17, { halo: 0 }); }); });
}
var permV = { name: 'A hair perm', steps: [
  { cap: 'Two protein chains in a straight hair. Disulfide bonds, S–S, hold them in place, so the hair stays straight.', secs: 0.8, draw: function (c) { perm(c, 0, 1, 0); } },
  { cap: 'First lotion: [H]. Reduction breaks each S–S into two –SH groups. Now the chains are free to slide.', secs: 2.2, draw: function (c, f) { perm(c, 0, 1 - seg(f, 0.3, 0.8), 0); label(c, '[H]', 240, 60, Math.min(seg(f, 0, 0.2), 1)); } },
  { cap: 'Wrap the hair on a roller. The chains bend and slide, so each S now faces a new partner.', secs: 3, draw: function (c, f) { perm(c, ease(f), 0, f < 0.5 ? 0 : 1); } },
  { cap: 'Predict first. Which one makes new S–S bonds and locks in the curl?', secs: 0.6, draw: function (c) { perm(c, 1, 0, 1); }, ask: { a: ['[O]', '[H]'], ok: 0, right: 'Yes! Oxidation takes the H atoms away, and new S–S bonds form.', wrong: '[H] was the first lotion, and it broke the bonds. To make them again, take the H atoms away with [O].' } },
  { cap: 'Second lotion: [O], often hydrogen peroxide. New S–S bonds form in new places, so the curl stays after the roller comes out.', secs: 2.4, draw: function (c, f) { perm(c, 1, seg(f, 0.25, 0.8), 1); label(c, '[O]', 240, 34, seg(f, 0, 0.2)); } }
] };

/* 3. Transamination ---------------------------------------------------------- */
function transV(x) { // x.l, x.r: side chains; the NH3+ starts on side x.from (0 left, 1 right)
  var at = { C: ['C', 'C'], A: ['G', 'COO⁻'], R1: ['G', x.l], C2: ['C', 'C'], A2: ['G', 'COO⁻'], R2: ['G', x.r], N: ['G', 'NH₃⁺'], H: ['H', 'H'], O: ['O', 'O'] };
  var fix = { C: [118, 200], A: [40, 200], R1: [118, 285], C2: [362, 200], A2: [440, 200], R2: [362, 285] }, fb = ['C-A', 'C-R1', 'C2-A2', 'C2-R2'];
  var Lf = { p: P2(fix, { N: [118, 112], H: [184, 200], O: [362, 112] }), b: fb.concat('C-N', 'C-H', 'C2-O:2') }, Rt = { p: P2(fix, { N: [362, 112], H: [296, 200], O: [118, 112] }), b: fb.concat('C2-N', 'C2-H', 'C-O:2') };
  var S0 = x.from ? Rt : Lf, S1 = x.from ? Lf : Rt;
  function go(f) { var g = ease(seg(f, 0.2, 0.8)), P = place(S0, S1, g), s = Math.sin(g * Math.PI); P.N = [P.N[0], P.N[1] - 58 * s]; P.O = [P.O[0], P.O[1] + 24 * s]; return P; }
  function names(c, a, b, k) { label(c, a, 112, 30, k); label(c, b, 362, 30, k); }
  return { name: x.name, steps: [
    { cap: x.meet, secs: 0.8, draw: function (c) { still(c, at, S0); names(c, x.n0[0], x.n0[1], 1); } },
    { cap: 'Predict first. Trans means across. Which two groups will trade places?', secs: 0.8, draw: function (c) { still(c, at, S0); names(c, x.n0[0], x.n0[1], 1); }, ask: { a: ['NH₃⁺ and O', 'The two COO⁻'], ok: 0, right: 'Yes! The amino group and the C=O oxygen trade places.', wrong: 'Those two are the same, so nothing would change. NH₃⁺ and O trade places.' } },
    { cap: 'Trade! The amino group, and one H, cross to the keto acid. The O crosses the other way. An enzyme with vitamin B₆ carries the amino group.', secs: 3.2, draw: function (c, f) { var p = go(f), b = f < 0.14 ? S0.b : f > 0.84 ? S1.b : fb; mol(c, at, { p: p, b: b }, { p: p, b: b }, 1, { under: function (P) { glow(c, P, ['H', 'O'], seg(f, 0, 0.12)); alpha(c, seg(f, 0, 0.12), function () { c.beginPath(); c.ellipse(P.N[0], P.N[1], 46, 30, 0, 0, TAU); c.fillStyle = '#a5d4f7'; c.fill(); }); } }); } },
    { cap: x.end, secs: 0.8, draw: function (c, f) { still(c, at, S1); names(c, x.n1[0], x.n1[1], f); } }
  ] };
}

/* 4. Beta-oxidation ----------------------------------------------------------- */
var boAt = { T: ['G', 'chain'], B: ['C', 'C'], A: ['C', 'C'], C: ['C', 'C'], O: ['O', 'O'], S: ['G', 'S–CoA'], b1: ['H', 'H'], b2: ['H', 'H'], a1: ['H', 'H'], a2: ['H', 'H'] };
var boP = { T: [52, 200], B: [142, 200], A: [226, 200], C: [310, 200], O: [310, 116], S: [410, 200], b1: [142, 134], b2: [142, 266], a1: [226, 134], a2: [226, 266] };
var spine = ['T-B', 'A-C', 'C-O:2', 'C-S'], bo0 = { p: boP, b: spine.concat('B-A', 'B-b1', 'B-b2', 'A-a1', 'A-a2') };
var bo1 = { p: P2(boP, { b1: [96, 62], a2: [134, 62] }), b: spine.concat('B-A:2', 'B-b2', 'A-a1') };
function greek(c, y) { label(c, 'β', 172, y || 228, 1, BROWN); label(c, 'α', 256, y || 228, 1, BROWN); }
function count4(c, n) { text(c, 'Reaction ' + n + ' of 4', 396, 28, 17, { color: BLUE }); }
var bo2at = Object.assign({}, boAt, { W: ['O', 'O'], w1: ['H', 'H'], w2: ['H', 'H'] }); delete bo2at.b1; delete bo2at.a2;
function drop(p) { var q = P2(p); delete q.b1; delete q.a2; return q; }
var bo2 = { p: P2(drop(boP), { W: [238, 62], w1: [194, 36], w2: [282, 36] }), b: spine.concat('B-A:2', 'B-b2', 'A-a1', 'W-w1', 'W-w2') };
var bo3 = { p: P2(bo2.p, { W: [142, 122], w1: [96, 88], w2: [226, 266] }), b: spine.concat('B-A', 'B-b2', 'A-a1', 'W-w1', 'B-W', 'A-w2') };
var bo4 = { p: P2(bo3.p, { W: [142, 116], w1: [112, 60], b2: [62, 60] }), b: spine.concat('B-A', 'A-a1', 'B-W:2', 'A-w2') };
var bo5at = Object.assign({}, bo2at, { K: ['G', 'S–CoA'], k: ['H', 'H'] }); delete bo5at.w1; delete bo5at.b2; function drop2(p) { var q = P2(p); delete q.w1; delete q.b2; return q; }
var bo5 = { p: P2(drop2(bo4.p), { K: [92, 318], k: [30, 318] }), b: spine.concat('B-A', 'A-a1', 'B-W:2', 'A-w2', 'K-k') };
var bo6 = { p: { T: [66, 118], B: [156, 118], W: [156, 44], K: [256, 118], A: [186, 268], a1: [186, 208], w2: [186, 326], k: [128, 268], C: [266, 268], O: [266, 192], S: [366, 268] }, b: spine.concat('B-W:2', 'A-a1', 'A-w2', 'B-K', 'A-k') };
function carrier(c, a, b, f, x) { badge(c, f < 0.75 ? a : b, x, 24, f < 0.75 ? '#4a5862' : BLUE); }
var oneTurn = { name: 'One turn', steps: [
  { cap: 'Meet a fatty acid chain, tied to CoA. Find the α carbon, next to the C=O, and the β carbon after it. All the action is at β.', secs: 0.8, draw: function (c) { still(c, boAt, bo0); greek(c); } },
  { cap: 'Reaction 1, lose H. FAD takes one H from β and one from α. A C=C forms, and it is trans. FAD becomes FADH₂.', secs: 2.8, draw: function (c, f) { mol(c, boAt, bo0, bo1, f, { move: [0.15, 0.75], cut: [0.05, 0.25], fade: { b1: 1 - seg(f, 0.72, 0.85), a2: 1 - seg(f, 0.72, 0.85) }, under: function (P) { glow(c, P, ['b1', 'a2'], Math.min(seg(f, 0, 0.12), 1 - seg(f, 0.7, 0.8))); } }); greek(c); carrier(c, 'FAD', 'FADH₂', f, 112); count4(c, 1); } },
  { cap: 'Reaction 2, add water. The doors open. OH goes on the β carbon and H goes on the α carbon.', secs: 2.8, draw: function (c, f) { mol(c, bo2at, bo2, bo3, f, { move: [0.2, 0.85], cut: [0.1, 0.35], join: [0.7, 1], under: function (P) { glow(c, P, ['W', 'w1', 'w2'], seg(f, 0, 0.12)); } }); greek(c); count4(c, 2); } },
  { cap: 'Reaction 3, lose H again. NAD⁺ takes two H, and the OH on β becomes C=O. The products are NADH and H⁺.', secs: 2.8, draw: function (c, f) { mol(c, bo2at, bo3, bo4, f, { move: [0.15, 0.75], cut: [0.05, 0.25], fade: { w1: 1 - seg(f, 0.72, 0.85), b2: 1 - seg(f, 0.72, 0.85) }, under: function (P) { glow(c, P, ['w1', 'b2'], Math.min(seg(f, 0, 0.12), 1 - seg(f, 0.7, 0.8))); } }); greek(c); carrier(c, 'NAD⁺', 'NADH + H⁺', f, 82); count4(c, 3); } },
  { cap: 'Predict first. A new CoA–SH arrives, and it will cut the chain. Where?', secs: 0.8, draw: function (c, f) { still(c, bo5at, bo5, { fade: { K: ease(f), k: ease(f) } }); greek(c); }, ask: { a: ['Between α and β', 'Between α and C=O'], ok: 0, right: 'Yes! The cut leaves a two-carbon piece: α and the old C=O.', wrong: 'Not this time. Two carbons leave together, α and the old C=O. So the cut is between α and β.' } },
  { cap: 'Reaction 4, cut. Snip between α and β! The new S–CoA goes on β, and its H goes on α.', secs: 3.4, draw: function (c, f) { var A = {}, k, g1 = ease(seg(f, 0.34, 0.6)), g2 = ease(seg(f, 0.55, 0.9)); for (k in bo6.p) { var kk = k === 'K' || k === 'k', g = kk ? g2 : g1; A[k] = [lerp(bo5.p[k][0], bo6.p[k][0], g) - (k === 'K' ? 86 * Math.sin(g * Math.PI) : 0), lerp(bo5.p[k][1], bo6.p[k][1], g)]; } mol(c, bo5at, { p: A, b: bo5.b }, { p: A, b: bo6.b }, f, { cut: [0.28, 0.34], join: [0.86, 1], under: function (P) { alpha(c, seg(f, 0, 0.15), function () { c.beginPath(); c.ellipse(P.K[0], P.K[1], 52, 28, 0, 0, TAU); c.fillStyle = '#a5d4f7'; c.fill(); }); glow(c, P, ['k'], seg(f, 0, 0.15)); } }); snips(c, 184, 205, 1 - ease(seg(f, 0.12, 0.28)), Math.min(seg(f, 0, 0.1), 1 - seg(f, 0.36, 0.44))); flash(c, 184, 200, seg(f, 0.27, 0.45)); count4(c, 4); } },
  { cap: 'Two carbons leave as acetyl CoA. The chain is two carbons shorter and already has a new CoA, so it goes around again. Each turn makes 1 FADH₂ and 1 NADH.', secs: 0.8, draw: function (c, f) { still(c, bo5at, bo6); label(c, '2 carbons shorter', 390, 118, f); label(c, 'acetyl CoA', 366, 226, f); } }
] };
/* sixteen carbons, cut into pairs from the CoA end */
function beads(c, cuts, f) { // cuts already made, f: progress of the next one
  for (var p = 7; p >= 0; p--) { // pair p counts from the far (CH3) end
    var k = 7 - p, gone = k < cuts ? 1 : k === cuts ? f : 0, g = ease(gone), last = p === 0; if (last) g = ease(seg(cuts + f, 6, 7)); // the last pair is what is left after cut 7
    for (var j = 0; j < 2; j++) {
      var i = p * 2 + j, x0 = 30 + i * 28, y0 = 120 + (i % 2 ? -13 : 13), slot = last ? 7 : k, x1 = 66 + (slot % 4) * 116 + (j ? 15 : -15), y1 = 226 + Math.floor(slot / 4) * 62, x = lerp(x0, x1, g), y = lerp(y0, y1, g);
      if (j) line(c, lerp(30 + (i - 1) * 28, x1 - 30, g), lerp(133, y1, g), x, y, 5); else if (p && gone < 0.02) line(c, 30 + (i - 1) * 28, 107, x, y, 5);
    }
    for (j = 0; j < 2; j++) { i = p * 2 + j; x0 = 30 + i * 28; y0 = 120 + (i % 2 ? -13 : 13); slot = last ? 7 : k; x1 = 66 + (slot % 4) * 116 + (j ? 15 : -15); y1 = 226 + Math.floor(slot / 4) * 62; c.beginPath(); c.arc(lerp(x0, x1, g), lerp(y0, y1, g), 13, 0, TAU); c.fillStyle = p % 2 ? '#3d4650' : BLUE; c.fill(); c.lineWidth = 1.6; c.strokeStyle = INK; c.stroke(); text(c, 'C', lerp(x0, x1, g), lerp(y0, y1, g) + 1, 15, { color: '#fff', halo: 0 }); }
  }
}
var countV = { name: 'Count the cuts', steps: [
  { cap: 'Meet palmitic acid: 16 carbons in a row. β-Oxidation cuts off two carbons at a time.', secs: 0.8, draw: function (c) { beads(c, 0, 0); label(c, 'palmitic acid, 16 C', 240, 50); label(c, 'C=O end', 420, 166); } },
  { cap: 'Predict first. Sixteen carbons make 8 pairs. How many cuts does it take?', secs: 0.8, draw: function (c) { beads(c, 0, 0); label(c, '16 C ÷ 2 = 8 pairs', 240, 50); label(c, 'C=O end', 420, 166); }, ask: { a: ['7', '8'], ok: 0, right: 'Yes! The last cut makes two pairs at once, so it is always one less than the pairs.', wrong: 'Close! Think of cutting a ribbon. The last cut makes two pairs at once, so 8 pairs need only 7 cuts.' } },
  { cap: 'Watch the scissors and count. Each cut is one full turn of the four reactions.', secs: 7, draw: function (c, f) { var u = Math.min(6.999, f * 7), n = Math.floor(u), g = u - n, x = 30 + (13 - n * 2) * 28 + 14; if (f >= 1) { n = 7; g = 0; } beads(c, n, seg(g, 0.45, 1)); if (n < 7) { snips(c, x, 126, 1 - ease(seg(g, 0.12, 0.38)), 1 - seg(g, 0.5, 0.65)); } label(c, 'cuts: ' + (n + (g > 0.42 ? 1 : 0)), 240, 34); } },
  { cap: 'Seven turns gave 8 acetyl CoA, 7 FADH₂ and 7 NADH. For any even chain: acetyl CoA is carbons ÷ 2, and turns are one less.', secs: 0.8, draw: function (c, f) { beads(c, 7, 0); label(c, '8 acetyl CoA', 240, 70, f); label(c, '7 FADH₂ + 7 NADH', 240, 104, f); label(c, '7 turns', 240, 36, f, INK); } }
] };

/* 5. Amine meets acid ------------------------------------------------------------ */
function pair(c, P, a) { alpha(c, a, function () { [-8, 8].forEach(function (d) { c.beginPath(); c.arc(P.N[0] + 30, P.N[1] + d, 5, 0, TAU); c.fillStyle = '#e08a00'; c.fill(); c.lineWidth = 1.4; c.strokeStyle = INK; c.stroke(); }); }); }
function amineV(x) { // x.x: the acid's other atoms; x.a, x.b: their positions before and after; x.xb: their bonds; x.link: the atom that holds H
  var at = Object.assign({ N: ['N', 'N'], M: ['G', 'CH₃'], h1: ['H', 'H'], h2: ['H', 'H'], H: ['H', 'H'] }, x.x), end = Object.assign({}, at, { N: ['NP', 'N⁺'] }, x.x2), am = { N: [160, 185], M: [76, 185], h1: [160, 112], h2: [160, 258] }, ab = ['N-M', 'N-h1', 'N-h2'].concat(x.xb);
  var S0 = { p: P2(am, x.a, { H: x.h }), b: ab.concat('H-' + x.link) }, S1 = { p: P2(am, x.b, { H: [232, 185] }), b: ab.concat('N-H') };
  return { name: x.name, steps: [
    { cap: x.meet + ' The two orange dots are nitrogen’s lone pair.', secs: 0.8, draw: function (c) { pair(c, still(c, at, S0), 1); label(c, 'methylamine', 118, 36); label(c, x.nm, x.nx, x.ny); } },
    { cap: 'Predict first. The acid has an H⁺ to give away. What picks it up?', secs: 1, draw: function (c, f) { var P = still(c, at, S0), k = Math.sin(f * TAU) * 3; pair(c, { N: [P.N[0] + k, P.N[1]] }, 1); }, ask: { a: ['The lone pair on N', 'An H on N'], ok: 0, right: 'Yes! The lone pair is open for a new bond, so N is the base.', wrong: 'Those H atoms already have their one bond. The lone pair is open, so N picks up the H⁺.' } },
    { cap: 'H⁺ hops over to the lone pair. ' + x.leave, secs: 2.8, draw: function (c, f) { var P = mol(c, f < 0.7 ? at : end, S0, S1, f, { move: [0.25, 0.8], cut: [0.15, 0.35], join: [0.75, 1], under: function (P) { glow(c, P, ['H'], seg(f, 0, 0.12)); } }); pair(c, P, 1 - seg(f, 0.62, 0.75)); arrow(c, 198, 166, 245, 118, x.h[0] - 14, x.h[1] - 24, Math.min(1, seg(f, 0, 0.2)) * (f < 0.28 ? 1 : 0)); } },
    { cap: x.end, secs: 0.8, draw: function (c, f) { still(c, end, S1, { under: function (P) { glow(c, P, ['H'], 1); } }); label(c, x.salt, 240, 30, f); } }
  ] };
}
var free = (function () {
  var at = { N: ['NP', 'N⁺'], M: ['G', 'CH₃'], h1: ['H', 'H'], h2: ['H', 'H'], H: ['H', 'H'], O: ['OM', 'O⁻'], h3: ['H', 'H'] }, end = Object.assign({}, at, { N: ['N', 'N'], O: ['O', 'O'] }), p = { N: [160, 185], M: [76, 185], h1: [160, 112], h2: [160, 258], H: [228, 185], O: [350, 185], h3: [400, 140] };
  var S0 = { p: p, b: ['N-M', 'N-h1', 'N-h2', 'N-H', 'O-h3'] }, S1 = { p: P2(p, { H: [330, 140], O: [370, 185], h3: [410, 140] }), b: ['N-M', 'N-h1', 'N-h2', 'O-H', 'O-h3'] };
  return { name: 'Get it back', steps: [
    { cap: 'Now start with the ammonium ion and add a strong base. OH⁻ comes from NaOH.', secs: 0.8, draw: function (c) { still(c, at, S0); label(c, 'methylammonium ion', 130, 36); label(c, 'hydroxide', 372, 236); } },
    { cap: 'Predict first. Which one ends up with the glowing H⁺?', secs: 0.8, draw: function (c) { still(c, at, S0, { under: function (P) { glow(c, P, ['H'], 1); } }); }, ask: { a: ['OH⁻', 'It stays on N'], ok: 0, right: 'Yes! OH⁻ is the stronger base, so it takes the H⁺ and becomes water.', wrong: 'OH⁻ is a stronger base than the amine, so OH⁻ takes the H⁺ and becomes water.' } },
    { cap: 'OH⁻ takes the H⁺ and becomes water. Nitrogen gets its lone pair back.', secs: 2.6, draw: function (c, f) { var P = mol(c, f < 0.4 ? at : end, S0, S1, f, { move: [0.2, 0.8], cut: [0.1, 0.35], join: [0.7, 1], under: function (P) { glow(c, P, ['H'], 1); } }); pair(c, P, seg(f, 0.4, 0.6)); } },
    { cap: 'The free amine is back, and so is its fishy smell. Acid makes the salt, and base sets the amine free.', secs: 0.8, draw: function (c, f) { pair(c, still(c, end, S1, { under: function (P) { glow(c, P, ['H'], 1); } }), 1); label(c, 'methylamine', 130, 36, f); label(c, 'H₂O', 370, 232, f); } }
  ] };
})();

/* 6. Benzene: substitute, do not add ------------------------------------------------ */
var HX = []; for (var h0 = 0; h0 < 6; h0++) HX.push([160 + 78 * Math.cos(-Math.PI / 6 + h0 * TAU / 6), 190 + 78 * Math.sin(-Math.PI / 6 + h0 * TAU / 6)]);
function ringOf(c, benz, skip, hot) { c.beginPath(); HX.forEach(function (q) { c.lineTo(q[0], q[1]); }); c.closePath(); c.fillStyle = '#fff'; c.lineWidth = 5; c.lineJoin = 'round'; c.strokeStyle = INK; if (!skip) c.stroke(); else { c.beginPath(); for (var i = 1; i < 7; i++) c.lineTo(HX[i % 6][0], HX[i % 6][1]); c.stroke(); } if (benz) { c.beginPath(); c.arc(160, 190, 46, 0, TAU); c.lineWidth = 5; c.strokeStyle = hot ? '#e08a00' : INK; c.stroke(); } }
var bzAt = { H: ['H', 'H'], X: ['Br', 'Br'], Y: ['Br', 'Br'] }, bz0 = { p: { H: [280, 118], X: [350, 80], Y: [402, 80], v: HX[0] }, b: ['v-H', 'X-Y'] }, bz1 = { p: { H: [388, 206], X: [286, 114], Y: [432, 206], v: HX[0] }, b: ['v-X', 'H-Y'] };
var bzV = { name: 'Benzene', steps: [
  { cap: 'Meet benzene. The circle stands for six electrons shared by the whole ring, and sharing makes it very stable. One of its six H atoms is drawn. Br₂ is waiting, with a catalyst.', secs: 0.8, draw: function (c) { ringOf(c, 1, 0, 1); still(c, bzAt, bz0); label(c, 'benzene', 160, 300); label(c, 'Br₂', 376, 40); } },
  { cap: 'Predict first. Will Br₂ add across the ring, or will one Br replace the H?', secs: 0.8, draw: function (c) { ringOf(c, 1, 0, 1); still(c, bzAt, bz0); }, ask: { a: ['Add', 'Replace the H'], ok: 1, right: 'Yes! Replacing H keeps the ring of six shared electrons.', wrong: 'Adding would break up the six shared electrons, and the ring is too stable for that. One Br replaces the H.' } },
  { cap: 'Trade! One Br takes the place of the H. The H leaves with the other Br. The ring never opens its doors.', secs: 3, draw: function (c, f) { ringOf(c, 1, 0, 1); var g = ease(seg(f, 0.2, 0.8)), P = place(bz0, bz1, g), s = Math.sin(g * Math.PI); P.H = [P.H[0] - 6 * s, P.H[1] + 34 * s]; var b = f < 0.15 ? bz0.b : f > 0.84 ? bz1.b : []; mol(c, bzAt, { p: P, b: b }, { p: P, b: b }, 1, { under: function (Q) { glow(c, Q, ['H', 'X'], seg(f, 0, 0.12)); } }); } },
  { cap: 'The products are bromobenzene and HBr. This is substitution: one group in, one H out, and the six shared electrons are still there.', secs: 0.8, draw: function (c, f) { ringOf(c, 1, 0, 1); still(c, bzAt, bz1, { under: function (P) { glow(c, P, ['H', 'X'], 1); } }); label(c, 'bromobenzene', 160, 300, f); label(c, 'HBr', 410, 252, f); } }
] };
function sideDoors(c, open, wood) { c.save(); c.translate(HX[0][0], HX[0][1]); c.rotate(Math.PI / 2); doors(c, [0, 0], [78, 0], open, wood); c.restore(); }
var cxAt = { X: ['Br', 'Br'], Y: ['Br', 'Br'] }, cx0 = { p: { X: [350, 80], Y: [402, 80] }, b: ['X-Y'] }, cx1 = { p: { X: [306, HX[0][1]], Y: [306, HX[1][1]], v: HX[0], w: HX[1] }, b: ['v-X', 'w-Y'] };
var cx1a = { p: P2(cx0.p, { v: HX[0], w: HX[1] }), b: cx0.b };
var cxV = { name: 'An alkene', steps: [
  { cap: 'For comparison, meet cyclohexene. It is a ring too, but with one ordinary C=C. Picture that double bond as closed cabinet doors.', secs: 0.8, draw: function (c) { ringOf(c, 0, 1); sideDoors(c, 0, 1); still(c, cxAt, cx0); label(c, 'cyclohexene', 160, 300); label(c, 'Br₂', 376, 40); } },
  { cap: 'Open the doors! One of the two bonds in C=C breaks.', secs: 2, draw: function (c, f) { ringOf(c, 0, 1); sideDoors(c, ease(f), 1); still(c, cxAt, cx0); } },
  { cap: 'Addition: one Br goes on each carbon, and nothing leaves.', secs: 2.4, draw: function (c, f) { ringOf(c, 0, 1); sideDoors(c, 1, 1 - seg(f, 0.7, 0.95)); mol(c, cxAt, cx1a, cx1, f, { cut: [0, 0.3], join: [0.7, 1] }); } },
  { cap: 'The product is 1,2-dibromocyclohexane. An alkene adds. Now try benzene and see the difference.', secs: 0.8, draw: function (c, f) { ringOf(c, 0, 0); still(c, cxAt, cx1); label(c, '1,2-dibromocyclohexane', 160, 300, f); } }
] };

/* 7. Denaturation or hydrolysis ------------------------------------------------------- */
var N = 15, COL = ['#1f4fa8', '#a5421f', '#2e7d32', '#6a3d9a', '#3d4650'], WEAK = [[0, 9], [1, 8], [2, 7], [3, 6], [5, 14], [6, 13], [7, 12], [8, 11]], fold = [], loose = [], apart = [];
for (var k0 = 0; k0 < N; k0++) { var row = Math.floor(k0 / 5), col = row % 2 ? 4 - k0 % 5 : k0 % 5; fold.push([130 + col * 54, 98 + row * 66]); loose.push([30 + k0 * 30, 165 + 52 * Math.sin(k0 * 0.9)]); apart.push([60 + (k0 % 5) * 90 + (row % 2 ? 16 : -8), 88 + row * 72 + (k0 % 2 ? 12 : -10)]); }
function chain(c, pos, weak, bonds) { // bonds: how many peptide bonds are left, counted from the end
  WEAK.forEach(function (q) { dots(c, pos(q[0]), pos(q[1]), weak); });
  for (var i = 0; i < N - 1; i++) if (i >= N - 1 - bonds) { var A = pos(i), B = pos(i + 1); line(c, A[0], A[1], B[0], B[1], 6); }
  for (i = 0; i < N; i++) { var p = pos(i); c.beginPath(); c.arc(p[0], p[1], 14, 0, TAU); c.fillStyle = COL[(i * 3 + (i >> 2)) % 5]; c.fill(); c.lineWidth = 1.8; c.strokeStyle = INK; c.stroke(); }
}
function mix(a, b, f, shake) { return function (i) { var s = shake || 0; return [lerp(a[i][0], b[i][0], f) + s * Math.sin(i * 2.1 + s * 9), lerp(a[i][1], b[i][1], f) + s * Math.cos(i * 1.7 + s * 7)]; }; }
function links(c, n) { text(c, 'peptide bonds: ' + n + ' of 14', 240, 306, 18, { color: n < 14 ? BROWN : BLUE }); }
function heat(c, a, f) { alpha(c, a, function () { for (var i = 0; i < 5; i++) { c.beginPath(); for (var y = 0; y <= 26; y += 2) { var x = 120 + i * 60 + 6 * Math.sin(y / 4 + f * 14); y ? c.lineTo(x, 284 - y) : c.moveTo(x, 284 - y); } c.lineWidth = 5; c.lineCap = 'round'; c.strokeStyle = '#e08a00'; c.stroke(); } }); }
var foldMeet = 'Meet a folded protein. Each ball is an amino acid. Solid lines are peptide bonds, which are strong. Red dots are weak attractions, such as hydrogen bonds, that hold the fold.';
var unfold = { name: 'Heat it', steps: [
  { cap: foldMeet, secs: 0.8, draw: function (c) { chain(c, mix(fold, fold, 0), 1, 14); links(c, 14); } },
  { cap: 'Add heat. Predict: what breaks first?', secs: 1.2, draw: function (c, f) { heat(c, 1, f); chain(c, mix(fold, fold, 0, 2.5 * Math.sin(f * 22) * (1 - seg(f, 0.8, 1))), 1, 14); links(c, 14); }, ask: { a: ['The weak attractions', 'The peptide bonds'], ok: 0, right: 'Yes! The red dots go first. Peptide bonds are much stronger.', wrong: 'Peptide bonds are strong covalent bonds, so they hold. The weak attractions, the red dots, go first.' } },
  { cap: 'The weak attractions let go, and the protein unfolds. This is denaturation.', secs: 3.4, draw: function (c, f) { heat(c, 1 - seg(f, 0.8, 1), f); chain(c, mix(fold, loose, ease(seg(f, 0.25, 0.95))), 1 - seg(f, 0.05, 0.35), 14); links(c, 14); } },
  { cap: 'The shape is gone, so the protein cannot do its job. But all 14 peptide bonds are still there, and the amino acid order is the same. This is what turns an egg white solid.', secs: 0.8, draw: function (c, f) { chain(c, mix(loose, loose, 0), 0, 14); links(c, 14); label(c, 'denatured: unfolded, not cut', 240, 40, f); } }
] };
var chop = { name: 'Cut it', steps: [
  { cap: foldMeet, secs: 0.8, draw: function (c) { chain(c, mix(fold, fold, 0), 1, 14); links(c, 14); } },
  { cap: 'Now use hydrolysis, the water scissors, with strong acid or an enzyme. Predict: how many waters separate 15 amino acids?', secs: 0.8, draw: function (c) { chain(c, mix(loose, loose, 0), 0, 14); links(c, 14); }, ask: { a: ['14', '15'], ok: 0, right: 'Yes! Fifteen amino acids have 14 links between them, and each cut uses one water.', wrong: 'Count the links, not the balls. Fifteen amino acids have 14 links, and each cut uses one water.' } },
  { cap: 'Snip, snip! Each cut breaks one peptide bond and uses one water.', secs: 5.6, draw: function (c, f) { var u = f * 15.6, n = Math.min(14, Math.floor(u)), g = u - n; chain(c, function (i) { var h = ease(seg(u, Math.min(i + 1, 14), Math.min(i + 1, 14) + 1.5)); return [lerp(loose[i][0], apart[i][0], h), lerp(loose[i][1], apart[i][1], h)]; }, 0, 14 - n); if (n < 14) { var A = loose[n], B = loose[n + 1]; snips(c, (A[0] + B[0]) / 2, (A[1] + B[1]) / 2 + 6, 1 - ease(seg(g, 0.2, 0.9)), 1); } links(c, 14 - n); } },
  { cap: 'Only single amino acids are left. Hydrolysis breaks the primary structure. Denaturation never does. This is what digestion does to the protein you eat.', secs: 0.8, draw: function (c, f) { chain(c, mix(apart, apart, 0), 0, 0); links(c, 0); label(c, 'hydrolyzed: 15 amino acids', 240, 34, f); } }
] };

var TRACK = 'These drawings track where the atoms end up. ';
Object.assign(window.ddScenes, {
  soap: { w: 480, h: 356, title: 'Saponification: making soap', note: TRACK + 'In the pot, OH⁻ joins the C=O carbon first, and an H⁺ moves over at the end.', variants: [makeSoap, trade, washV] },
  disulfide: { w: 480, h: 330, title: 'Disulfide bonds: link and unlink', note: TRACK + '[O] and [H] are shorthand for an oxidizing agent and a reducing agent.', variants: [linkV, breakV, permV] },
  transamination: { w: 480, h: 324, title: 'Transamination: the amino group trades places', note: TRACK + 'In the enzyme, vitamin B₆ (as PLP) holds the amino group between two separate steps, and water takes part.', variants: [
    transV({ name: 'Alanine', from: 0, l: 'CH₃', r: 'CH₂CH₂COO⁻', meet: 'Meet alanine, an amino acid (left), and α-ketoglutarate, a keto acid (right).', n0: ['alanine', 'α-ketoglutarate'], n1: ['pyruvate', 'glutamate'], end: 'Alanine became pyruvate, a keto acid. α-Ketoglutarate became glutamate, an amino acid. The carbon skeletons never moved.' }),
    transV({ name: 'Aspartate', from: 0, l: 'CH₂COO⁻', r: 'CH₂CH₂COO⁻', meet: 'Meet aspartate, an amino acid (left), and α-ketoglutarate, a keto acid (right).', n0: ['aspartate', 'α-ketoglutarate'], n1: ['oxaloacetate', 'glutamate'], end: 'Aspartate became oxaloacetate, which is part of the citric acid cycle. α-Ketoglutarate became glutamate again.' }),
    transV({ name: 'Run it backward', from: 1, l: 'CH₃', r: 'CH₂CH₂COO⁻', meet: 'Meet pyruvate, a keto acid (left), and glutamate, an amino acid (right). Your body can make an amino acid this way.', n0: ['pyruvate', 'glutamate'], n1: ['alanine', 'α-ketoglutarate'], end: 'Pyruvate became alanine. This is how your body makes some of the nonessential amino acids.' })] },
  betaox: { w: 480, h: 350, title: 'β-Oxidation: two carbons at a time', note: TRACK + 'Each step has its own enzyme, inside the mitochondria.', variants: [oneTurn, countV] },
  amine: { w: 480, h: 324, title: 'Amine meets acid: the lone pair takes H⁺', note: 'The curved arrow starts at the lone pair, because the electrons on N make the new bond.', variants: [
    amineV({ name: 'With HCl', meet: 'Meet methylamine and HCl.', x: { X: ['Cl', 'Cl'] }, x2: { X: ['CM', 'Cl⁻'] }, xb: [], link: 'X', h: [330, 185], a: { X: [386, 185] }, b: { X: [386, 185] }, nm: 'hydrochloric acid', nx: 366, ny: 238, leave: 'Nitrogen now has four bonds and a + charge. Cl keeps the electrons and becomes Cl⁻.', salt: 'methylammonium chloride', end: 'The product is a salt. Ions dissolve in water and do not float off into the air, so the fishy smell is gone.' }),
    amineV({ name: 'With vinegar', meet: 'Meet methylamine and acetic acid, the acid in vinegar.', x: { X: ['O', 'O'], C: ['C', 'C'], D: ['O', 'O'], Z: ['G', 'CH₃'] }, x2: { X: ['OM', 'O⁻'] }, xb: ['X-C', 'C-D:2', 'C-Z'], link: 'X', h: [296, 185], a: { X: [346, 185], C: [414, 185], D: [414, 108], Z: [414, 262] }, b: { X: [346, 185], C: [414, 185], D: [414, 108], Z: [414, 262] }, nm: 'acetic acid', nx: 414, ny: 308, leave: 'Nitrogen now has four bonds and a + charge. The acid becomes acetate, with an O⁻.', salt: 'methylammonium acetate', end: 'The product is a salt, with no fishy smell. This is why lemon or vinegar goes so well with fish.' }), free] },
  benzene: { w: 480, h: 330, title: 'Benzene: substitute, do not add', note: TRACK + 'In the flask, benzene needs a catalyst, such as FeBr₃, and the bonds change over several smaller steps.', variants: [bzV, cxV] },
  denature: { w: 480, h: 330, title: 'Protein: unfold it or cut it', note: 'This is a simple model. A real protein folds in three dimensions and has many more amino acids.', variants: [unfold, chop] }
});
})();
