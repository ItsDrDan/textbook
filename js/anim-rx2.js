/* Stepped reaction animations, set 3 (loaded after anim-rx.js, which shares its drawing helpers as window.ddRx, and before anim.js).
   Scenes: soap (saponification, trade the positives, micelle), disulfide (link, break, perm), transamination, betaox (one turn, count the cuts),
   amine (lone pair takes H+), benzene (add or substitute), denature (unfold or cut).
   "Trade the positives" is from Dr. Dan's video on ester hydrolysis (vfSSUIcgzTY, 8:58). */
(function () {
'use strict';
var R = window.ddRx, TAU = R.TAU, INK = R.INK, BLUE = R.BLUE, RED = R.RED, KIND = R.KIND, ease = R.ease, seg = R.seg, lerp = R.lerp, text = R.text, line = R.line, alpha = R.alpha, eyes = R.eyes, atom = R.atom, mol = R.mol, place = R.place, doors = R.doors, cabinet = R.cabinet, badge = R.badge, dots = R.dots, arrow = R.arrow, glow = R.glow, flash = R.flash, face = R.face, blades = R.blades;
var BROWN = '#a85b00';
KIND.SU = ['#f2c230', INK, 21]; KIND.NA = ['#6a3d9a', '#fff', 21]; KIND.OM = [RED, '#fff', 20]; KIND.CM = ['#2e7d32', '#fff', 21]; KIND.GL = KIND.GR = KIND.G; KIND.X = ['rgba(0,0,0,0)', INK, 0]; KIND.NP = ['#1f4fa8', '#fff', 21];
function P2(o, n, m) { return Object.assign({}, o, n, m); }
function still(c, at, s, o) { return mol(c, at, s, s, 1, o); }
function label(c, s, x, y, a, col) { alpha(c, a === undefined ? 1 : a, function () { text(c, s, x, y, 18, { color: col || BLUE }); }); }
function snips(c, x, y, open, a, up) { // small scissors pointing down (or up); the tips meet at (x, y)
  alpha(c, a, function () {
    c.save(); c.translate(x, y + (up ? 34 : -34)); if (up) c.rotate(Math.PI); [-1, 1].forEach(function (s) { c.save(); c.rotate(s * (0.07 + open * 0.4)); line(c, 0, 0, 0, 34, 5, BLUE); line(c, 0, 0, s * 6, -12, 5, BLUE); c.beginPath(); c.arc(s * 8, -19, 8, 0, TAU); c.fillStyle = '#fff'; c.fill(); c.lineWidth = 4; c.strokeStyle = BLUE; c.stroke(); c.restore(); }); c.restore();
  });
}

/* 1. Saponification -------------------------------------------------------- */
function tube(c, pts, col, w) { // a rounded cord with a dark edge and a highlight
  function run(W, k) { c.beginPath(); pts.forEach(function (p, i) { i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]); }); c.lineWidth = W; c.lineJoin = c.lineCap = 'round'; c.strokeStyle = k; c.stroke(); }
  run(w + 3, INK); run(w, col); alpha(c, 0.45, function () { run(w * 0.28, '#fff'); });
}
function zig(x, y, n, dx, dy) { var p = []; for (var i = 0; i <= n; i++) p.push([x + i * dx, y + (i % 2 ? dy : 0)]); return p; }
var GOLD = '#d98a1f', Y = [66, 160, 254], STRIP = 334, SX = [240, 92, 388], fatAt = {}, fat = { p: {}, b: [] }, fatCut = { p: {}, b: [] }, soapS = { p: {}, b: [] };
Y.forEach(function (y, i) {
  var a = { g: ['GL', i === 1 ? 'CH' : 'CH₂'], o: ['O', 'O'], c: ['C', 'C'], d: ['O', 'O'], n: ['NA', 'Na⁺'], q: ['OM', 'O⁻'], h: ['H', 'H'] }, k; for (k in a) fatAt[k + i] = a[k];
  function put(s, cx, n, q, h) { s.p['g' + i] = [26, y]; s.p['o' + i] = [104, y]; s.p['c' + i] = [cx, y]; s.p['d' + i] = [cx, y - 46]; s.p['n' + i] = n; s.p['q' + i] = q; s.p['h' + i] = h; s.b.push('g' + i + '-o' + i, 'c' + i + '-d' + i + ':2'); if (i) s.b.push('g' + (i - 1) + '-g' + i); }
  var X = SX[i], N = [[X - 46, STRIP], [X, STRIP], [X + 42, STRIP]];
  put(fat, 170, N[0], N[1], N[2]); fat.b.push('o' + i + '-c' + i, 'q' + i + '-h' + i);
  put(fatCut, 308, N[0], N[1], N[2]); fatCut.b.push('q' + i + '-h' + i);
  put(soapS, 308, [200, y], [250, y], [146, y]); soapS.b.push('o' + i + '-h' + i, 'c' + i + '-q' + i);
});
function tails(P) { return function (c) { Y.forEach(function (y, i) { tube(c, zig(P['c' + i][0], P['c' + i][1], 8, 19, 11), GOLD, 5); }); }; }
function fatDraw(c, a, b, f) { return mol(c, fatAt, a, b, f, { under: function (P) { tails(P)(c); } }); }
function corner(a, b, u) { var h = ease(seg(u, 0, 0.45)), v = ease(seg(u, 0.35, 1)); return [lerp(a[0], b[0], h), lerp(a[1], b[1], v)]; } // along the strip, then up the gap
var makeSoap = { name: 'Make soap', steps: [
  { cap: 'Meet a fat: glycerol (left) holding three long fatty acid chains. Each link is an ester. Below are three NaOH, each one Na⁺ and OH⁻.', secs: 0.8, draw: function (c, f) { fatDraw(c, fat, fat, f); } },
  { cap: 'Predict first. How many NaOH does it take to free all three chains?', secs: 0.8, draw: function (c, f) { fatDraw(c, fat, fat, f); }, ask: { a: ['One', 'Three'], ok: 1, right: 'Yes! There are three ester links, and each one uses up one NaOH.', wrong: 'Count the ester links. There are three, and each one uses up its own NaOH.' } },
  { cap: 'Snip, snip, snip! Each cut lands on the single bond between the C=O carbon and the linking O.', secs: 4, draw: function (c, f) {
    var P = {}, k; Y.forEach(function (y, i) { var h = ease(seg(f, 0.2 + i * 0.27, 0.42 + i * 0.27)); for (k in fat.p) if (k.slice(1) == i) P[k] = [lerp(fat.p[k][0], fatCut.p[k][0], h), fat.p[k][1]]; });
    var b = fat.b.filter(function (s) { return !/^o/.test(s) || f < 0.2 + s[1] * 0.27; }); fatDraw(c, { p: P, b: b }, { p: P, b: b }, 1);
    Y.forEach(function (y, i) { var u = seg(f, i * 0.27, 0.2 + i * 0.27), v = seg(f, 0.2 + i * 0.27, 0.3 + i * 0.27); snips(c, 137, y - 5, 1 - ease(seg(u, 0.6, 1)), Math.min(seg(u, 0, 0.25), 1 - v), 1); flash(c, 137, y, seg(f, 0.19 + i * 0.27, 0.36 + i * 0.27)); }); } },
  { cap: 'Each OH⁻ fills the two open ends. Its H goes to glycerol. Its O⁻ joins the C=O carbon, and Na⁺ stays beside it.', secs: 5.5, draw: function (c, f) {
    var A = {}, k, b = fatCut.b.slice(); for (k in soapS.p) A[k] = soapS.p[k];
    [0, 1, 2].forEach(function (i) { var u = seg(f, i * 0.26, i * 0.26 + 0.44), hu = seg(u, 0, 0.62), qu = seg(u, 0.18, 1); A['h' + i] = corner(fatCut.p['h' + i], soapS.p['h' + i], hu); A['n' + i] = corner(fatCut.p['n' + i], soapS.p['n' + i], qu); A['q' + i] = corner(fatCut.p['q' + i], soapS.p['q' + i], qu); if (u > 0.04) b = b.filter(function (s) { return s !== 'q' + i + '-h' + i; }); if (hu >= 0.97) b.push('o' + i + '-h' + i); if (qu >= 0.97) b.push('c' + i + '-q' + i); });
    mol(c, fatAt, { p: A, b: b }, { p: A, b: b }, 1, { under: function (P) { [0, 1, 2].forEach(function (i) { glow(c, P, ['q' + i, 'h' + i], Math.min(seg(f, i * 0.26, i * 0.26 + 0.06), 1)); }); tails(P)(c); } }); } },
  { cap: 'One fat and three NaOH gave glycerol and three soaps. The NaOH is used up, so this does not run backward.', secs: 0.8, draw: function (c, f) { still(c, fatAt, soapS, { under: function (P) { tails(P)(c); } }); label(c, 'glycerol', 88, 318, f); label(c, '3 soaps', 330, 318, f); } }
] };

var trAt = { M: ['G', 'CH₃'], C: ['C', 'C'], D: ['O', 'O'], O: ['O', 'O'], E: ['G', 'CH₂CH₃'], h: ['H', 'H'], Q: ['OM', 'O⁻'], N: ['NA', 'Na⁺'] }, trMid = Object.assign({}, trAt, { O: ['OM', 'O⁻'] }), trEnd = Object.assign({}, trMid, { Q: ['O', 'O'] });
var tr0 = { M: [50, 140], C: [130, 140], D: [130, 58], O: [212, 140], E: [330, 140], h: [162, 268], Q: [212, 268], N: [330, 268] }, trB = ['M-C', 'C-D:2', 'C-O', 'h-Q'];
function signs(c, P, a) { alpha(c, a, function () { [['O', '–', 0], ['E', '+', 1], ['Q', '–', 0], ['N', '+', 1]].forEach(function (q) { var x = P[q[0]][0], y = P[q[0]][1] - 36; c.beginPath(); c.arc(x, y, 12, 0, TAU); c.fillStyle = q[2] ? BLUE : '#fff'; c.fill(); c.lineWidth = 2.5; c.strokeStyle = BLUE; c.stroke(); text(c, q[1], x, y + 1, 20, { color: q[2] ? '#fff' : BLUE, halo: 0 }); }); }); }
function trP(f) { var g = ease(f), s = Math.sin(g * Math.PI); return P2(tr0, { E: [lerp(330, 316, g) + 66 * s, lerp(140, 268, g)], N: [lerp(330, 264, g) - 24 * s, lerp(268, 140, g)] }); }
var trade = { name: 'Trade the positives', steps: [
  { cap: 'Meet ethyl acetate, an ester, with NaOH below it. Here is a quick way to write the products.', secs: 0.8, draw: function (c, f) { still(c, trAt, { p: tr0, b: trB.concat('O-E') }); } },
  { cap: 'O and OH are negative. CH₂CH₃ and Na⁺ are positive. What trades?', secs: 1, draw: function (c, f) { var P = still(c, trAt, { p: tr0, b: trB.concat('O-E') }); signs(c, P, f); }, ask: { a: ['The positives', 'The C=O'], ok: 0, right: 'Yes! Trade positives, because we always like being positive around here.', wrong: 'The one C=O stays put. Trade the two plus signs!' } },
  { cap: 'Trade the positives! Na⁺ moves up beside the O⁻. CH₂CH₃ moves down, and its carbon joins the O of the OH.', secs: 3.2, draw: function (c, f) { var g = seg(f, 0.15, 0.82), b0 = trB.concat('O-E'), b1 = trB.concat('Q-E'), p = trP(g), P = f < 0.5 ? mol(c, f < 0.12 ? trAt : trMid, { p: p, b: b0 }, { p: p, b: trB }, f, { cut: [0.04, 0.16], move: [0, 0] }) : mol(c, f < 0.86 ? trMid : trEnd, { p: p, b: trB }, { p: p, b: b1 }, f, { join: [0.82, 0.96], move: [0, 0] }); signs(c, P, 1 - seg(f, 0.84, 0.96)); } },
  { cap: 'The products are sodium acetate, a salt, and ethanol, HO–CH₂CH₃. The trade is a shortcut. In the flask, the bond that breaks is between the C=O carbon and the O.', secs: 0.8, draw: function (c, f) { still(c, trEnd, { p: trP(1), b: trB.concat('Q-E') }); label(c, 'sodium acetate', 262, 92, f); label(c, 'ethanol', 262, 316, f); } }
] };

/* washing: water molecules, skin made of flat cells, a fat droplet and soap ions */
function h2o(c, x, y, r, s) { s = s || 1; [-0.91, 0.91].forEach(function (d) { c.beginPath(); c.arc(x + 10 * s * Math.cos(r + d), y + 10 * s * Math.sin(r + d), 6 * s, 0, TAU); c.fillStyle = '#fff'; c.fill(); c.lineWidth = 1.3; c.strokeStyle = '#5b7486'; c.stroke(); }); c.beginPath(); c.arc(x, y, 8.5 * s, 0, TAU); c.fillStyle = '#d9483b'; c.fill(); c.lineWidth = 1.3; c.strokeStyle = '#7d1f16'; c.stroke(); c.beginPath(); c.arc(x - 2.6 * s, y - 2.8 * s, 2.4 * s, 0, TAU); c.fillStyle = 'rgba(255,255,255,.6)'; c.fill(); }
var SKIN = 306; function skinY(x) { return SKIN + 3 * Math.sin(x / 38) + 2 * Math.sin(x / 17 + 1); }
function bath(c) { var g = c.createLinearGradient(0, 0, 0, SKIN); g.addColorStop(0, '#eef7fd'); g.addColorStop(1, '#d3e9f7'); c.fillStyle = g; c.fillRect(0, 0, 480, 366);
  c.save(); c.beginPath(); c.moveTo(0, 366); for (var x = 0; x <= 480; x += 6) c.lineTo(x, skinY(x)); c.lineTo(480, 366); c.closePath(); c.fillStyle = '#c98f6e'; c.fill(); c.clip();
  for (var r = 0; r < 4; r++) for (var i = -1; i < 9; i++) { var cx = i * 62 + (r % 2 ? 31 : 0) + 20, cy = skinY(cx) + 9 + r * 17; c.beginPath(); c.ellipse(cx, cy, 30, 7.5, 0.05 * Math.sin(i * 2 + r), 0, TAU); c.fillStyle = ['#f3cdb2', '#efc3a5', '#eab998', '#e4ae8b'][r]; c.fill(); if (r > 1) { c.beginPath(); c.ellipse(cx + 4, cy, 6, 3, 0, 0, TAU); c.fillStyle = '#a8674a'; c.fill(); } } c.restore();
  c.beginPath(); for (x = 0; x <= 480; x += 6) x ? c.lineTo(x, skinY(x)) : c.moveTo(x, skinY(x)); c.lineWidth = 2.5; c.strokeStyle = '#8a5a41'; c.stroke(); text(c, 'skin cells', 428, 350, 17); }
function grease(c, x, y, sq) { var R = 54, p = [], i, a, r; for (i = 0; i < 40; i++) { a = i * TAU / 40; r = R * (1 + 0.035 * Math.sin(3 * a + 1) + 0.02 * Math.sin(5 * a)); p.push([x + r * Math.cos(a) * (1 + 0.3 * sq), Math.min(y + r * Math.sin(a) * (1 - 0.14 * sq), y + lerp(R + 6, 41, sq))]); }
  c.beginPath(); p.forEach(function (q) { c.lineTo(q[0], q[1]); }); c.closePath(); var g = c.createRadialGradient(x - 18, y - 20, 6, x, y, R * 1.3); g.addColorStop(0, '#fff3bf'); g.addColorStop(0.55, '#f3cd57'); g.addColorStop(1, '#cf9420'); c.fillStyle = g; c.fill(); c.lineWidth = 2.5; c.strokeStyle = '#8a6410'; c.stroke();
  alpha(c, 0.55, function () { [[-30, -24], [12, -30], [-24, 18], [16, 20]].forEach(function (q) { var X = x + q[0] * (1 + 0.2 * sq), Y0 = y + q[1] * (1 - 0.1 * sq); line(c, X, Y0 - 6, X, Y0 + 6, 3, '#8a5a10'); [-6, 0, 6].forEach(function (d) { c.beginPath(); zig(X, Y0 + d, 4, 4.5, 2.2).forEach(function (t) { c.lineTo(t[0], t[1]); }); c.lineWidth = 1.8; c.strokeStyle = '#8a5a10'; c.stroke(); }); }); });
  text(c, 'grease', x, y, 17); }
function soapIon(c, x, y, a, L) { c.save(); c.translate(x, y); c.rotate(a); tube(c, zig(0, -2, 6, L / 6, 5), GOLD, 4); c.restore(); var g = c.createRadialGradient(x - 4, y - 4, 1, x, y, 13); g.addColorStop(0, '#6fb0ee'); g.addColorStop(1, '#174f8f'); c.beginPath(); c.arc(x, y, 12, 0, TAU); c.fillStyle = g; c.fill(); c.lineWidth = 1.8; c.strokeStyle = INK; c.stroke(); text(c, '–', x, y, 19, { color: '#fff', halo: 0 }); }
var ions = []; for (var i0 = 0; i0 < 12; i0++) { var an = -Math.PI / 2 + (i0 - 5.5) * TAU / 12, west = i0 < 6, im = west ? 5 - i0 : i0 - 6; ions.push({ t: an, x: west ? 34 + (im % 2) * 88 : 446 - (im % 2) * 88, y: 36 + Math.floor(im / 2) * 78 + (im % 2) * 26, a: west ? [0.5, -0.4, 0.1, 0.9, -0.5, 0.3][im] : Math.PI - [-0.3, 0.6, 0.5, -0.2, 0.2, -0.6][im] }); }
[[0, 66, 0.15], [11, 414, Math.PI + 0.1]].forEach(function (q) { ions[q[0]].x = q[1]; ions[q[0]].y = 270; ions[q[0]].a = q[2]; }); // two wait low, then close in underneath
var WAT = [[62, 76, 1], [160, 28, 2.4], [206, 66, 0.4], [250, 24, 3.6], [296, 78, 5], [330, 24, 1.8], [420, 92, 4.2], [24, 160, 0.2], [170, 128, 5.4], [222, 118, 2], [290, 136, 0.9], [398, 172, 3], [60, 250, 5.9], [118, 276, 4], [366, 272, 2.6], [446, 268, 1.2], [250, 172, 4.4], [20, 286, 5]];
function wash(c, g, lift) { var x = 240, y = 263 - 103 * ease(lift); bath(c);
  ions.forEach(function (q, i) { var low = Math.sin(q.t) > 0.3 ? seg(lift, 0.35, 0.85) : seg(g, 0.02 * i, 0.72 + 0.02 * i), h = ease(low), tx = x + 95 * Math.cos(q.t), ty = y + 95 * Math.sin(q.t), da = q.t + Math.PI - q.a; da = Math.atan2(Math.sin(da), Math.cos(da)); q.now = [lerp(q.x, tx, h), lerp(q.y, ty, h), q.a + da * h]; });
  var pts = [[x, y, lerp(78, 120, Math.max(ease(seg(g, 0.3, 0.9)), lift))], [240, 22, 64]]; ions.forEach(function (q) { [0, 24, 48].forEach(function (d) { pts.push([q.now[0] + d * Math.cos(q.now[2]), q.now[1] + d * Math.sin(q.now[2]), d ? 22 : 31]); }); });
  WAT.forEach(function (w) { var X = w[0], Z = w[1]; for (var k = 0; k < 14; k++) { pts.forEach(function (p) { var dx = X - p[0], dy = Z - p[1], l = Math.hypot(dx, dy) || 1; if (l < p[2]) { X += dx / l * (p[2] - l) * 0.7; Z += dy / l * (p[2] - l) * 0.7; } }); X = Math.max(18, Math.min(462, X)); Z = Math.max(18, Math.min(284, Z)); } var bad = pts.some(function (p) { return Math.hypot(X - p[0], Z - p[1]) < p[2] - 7; }); if (!bad) h2o(c, X, Z, w[2] + 0.6 * Math.sin(g * 5 + w[0]) + lift, 1); });
  grease(c, x, y, 1 - ease(lift)); ions.forEach(function (q) { soapIon(c, q.now[0], q.now[1], q.now[2], 46); }); }
var washV = { name: 'Wash off grease', steps: [
  { cap: 'One soap ion has two ends. The head is COO⁻, an ion, so it likes water. The long tail is all C and H, so it likes grease.', secs: 0.8, draw: function (c, f) { bath(c); [[36, 70, 0.6], [150, 44, 2], [30, 206, 5.6], [106, 232, 4.8], [40, 138, 0], [230, 60, 3], [400, 60, 1], [330, 262, 4], [214, 270, 5], [440, 250, 2.4]].forEach(function (w) { h2o(c, w[0], w[1], w[2], 1.25); }); c.save(); c.translate(126, 144); c.scale(2.3, 2.3); soapIon(c, 0, 0, 0, 104); c.restore(); label(c, 'head: likes water', 126, 98); label(c, 'tail: likes grease', 292, 192, 1, '#8a4a00'); } },
  { cap: 'Grease is stuck to skin, and water alone cannot lift it. Predict: which end of the soap goes into the grease?', secs: 0.8, draw: function (c) { wash(c, 0, 0); }, ask: { a: ['The tail', 'The head'], ok: 0, right: 'Yes! Like dissolves like. The nonpolar tail goes into the nonpolar grease.', wrong: 'The head is an ion and stays in the water. The nonpolar tail goes into the nonpolar grease.' } },
  { cap: 'The tails dive into the grease. The heads stay outside, in the water.', secs: 3, draw: function (c, f) { wash(c, f, 0); } },
  { cap: 'The grease lifts off the skin, and more soap closes in underneath. This ball is a micelle: tails inside, heads outside.', secs: 3, draw: function (c, f) { wash(c, 1, f); } },
  { cap: 'The outside of the micelle is all heads, so water surrounds it and carries the whole thing down the drain.', secs: 1, draw: function (c, f) { wash(c, 1, 1); label(c, 'micelle', 240, 24, f); } }
] };

/* 2. Disulfide bonds -------------------------------------------------------- */
var CLS = { np: '#ffe0a3', pn: '#c4e8c9', ac: '#f8bdb8', ba: '#bdd8f7' }, AAC = { Gly: 'np', Ala: 'np', Val: 'np', Leu: 'np', Ile: 'np', Phe: 'np', Ser: 'pn', Thr: 'pn', Asn: 'pn', Gln: 'pn', Cys: 'pn', Glu: 'ac', Lys: 'ba' }; // side-chain groups and colors as in Peptide Party
function bead(c, x, y, s, r) { c.beginPath(); c.arc(x, y, r, 0, TAU); c.fillStyle = CLS[AAC[s]]; c.fill(); c.lineWidth = 2; c.strokeStyle = INK; c.stroke(); text(c, s, x, y + 1, Math.round(r * 0.76), { halo: 0 }); }
function seg3(p, i) { // smooth cord between point i and point i + 1
  var a = p[Math.max(0, i - 1)], b = p[i], d = p[i + 1], e = p[Math.min(p.length - 1, i + 2)], o = []; for (var k = 0; k <= 12; k++) { var t = k / 12, m = 1 - t, q = [b[0] + (d[0] - a[0]) / 6, b[1] + (d[1] - a[1]) / 6], r = [d[0] - (e[0] - b[0]) / 6, d[1] - (e[1] - b[1]) / 6]; o.push([0, 1].map(function (j) { return m * m * m * b[j] + 3 * m * m * t * q[j] + 3 * m * t * t * r[j] + t * t * t * d[j]; })); } return o; }
var CORD = '#8fb9b1';
var dsAt = { Z: ['X', ''], Z2: ['X', ''], K: ['G', 'CH₂'], S: ['SU', 'S'], H: ['H', 'H'], K2: ['G', 'CH₂'], S2: ['SU', 'S'], H2: ['H', 'H'], A: ['OX', '[O]'] };
var dsO = Object.assign({}, dsAt, { A: ['O', 'O'] }), dsH = Object.assign({}, dsAt); delete dsH.A; var dsHX = Object.assign({}, dsH, { H: ['HX', '[H]'], H2: ['HX', '[H]'] }), dsBase = ['Z-K', 'K-S', 'Z2-K2', 'K2-S2'];
var ds0 = { p: { Z: [42, 190], K: [108, 190], S: [164, 190], H: [210, 190], H2: [270, 190], S2: [316, 190], K2: [372, 190], Z2: [438, 190], A: [240, 74] }, b: dsBase.concat('S-H', 'S2-H2') };
var ds1 = { p: { Z: [68, 190], K: [138, 190], S: [203, 190], H: [203, 92], H2: [277, 92], S2: [277, 190], K2: [342, 190], Z2: [412, 190], A: [240, 62] }, b: dsBase.concat('S-S2', 'A-H', 'A-H2') };
var ds2 = { p: P2(ds1.p, { H: [205, 80], H2: [275, 80] }), b: dsBase.concat('S-S2') }, ds3 = { p: P2(ds0.p), b: ds0.b }; delete ds2.p.A; delete ds3.p.A;
var SIDE = [['Ala', 'Ser', 'Cys', 'Leu', 'Gly'], ['Glu', 'Val', 'Cys', 'Thr', 'Ala']];
function strandDots(x, d) { return [-124, -62, 0, 62, 124].map(function (y) { return [x - d * 10 * Math.pow(y / 62, 2) / 4, 190 + y]; }); }
function dsm(c, at, a, b, f, o) { o = o || {}; var P = mol(c, at, a, b, f, Object.assign({}, o, { under: function (P) { [['Z', 1], ['Z2', -1]].forEach(function (q) { var p = strandDots(P[q[0]][0], q[1]), full = [[p[0][0] - q[1] * 6, 34]].concat(p, [[p[4][0] - q[1] * 6, 346]]), all = []; for (var i = 0; i < full.length - 1; i++) all = all.concat(seg3(full, i)); tube(c, all, CORD, 9); }); if (o.g) glow(c, P, ['H', 'H2'], o.g); } }));
  [['Z', 1], ['Z2', -1]].forEach(function (q, k) { strandDots(P[q[0]][0], q[1]).forEach(function (p, i) { bead(c, p[0], p[1], SIDE[k][i], 23); }); }); return P; }
var linkV = { name: 'Link up', steps: [
  { cap: 'Meet two protein chains. Each has a cysteine (Cys), and its side chain ends in a thiol, –SH. [O] stands for any oxidizing agent.', secs: 0.8, draw: function (c, f) { face(c, dsm(c, dsAt, ds0, ds0, f), 'A', [0, 1]); } },
  { cap: 'Predict first. What has to leave before the two S atoms can bond?', secs: 0.8, draw: function (c, f) { face(c, dsm(c, dsAt, ds0, ds0, f), 'A', [Math.sin(f * TAU), 0.8]); }, ask: { a: ['The two H atoms', 'The two CH₂'], ok: 0, right: 'Yes! Each S lets go of its H, and that opens a spot on each S.', wrong: 'The CH₂ groups hold S to the chain, so they stay. Each S lets go of its H.' } },
  { cap: 'Lose H. [O] takes both H atoms and they leave as water. The two S atoms join.', secs: 3, draw: function (c, f) { dsm(c, f < 0.3 ? dsAt : dsO, ds0, ds1, f, { cut: [0.05, 0.2], join: [0.75, 1], g: seg(f, 0, 0.12) }); } },
  { cap: 'The S–S link is a disulfide bond. Losing H is oxidation. This is a real covalent bond, so it helps lock a protein’s shape.', secs: 0.8, draw: function (c, f) { dsm(c, dsO, ds1, ds1, f, { g: 1 }); label(c, 'disulfide bond', 240, 238, f); label(c, 'H₂O', 240, 26, f); } }
] };
var breakV = { name: 'Break it', steps: [
  { cap: 'Two protein chains are held together by a disulfide bond, S–S. [H] stands for any reducing agent.', secs: 0.8, draw: function (c, f) { var P = dsm(c, dsHX, ds2, ds2, f); face(c, P, 'H', [0.3, 1]); face(c, P, 'H2', [-0.3, 1]); } },
  { cap: 'Predict first. The S–S bond is about to break. Where do the two H atoms go?', secs: 0.8, draw: function (c, f) { var P = dsm(c, dsHX, ds2, ds2, f), k = Math.sin(f * TAU); face(c, P, 'H', [k, 0.8]); face(c, P, 'H2', [-k, 0.8]); }, ask: { a: ['One on each S', 'Both on one S'], ok: 0, right: 'Yes! When S–S breaks, each S has room for one H.', wrong: 'Each S makes two bonds. After S–S breaks, each S has room for one H.' } },
  { cap: 'Gain H. The S–S bond breaks, and each S picks up one H.', secs: 3, draw: function (c, f) { var P = dsm(c, f < 0.5 ? dsHX : dsH, ds2, ds3, f, { cut: [0.1, 0.25], join: [0.8, 1], g: seg(f, 0.5, 0.65) }); if (f < 0.5) { face(c, P, 'H', [0.3, 1]); face(c, P, 'H2', [-0.3, 1]); } } },
  { cap: 'Two thiols, –SH, are back, and the chains can move apart. Gaining H is reduction. Heat and alcohol cannot break this bond, but a reducing agent can.', secs: 0.8, draw: function (c, f) { dsm(c, dsH, ds3, ds3, f, { g: 1 }); label(c, '–SH', 188, 142, f); label(c, 'HS–', 292, 142, f); } }
] };
/* a perm: two chains side by side on one center line that bends into an arc. bend 0 = straight, 1 = around the roller; the inner chain also slides by one S */
var SITE = [0.14, 0.38, 0.62, 0.86], LEN = 372, RAD = 122, HALF = 37;
function onChain(k, u, b) { var K = Math.max(1e-4, b / RAD), t = (u - 0.5) * LEN, top = lerp(168, 106, b), s = Math.sin(K * t), q = Math.cos(K * t), d = k ? -HALF : HALF; return { x: 240 + s / K + s * d, y: top + (1 - q) / K - q * d, nx: k ? s : -s, ny: k ? -q : q }; } // n points at the other chain
function sBall(c, p) { var g = c.createRadialGradient(p.x - 5, p.y - 5, 2, p.x, p.y, 16); g.addColorStop(0, '#ffe88a'); g.addColorStop(1, '#e8b012'); c.beginPath(); c.arc(p.x, p.y, 15, 0, TAU); c.fillStyle = g; c.fill(); c.lineWidth = 2; c.strokeStyle = INK; c.stroke(); text(c, 'S', p.x, p.y + 1, 18, { halo: 0 }); }
function hBall(c, p, a) { alpha(c, a, function () { var x = p.x + p.nx * 25, y = p.y + p.ny * 25; line(c, p.x, p.y, x, y, 4); c.beginPath(); c.arc(x, y, 10, 0, TAU); c.fillStyle = '#fff'; c.fill(); c.lineWidth = 1.8; c.strokeStyle = INK; c.stroke(); text(c, 'H', x, y + 1, 13, { halo: 0 }); }); }
function perm(c, b, link, mode) { // mode 0 = old links, 1 = new links; link = how much of each S–S shows
  var s = 0.24 * ease(seg(b, 0.35, 1)), T = SITE.map(function (u) { return onChain(0, u, b); }), B = SITE.map(function (u) { return onChain(1, u - s, b); });
  alpha(c, seg(b, 0.55, 0.95), function () { var y = lerp(168, 106, b) + RAD, g = c.createRadialGradient(225, y - 16, 6, 240, y, 56); g.addColorStop(0, '#f1eafb'); g.addColorStop(1, '#c6b2e6'); c.beginPath(); c.arc(240, y, 50, 0, TAU); c.fillStyle = g; c.fill(); c.lineWidth = 2.5; c.strokeStyle = '#6a3d9a'; c.stroke(); text(c, 'roller', 240, y + 1, 18, { halo: 0 }); });
  [0, 1].forEach(function (k) { var p = []; for (var i = 0; i <= 60; i++) { var q = onChain(k, i / 60 - (k ? s : 0), b); p.push([q.x, q.y]); } tube(c, p, '#a8703f', 12); });
  alpha(c, link, function () { T.forEach(function (t, i) { var d = B[i + mode]; if (d) line(c, t.x, t.y, d.x, d.y, 6, INK); }); });
  T.forEach(function (t, i) { hBall(c, t, mode && i === 3 ? 1 : 1 - link); }); B.forEach(function (t, i) { hBall(c, t, mode && i === 0 ? 1 : 1 - link); }); T.concat(B).forEach(function (t) { sBall(c, t); });
}
function lotion(c, s, what, y, a) { alpha(c, a, function () { badge(c, s, 240, y, s === '[O]' ? RED : BLUE); text(c, what, 240, y + 28, 17, { color: INK }); }); }
var permV = { name: 'A hair perm', steps: [
  { cap: 'Two protein chains in a straight hair. Disulfide bonds, S–S, hold them in place, so the hair stays straight.', secs: 0.8, draw: function (c) { perm(c, 0, 1, 0); label(c, 'protein chain', 240, 88, 1, INK); label(c, 'S–S bonds hold the shape', 240, 256); } },
  { cap: 'First lotion: [H]. Reduction breaks each S–S into two –SH groups. Now the chains are free to slide.', secs: 2.4, draw: function (c, f) { perm(c, 0, 1 - seg(f, 0.3, 0.8), 0); lotion(c, '[H]', 'first lotion', 44, seg(f, 0, 0.2)); } },
  { cap: 'Wrap the hair on a roller. The chains bend and slide, so each S now faces a new partner.', secs: 3.4, draw: function (c, f) { perm(c, ease(f), 0, 1); } },
  { cap: 'Predict first. Which one makes new S–S bonds and locks in the curl?', secs: 0.6, draw: function (c) { perm(c, 1, 0, 1); }, ask: { a: ['[O]', '[H]'], ok: 0, right: 'Yes! Oxidation takes the H atoms away, and new S–S bonds form.', wrong: '[H] was the first lotion, and it broke the bonds. To make them again, take the H atoms away with [O].' } },
  { cap: 'Second lotion: [O], often hydrogen peroxide. New S–S bonds form in new places, so the curl stays after the roller comes out.', secs: 2.6, draw: function (c, f) { perm(c, 1, seg(f, 0.3, 0.85), 1); alpha(c, seg(f, 0, 0.2), function () { badge(c, '[O]', 60, 44, RED); text(c, 'second lotion', 70, 72, 17); }); } }
] };

/* 3. Transamination ---------------------------------------------------------- */
function transV(x) { // x.l, x.r: side chains; the NH3+ starts on side x.from (0 left, 1 right)
  var at = { C: ['C', 'C'], A: ['GR', '⁻OOC'], C2: ['C', 'C'], A2: ['GL', 'COO⁻'], N: ['GL', 'NH₃⁺'], H: ['H', 'H'], O: ['O', 'O'] };
  var fix = { C: [128, 178], A: [66, 178], C2: [352, 178], A2: [418, 178] }, fb = ['C-A', 'C2-A2'];
  [['L', 'C', x.l], ['R', 'C2', x.r]].forEach(function (q) { q[2].forEach(function (g, i) { var id = q[0] + i; at[id] = ['GL', g]; fix[id] = [fix[q[1]][0], 178 + 60 * (i + 1)]; fb.push((i ? q[0] + (i - 1) : q[1]) + '-' + id); }); });
  var Lf = { p: P2(fix, { N: [128, 98], H: [190, 178], O: [352, 98] }), b: fb.concat('C-N', 'C-H', 'C2-O:2') }, Rt = { p: P2(fix, { N: [352, 98], H: [290, 178], O: [128, 98] }), b: fb.concat('C2-N', 'C2-H', 'C-O:2') };
  var S0 = x.from ? Rt : Lf, S1 = x.from ? Lf : Rt;
  function go(f) { var g = ease(seg(f, 0.2, 0.8)), P = place(S0, S1, g), s = Math.sin(g * Math.PI); P.N = [P.N[0], P.N[1] - 58 * s]; P.O = [P.O[0], P.O[1] + 24 * s]; return P; }
  function names(c, a, b, k) { label(c, a, 128, 30, k); label(c, b, 352, 30, k); }
  return { name: x.name, steps: [
    { cap: x.meet, secs: 0.8, draw: function (c) { still(c, at, S0); names(c, x.n0[0], x.n0[1], 1); } },
    { cap: 'Predict first. Trans means across. Which two groups will trade places?', secs: 0.8, draw: function (c) { still(c, at, S0); names(c, x.n0[0], x.n0[1], 1); }, ask: { a: ['NH₃⁺ and O', 'The two COO⁻'], ok: 0, right: 'Yes! The amino group and the C=O oxygen trade places.', wrong: 'Those two are the same, so nothing would change. NH₃⁺ and O trade places.' } },
    { cap: 'Trade! The amino group, and one H, cross to the keto acid. The O crosses the other way. An enzyme with vitamin B₆ carries the amino group.', secs: 3.2, draw: function (c, f) { var p = go(f), b = f < 0.14 ? S0.b : f > 0.84 ? S1.b : fb; mol(c, at, { p: p, b: b }, { p: p, b: b }, 1, { under: function (P) { glow(c, P, ['H', 'O'], seg(f, 0, 0.12)); alpha(c, seg(f, 0, 0.12), function () { c.beginPath(); c.ellipse(P.N[0] + 18, P.N[1], 48, 30, 0, 0, TAU); c.fillStyle = '#a5d4f7'; c.fill(); }); } }); } },
    { cap: x.end, secs: 0.8, draw: function (c, f) { still(c, at, S1); names(c, x.n1[0], x.n1[1], f); } }
  ] };
}

/* 4. Beta-oxidation ----------------------------------------------------------- */
var boAt = { T: ['G', 'chain'], B: ['C', 'C'], A: ['C', 'C'], C: ['C', 'C'], O: ['O', 'O'], S: ['G', 'S–CoA'], b1: ['H', 'H'], b2: ['H', 'H'], a1: ['H', 'H'], a2: ['H', 'H'] };
var boP = { T: [52, 200], B: [142, 200], A: [226, 200], C: [310, 200], O: [310, 116], S: [410, 200], b1: [142, 134], b2: [142, 266], a1: [226, 134], a2: [226, 266] };
var spine = ['T-B', 'A-C', 'C-O:2', 'C-S'], bo0 = { p: boP, b: spine.concat('B-A', 'B-b1', 'B-b2', 'A-a1', 'A-a2') };
var bo1 = { p: P2(boP, { b1: [96, 62], a2: [134, 62] }), b: spine.concat('B-A:2', 'B-b2', 'A-a1') };
function greek(c, y) { label(c, 'β', 172, y || 228, 1, BROWN); label(c, 'α', 256, y || 228, 1, BROWN); }
function shut(c, open) { cabinet(c, 146, 298, open); }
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
  { cap: 'Reaction 1, elimination: close the doors! FAD takes one H from β and one from α, and a trans C=C forms.', secs: 2.8, draw: function (c, f) { mol(c, boAt, bo0, bo1, f, { move: [0.15, 0.75], cut: [0.05, 0.25], fade: { b1: 1 - seg(f, 0.72, 0.85), a2: 1 - seg(f, 0.72, 0.85) }, under: function (P) { glow(c, P, ['b1', 'a2'], Math.min(seg(f, 0, 0.12), 1 - seg(f, 0.7, 0.8))); } }); greek(c); shut(c, 1 - ease(seg(f, 0.45, 0.9))); carrier(c, 'FAD', 'FADH₂', f, 112); count4(c, 1); } },
  { cap: 'Reaction 2, addition: open the doors! Water adds. OH goes on the β carbon and H goes on the α carbon.', secs: 2.8, draw: function (c, f) { var g = ease(seg(f, 0.2, 0.85)), Q = place(bo2, bo3, g); Q.w2 = [Q.w2[0] + 13 * Math.sin(g * Math.PI), Q.w2[1]]; mol(c, bo2at, { p: Q, b: bo2.b }, { p: Q, b: bo3.b }, f, { cut: [0.1, 0.35], join: [0.8, 1], under: function (P) { glow(c, P, ['W', 'w1', 'w2'], seg(f, 0, 0.12)); } }); greek(c); shut(c, ease(seg(f, 0.05, 0.45))); count4(c, 2); } },
  { cap: 'Reaction 3, lose H again: close the doors on C and O! NAD⁺ takes two H, and the OH on β becomes C=O.', secs: 2.8, draw: function (c, f) { mol(c, bo2at, bo3, bo4, f, { move: [0.15, 0.75], cut: [0.05, 0.25], fade: { w1: 1 - seg(f, 0.72, 0.85), b2: 1 - seg(f, 0.72, 0.85) }, under: function (P) { glow(c, P, ['w1', 'b2'], Math.min(seg(f, 0, 0.12), 1 - seg(f, 0.7, 0.8))); } }); greek(c); shut(c, 1 - ease(seg(f, 0.45, 0.9))); carrier(c, 'NAD⁺', 'NADH + H⁺', f, 82); count4(c, 3); } },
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
function roles(c, x, a) { label(c, 'base: receives H⁺', 118, 36, a); label(c, 'acid: donates H⁺', x.nx - 6, x.ry, a, '#a02020'); }
function amineV(x) { // x.x: the acid's other atoms; x.a, x.b: their positions before and after; x.xb: their bonds; x.link: the atom that holds H
  var at = Object.assign({ N: ['N', 'N'], M: ['G', 'CH₃'], h1: ['H', 'H'], h2: ['H', 'H'], H: ['H', 'H'] }, x.x), end = Object.assign({}, at, { N: ['NP', 'N⁺'] }, x.x2), am = { N: [160, 185], M: [76, 185], h1: [160, 112], h2: [160, 258] }, ab = ['N-M', 'N-h1', 'N-h2'].concat(x.xb);
  var S0 = { p: P2(am, x.a, { H: x.h }), b: ab.concat('H-' + x.link) }, S1 = { p: P2(am, x.b, { H: [232, 185] }), b: ab.concat('N-H') };
  return { name: x.name, steps: [
    { cap: x.meet + ' Acids donate protons (H⁺). Bases receive them.', secs: 0.8, draw: function (c) { pair(c, still(c, at, S0), 1); label(c, 'methylamine', 118, 36); label(c, x.nm, x.nx, x.ny); } },
    { cap: 'Predict first. The orange dots are nitrogen’s lone pair. What will receive the proton?', secs: 1, draw: function (c, f) { var P = still(c, at, S0), k = Math.sin(f * TAU) * 3; roles(c, x, 1); pair(c, { N: [P.N[0] + k, P.N[1]] }, 1); }, ask: { a: ['The lone pair on N', 'An H on N'], ok: 0, right: 'Yes! The lone pair is open for a new bond, so N is the base.', wrong: 'Those H atoms already have their one bond. The lone pair is open, so N picks up the H⁺.' } },
    { cap: 'The acid donates its proton, and the lone pair receives it. ' + x.leave, secs: 2.8, draw: function (c, f) { roles(c, x, 1); var P = mol(c, f < 0.7 ? at : end, S0, S1, f, { move: [0.25, 0.8], cut: [0.15, 0.35], join: [0.75, 1], under: function (P) { glow(c, P, ['H'], seg(f, 0, 0.12)); } }); pair(c, P, 1 - seg(f, 0.62, 0.75)); arrow(c, 198, 166, 245, 118, x.h[0] - 14, x.h[1] - 24, Math.min(1, seg(f, 0, 0.2)) * (f < 0.28 ? 1 : 0)); } },
    { cap: x.end, secs: 0.8, draw: function (c, f) { still(c, end, S1, { under: function (P) { glow(c, P, ['H'], 1); } }); label(c, x.salt, 240, 30, f); } }
  ] };
}
var free = (function () {
  var at = { N: ['NP', 'N⁺'], M: ['G', 'CH₃'], h1: ['H', 'H'], h2: ['H', 'H'], H: ['H', 'H'], O: ['OM', 'O⁻'], h3: ['H', 'H'] }, end = Object.assign({}, at, { N: ['N', 'N'], O: ['O', 'O'] }), p = { N: [160, 185], M: [76, 185], h1: [160, 112], h2: [160, 258], H: [228, 185], O: [350, 185], h3: [400, 140] };
  var S0 = { p: p, b: ['N-M', 'N-h1', 'N-h2', 'N-H', 'O-h3'] }, S1 = { p: P2(p, { H: [330, 140], O: [370, 185], h3: [410, 140] }), b: ['N-M', 'N-h1', 'N-h2', 'O-H', 'O-h3'] };
  return { name: 'Get it back', steps: [
    { cap: 'Now the ammonium ion is the acid. Add a strong base, OH⁻, from NaOH.', secs: 0.8, draw: function (c) { still(c, at, S0); label(c, 'methylammonium ion', 130, 36); label(c, 'hydroxide', 372, 236); } },
    { cap: 'Predict first. Which one ends up with the glowing H⁺?', secs: 0.8, draw: function (c) { still(c, at, S0, { under: function (P) { glow(c, P, ['H'], 1); } }); }, ask: { a: ['OH⁻', 'It stays on N'], ok: 0, right: 'Yes! OH⁻ is the stronger base, so it takes the H⁺ and becomes water.', wrong: 'OH⁻ is a stronger base than the amine, so OH⁻ takes the H⁺ and becomes water.' } },
    { cap: 'The ammonium ion donates a proton, OH⁻ receives it, and water forms. Nitrogen gets its lone pair back.', secs: 2.6, draw: function (c, f) { var P = mol(c, f < 0.4 ? at : end, S0, S1, f, { move: [0.2, 0.8], cut: [0.1, 0.35], join: [0.7, 1], under: function (P) { glow(c, P, ['H'], 1); } }); pair(c, P, seg(f, 0.4, 0.6)); } },
    { cap: 'The free amine is back, and so is its fishy smell. Acid makes the salt, and base sets the amine free.', secs: 0.8, draw: function (c, f) { pair(c, still(c, end, S1, { under: function (P) { glow(c, P, ['H'], 1); } }), 1); label(c, 'methylamine', 130, 36, f); label(c, 'H₂O', 370, 232, f); } }
  ] };
})();

/* 6. Benzene: substitute, do not add ------------------------------------------------ */
var HX = []; for (var h0 = 0; h0 < 6; h0++) HX.push([160 + 78 * Math.cos(-Math.PI / 6 + h0 * TAU / 6), 190 + 78 * Math.sin(-Math.PI / 6 + h0 * TAU / 6)]);
function ringOf(c, benz, skip, hot) { c.beginPath(); HX.forEach(function (q) { c.lineTo(q[0], q[1]); }); c.closePath(); c.fillStyle = '#fff'; c.lineWidth = 5; c.lineJoin = 'round'; c.strokeStyle = INK; if (!skip) c.stroke(); else { c.beginPath(); for (var i = 1; i < 7; i++) c.lineTo(HX[i % 6][0], HX[i % 6][1]); c.stroke(); } if (benz) { c.beginPath(); c.arc(160, 190, 46, 0, TAU); if (hot) { c.lineWidth = 17; c.strokeStyle = '#fde3b5'; c.stroke(); } c.lineWidth = 5; c.strokeStyle = hot ? '#e08a00' : INK; c.stroke(); } }
var bzAt = { H: ['H', 'H'], X: ['Br', 'Br'], Y: ['Br', 'Br'] }, bz0 = { p: { H: [280, 118], X: [350, 80], Y: [402, 80], v: HX[0] }, b: ['v-H', 'X-Y'] }, bz1 = { p: { H: [388, 206], X: [286, 114], Y: [432, 206], v: HX[0] }, b: ['v-X', 'H-Y'] };
var bzV = { name: 'Benzene', steps: [
  { cap: 'Meet benzene. The circle stands for six electrons shared by the whole ring, and sharing makes it very stable. One of its six H atoms is drawn.', secs: 0.8, draw: function (c) { ringOf(c, 1, 0, 1); still(c, bzAt, bz0); label(c, 'benzene', 160, 300); label(c, 'Br₂', 376, 40); } },
  { cap: 'Predict first. Will Br₂ add across the ring, or will one Br replace the H?', secs: 0.8, draw: function (c) { ringOf(c, 1, 0, 1); still(c, bzAt, bz0); }, ask: { a: ['Add', 'Replace the H'], ok: 1, right: 'Yes! Replacing H keeps the ring of six shared electrons.', wrong: 'Adding would break up the six shared electrons, and the ring is too stable for that. One Br replaces the H.' } },
  { cap: 'Trade! One Br takes the place of the H. The H leaves with the other Br. The ring never opens its doors.', secs: 3, draw: function (c, f) { ringOf(c, 1, 0, 1); var g = ease(seg(f, 0.2, 0.8)), P = place(bz0, bz1, g), s = Math.sin(g * Math.PI); P.H = [P.H[0] - 6 * s, P.H[1] + 34 * s]; P.Y = [P.Y[0] + 28 * s, P.Y[1]]; badge(c, 'FeBr₃ catalyst', 390, 26, '#4a5862'); var b = f < 0.15 ? bz0.b : f > 0.84 ? bz1.b : []; mol(c, bzAt, { p: P, b: b }, { p: P, b: b }, 1, { under: function (Q) { glow(c, Q, ['H', 'X'], seg(f, 0, 0.12)); } }); } },
  { cap: 'The products are bromobenzene and HBr. This is substitution: one group in, one H out, and the six shared electrons are still there.', secs: 0.8, draw: function (c, f) { ringOf(c, 1, 0, 1); still(c, bzAt, bz1, { under: function (P) { glow(c, P, ['H', 'X'], 1); } }); label(c, 'bromobenzene', 160, 300, f); label(c, 'HBr', 410, 252, f); } }
] };
function sideDoors(c, open, wood) { c.save(); c.translate(HX[0][0], HX[0][1]); c.rotate(Math.PI / 2); doors(c, [0, 0], [78, 0], open, wood); c.restore(); }
var cxAt = { X: ['Br', 'Br'], Y: ['Br', 'Br'] }, cx0 = { p: { X: [350, 80], Y: [402, 80] }, b: ['X-Y'] }, cx1 = { p: { X: [306, HX[0][1]], Y: [306, HX[1][1]], v: HX[0], w: HX[1] }, b: ['v-X', 'w-Y'] };
var cx1a = { p: P2(cx0.p, { v: HX[0], w: HX[1] }), b: cx0.b };
var cxV = { name: 'An alkene', steps: [
  { cap: 'For comparison, meet cyclohexene. It is a ring too, but with one ordinary C=C. Picture that double bond as closed cabinet doors.', secs: 0.8, draw: function (c) { ringOf(c, 0, 1); sideDoors(c, 0, 1); still(c, cxAt, cx0); label(c, 'cyclohexene', 160, 300); label(c, 'Br₂', 376, 40); } },
  { cap: 'Predict first. Will Br₂ add to this ring, or will one Br replace an H?', secs: 0.8, draw: function (c) { ringOf(c, 0, 1); sideDoors(c, 0, 1); still(c, cxAt, cx0); }, ask: { a: ['Add', 'Replace an H'], ok: 0, right: 'Yes! An ordinary C=C opens its doors, and Br₂ adds.', wrong: 'That is what benzene does. An ordinary C=C opens its doors, and Br₂ adds.' } },
  { cap: 'Open the doors! One of the two bonds in C=C breaks.', secs: 2, draw: function (c, f) { ringOf(c, 0, 1); sideDoors(c, ease(f), 1); still(c, cxAt, cx0); } },
  { cap: 'Addition: one Br goes on each carbon, and nothing leaves.', secs: 2.4, draw: function (c, f) { ringOf(c, 0, 1); sideDoors(c, 1, 1 - seg(f, 0.7, 0.95)); var g = ease(seg(f, 0.1, 0.8)), P = place(cx1a, cx1, g), s = Math.sin(g * Math.PI); P.Y = [P.Y[0] + 44 * s, P.Y[1]]; mol(c, cxAt, { p: P, b: cx1a.b }, { p: P, b: cx1.b }, f, { cut: [0, 0.15], join: [0.78, 1] }); } },
  { cap: 'The product is 1,2-dibromocyclohexane. An alkene adds. Now try benzene and see the difference.', secs: 0.8, draw: function (c, f) { ringOf(c, 0, 0); still(c, cxAt, cx1); label(c, '1,2-dibromocyclohexane', 160, 300, f); } }
] };

/* 7. Denaturation or hydrolysis (beads, colors and forces as in Peptide Party) ------------- */
var SEQ = ['Glu', 'Ser', 'Leu', 'Val', 'Gly', 'Ser', 'Phe', 'Ile', 'Gln', 'Lys', 'Ala', 'Asn', 'Val', 'Leu', 'Thr'], NA = 15, BR = 22;
var fold = [[104, 62], [162, 44], [220, 58], [278, 44], [336, 62], [368, 116], [316, 142], [258, 134], [200, 146], [142, 134], [98, 178], [140, 226], [198, 236], [256, 224], [314, 236]].map(function (p) { return [p[0] + 10, p[1] + 14]; }), loose = [], apart = [];
(function () { var L = [], tot = 0, last, k, x; for (x = 0; x <= 1.0001; x += 0.002) { var q = [30 + 420 * x, 162 + 94 * Math.sin(x * TAU * 1.5 + 0.35)]; if (last) tot += Math.hypot(q[0] - last[0], q[1] - last[1]); L.push([q, tot]); last = q; } for (k = 0; k < NA; k++) { var want = tot * k / (NA - 1), j = 0; while (j < L.length - 1 && L[j][1] < want) j++; loose.push(L[j][0]); } for (k = 0; k < NA; k++) { var A = loose[Math.max(0, k - 1)], B = loose[Math.min(NA - 1, k + 1)], l = Math.hypot(B[0] - A[0], B[1] - A[1]), s = k % 2 ? 27 : -27; apart.push([Math.max(26, Math.min(454, loose[k][0] - (B[1] - A[1]) / l * s)), Math.max(58, Math.min(284, loose[k][1] + (B[0] - A[0]) / l * s))]); }
  for (var z = 0; z < 60; z++) for (k = 0; k < NA; k++) { for (j = 0; j < k; j++) { var X = apart[k][0] - apart[j][0], Z = apart[k][1] - apart[j][1], D = Math.hypot(X, Z) || 1; if (D < 62) { var h = (62 - D) / 2 / D; apart[k][0] += X * h; apart[k][1] += Z * h; apart[j][0] -= X * h; apart[j][1] -= Z * h; } } apart[k][0] = Math.max(26, Math.min(454, apart[k][0])); apart[k][1] = Math.max(60, Math.min(282, apart[k][1])); } })();
function links(p) { var o = [], last = 0; for (var i = 0; i < NA - 1; i++) { var dx = p[i + 1][0] - p[i][0], dy = p[i + 1][1] - p[i][1], a = Math.atan2(dy, dx), d = a - last; a = last + Math.atan2(Math.sin(d), Math.cos(d)); last = a; o.push([a, Math.hypot(dx, dy)]); } return o; }
function center(p) { return [0, 1].map(function (j) { var a = p.map(function (q) { return q[j]; }); return (Math.min.apply(null, a) + Math.max.apply(null, a)) / 2; }); }
var LF = links(fold), LL = links(loose), CF = center(fold), CL = center(loose);
function unfolding(f) { var x = 0, y = 0, p = [[0, 0]]; LF.forEach(function (q, i) { var a = lerp(q[0], LL[i][0], f), l = lerp(q[1], LL[i][1], f); x += l * Math.cos(a); y += l * Math.sin(a); p.push([x, y]); }); var m = center(p), lo = [26, 46], hi = [454, 258], k = 1; [0, 1].forEach(function (j) { p.forEach(function (q) { k = Math.min(k, (hi[j] - lo[j]) / 2 / Math.abs(q[j] - m[j] || 1)); }); }); // stay inside the frame
  var at = p.map(function (q) { return [0, 1].map(function (j) { return (q[j] - m[j]) * k + lerp(CF[j], CL[j], f); }); }); [0, 1].forEach(function (j) { var v = at.map(function (q) { return q[j]; }), d = Math.max(0, lo[j] - Math.min.apply(null, v)) - Math.max(0, Math.max.apply(null, v) - hi[j]); at.forEach(function (q) { q[j] += d; }); }); return function (i) { return at[i]; }; }
var HB = [[1, 8], [5, 14], [8, 11]], SALT = [0, 9];
function dash(c, A, B, col) { var l = Math.hypot(B[0] - A[0], B[1] - A[1]), r = Math.min(0.45, (BR + 5) / l); c.save(); c.setLineDash([4, 7]); line(c, lerp(A[0], B[0], r), lerp(A[1], B[1], r), lerp(B[0], A[0], r), lerp(B[1], A[1], r), 4, col); c.restore(); }
function protein(c, pos, weak, bonds) { // bonds: how many peptide bonds are left, counted from the C-terminus
  var P = SEQ.map(function (s, i) { return pos(i); }), i;
  alpha(c, weak, function () { var g = c.createRadialGradient(272, 150, 10, 272, 150, 104); g.addColorStop(0, 'rgba(255,205,80,.75)'); g.addColorStop(0.6, 'rgba(255,221,130,.45)'); g.addColorStop(1, 'rgba(255,233,184,0)'); c.fillStyle = g; c.fillRect(150, 40, 250, 220); });
  for (i = 0; i < NA - 1; i++) if (i >= NA - 1 - bonds) tube(c, seg3(P, i), CORD, 8);
  alpha(c, weak, function () { HB.forEach(function (q) { dash(c, P[q[0]], P[q[1]], '#1f78b4'); }); dash(c, P[SALT[0]], P[SALT[1]], RED); });
  for (i = 0; i < NA; i++) bead(c, P[i][0], P[i][1], SEQ[i], BR);
}
function from(a, b, f, sh) { return function (i) { return [lerp(a[i][0], b[i][0], f) + (sh || 0) * Math.sin(i * 2.1 + (sh || 0) * 9), lerp(a[i][1], b[i][1], f) + (sh || 0) * Math.cos(i * 1.7 + (sh || 0) * 7)]; }; }
function tally(c, n, w) { text(c, 'peptide bonds: ' + n + ' of 14', w === undefined ? 240 : 136, 324, 18, { color: n < 14 ? '#8a4a00' : BLUE }); if (w !== undefined) text(c, 'water used: ' + w, 364, 324, 18, { color: BLUE }); }
function heat(c, a, f) { alpha(c, a, function () { for (var i = 0; i < 6; i++) { c.beginPath(); for (var y = 0; y <= 20; y += 2) { var x = 90 + i * 60 + 5 * Math.sin(y / 3.4 + f * 14); y ? c.lineTo(x, 303 - y) : c.moveTo(x, 303 - y); } c.lineWidth = 5; c.lineCap = 'round'; c.strokeStyle = '#e06a00'; c.stroke(); } }); }
function key(c) { [['#1f78b4', 'H bond'], [RED, 'salt bridge']].forEach(function (q, i) { var x = 24 + i * 108; c.save(); c.setLineDash([4, 6]); line(c, x, 297, x + 22, 297, 4, q[0]); c.restore(); text(c, q[1], x + 30, 298, 16, { align: 'left' }); }); c.beginPath(); c.arc(282, 297, 10, 0, TAU); c.fillStyle = '#ffd566'; c.fill(); text(c, 'nonpolar side chains', 298, 298, 16, { align: 'left' }); }
var foldMeet = 'Meet a folded protein. The cord is a chain of amino acids joined by strong peptide bonds. Weaker forces hold the fold: H bonds, a salt bridge, and nonpolar side chains packed inside.';
var unfold = { name: 'Heat it', steps: [
  { cap: foldMeet, secs: 0.8, draw: function (c) { protein(c, from(fold, fold, 0), 1, 14); key(c); } },
  { cap: 'Add heat. Predict: what breaks first?', secs: 1.4, draw: function (c, f) { heat(c, 1, f); protein(c, from(fold, fold, 0, 2.5 * Math.sin(f * 22) * (1 - seg(f, 0.8, 1))), 1, 14); tally(c, 14); }, ask: { a: ['The weak forces', 'The peptide bonds'], ok: 0, right: 'Yes! The dashed lines go first. Peptide bonds are much stronger.', wrong: 'Peptide bonds are strong covalent bonds, so they hold. The weak forces, the dashed lines, go first.' } },
  { cap: 'The weak forces let go, and the protein unfolds. This is denaturation.', secs: 3.6, draw: function (c, f) { heat(c, 1 - seg(f, 0.8, 1), f); protein(c, unfolding(ease(seg(f, 0.2, 0.95))), 1 - seg(f, 0.05, 0.35), 14); tally(c, 14); } },
  { cap: 'The shape is gone, so the protein cannot do its job. But all 14 peptide bonds are still there, and the amino acid order is the same. This is what turns an egg white solid.', secs: 0.8, draw: function (c, f) { protein(c, from(loose, loose, 0), 0, 14); tally(c, 14); label(c, 'denatured: unfolded, not cut', 240, 18, f); } }
] };
var chop = { name: 'Cut it', steps: [
  { cap: 'Now use hydrolysis, the water scissors, with strong acid or an enzyme. The protein is already unfolded, as it is in your stomach.', secs: 0.8, draw: function (c) { protein(c, from(loose, loose, 0), 0, 14); tally(c, 14, 0); } },
  { cap: 'Predict first. How many waters does it take to separate 15 amino acids?', secs: 0.8, draw: function (c) { protein(c, from(loose, loose, 0), 0, 14); tally(c, 14, 0); }, ask: { a: ['14', '15'], ok: 0, right: 'Yes! Fifteen amino acids have 14 links between them, and each cut uses one water.', wrong: 'Count the links, not the beads. Fifteen amino acids have 14 links, and each cut uses one water.' } },
  { cap: 'Snip, snip! Each cut breaks one peptide bond and uses one water.', secs: 9, draw: function (c, f) { var u = f * 15.6, n = Math.min(14, Math.floor(u)), g = u - n; protein(c, function (i) { var a = Math.min(i + 1, 14), h = ease(seg(u, a, a + 1.5)); return [lerp(loose[i][0], apart[i][0], h), lerp(loose[i][1], apart[i][1], h)]; }, 0, 14 - n); if (n < 14) { var A = loose[n], B = loose[n + 1], x = (A[0] + B[0]) / 2, y = (A[1] + B[1]) / 2, w = ease(seg(g, 0, 0.7)); alpha(c, 1 - seg(g, 0.75, 0.95), function () { h2o(c, x + 40 * (1 - w) + 8, y - 30 * (1 - w), 0.6, 1.1); }); snips(c, x, y + 6, 1 - ease(seg(g, 0.3, 0.9)), 1); } tally(c, 14 - n, n); } },
  { cap: 'Only single amino acids are left. Hydrolysis breaks the primary structure. Denaturation never does. This is what digestion does to the protein you eat.', secs: 0.8, draw: function (c, f) { protein(c, from(apart, apart, 0), 0, 0); tally(c, 0, 14); label(c, 'hydrolyzed: 15 amino acids', 240, 24, f); } }
] };

Object.assign(R, { P2: P2, still: still, label: label, snips: snips, tube: tube, h2o: h2o, bead: bead, seg3: seg3, fatKit: { at: fatAt, fat: fat, Y: Y, tails: tails, corner: corner } }); // for js/anim-rx3.js and anim-rx5.js
var TRACK = 'These drawings track where the atoms end up. ';
Object.assign(window.ddScenes, {
  soap: { w: 480, h: 366, title: 'Saponification: making soap', note: TRACK + 'In the pot, OH⁻ joins the C=O carbon first, and an H⁺ moves over at the end.', variants: [makeSoap, trade, washV] },
  disulfide: { w: 480, h: 372, title: 'Disulfide bonds: link and unlink', note: TRACK + '[O] and [H] are shorthand for an oxidizing agent and a reducing agent.', variants: [linkV, breakV, permV] },
  transamination: { w: 480, h: 386, title: 'Transamination: the amino group trades places', note: TRACK + 'In the enzyme, vitamin B₆ (as PLP) holds the amino group between two separate steps, and water takes part.', variants: [
    transV({ name: 'Alanine', from: 0, l: ['CH₃'], r: ['CH₂', 'CH₂', 'COO⁻'], meet: 'Meet alanine, an amino acid (left), and α-ketoglutarate, a keto acid (right).', n0: ['alanine', 'α-ketoglutarate'], n1: ['pyruvate', 'glutamate'], end: 'Alanine became pyruvate, a keto acid. α-Ketoglutarate became glutamate, an amino acid. The carbon skeletons never moved.' }),
    transV({ name: 'Aspartate', from: 0, l: ['CH₂', 'COO⁻'], r: ['CH₂', 'CH₂', 'COO⁻'], meet: 'Meet aspartate, an amino acid (left), and α-ketoglutarate, a keto acid (right).', n0: ['aspartate', 'α-ketoglutarate'], n1: ['oxaloacetate', 'glutamate'], end: 'Aspartate became oxaloacetate, which is part of the citric acid cycle. α-Ketoglutarate became glutamate again.' }),
    transV({ name: 'Run it backward', from: 1, l: ['CH₃'], r: ['CH₂', 'CH₂', 'COO⁻'], meet: 'Meet pyruvate, a keto acid (left), and glutamate, an amino acid (right). Your body can make an amino acid this way.', n0: ['pyruvate', 'glutamate'], n1: ['alanine', 'α-ketoglutarate'], end: 'Pyruvate became alanine. This is how your body makes some of the nonessential amino acids.' })] },
  betaox: { w: 480, h: 368, title: 'β-Oxidation: two carbons at a time', note: TRACK + 'Each step has its own enzyme, inside the mitochondria.', variants: [oneTurn, countV] },
  amine: { w: 480, h: 324, title: 'Amine meets acid: the lone pair takes H⁺', note: 'The curved arrow starts at the lone pair, because the electrons on N make the new bond.', variants: [
    amineV({ name: 'With HCl', meet: 'Meet methylamine and HCl.', x: { X: ['Cl', 'Cl'] }, x2: { X: ['CM', 'Cl⁻'] }, xb: [], link: 'X', h: [330, 185], a: { X: [386, 185] }, b: { X: [386, 185] }, nm: 'hydrochloric acid', nx: 366, ny: 238, ry: 238, leave: 'N now has four bonds and a + charge, and Cl becomes Cl⁻.', salt: 'methylammonium chloride', end: 'The product is a salt. Ions dissolve in water and do not float off into the air, so the fishy smell is gone.' }),
    amineV({ name: 'With vinegar', meet: 'Meet methylamine and acetic acid, the acid in vinegar.', x: { X: ['O', 'O'], C: ['C', 'C'], D: ['O', 'O'], Z: ['GL', 'CH₃'] }, x2: { X: ['OM', 'O⁻'] }, xb: ['X-C', 'C-D:2', 'C-Z'], link: 'X', h: [296, 185], a: { X: [346, 185], C: [414, 185], D: [414, 108], Z: [414, 262] }, b: { X: [346, 185], C: [414, 185], D: [414, 108], Z: [414, 262] }, nm: 'acetic acid', nx: 400, ny: 306, ry: 306, leave: 'N now has four bonds and a + charge, and the acid becomes acetate.', salt: 'methylammonium acetate', end: 'The product is a salt, with no fishy smell. This is why lemon or vinegar goes so well with fish.' }), free] },
  benzene: { w: 480, h: 330, title: 'Benzene: substitute, do not add', note: TRACK + 'In the flask, benzene needs a catalyst, such as FeBr₃, and the bonds change over several smaller steps.', variants: [bzV, cxV] },
  denature: { w: 480, h: 342, title: 'Protein: unfold it or cut it', note: 'This is a simple model. A real protein folds in three dimensions and has many more amino acids.', variants: [unfold, chop] }
});
})();
