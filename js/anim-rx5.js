/* Stepped animations, set 6 (loaded after anim-rx4.js, before anim.js). Scenes:
   digest: the water scissors on a carbohydrate, a fat and a protein. The carbohydrate and protein parts are the scenes from anim-rx.js and
           anim-rx2.js; the fat part (pancreatic lipase, two cuts out of three) is new and uses the soap drawing.
   replication: one helix becomes two; then the replication fork, drawn like Figure 12.3.4 (the fork moves left, the lower strand is the leading strand). */
(function () {
'use strict';
var R = window.ddRx, B = window.ddBio, T = window.ddRx3, N = window.ddNA, K = R.fatKit, S = window.ddScenes, TAU = R.TAU, INK = R.INK, BLUE = R.BLUE, RED = R.RED, ease = R.ease, seg = R.seg, lerp = R.lerp, text = R.text, line = R.line, alpha = R.alpha, mol = R.mol, glow = R.glow, flash = R.flash, snips = R.snips, label = R.label;

/* 1. Digestion --------------------------------------------------------------- */
var at = {}, k, OUT = [0, 2], STRIP = 334, WX = [240, 0, 372], fat = { p: {}, b: K.fat.b.filter(function (s) { return !/^q/.test(s); }) };
for (k in K.at) if (!/^[nq]|^h1/.test(k)) at[k] = K.at[k];
OUT.forEach(function (i) { at['q' + i] = ['OH', 'OH']; });
for (k in at) fat.p[k] = K.fat.p[k];
OUT.forEach(function (i) { fat.p['h' + i] = [WX[i] - 42, STRIP]; fat.p['q' + i] = [WX[i], STRIP]; fat.b.push('h' + i + '-q' + i); });
var cut = { p: Object.assign({}, fat.p), b: fat.b.filter(function (s) { return !/^o[02]-c/.test(s); }) }, done = { p: Object.assign({}, fat.p), b: fat.b.filter(function (s) { return !/^o[02]-c|^h/.test(s); }) };
OUT.forEach(function (i) { var y = K.Y[i]; [cut, done].forEach(function (s) { s.p['c' + i] = [308, y]; s.p['d' + i] = [308, y - 46]; }); done.p['h' + i] = [146, y]; done.p['q' + i] = [250, y]; done.b.push('o' + i + '-h' + i, 'c' + i + '-q' + i); });
function draw(c, a, b, u) { return mol(c, at, { p: a, b: b }, { p: a, b: b }, 1, { under: function (P) { if (u) u(P); K.tails(P)(c); } }); }
var lipase = { name: 'A fat', steps: [
  { cap: 'Meet a fat: glycerol (left) holding three long fatty acid chains. Each link is an ester. Below are two waters, H and OH.', secs: 0.8, draw: function (c) { draw(c, fat.p, fat.b); } },
  { cap: 'Bile salts have broken the fat into tiny droplets, so pancreatic lipase can reach it. Predict: how many chains does lipase cut off in your intestine?', secs: 0.8, draw: function (c) { draw(c, fat.p, fat.b); }, ask: { a: ['Two', 'All three'], ok: 0, right: 'Yes! Pancreatic lipase cuts the two outer links and leaves the middle one.', wrong: 'Lipase stops early here. It cuts the two outer links and leaves the middle one.' } },
  { cap: 'Snip, snip! Each cut lands on the single bond between the C=O carbon and the linking O.', secs: 3.2, draw: function (c, f) {
    var P = {}, q; for (q in fat.p) P[q] = fat.p[q].slice(); OUT.forEach(function (i, n) { var h = ease(seg(f, 0.28 + n * 0.38, 0.55 + n * 0.38)); ['c' + i, 'd' + i].forEach(function (z) { P[z][0] = lerp(170, 308, h); }); });
    draw(c, P, fat.b.filter(function (s) { return !(/^o0-c/.test(s) && f >= 0.28) && !(/^o2-c/.test(s) && f >= 0.66); }));
    OUT.forEach(function (i, n) { var y = K.Y[i], t = n * 0.38; snips(c, 137, y - 5, 1 - ease(seg(f, t + 0.16, t + 0.28)), Math.min(seg(f, t, t + 0.06), 1 - seg(f, t + 0.28, t + 0.4)), 1); flash(c, 137, y, seg(f, t + 0.27, t + 0.48)); }); } },
  { cap: 'Each water splits into OH and H. The H goes on the O of glycerol. The OH goes on the C=O carbon.', secs: 4, draw: function (c, f) {
    var P = {}, q, b = cut.b.slice(); for (q in cut.p) P[q] = cut.p[q]; OUT.forEach(function (i, n) { var u = seg(f, n * 0.4, n * 0.4 + 0.58), h = seg(u, 0, 0.7), o = seg(u, 0.2, 1); P['h' + i] = K.corner(cut.p['h' + i], done.p['h' + i], h); P['q' + i] = K.corner(cut.p['q' + i], done.p['q' + i], o); if (u > 0.04) b = b.filter(function (s) { return s !== 'h' + i + '-q' + i; }); if (h >= 0.97) b.push('o' + i + '-h' + i); if (o >= 0.97) b.push('c' + i + '-q' + i); });
    draw(c, P, b, function (Q) { OUT.forEach(function (i, n) { glow(c, Q, ['h' + i, 'q' + i], seg(f, n * 0.4, n * 0.4 + 0.08)); }); }); } },
  { cap: 'Two links cut, two waters used. The products are a monoacylglycerol, with one chain left, and two fatty acids. At the pH of the intestine, the fatty acids then lose H⁺ and become COO⁻.', secs: 0.8, draw: function (c, f) { draw(c, done.p, done.b, function (Q) { glow(c, Q, ['h0', 'q0', 'h2', 'q2'], 1); }); label(c, 'monoacylglycerol', 100, 318, f); label(c, '2 fatty acids', 350, 318, f); } }
] };
function down(v, name, dy) { return { name: name, steps: v.steps.map(function (s) { return Object.assign({}, s, { draw: function (c, f) { c.save(); c.translate(0, dy); s.draw(c, f); c.restore(); } }); }) }; }
S.digest = { w: 480, h: 366, title: 'Digestion: the same water scissors', note: 'Every enzyme that digests your food is a hydrolase. It cuts a bond and adds water, one water for each cut.',
  variants: [down(S.hydrolysis.variants[2], 'A carbohydrate', (366 - S.hydrolysis.h) / 2), lipase, down(S.denature.variants[1], 'A protein', (366 - S.denature.h) / 2)] };

/* 2. Replication --------------------------------------------------------------- */
var OLD = '#5b86bd', NEW = '#dd7a1e', PRI = '#c0578f', BROWN = '#8a4a00', PLUM = '#8a2f62', nx = N.nx, V = 356;
function back(c, n) { // the new strand on the top template: its 5' end is at the right, so it grows to the left
  if (n > 0) line(c, nx(12 - n) - 18, 147, nx(11) + 18, 147, 7, NEW); for (var i = 12 - n; i < 12; i++) N.nt(c, N.TEMP[i], nx(i), 126); }
function pol(c, x, y, a) { alpha(c, a, function () { alpha(c, 0.6, function () { B.surface(c, B.oval(x, y, 44, 56, 3, 0.03), '#a9d3c4', '#3f7a68', 7); }); }); }
function oldEnds(c, a) { alpha(c, a === undefined ? 1 : a, function () { N.ends(c, '', 92, '5′', '3′'); N.ends(c, '', 254, '3′', '5′'); }); }
function newEnds(c, a) { alpha(c, a, function () { N.ends(c, '', 126, '3′', '5′', BROWN); N.ends(c, '', 220, '5′', '3′', BROWN); }); }
var copy = { name: 'One helix becomes two', steps: [
  { cap: 'Before a cell divides, it copies its DNA. Lay the double helix flat to see the letters. A pairs with T, and G pairs with C.', secs: 3, draw: function (c, f) { var g = ease(seg(f, 0.15, 0.6)); alpha(c, 1 - seg(f, 0.5, 0.7), function () { B.helix(c, lerp(40, 0, g), lerp(440, 480, g), 163, lerp(40, 46, g), 2.4, lerp(8, 10, g)); }); alpha(c, seg(f, 0.6, 0.85), function () { N.dna(c, 0); }); label(c, 'DNA', 240, 84); } },
  { cap: 'Unzip it. The enzyme helicase breaks the hydrogen bonds between the letters. The strong covalent bonds along each strand do not break.', secs: 2.4, draw: function (c, f) { N.dna(c, ease(f)); oldEnds(c, seg(f, 0.6, 1)); label(c, 'two old strands', 240, 173, seg(f, 0.6, 1)); } },
  { cap: 'Predict first. The lower strand has an A. Which DNA letter pairs with it?', secs: 0.8, draw: function (c) { N.dna(c, 1); oldEnds(c); c.lineWidth = 4; c.strokeStyle = RED; c.strokeRect(nx(1) - 17, 236, 34, 36); }, ask: { a: ['T', 'U'], ok: 0, right: 'Yes! In DNA, A pairs with T.', wrong: 'U is only in RNA. This copy is DNA, so A pairs with T.' } },
  { cap: 'DNA polymerase reads each old strand and adds the matching letters. It builds each new strand from 5′ to 3′, so the two copies grow in opposite directions.', secs: 6.5, draw: function (c, f) { var n = Math.min(12, Math.floor(f * 12.6)), a = 1 - seg(f, 0.96, 1); N.dna(c, 1); oldEnds(c); N.strand(c, N.CODE, 220, -1, NEW, n); back(c, n); pol(c, nx(Math.min(11, n)), 237, a); pol(c, nx(Math.max(0, 11 - n)), 109, a); newEnds(c, seg(f, 0.94, 1)); } },
  { cap: 'One helix became two, and they match. Each one has one old strand (blue) and one new strand (orange). This is called semiconservative replication.', secs: 0.8, draw: function (c, f) { N.dna(c, 1); oldEnds(c); N.strand(c, N.CODE, 220, -1, NEW); back(c, 12); newEnds(c, 1); label(c, 'copy 1: one old, one new', 240, 50, f); label(c, 'copy 2: one old, one new', 240, 300, f); } }
] };
/* the fork: x position F. Left of F the parent is still a double strand. The open templates bend away over 56 units. */
var MID = 176, GAP = 15, ARM = 84, END = 446;
function off(x, F) { return lerp(GAP, ARM, ease(seg(x, F, F + 56))); }
function curve(c, F, x0, x1, side, d, w, col) { c.beginPath(); for (var i = 0; i <= 40; i++) { var x = lerp(x0, x1, i / 40); c.lineTo(x, MID + side * (off(x, F) - d)); } c.lineWidth = w; c.lineCap = 'butt'; c.lineJoin = 'round'; c.strokeStyle = col; c.stroke(); }
function rungs(c, F, x0, x1, side, d0, d1, col) { for (var x = 26; x < END; x += 14) if (x > x0 + 3 && x < x1 - 3) { var y = MID + side * off(x, F); line(c, x, y - side * d0, x, y - side * d1, 3.4, col); } }
function parent(c, F) { [-1, 1].forEach(function (s) { rungs(c, F, 14, F, s, 3, GAP - 1, '#9db9da'); rungs(c, F, F, END, s, 3, 15, '#9db9da'); curve(c, F, 14, END, s, 0, 7, OLD); }); }
function piece(c, F, x0, x1, side, col) { if (x1 - x0 < 2) return; rungs(c, F, x0, x1, side, 15, 27, col === PRI ? '#dd9cc0' : '#f0b67c'); curve(c, F, x0, x1, side, 30, 7, col); }
function tip(c, F, x, side, dir, col) { var y = MID + side * (off(x, F) - 30); c.beginPath(); c.moveTo(x + dir * 13, y); c.lineTo(x - dir * 3, y - 9); c.lineTo(x - dir * 3, y + 9); c.closePath(); c.fillStyle = col; c.fill(); }
function heli(c, F, a) { alpha(c, a === undefined ? 1 : a, function () { B.surface(c, B.oval(F + 4, MID, 25, 34, 5, 0.04), '#f3c46b', '#8a5a10', 3); }); }
function tEnds(c, lo, up) { text(c, '5′', END + 17, MID - ARM, 17); text(c, '3′', END + 17, MID + ARM, 17); if (lo) text(c, '5′', END + 17, MID + ARM - 30, 17, { color: BROWN }); if (up) text(c, '3′', END + 17, MID - ARM + 30, 17, { color: BROWN }); }
function key(c) { [[OLD, 'old DNA', 40], [NEW, 'new DNA', 176], [PRI, 'RNA primer', 312]].forEach(function (q) { line(c, q[2], 336, q[2] + 24, 336, 7, q[0]); text(c, q[1], q[2] + 34, 337, 17, { align: 'left' }); }); }
function pol2(c, F, x, side, a) { alpha(c, a, function () { alpha(c, 0.72, function () { B.surface(c, B.oval(x, MID + side * (off(x, F) - 17), 24, 30, 3, 0.03), '#a9d3c4', '#3f7a68', 7); }); }); }
var F0 = 336, F1 = 84, L0 = F1 + 62, FR = [[352, 446], [250, 344], [148, 242]], PL = 24;
function lead(c, F, x, prim) { piece(c, F, x, END - PL, 1, NEW); piece(c, F, END - PL, END, 1, prim ? PRI : NEW); if (x < END - PL - 8) tip(c, F, x, 1, -1, NEW); }
function frag(c, i, u, prim, noTip) { var q = FR[i], x = lerp(q[0] + PL, q[1], u); piece(c, F1, q[0], q[0] + PL, -1, prim ? PRI : NEW); piece(c, F1, q[0] + PL, x, -1, NEW); if (!noTip && u > 0.15) tip(c, F1, x - 13, -1, 1, NEW); }
var fork = { name: 'The replication fork', steps: [
  { cap: 'Zoom in where helicase is working. The place where the DNA opens is the replication fork. The two old strands run in opposite directions.', secs: 2.6, draw: function (c, f) { var F = lerp(430, F0, ease(f)); parent(c, F); heli(c, F); label(c, 'helicase', F - 36, MID - 48, 1, BROWN); alpha(c, seg(f, 0.7, 1), function () { tEnds(c); }); key(c); } },
  { cap: 'Predict first. DNA polymerase builds only from 5′ to 3′. Which new strand can follow the fork without stopping?', secs: 0.8, draw: function (c) { parent(c, F0); heli(c, F0); tEnds(c); label(c, 'upper', 416, MID - ARM - 26); label(c, 'lower', 416, MID + ARM + 26); key(c); }, ask: { a: ['The lower one', 'The upper one'], ok: 0, right: 'Yes! The lower old strand ends in 3′ at the right. Its new strand starts there with 5′ and grows toward the fork.', wrong: 'On the upper strand, 5′ to 3′ points away from the fork. On the lower one it points toward the fork, so that copy never stops.' } },
  { cap: 'The leading strand. Primase makes a short RNA primer to start from. Then DNA polymerase follows the fork and never has to stop.', secs: 5, draw: function (c, f) { var g = ease(seg(f, 0.22, 1)), F = lerp(F0, F1, g), x = lerp(END - PL, L0, g); parent(c, F); alpha(c, seg(f, 0, 0.12), function () { lead(c, F, f < 0.22 ? END - PL : Math.max(x, F + 62), 1); }); heli(c, F); pol2(c, F, Math.max(x, F + 62), 1, Math.min(seg(f, 0.14, 0.22), 1 - seg(f, 0.95, 1))); tEnds(c, 1); label(c, 'leading strand', 330, MID + ARM + 28, seg(f, 0.7, 0.9)); key(c); } },
  { cap: 'The lagging strand. Here 5′ to 3′ points away from the fork, so it is made in short pieces called Okazaki fragments. Each piece needs its own primer.', secs: 7, draw: function (c, f) { parent(c, F1); lead(c, F1, L0, 1); [0, 1, 2].forEach(function (i) { var u = seg(f, i * 0.32, i * 0.32 + 0.32); if (u > 0) { var e = ease(seg(u, 0.25, 0.92)); alpha(c, seg(u, 0, 0.15), function () { frag(c, i, e, 1); }); pol2(c, F1, lerp(FR[i][0] + PL, FR[i][1], e), -1, Math.min(seg(u, 0.12, 0.22), 1 - seg(u, 0.92, 1))); } }); heli(c, F1); tEnds(c, 1, f > 0.3); label(c, 'leading strand', 330, MID + ARM + 28); label(c, 'lagging strand', 330, MID - ARM - 28, seg(f, 0.05, 0.15)); key(c); } },
  { cap: 'Finish the job. DNA replaces the RNA primers. Then DNA ligase seals the gaps between the pieces, like glue.', secs: 4.5, draw: function (c, f) { parent(c, F1); lead(c, F1, L0, f < 0.2); [0, 1, 2].forEach(function (i) { frag(c, i, 1, f < 0.2 + i * 0.1, f > 0.45); }); [0, 1].forEach(function (i) { var x = FR[i][0], t = 0.55 + i * 0.2; if (f >= t) piece(c, F1, x - 24, x + 24, -1, NEW); flash(c, x - 4, MID - ARM + 30, seg(f, t - 0.02, t + 0.2)); }); heli(c, F1); tEnds(c, 1, 1); label(c, 'DNA ligase seals each gap', 330, MID - ARM - 28, seg(f, 0.45, 0.55), '#2f5f51'); label(c, 'leading strand', 330, MID + ARM + 28); key(c); } },
  { cap: 'Helicase unzips, primase makes primers, DNA polymerase builds, and ligase seals. Behind the fork there are now two double strands, each with one old strand and one new strand.', secs: 0.8, draw: function (c, f) { parent(c, F1); lead(c, F1, L0, 0); piece(c, F1, FR[2][0], END, -1, NEW); tip(c, F1, END - 13, -1, 1, NEW); heli(c, F1); tEnds(c, 1, 1); label(c, 'one old, one new', 330, MID - ARM - 28, f); label(c, 'one old, one new', 330, MID + ARM + 28, f); key(c); } }
] };
S.replication = { w: 480, h: V, title: 'DNA replication: one helix becomes two', note: 'This is a simple model. In the cell, both strands are copied at the same time, and many more proteins help. The first button leaves out the primers; the second one shows them.', variants: T.on('nucleus', V, [copy, fork]) };
})();
