/* Drawing kit for the biochemistry animations (loaded after anim-rx2.js and before anim-rx3.js). Shared as window.ddBio:
   shaded balls, protein surfaces, lipid bilayer, mitochondrion, cell, DNA helix, tRNA, ribosome, red blood cells,
   and play(), which moves a structure from frame to frame (atoms, groups and bonds). No scenes in this file. */
(function () {
'use strict';
var R = window.ddRx, TAU = R.TAU, INK = R.INK, BLUE = R.BLUE, RED = R.RED, ease = R.ease, seg = R.seg, lerp = R.lerp, text = R.text, line = R.line, alpha = R.alpha;
function rnd(n) { var x = Math.sin(n * 127.1 + 11.7) * 43758.5453; return x - Math.floor(x); }
function shade(c, x, y, r) { var g = c.createRadialGradient(x - r * 0.4, y - r * 0.45, r * 0.05, x, y, r); g.addColorStop(0, 'rgba(255,255,255,.6)'); g.addColorStop(0.45, 'rgba(255,255,255,.08)'); g.addColorStop(0.75, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,.2)'); c.beginPath(); c.arc(x, y, r, 0, TAU); c.fillStyle = g; c.fill(); }
function ball(c, x, y, r, fill, s, col, px) { c.beginPath(); c.arc(x, y, r, 0, TAU); c.fillStyle = fill; c.fill(); shade(c, x, y, r); c.beginPath(); c.arc(x, y, r, 0, TAU); c.lineWidth = 1.8; c.strokeStyle = INK; c.stroke(); if (s) text(c, s, x, y + 1, px || Math.round(r * 0.95), { color: col || INK, halo: 0 }); }

/* protein surface: a wobbly outline filled with soft bumps, so it looks like a folded chain and not like a box */
function trace(c, P, open) { c.beginPath(); P.forEach(function (p, i) { i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]); }); if (!open) c.closePath(); }
function oval(x, y, rx, ry, seed, amp) { var P = []; for (var i = 0; i < 72; i++) { var a = i * TAU / 72, w = 1 + (amp === undefined ? 0.035 : amp) * (Math.sin(a * 5 + seed) + 0.7 * Math.sin(a * 9 + seed * 2.3)); P.push([x + rx * w * Math.cos(a), y + ry * w * Math.sin(a)]); } return P; }
function box(x, y, w, h, r, seed) { // a rounded box with a wobbly edge
  var P = [], n = 16, i, q = [[x + w - r, y + r, -Math.PI / 2], [x + w - r, y + h - r, 0], [x + r, y + h - r, Math.PI / 2], [x + r, y + r, Math.PI]], S = [];
  q.forEach(function (k) { for (i = 0; i <= 5; i++) S.push([k[0] + r * Math.cos(k[2] + i * Math.PI / 10), k[1] + r * Math.sin(k[2] + i * Math.PI / 10)]); });
  S.forEach(function (p, j) { var b = S[(j + 1) % S.length], L = Math.hypot(b[0] - p[0], b[1] - p[1]), m = Math.max(1, Math.round(L / 5)); for (i = 0; i < m; i++) P.push([lerp(p[0], b[0], i / m), lerp(p[1], b[1], i / m)]); }); return wob(P, 1.6, seed); }
function wob(P, amp, seed) { var s = 0; return P.map(function (p, i) { var b = P[(i + 1) % P.length], a = P[(i + P.length - 1) % P.length], dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1; s += Math.hypot(p[0] - a[0], p[1] - a[1]); var w = amp * (Math.sin(s / 7 + seed) + 0.6 * Math.sin(s / 4.1 + seed * 3)); return [p[0] + dy / l * w, p[1] - dx / l * w]; }); }
function surface(c, P, col, dark, seed) { // col: base color, dark: edge color
  var x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9, n = 0, x, y; P.forEach(function (p) { x0 = Math.min(x0, p[0]); x1 = Math.max(x1, p[0]); y0 = Math.min(y0, p[1]); y1 = Math.max(y1, p[1]); });
  trace(c, P); c.fillStyle = col; c.fill(); c.save(); trace(c, P); c.clip();
  for (y = y0; y < y1 + 8; y += 11) for (x = x0; x < x1 + 8; x += 13) { n++; var r = 7 + 4 * rnd(n + seed), X = x + 9 * rnd(n * 3 + seed), Y = y + 8 * rnd(n * 7 + seed);
    c.beginPath(); c.arc(X + 1.3, Y + 1.8, r, 0, TAU); c.fillStyle = 'rgba(0,0,0,.075)'; c.fill(); c.beginPath(); c.arc(X - 0.8, Y - 1.2, r * 0.86, 0, TAU); c.fillStyle = 'rgba(255,255,255,.13)'; c.fill(); }
  var g = c.createLinearGradient(x0, y0, x1 * 0.4 + x0 * 0.6, y1); g.addColorStop(0, 'rgba(255,255,255,.32)'); g.addColorStop(0.5, 'rgba(255,255,255,0)'); g.addColorStop(1, 'rgba(0,0,0,.16)'); c.fillStyle = g; c.fillRect(x0, y0, x1 - x0, y1 - y0); c.restore();
  trace(c, P); c.lineWidth = 2.6; c.lineJoin = 'round'; c.strokeStyle = dark || INK; c.stroke(); }

/* places inside the cell */
var TINT = { cytosol: ['#fffaec', '#f6e4b8'], matrix: ['#eef8f1', '#bfe0cb'], nucleus: ['#f5f1fb', '#d8caee'], gut: ['#fff4f1', '#f3cfc6'], water: ['#f1f8fd', '#c5def0'] };
function place(c, w, h, k) { // a tinted background with faint shapes, because a cell is crowded
  c.fillStyle = TINT[k][0]; c.fillRect(0, 0, w, h); for (var i = 0; i < 26; i++) { var x = w * rnd(i + 3), y = h * rnd(i * 5 + 1), r = 6 + 12 * rnd(i * 9 + 2); alpha(c, 0.22, function () { c.beginPath(); c.ellipse(x, y, r, r * (0.6 + 0.4 * rnd(i + 40)), rnd(i) * 3, 0, TAU); c.fillStyle = TINT[k][1]; c.fill(); }); } }
function bilayer(c, y0, y1, x0, x1) { // heads outside, two wavy tails each
  c.fillStyle = '#fdf0cf'; c.fillRect(x0, y0, x1 - x0, y1 - y0); var m = (y0 + y1) / 2;
  for (var x = x0 + 6, i = 0; x < x1; x += 12, i++) [[y0, 1], [y1, -1]].forEach(function (k) { [-2.6, 2.6].forEach(function (d) { c.beginPath(); c.moveTo(x + d, k[0] + k[1] * 6); for (var j = 1; j <= 6; j++) c.lineTo(x + d + 1.5 * Math.sin(j * 1.9 + i * 1.3), lerp(k[0] + k[1] * 6, m - k[1] * 2, j / 6)); c.lineWidth = 1.6; c.strokeStyle = '#b98a33'; c.stroke(); });
    c.beginPath(); c.arc(x, k[0], 6, 0, TAU); c.fillStyle = '#eda43c'; c.fill(); c.beginPath(); c.arc(x - 1.8, k[0] - 2, 2.1, 0, TAU); c.fillStyle = 'rgba(255,255,255,.6)'; c.fill(); c.beginPath(); c.arc(x, k[0], 6, 0, TAU); c.lineWidth = 1.1; c.strokeStyle = '#96601a'; c.stroke(); }); }
function pill(c, x, y, w, h) { var r = Math.min(w, h) / 2; c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); }
var FOLD = [[78, 0, 52], [122, 1, 66], [166, 0, 74], [210, 1, 60], [254, 0, 78], [298, 1, 70], [340, 0, 50]];
function mito(c, x, y, k) { // cutaway: outer membrane, folded inner membrane (cristae), matrix with DNA and ribosomes. 420 by 190 at k = 1
  c.save(); c.translate(x, y); c.scale(k, k); pill(c, 0, 0, 420, 190); c.fillStyle = '#c9652f'; c.fill(); c.lineWidth = 3; c.strokeStyle = '#7d3411'; c.stroke(); pill(c, 9, 9, 402, 172); c.fillStyle = '#fdeae4'; c.fill();
  pill(c, 20, 20, 380, 150); c.fillStyle = '#e58a4e'; c.fill(); c.lineWidth = 2; c.strokeStyle = '#9b4a1c'; c.stroke(); pill(c, 29, 29, 362, 132); c.fillStyle = '#dff1e5'; c.fill();
  FOLD.forEach(function (q) { var a = q[1] ? 164 : 26, b = q[1] ? a - q[2] - 14 : a + q[2] + 14; function s(w, col) { c.beginPath(); c.moveTo(q[0], a); c.bezierCurveTo(q[0] + 7, lerp(a, b, 0.35), q[0] - 7, lerp(a, b, 0.7), q[0], b); c.lineWidth = w; c.lineCap = 'round'; c.strokeStyle = col; c.stroke(); } s(26, '#9b4a1c'); s(22.5, '#e58a4e'); a += q[1] ? 14 : -14; s(8, '#fdeae4'); });
  c.beginPath(); c.ellipse(370, 74, 12, 8, 0.4, 0, TAU); c.lineWidth = 3; c.strokeStyle = '#4a6fb0'; c.stroke(); for (var i = 0; i < 16; i++) { c.beginPath(); c.arc(50 + 325 * rnd(i + 60), i % 2 ? 40 + 14 * rnd(i) : 134 + 14 * rnd(i), 2.6, 0, TAU); c.fillStyle = '#4c8a66'; c.fill(); } c.restore(); }

/* DNA: twist 1 = a helix seen from the side, twist 0 = a flat ladder */
function helix(c, x0, x1, y, amp, turns, w) { // only the two ribbons and their rungs, for small drawings
  var n = 90, i, s; function Y(t, k) { return y + amp * Math.cos(t * turns * TAU + k * 2.5); } function front(t, k) { return Math.sin(t * turns * TAU + k * 2.5) > 0; }
  function rib(k, f) { for (i = 0; i < n; i++) { var t = i / n, u = (i + 1.15) / n; if (front((t + u) / 2, k) !== f) continue; line(c, lerp(x0, x1, t), Y(t, k), lerp(x0, x1, u), Y(u, k), w + 2.4, '#26415f'); } for (i = 0; i < n; i++) { t = i / n; u = (i + 1.15) / n; if (front((t + u) / 2, k) !== f) continue; line(c, lerp(x0, x1, t), Y(t, k), lerp(x0, x1, u), Y(u, k), w, k ? '#7fa9d6' : '#5b86bd'); } }
  rib(0, false); rib(1, false); var m = Math.round(turns * 9), COL = ['#e9b44c', '#7fb685', '#d9807a', '#8fb7e3']; for (i = 1; i < m; i++) { var t = i / m, a = Y(t, 0), b = Y(t, 1), X = lerp(x0, x1, t); if (Math.abs(a - b) < 7) continue; line(c, X, a, X, (a + b) / 2, w * 0.6, COL[i * 3 % 4]); line(c, X, (a + b) / 2, X, b, w * 0.6, COL[(i * 3 + 1) % 4]); } rib(0, true); rib(1, true); }
function squiggle(c, x, y, L, w, col, ph) { function s(W, k) { c.beginPath(); for (var i = 0; i <= 30; i++) c.lineTo(x - L / 2 + L * i / 30, y + 6 * Math.sin(i * 0.75 + (ph || 0))); c.lineWidth = W; c.lineCap = 'round'; c.lineJoin = 'round'; c.strokeStyle = k; c.stroke(); } s(w + 3, '#6d2450'); s(w, col); }

function tube(c, P, w, col, edge) { [[w + 3.4, edge], [w, col], [w * 0.3, 'rgba(255,255,255,.45)']].forEach(function (k) { c.beginPath(); P.forEach(function (p, i) { i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]); }); c.lineWidth = k[0]; c.lineCap = 'round'; c.lineJoin = 'round'; c.strokeStyle = k[1]; c.stroke(); }); }
function trna(c, x, y) { // a cloverleaf, folded from one strand; (x, y) is the middle letter of the anticodon
  function loop(cx, cy, r, a0, a1) { var P = []; for (var i = 0; i <= 14; i++) { var a = lerp(a0, a1, i / 14); P.push([cx + r * Math.cos(a), cy + r * Math.sin(a)]); } return P; }
  var P = [[x + 5, y - 90], [x + 5, y - 66]].concat(loop(x + 30, y - 55, 12, -2.6, 2.6), [[x + 6, y - 45], [x + 7, y - 36], [x + 26, y - 25], [x + 40, y - 21]]), Q = [[x - 5, y - 84], [x - 5, y - 66]].concat(loop(x - 30, y - 55, 12, -0.54, -5.74), [[x - 6, y - 45], [x - 7, y - 36], [x - 26, y - 25], [x - 40, y - 21]]);
  [[-78], [-71], [-41]].forEach(function (d) { line(c, x - 5, y + d[0], x + 5, y + d[0], 2.6, '#a8571a'); }); tube(c, Q, 6, '#ef9a4b', '#8a4413'); tube(c, P, 6, '#ef9a4b', '#8a4413'); tube(c, [[x - 40, y - 21], [x + 40, y - 21]], 6, '#ef9a4b', '#8a4413'); }
var BIG = {}, SM = {};
function ribosome(c, x, a) { alpha(c, a === undefined ? 1 : a, function () { c.save(); c.translate(x, 0); surface(c, SM.p || (SM.p = oval(0, 312, 118, 33, 2, 0.03)), '#8fb9d8', '#3f6f93', 5); surface(c, BIG.p || (BIG.p = oval(0, 190, 128, 96, 1, 0.025)), '#a9d3c4', '#3f7a68', 9); c.restore(); }); }

function redCell(c, x, y, r) { c.beginPath(); c.arc(x, y, r, 0, TAU); c.fillStyle = '#cf3b35'; c.fill(); var g = c.createRadialGradient(x, y, r * 0.08, x, y, r); g.addColorStop(0, 'rgba(255,190,180,.75)'); g.addColorStop(0.45, 'rgba(255,150,140,.25)'); g.addColorStop(0.75, 'rgba(120,0,0,0)'); g.addColorStop(1, 'rgba(90,0,0,.4)'); c.fillStyle = g; c.fill(); c.lineWidth = 2; c.strokeStyle = '#7d1712'; c.stroke(); }
function sickle(c, x, y, r) { c.save(); c.translate(x, y); c.rotate(-0.5); c.beginPath(); c.moveTo(-r * 1.25, r * 0.35); c.quadraticCurveTo(0, -r * 1.15, r * 1.25, r * 0.35); c.quadraticCurveTo(0, r * 0.12, -r * 1.25, r * 0.35); c.closePath(); c.fillStyle = '#b22a26'; c.fill(); c.lineWidth = 2; c.lineJoin = 'round'; c.strokeStyle = '#6d100c'; c.stroke(); c.beginPath(); c.moveTo(-r * 0.8, -r * 0.05); c.quadraticCurveTo(0, -r * 0.75, r * 0.8, -r * 0.05); c.lineWidth = 3; c.lineCap = 'round'; c.strokeStyle = 'rgba(255,190,180,.55)'; c.stroke(); c.restore(); }

/* Structures. A frame: {n: {id: [kind, label, x, y, [bow x, bow y]]}, b: 'a-b c-d:2'}.
   Kinds: c carbon, o oxygen, h hydrogen, p phosphate, g group (centered), gf group with its first letter on the bond, gl last letter on the bond,
   rf and rl the same in red (OH, HO), y / yf / yl gold (carbons from acetyl CoA), s / sf purple (coenzyme A), w water */
var KD = { c: ['#46515c', '#fff', 16], y: ['#f2c230', INK, 0], o: [RED, '#fff', 16], h: ['#fff', INK, 12], p: ['#f5a840', INK, 15], g: ['#46515c', '#fff', 0], r: [RED, '#fff', 0], s: ['#6a3d9a', '#fff', 0], w: ['#1b6f9c', '#fff', 0], yc: ['#f2c230', INK, 16] };
function node(c, q, x, y, a) { alpha(c, a, function () { var k = q[0], K = KD[k] || KD[k[0]]; if (K[2]) return ball(c, x, y, K[2], K[0], q[1], K[1], K[2] > 13 ? 18 : 16);
  c.font = '700 18px Inter,Helvetica,Arial,sans-serif'; var w = c.measureText(q[1]).width + 14; if (k[1] === 'f') x += w / 2 - 7 - c.measureText(q[1][0]).width / 2; if (k[1] === 'l') x -= w / 2 - 7 - c.measureText(q[1].slice(-1)).width / 2;
  c.beginPath(); var h = 15, r = 10; c.moveTo(x - w / 2 + r, y - h); c.arcTo(x + w / 2, y - h, x + w / 2, y + h, r); c.arcTo(x + w / 2, y + h, x - w / 2, y + h, r); c.arcTo(x - w / 2, y + h, x - w / 2, y - h, r); c.arcTo(x - w / 2, y - h, x + w / 2, y - h, r); c.closePath(); c.fillStyle = K[0]; c.fill(); var g = c.createLinearGradient(0, y - h, 0, y + h); g.addColorStop(0, 'rgba(255,255,255,.26)'); g.addColorStop(0.5, 'rgba(255,255,255,0)'); g.addColorStop(1, 'rgba(0,0,0,.14)'); c.fillStyle = g; c.fill(); c.lineWidth = 1.8; c.strokeStyle = INK; c.stroke(); text(c, q[1], x, y + 1, 18, { color: K[1], halo: 0 }); }); }
function bonds(s) { var m = {}; (s || '').split(' ').forEach(function (k) { if (!k) return; var q = k.split(':'); m[q[0]] = +(q[1] || 1); }); return m; }
function next(F, o) { // a new frame from an old one: o.n changes (null removes), o.b adds or changes bonds, o.x removes bonds
  var N = Object.assign({}, F.n), B = bonds(F.b), k; for (k in (o.n || {})) { if (o.n[k] === null) delete N[k]; else N[k] = o.n[k]; } (o.x || '').split(' ').forEach(function (q) { delete B[q]; }); Object.assign(B, bonds(o.b));
  for (k in B) { var e = k.split('-'); if (!N[e[0]] || !N[e[1]]) delete B[k]; } return { n: N, b: Object.keys(B).map(function (q) { return q + ':' + B[q]; }).join(' ') }; }
function play(c, T, f) { // T: [[time, frame], ...]
  var i = 0; while (i < T.length - 2 && f >= T[i + 1][0]) i++; var A = T[i][1], B = (T[i + 1] || T[i])[1], g = T[i + 1] ? ease(seg(f, T[i][0], T[i + 1][0])) : 0, P = {}, id, k, m0 = bonds(A.b), m1 = bonds(B.b), all = Object.assign({}, m0, m1);
  for (id in A.n) { var a = A.n[id], b = B.n[id] || a, w = b[4] || [0, 0], s = Math.sin(g * Math.PI); P[id] = [lerp(a[2], b[2], g) + w[0] * s, lerp(a[3], b[3], g) + w[1] * s]; } for (id in B.n) if (!P[id]) P[id] = [B.n[id][2], B.n[id][3]];
  for (k in all) { var q = k.split('-'), U = P[q[0]], V = P[q[1]], out = 1 - seg(g, 0, 0.3), inn = seg(g, 0.7, 1), a1 = (m0[k] ? out : 0) + (m1[k] ? inn : 0), a2 = m0[k] > 1 && m1[k] > 1 ? 1 : (m0[k] > 1 ? out : 0) + (m1[k] > 1 ? inn : 0), dx = V[0] - U[0], dy = V[1] - U[1], l = Math.hypot(dx, dy) || 1, nx = -dy / l * 4.6 * a2, ny = dx / l * 4.6 * a2, col = !m0[k] && g < 1 ? BLUE : INK; if (m0[k] && m1[k]) a1 = 1;
    alpha(c, a1, function () { line(c, U[0] + nx, U[1] + ny, V[0] + nx, V[1] + ny, 4.2, col); }); alpha(c, a2, function () { line(c, U[0] - nx, U[1] - ny, V[0] - nx, V[1] - ny, 4.2, m0[k] > 1 ? INK : g < 1 ? BLUE : INK); }); }
  for (id in P) { a = A.n[id]; b = B.n[id]; if (!b) node(c, a, P[id][0], P[id][1], 1 - g); else if (!a) node(c, b, P[id][0], P[id][1], g); else if (a[0] === b[0] && a[1] === b[1]) node(c, b, P[id][0], P[id][1], 1); else node(c, g < 0.5 ? a : b, P[id][0], P[id][1], 1); }
  return P; }

window.ddBio = { rnd: rnd, shade: shade, ball: ball, oval: oval, box: box, wob: wob, surface: surface, place: place, bilayer: bilayer, mito: mito, helix: helix, squiggle: squiggle, tube: tube, trna: trna, ribosome: ribosome, redCell: redCell, sickle: sickle, next: next, play: play, pill: pill };
})();
