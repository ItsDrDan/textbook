/* Stepped reaction animations for anim.html (loaded before anim.js, which plays them).
   Scenes: doors (addition), friends (Markovnikov), hunt (Zaitsev), hemiacetal (two molecules, or one that closes into a ring),
   snake (D-glucose closes: aldehyde head, tail = OH on the last chiral carbon), haworth (Fischer to Haworth, and back),
   hydrolysis (water scissors), condensation (remove water), oxidation ([O]) and reduction ([H]).
   Each scene: {w, h, title, variants: [{name, steps: [{cap, secs, draw(ctx, f), ask}]}]}; f runs 0 to 1 once per step.
   The stories come from Dr. Dan's lectures, videos and hemiacetal notes. */
(function () {
'use strict';
var TAU = Math.PI * 2, INK = '#1d2b36', BLUE = '#1b5fa8', RED = '#c62828', WOOD = '#9a5b22';
var KIND = { C: ['#3d4650', '#fff', 19], H: ['#fff', INK, 17], O: [RED, '#fff', 19], OH: [RED, '#fff', 21], Cl: ['#2e7d32', '#fff', 21], Br: ['#8a3b12', '#fff', 21], G: ['#3d4650', '#fff', 0] };
function ease(x) { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); }
function seg(u, a, b) { return Math.max(0, Math.min(1, (u - a) / (b - a))); }
function lerp(a, b, f) { return a + (b - a) * f; }
function text(c, s, x, y, px, o) {
  o = o || {}; c.font = (o.bold === 0 ? '500 ' : '700 ') + px + 'px Inter,Helvetica,Arial,sans-serif'; c.textAlign = o.align || 'center'; c.textBaseline = 'middle';
  if (o.halo !== 0) { c.lineWidth = 5; c.lineJoin = 'round'; c.strokeStyle = '#fff'; c.strokeText(s, x, y); }
  c.fillStyle = o.color || INK; c.fillText(s, x, y);
}
function line(c, x1, y1, x2, y2, w, col) { c.beginPath(); c.moveTo(x1, y1); c.lineTo(x2, y2); c.lineWidth = w; c.lineCap = 'round'; c.strokeStyle = col || INK; c.stroke(); }
function alpha(c, a, fn) { if (a <= 0.01) return; c.save(); c.globalAlpha *= Math.min(1, a); fn(); c.restore(); }
function eyes(c, x, y, look, mood) { // eyes sit on top of a ball
  for (var s = -1; s < 2; s += 2) {
    c.beginPath(); c.arc(x + s * 7, y, 6, 0, TAU); c.fillStyle = '#fff'; c.fill(); c.lineWidth = 1.4; c.strokeStyle = INK; c.stroke();
    c.beginPath(); c.arc(x + s * 7 + 2.4 * look[0], y + 2.4 * look[1], 2.7, 0, TAU); c.fillStyle = INK; c.fill();
    if (mood === 'hunt') line(c, x + s * 14, y - 11, x + s * 3, y - 5, 2.6);
    if (mood === 'fear') line(c, x + s * 13, y - 6, x + s * 4, y - 11, 2);
  }
}
function atom(c, k, label, x, y) {
  var K = KIND[k];
  if (k === 'S') { // a sugar ring: carbon 1 at the right point, carbon 4 at the left, ring O at the back right
    c.beginPath(); for (var i = 0; i < 6; i++) c.lineTo(x + 46 * Math.cos(i * TAU / 6), y + 46 * Math.sin(i * TAU / 6)); c.closePath(); c.fillStyle = '#fdf3dc'; c.fill(); c.lineWidth = 4; c.lineJoin = 'round'; c.strokeStyle = INK; c.stroke();
    line(c, x - 23, y + 40, x + 23, y + 40, 8); c.beginPath(); c.arc(x + 23, y - 40, 14, 0, TAU); c.fillStyle = RED; c.fill(); c.lineWidth = 1.8; c.strokeStyle = INK; c.stroke(); text(c, 'O', x + 23, y - 39, 16, { color: '#fff', halo: 0 }); text(c, label, x - 1, y + 3, 17, { halo: 0 }); return;
  }
  if (k === 'X') return; // a bond end with nothing drawn
  if (k[0] === 'G') { // a whole group, such as CH3. GL: the first letter sits on the bond; GR: the last letter does
    c.font = '700 19px Inter,Helvetica,Arial,sans-serif'; var w = c.measureText(label).width + 16; if (k === 'GL') x += w / 2 - 8 - c.measureText(label[0]).width / 2; if (k === 'GR') x -= w / 2 - 8 - c.measureText(label.slice(-1)).width / 2;
    c.beginPath(); c.moveTo(x - w / 2 + 9, y - 16); c.arcTo(x + w / 2, y - 16, x + w / 2, y + 16, 9); c.arcTo(x + w / 2, y + 16, x - w / 2, y + 16, 9); c.arcTo(x - w / 2, y + 16, x - w / 2, y - 16, 9); c.arcTo(x - w / 2, y - 16, x + w / 2, y - 16, 9); c.closePath();
  } else { c.beginPath(); c.arc(x, y, K[2], 0, TAU); }
  c.fillStyle = K[0]; c.fill(); c.lineWidth = 1.8; c.strokeStyle = INK; c.stroke();
  text(c, label, x, y + 1, 19, { color: K[1], halo: 0 });
}
/* Molecule tween. atoms: {id: [kind, label]}; a state has p (positions) and b (bonds 'A-B' or 'A-B:2').
   Bonds that end fade out during cut, bonds that start fade in during join. */
function bondMap(b) { var m = {}; b.forEach(function (s) { var q = s.split(':'); m[q[0]] = +(q[1] || 1); }); return m; }
function place(s0, s1, f) { var P = {}, id; for (id in s1.p) { var a = s0.p[id] || s1.p[id], b = s1.p[id]; P[id] = [lerp(a[0], b[0], f), lerp(a[1], b[1], f)]; } return P; }
function bond(c, A, B, o1, o2, col) { // o1, o2: how much of the first and second line shows
  var dx = B[0] - A[0], dy = B[1] - A[1], l = Math.hypot(dx, dy) || 1, nx = -dy / l * 5 * o2, ny = dx / l * 5 * o2;
  alpha(c, o1, function () { line(c, A[0] + nx, A[1] + ny, B[0] + nx, B[1] + ny, 4.5, col); });
  alpha(c, o2, function () { line(c, A[0] - nx, A[1] - ny, B[0] - nx, B[1] - ny, 4.5, col); });
}
function mol(c, atoms, s0, s1, f, o) {
  o = o || {}; var P = place(s0, s1, ease(seg(f, (o.move || [0, 1])[0], (o.move || [0, 1])[1])));
  var m0 = bondMap(s0.b), m1 = bondMap(s1.b), cut = 1 - ease(seg(f, (o.cut || [0, 0.4])[0], (o.cut || [0, 0.4])[1])), join = ease(seg(f, (o.join || [0.6, 1])[0], (o.join || [0.6, 1])[1])), k, all = {};
  for (k in m0) all[k] = 1; for (k in m1) all[k] = 1;
  function amt(n) { var a = (m0[k] || 0) >= n, b = (m1[k] || 0) >= n; return a && b ? 1 : a ? cut : b ? join : 0; }
  if (o.under) o.under(P);
  for (k in all) { var q = k.split('-'); bond(c, P[q[0]], P[q[1]], amt(1), amt(2), !m0[k] && m1[k] ? BLUE : INK); }
  if (o.mid) o.mid(P);
  for (var id in atoms) if (P[id]) (function (id) { alpha(c, o.fade && o.fade[id] !== undefined ? o.fade[id] : 1, function () { atom(c, atoms[id][0], atoms[id][1], P[id][0], P[id][1]); }); })(id);
  return P;
}
/* The double bond as two cabinet doors, hinged on the two carbons. open 0 = closed (C=C), 1 = wide open (a new bond spot on each carbon) */
function doors(c, A, B, open, wood) {
  var half = (B[0] - A[0]) / 2, L = lerp(half, 62, open), a = open * Math.PI / 2, off = 7 * (1 - open);
  line(c, A[0], A[1] + off, B[0], B[1] + off, 4.5);
  [[A, 1], [B, -1]].forEach(function (d) {
    var x = d[0][0], y = d[0][1] - off, ex = x + d[1] * L * Math.cos(a), ey = y - L * Math.sin(a);
    alpha(c, wood, function () { line(c, x, y, ex, ey, 11, WOOD); });
    line(c, x, y, ex, ey, 4.5, wood > 0.5 ? '#f3dcc0' : INK);
    alpha(c, wood, function () { var k = 0.84; c.beginPath(); c.arc(lerp(x, ex, k), lerp(y, ey, k), 5, 0, TAU); c.fillStyle = '#f2b705'; c.fill(); c.lineWidth = 1.5; c.strokeStyle = INK; c.stroke(); });
  });
}
function cabinet(c, x, y, open) { // the same doors seen from the front
  c.fillStyle = '#5f3511'; c.fillRect(x, y, 76, 60); c.fillStyle = '#2c1806'; c.fillRect(x + 5, y + 5, 66, 50); line(c, x + 6, y + 31, x + 70, y + 31, 3, WOOD);
  var w = 33 * Math.cos(open * 1.9), k = 7 * Math.sin(Math.min(1, open) * Math.PI / 2);
  [[x + 5, 1], [x + 71, -1]].forEach(function (d) {
    var e = d[0] + d[1] * w; c.beginPath(); c.moveTo(d[0], y + 5); c.lineTo(e, y + 5 - k); c.lineTo(e, y + 55 + k); c.lineTo(d[0], y + 55); c.closePath(); c.fillStyle = '#c98a4b'; c.fill(); c.lineWidth = 2; c.strokeStyle = '#5f3511'; c.stroke();
    c.beginPath(); c.arc(e - d[1] * 5 * Math.sign(w || 1), y + 30, 3, 0, TAU); c.fillStyle = '#f2b705'; c.fill();
  });
}
function badge(c, s, x, y, col) { c.font = '700 17px Inter,Helvetica,Arial,sans-serif'; var w = c.measureText(s).width + 20; c.fillStyle = col; c.beginPath(); c.moveTo(x - w / 2 + 14, y - 14); c.lineTo(x + w / 2 - 14, y - 14); c.arc(x + w / 2 - 14, y, 14, -Math.PI / 2, Math.PI / 2); c.lineTo(x - w / 2 + 14, y + 14); c.arc(x - w / 2 + 14, y, 14, Math.PI / 2, Math.PI * 1.5); c.closePath(); c.fill(); text(c, s, x, y + 1, 17, { color: '#fff', halo: 0 }); }
function dots(c, A, B, a) { alpha(c, a, function () { var l = Math.hypot(B[0] - A[0], B[1] - A[1]), r0 = 25 / l; for (var i = 0; i < 4; i++) { var t = lerp(r0, 1 - r0, (i + 0.5) / 4); c.beginPath(); c.arc(lerp(A[0], B[0], t), lerp(A[1], B[1], t), 3.6, 0, TAU); c.fillStyle = RED; c.fill(); } }); }
function cross(c, x, y, a) { alpha(c, a, function () { line(c, x - 9, y - 9, x + 9, y + 9, 9, '#fff'); line(c, x + 9, y - 9, x - 9, y + 9, 9, '#fff'); line(c, x - 9, y - 9, x + 9, y + 9, 5, BLUE); line(c, x + 9, y - 9, x - 9, y + 9, 5, BLUE); }); }
function arrow(c, x1, y1, qx, qy, x2, y2, f) { // curved arrow that draws itself
  if (f <= 0.02) return; c.beginPath(); c.moveTo(x1, y1); var n = 24, x = x1, y = y1, px = x1, py = y1;
  for (var i = 1; i <= n; i++) { var t = f * i / n; px = x; py = y; x = (1 - t) * (1 - t) * x1 + 2 * t * (1 - t) * qx + t * t * x2; y = (1 - t) * (1 - t) * y1 + 2 * t * (1 - t) * qy + t * t * y2; c.lineTo(x, y); }
  c.lineWidth = 4; c.lineCap = 'round'; c.strokeStyle = BLUE; c.stroke(); var a = Math.atan2(y - py, x - px);
  c.beginPath(); c.moveTo(x + 9 * Math.cos(a), y + 9 * Math.sin(a)); c.lineTo(x + 9 * Math.cos(a + 2.4), y + 9 * Math.sin(a + 2.4)); c.lineTo(x + 9 * Math.cos(a - 2.4), y + 9 * Math.sin(a - 2.4)); c.closePath(); c.fillStyle = BLUE; c.fill();
}
function mid(A, B) { return [(A[0] + B[0]) / 2, (A[1] + B[1]) / 2]; }

/* 1. Addition: open the doors --------------------------------------------- */
function doorsVariant(x) {
  var at = { C1: ['C', 'C'], C2: ['C', 'C'], a: ['H', 'H'], b: ['H', 'H'], d: ['H', 'H'], e: ['H', 'H'], X: [x.k, x.k], Y: [x.k, x.k] };
  var flat = { C1: [165, 205], C2: [305, 205], a: [136, 155], b: [136, 255], d: [334, 155], e: [334, 255], X: [205, 45], Y: [265, 45] };
  var wide = { C1: [165, 205], C2: [305, 205], a: [106, 205], b: [165, 264], d: [364, 205], e: [305, 264], X: [205, 45], Y: [265, 45] };
  var done = Object.assign({}, wide, { X: [165, 143], Y: [305, 143] });
  var cc = ['C1-a', 'C1-b', 'C2-d', 'C2-e'], S0 = { p: flat, b: cc.concat('X-Y') }, S1 = { p: wide, b: cc.concat('X-Y') }, S2 = { p: done, b: cc };
  function sc(c, s0, s1, f, o0, o1, wood) { var o = lerp(o0, o1, ease(f)); mol(c, at, s0, s1, f, { cut: [0, 0.3], mid: function (P) { doors(c, P.C1, P.C2, o, wood); } }); cabinet(c, 390, 262, o); }
  return { name: x.name, steps: [
    { cap: 'Here is an alkene. Picture the double bond as a pair of closed cabinet doors. Each door hangs on one carbon. ' + x.meet, secs: 0.6, draw: function (c, f) { sc(c, S0, S0, f, 0, 0, 1); text(c, 'closed doors', 235, 176, 17, { color: '#7a4315' }); } },
    { cap: 'Open the doors! One of the two bonds in C=C breaks. The other bond stays, so the carbons never let go of each other.', secs: 2, draw: function (c, f) { sc(c, S0, S1, f, 0, 1, 1); } },
    { cap: x.name.replace('Add ', '') + ' splits into two pieces. One piece goes on each door: ' + x.piece + ' on the left carbon and ' + x.piece + ' on the right carbon.', secs: 2.2, draw: function (c, f) { sc(c, S1, S2, f, 1, 1, 1 - seg(f, 0.8, 1)); } },
    { cap: x.done + ' Two reactants became one product, C=C became C–C, and each carbon still has four bonds.', secs: 0.8, draw: function (c, f) { sc(c, S2, S2, f, 1, 1, 0); alpha(c, ease(f), function () { text(c, x.prod, 235, 30, 21); text(c, x.pname, 235, 58, 18, { color: BLUE }); }); } }
  ] };
}

/* 2. Markovnikov: hydrogen wants to make friends -------------------------- */
function friendsVariant(x) {
  var at = { C1: ['C', 'C'], C2: ['C', 'C'], a: ['H', 'H'], b: ['H', 'H'], d: ['H', 'H'], M: ['G', 'CH₃'], N: ['H', 'H'], X: [x.k, x.k] };
  var flat = { C1: [150, 205], C2: [280, 205], a: [121, 155], b: [121, 255], d: [309, 255], M: [320, 150], N: [186, 50], X: [240, 50] };
  var done = { C1: [150, 205], C2: [280, 205], a: [91, 205], b: [150, 264], d: [280, 264], M: [348, 205], N: [150, 143], X: [280, 143] };
  var cc = ['C1-a', 'C1-b', 'C2-d', 'C2-M'], S0 = { p: flat, b: cc.concat('N-X') }, S1 = { p: done, b: cc };
  function faces(c, P, look, joy) { ['a', 'b', 'd'].forEach(function (k) { if (k === 'd' && joy) return; eyes(c, P[k][0], P[k][1] - 17, k === 'd' ? [-0.3, -1] : [0.4, -0.8]); }); eyes(c, P.N[0], P.N[1] - 17, look); }
  function base(c, f) { return mol(c, at, S0, S0, f, { mid: function (P) { doors(c, P.C1, P.C2, 0, 1); } }); }
  return { name: x.name, steps: [
    { cap: x.meet + ' Now the two pieces are different, so it matters which carbon gets the H.', secs: 1.6, draw: function (c, f) { var P = base(c, f); faces(c, P, [Math.sin(f * TAU), 0.7]); if (x.cat) text(c, x.cat, 330, 50, 17, { bold: 0 }); } },
    { cap: 'Hydrogen wants to make friends. Count the H atoms already on each carbon of the double bond. Where will the new H go?', secs: 1, draw: function (c, f) { var P = base(c, f); faces(c, P, [Math.sin(f * TAU) * 0.9, 0.7]); alpha(c, ease(f * 2), function () { badge(c, 'Left: 2 H', 150, 304, '#4a5661'); badge(c, 'Right: 1 H', 290, 304, '#4a5661'); }); },
      ask: { a: ['Left carbon', 'Right carbon'], ok: 0, right: 'Yes! The left carbon already has 2 H atoms, so the new H finds the most friends there.', wrong: 'Not this time. The right carbon has only 1 H. The left carbon has 2, so H finds more friends there.' } },
    { cap: 'The doors open. H joins the carbon with more hydrogens, and ' + x.k + ' takes the other door.', secs: 2.6, draw: function (c, f) { var o = ease(seg(f, 0, 0.55)); var P = mol(c, at, S0, S1, f, { move: [0.1, 0.9], cut: [0.1, 0.35], mid: function (P) { doors(c, P.C1, P.C2, o, 1 - seg(f, 0.85, 1)); } }); faces(c, P, [-0.6, 0.8]); } },
    { cap: 'That is Markovnikov’s rule. The major product is ' + x.pname + '. The chemistry behind the story: as H adds, the carbon with more carbon groups handles the positive charge better, so ' + x.k + ' ends up there.', secs: 0.9, draw: function (c, f) { var P = mol(c, at, S1, S1, f, { mid: function (P) { doors(c, P.C1, P.C2, 1, 0); } }); faces(c, P, [0.2, 0.8], 1); alpha(c, ease(f), function () { text(c, x.prod, 235, 28, 21); text(c, x.pname + ' (major)', 235, 56, 18, { color: BLUE }); badge(c, '3 H together', 150, 310, BLUE); }); } }
  ] };
}

/* 3. Zaitsev: predator and prey ------------------------------------------- */
var hunt = (function () {
  var at = { C1: ['C', 'C'], C2: ['C', 'C'], C3: ['C', 'C'], M: ['G', 'CH₃'], a: ['H', 'H'], b: ['H', 'H'], d: ['H', 'H'], h2: ['H', 'H'], p: ['H', 'H'], q: ['H', 'H'], O: ['OH', 'OH'] };
  var p0 = { C1: [105, 205], C2: [205, 205], C3: [315, 205], M: [405, 205], a: [46, 205], b: [105, 146], d: [105, 264], h2: [205, 264], p: [315, 143], q: [315, 264], O: [205, 143] };
  var p1 = Object.assign({}, p0, { O: [245, 72], p: [292, 72] }), p2 = Object.assign({}, p0, { O: [385, 58], p: [432, 58] });
  var cc = ['C1-C2', 'C3-M', 'C1-a', 'C1-b', 'C1-d', 'C2-h2', 'C3-q'], S0 = { p: p0, b: cc }, S1 = { p: p1, b: cc.concat('O-p') }, S2 = { p: p2, b: cc.concat('O-p') };
  function prey(c, P, look) { ['a', 'b', 'd', 'p', 'q'].forEach(function (k) { eyes(c, P[k][0], P[k][1] - 17, look, 'fear'); }); }
  function open(c) { return function (P) { doors(c, P.C2, P.C3, 1, 0); }; }
  return [{ name: '2-Butanol', steps: [
    { cap: 'Elimination runs addition backward. With H₂SO₄ and heat, 2-butanol loses OH from one carbon and H from a carbon right next door. The OH is our predator.', secs: 1.4, draw: function (c, f) { var P = mol(c, at, S0, S0, f, { mid: open(c) }); eyes(c, P.O[0], P.O[1] - 20, [Math.sin(f * TAU), 0.3], 'hunt'); text(c, 'H₂SO₄, heat', 240, 28, 18, { bold: 0 }); } },
    { cap: 'Two herds of hydrogens live next door. A predator goes after the easy target, the hydrogens with the least company. Which carbon loses an H?', secs: 1.2, draw: function (c, f) { var P = mol(c, at, S0, S0, f, { mid: open(c) }); prey(c, P, [0, -0.4]); eyes(c, P.O[0], P.O[1] - 20, [Math.sin(f * TAU), 0.3], 'hunt'); alpha(c, ease(f * 2), function () { badge(c, 'Left: 3 H', 105, 308, '#4a5661'); badge(c, 'Right: 2 H', 315, 308, '#4a5661'); }); },
      ask: { a: ['Left carbon', 'Right carbon'], ok: 1, right: 'Yes! The right carbon has only 2 H atoms, so its hydrogens are the lonelier, easier target.', wrong: 'Not this time. The left carbon has a herd of 3 H atoms. The right carbon has only 2, so it is the easier target.' } },
    { cap: 'Caught! The predator takes one H from the smaller herd. OH and H together make water, H₂O.', secs: 2.2, draw: function (c, f) { var P = mol(c, at, S0, S1, f, { cut: [0, 0.2], join: [0.7, 1], mid: open(c) }); prey(c, P, [0.3, -0.6]); eyes(c, P.O[0], P.O[1] - 20, [1, 0.3], 'hunt'); } },
    { cap: 'Water leaves, and the doors close. The two open spots join to make the new double bond.', secs: 2.2, draw: function (c, f) { mol(c, at, S1, S2, f, { mid: function (P) { doors(c, P.C2, P.C3, 1 - ease(seg(f, 0.25, 0.9)), seg(f, 0, 0.25)); } }); text(c, 'H₂O', 408, 98, 18, { color: BLUE }); } },
    { cap: 'That is Zaitsev’s rule. 2-Butene is the major product (mostly trans), and a little 1-butene forms too. The chemistry behind the story: a C=C with more carbon groups on it is more stable.', secs: 0.9, draw: function (c, f) { mol(c, at, { p: p0, b: cc }, { p: p0, b: cc }, f, { fade: { O: 0, p: 0 }, mid: function (P) { doors(c, P.C2, P.C3, 0, 0); } }); alpha(c, ease(f), function () { text(c, 'Major: CH₃–CH=CH–CH₃', 240, 34, 21, { color: BLUE }); text(c, 'Minor: CH₂=CH–CH₂–CH₃', 240, 70, 18, { bold: 0 }); text(c, '2-butene', 260, 312, 19, { color: BLUE }); }); } }
  ] }];
})();

/* 4a. Hemiacetal and acetal from two molecules, after Dr. Dan's notes ----- */
var two = (function () {
  var at = { C: ['C', 'C'], O1: ['O', 'O'], h: ['H', 'H'], M: ['G', 'CH₃'], O2: ['O', 'O'], N: ['H', 'H'], M2: ['G', 'CH₃'], O3: ['O', 'O'], N3: ['H', 'H'], M3: ['G', 'CH₃'] };
  var off = { O3: [70, -70], N3: [115, -70], M3: [10, -70] };
  var far = Object.assign({ C: [160, 210], O1: [160, 110], h: [104, 178], M: [98, 252], O2: [350, 210], N: [350, 110], M2: [408, 252] }, off);
  var near = Object.assign({}, far, { O2: [290, 210], N: [290, 110], M2: [348, 252] });
  var hemi = Object.assign({}, near, { O2: [250, 210], N: [216, 110], M2: [318, 210] });
  var come = Object.assign({}, hemi, { O3: [62, 60], N3: [108, 60], M3: [62, 110] });
  var gone = Object.assign({}, hemi, { O1: [330, 70], N: [378, 70], N3: [330, 118], O3: [160, 110], M3: [160, 50] });
  var b0 = ['C-O1:2', 'C-h', 'C-M', 'O2-N', 'O2-M2', 'O3-N3', 'O3-M3'], b1 = ['C-O1', 'C-O2', 'O1-N', 'C-h', 'C-M', 'O2-M2', 'O3-N3', 'O3-M3'], b2 = ['C-O3', 'C-O2', 'O1-N', 'O1-N3', 'C-h', 'C-M', 'O2-M2', 'O3-M3'];
  var F = { p: far, b: b0 }, N = { p: near, b: b0 }, H = { p: hemi, b: b1 }, K = { p: come, b: b1 }, G = { p: gone, b: b2 };
  function delta(c, P, a) { alpha(c, a, function () { text(c, 'δ−', P.O1[0] - 34, P.O1[1] - 8, 18, { color: RED }); text(c, 'δ+', P.C[0] + 8, P.C[1] + 33, 18, { color: BLUE }); text(c, 'δ+', P.N[0] + 32, P.N[1] - 8, 18, { color: BLUE }); text(c, 'δ−', P.O2[0] - 4, P.O2[1] + 33, 18, { color: RED }); }); }
  return { name: 'Two molecules', steps: [
    { cap: 'An aldehyde (left) meets an alcohol (right). Opposite partial charges attract: O to H on top, and C to O on the bottom.', secs: 2, draw: function (c, f) { var P = mol(c, at, F, N, f); dots(c, P.O1, P.N, seg(f, 0.5, 1)); dots(c, P.C, P.O2, seg(f, 0.5, 1)); delta(c, P, seg(f, 0.2, 0.6)); } },
    { cap: 'Break 2, form 2. The blue X marks show the two bonds that break: one bond of C=O, and the O\u2060–\u2060H bond. The arrows show where the two new bonds form.', secs: 2.2, draw: function (c, f) { var P = mol(c, at, N, N, f); dots(c, P.O1, P.N, 1); dots(c, P.C, P.O2, 1); var a = mid(P.C, P.O1), b = mid(P.O2, P.N); cross(c, a[0], a[1], seg(f, 0, 0.2)); cross(c, b[0], b[1], seg(f, 0.1, 0.3)); arrow(c, a[0] + 16, a[1] - 2, a[0] + 62, a[1] - 4, 222, 126, ease(seg(f, 0.35, 0.9))); arrow(c, b[0] - 16, b[1] + 2, b[0] - 62, b[1] + 4, 228, 194, ease(seg(f, 0.35, 0.9))); } },
    { cap: 'This is a hemiacetal: one carbon holding an OH and an OR. Look for the goggle eyes, two oxygens on the same carbon. The C=O became an alcohol, and the alcohol became an ether.', secs: 2, draw: function (c, f) { var P = mol(c, at, N, H, f, { cut: [0, 0.35], join: [0.4, 0.9] }); alpha(c, seg(f, 0.85, 1), function () { eyes(c, P.O1[0], P.O1[1] - 19, [0, 1]); eyes(c, P.O2[0], P.O2[1] - 19, [-1, 0.2]); text(c, 'hemiacetal', 250, 296, 20, { color: BLUE }); }); } },
    { cap: 'With extra alcohol and acid (H⁺), it keeps going. A second alcohol comes in. The OH and an H leave together as water.', secs: 3.4, draw: function (c, f) { var g = seg(f, 0.4, 1), P = f < 0.4 ? mol(c, at, H, K, f / 0.4) : mol(c, at, K, G, g, { cut: [0, 0.25], join: [0.65, 1] }); text(c, 'H⁺', 440, 30, 20, { color: BLUE }); if (g > 0.7) alpha(c, seg(g, 0.7, 1), function () { text(c, 'H₂O leaves', 404, 150, 18, { color: BLUE }); }); } },
    { cap: 'Now it is a full acetal: the same carbon holds two OR groups. Every step can run backward, so water and acid can take it apart again.', secs: 0.8, draw: function (c, f) { var P = mol(c, at, G, G, f); eyes(c, P.O3[0], P.O3[1] - 19, [0, 1]); eyes(c, P.O2[0], P.O2[1] - 19, [-1, 0.2]); text(c, 'H₂O', 380, 118, 18, { color: BLUE }); text(c, 'acetal', 250, 296, 20, { color: BLUE }); } }
  ] };
})();

/* 4b. One molecule closes into a ring: the snake bites its own tail -------- */
var ring = (function () {
  var at = { C1: ['C', 'C'], C2: ['G', 'CH₂'], C3: ['G', 'CH₂'], C4: ['G', 'CH₂'], C5: ['G', 'CH₂'], O6: ['O', 'O'], O1: ['O', 'O'], h: ['H', 'H'], N: ['H', 'H'] };
  function curl(g) { // g 0 = straight chain, 1 = hexagon; every bond turns by the same angle
    var R = Math.PI / 180, L = lerp(69, 99, g), x = lerp(410, 310, g), y = lerp(180, 185, g) + 58 * Math.sin(Math.PI * g), h = lerp(180, 120, g), p = { C1: [x, y] }, P;
    ['C2', 'C3', 'C4', 'C5', 'O6'].forEach(function (k) { x += L * Math.cos(h * R); y += L * Math.sin(h * R); p[k] = [x, y]; h += 60 * g; });
    P = p.C1; p.O1 = [P[0] + 62 * g, P[1] - lerp(68, 57, g)]; p.h = [P[0] + lerp(42, 56, g), P[1] + lerp(42, 37, g)];
    var a = lerp(223, 334, g) * R; p.N = [p.O6[0] + 58 * Math.cos(a), p.O6[1] + 58 * Math.sin(a)]; return p;
  }
  var ch = curl(0), cur = curl(1), don = Object.assign({}, cur, { N: [424, 98] });
  var sk = ['C1-C2', 'C2-C3', 'C3-C4', 'C4-C5', 'C5-O6', 'C1-h'], A = { p: ch, b: sk.concat('C1-O1:2', 'O6-N') }, B = { p: cur, b: sk.concat('C1-O1:2', 'O6-N') }, D = { p: don, b: sk.concat('C1-O1', 'C1-O6', 'O1-N') };
  var ids = ['C1', 'C2', 'C3', 'C4', 'C5', 'O6'];
  function snake(c, a, closed) { return function (P) { alpha(c, a, function () {
    var q = ids.map(function (k) { return P[k]; }); c.beginPath(); c.moveTo(q[0][0], q[0][1]); for (var i = 1; i < 5; i++) { var m = mid(q[i], q[i + 1]); c.quadraticCurveTo(q[i][0], q[i][1], m[0], m[1]); } c.lineTo(q[5][0], q[5][1]); if (closed) c.lineTo(q[0][0], q[0][1]);
    c.lineWidth = 50; c.lineCap = 'round'; c.lineJoin = 'round'; c.strokeStyle = '#4f8f3a'; c.stroke(); c.lineWidth = 45; c.strokeStyle = '#cfe8bf'; c.stroke();
  }); }; }
  function nums(c, P, n) { ids.forEach(function (k, i) { if (n <= i) return; var cx = 211, cy = 185, chain = P.C1[0] > 380, x = P[k][0], y = P[k][1]; if (chain) y += 42; else { var l = Math.hypot(x - cx, y - cy); x -= (x - cx) / l * 38; y -= (y - cy) / l * 38; } c.beginPath(); c.arc(x, y, 12, 0, TAU); c.fillStyle = BLUE; c.fill(); text(c, String(i + 1), x, y + 1, 16, { color: '#fff', halo: 0 }); }); }
  function face(c, P) { eyes(c, P.C1[0] - 16, P.C1[1] - 21, [-0.7, -0.7]); }
  return { name: 'One molecule: the ring', steps: [
    { cap: 'Now the C=O and the OH are on the same chain. Count the ring first. Start at the C=O carbon and stop at the O of the OH: 1, 2, 3, 4, 5, 6.', secs: 2.6, draw: function (c, f) { var P = mol(c, at, A, A, f); nums(c, P, Math.floor(f * 6.99)); } },
    { cap: 'Think of a snake. The C=O is the head and the OH is the tail. The chain curls until the head and tail line up, δ− next to δ+.', secs: 3, draw: function (c, f) { var S = { p: curl(ease(f)), b: A.b }, P = mol(c, at, S, S, f, { under: snake(c, 1) }); face(c, P); if (f > 0.95) nums(c, P, 6); dots(c, P.O1, P.N, seg(f, 0.85, 1)); } },
    { cap: 'The snake bites its own tail! Same rule as before: break 2, form 2. One bond of C=O and the O\u2060–\u2060H bond break. A new C–O bond closes the ring, and H moves to the other O.', secs: 3.6, draw: function (c, f) {
      if (f < 0.55) { var g = f / 0.55, P = mol(c, at, B, B, g, { under: snake(c, 1) }), a = mid(P.C1, P.O1), b = mid(P.O6, P.N); dots(c, P.O1, P.N, 1); dots(c, P.C1, P.O6, 1); cross(c, a[0], a[1], seg(g, 0.1, 0.35)); face(c, P); cross(c, b[0], b[1], seg(g, 0.2, 0.45)); arrow(c, 331, 146, 316, 126, 334, 109, ease(seg(g, 0.45, 0.95))); arrow(c, 287, 99, 300, 116, 290, 131, ease(seg(g, 0.45, 0.95))); }
      else face(c, mol(c, at, B, D, (f - 0.55) / 0.45, { under: snake(c, 1, f > 0.85), cut: [0, 0.3], join: [0.5, 0.95] })); } },
    { cap: 'A cyclic hemiacetal. Carbon 1 has the goggle eyes: a ring O and an OH on the same carbon. Sugars do exactly this. In glucose, the OH on carbon 5 bites carbon 1, and the reaction can run backward.', secs: 0.9, draw: function (c, f) { var P = mol(c, at, D, D, f, { under: snake(c, 1 - f, 1) }); nums(c, P, 6); eyes(c, P.O6[0], P.O6[1] - 19, [0.8, 1]); eyes(c, P.O1[0], P.O1[1] - 19, [-0.8, 1]); alpha(c, ease(f), function () { text(c, 'cyclic hemiacetal', 390, 286, 19, { color: BLUE }); }); } }
  ] };
})();

/* 5 and 6. Sugars: one drawing that runs from the Fischer projection to the Haworth ring.
   State: rot 0 upright, 1 on its side; g 0 straight, 1 wrapped; r 0/1 the turn at C5; c 0 open, 1 closed; an 1 beta (OH up), 0 alpha (OH down).
   right[n] is 1 when the OH on carbon n is on the right in the Fischer projection. */
function sugarAt(s) {
  var a = s.rot * Math.PI / 2, ca = Math.cos(a), sa = Math.sin(a), P = {}, g = s.g, i;
  function turn(dx, dy) { return [dx * ca - dy * sa, dx * sa + dy * ca]; }
  function mixp(A, B, f) { return [lerp(A[0], B[0], f), lerp(A[1], B[1], f)]; }
  function add(A, d) { return [A[0] + d[0], A[1] + d[1]]; }
  // backbone: a line that turns by the same angle at each carbon, squashed a little to look tipped back
  var L = lerp(51, 110, g), h = Math.PI * lerp(1, 2 / 3, g), x = 0, y = 0, Q = [[0, 0]];
  for (i = 1; i < 6; i++) { x += L * Math.cos(h); y += L * Math.sin(h); Q.push([x, y]); h += Math.PI / 3 * g; }
  var sq = lerp(1, 0.8, g), dip = 26 * Math.sin(Math.PI * g);
  Q.forEach(function (q, i) { var d = turn(0, -127.5 + 51 * i), st = [235 + d[0], 190 + d[1]], hz = [lerp(362.5, 345, g) + q[0], 190 + q[1] * sq + dip]; P['C' + (i + 1)] = g > 0 ? hz : st; });
  var len = lerp(60, 46, g), U = turn(-len, 0), D = turn(len, 0);
  for (i = 2; i < 5; i++) { P['u' + i] = add(P['C' + i], U); P['d' + i] = add(P['C' + i], D); }
  // C5: CH2OH swings up, H goes down, OH swings into the ring
  var C5 = P.C5, slot = P.C6, r = s.r, up = add(C5, [0, -46]), dn = add(C5, [0, 46]);
  function swing(A, B, dx, dy) { var m = mixp(A, B, r), k = 4 * r * (1 - r); return [m[0] + dx * k, m[1] + dy * k]; }
  var u5 = add(C5, U), o5 = add(C5, D); P.C6 = swing(slot, up, 14, -22); P.u5 = swing(u5, dn, -40, 0); P.O5 = swing(o5, slot, 22, 22);
  // C1 with its O and H
  var C1 = P.C1, O0 = turn(42, -36), H0 = turn(-42, -36), oB = [0, -46], hB = [0, 46], open1 = [52, -40], openH = [50, 38], w = 4 * s.an * (1 - s.an);
  var Oop = mixp(O0, open1, r), Hop = mixp(H0, openH, r), Ocl = [46 * w, lerp(46, -46, s.an)], Hcl = [-20 * w, lerp(-46, 46, s.an)];
  P.O1 = add(C1, mixp(Oop, Ocl, s.c)); P.h1 = add(C1, mixp(Hop, Hcl, s.c));
  P.C6 = add(P.C6, [-16 * s.rot * (1 - g), 0]);
  var hd = mixp(mixp(turn(38, 0), [38, 12], g), [44, -14], r); P.H5 = mixp(add(P.O5, hd), add(P.O1, [38, 0]), s.c);
  return P;
}
function lerpS(a, b, f) { var o = {}; for (var k in b) o[k] = lerp(a[k], b[k], f); return o; }
function sugar(c, right, s, o) {
  o = o || {}; var P = sugarAt(s), i, f = seg(s.g, 0.4, 1);
  if (o.under) o.under(P);
  function b(A, B, w, col, a) { alpha(c, a === undefined ? 1 : a, function () { line(c, A[0], A[1], B[0], B[1], w, col); }); }
  function wedge(A, B, wa, wb) { var l = Math.hypot(B[0] - A[0], B[1] - A[1]), nx = -(B[1] - A[1]) / l / 2, ny = (B[0] - A[0]) / l / 2; c.beginPath(); c.moveTo(A[0] + nx * wa, A[1] + ny * wa); c.lineTo(B[0] + nx * wb, B[1] + ny * wb); c.lineTo(B[0] - nx * wb, B[1] - ny * wb); c.lineTo(A[0] - nx * wa, A[1] - ny * wa); c.closePath(); c.fillStyle = INK; c.fill(); }
  wedge(P.C1, P.C2, 4.5, 4.5 + 6 * f); wedge(P.C2, P.C3, 4.5 + 6 * f, 4.5 + 6 * f); wedge(P.C3, P.C4, 4.5 + 6 * f, 4.5); b(P.C4, P.C5, 4.5); b(P.C5, P.C6, 4);
  for (i = 2; i < 5; i++) { b(P['C' + i], P['u' + i], 4); b(P['C' + i], P['d' + i], 4); }
  b(P.C5, P.u5, 4); b(P.C5, P.O5, 4.5); b(P.C1, P.h1, 4); bond(c, P.C1, P.O1, 1, 1 - s.c);
  b(P.O5, P.H5, 4, INK, 1 - s.c * 2); b(P.O1, P.H5, 4, INK, s.c * 2 - 1); b(P.C1, P.O5, 5, o.fresh ? BLUE : INK, s.c * 2 - 1);
  if (o.mid) o.mid(P);
  function sm(k, lab, q) { var K = KIND[k], R = k === 'H' ? 14 : 18; c.beginPath(); c.arc(q[0], q[1], R, 0, TAU); c.fillStyle = K[0]; c.fill(); c.lineWidth = 1.6; c.strokeStyle = INK; c.stroke(); text(c, lab, q[0], q[1] + 1, 16.5, { color: K[1], halo: 0 }); }
  for (i = 2; i < 5; i++) { sm(right[i] ? 'H' : 'OH', right[i] ? 'H' : 'OH', P['u' + i]); sm(right[i] ? 'OH' : 'H', right[i] ? 'OH' : 'H', P['d' + i]); }
  sm('H', 'H', P.u5); sm('H', 'H', P.h1); sm('H', 'H', P.H5); sm('O', 'O', P.O5); sm('O', 'O', P.O1); atom(c, 'G', 'CH₂OH', P.C6[0], P.C6[1]);
  for (i = 1; i < 6; i++) { var q = P['C' + i]; c.beginPath(); c.arc(q[0], q[1], 11.5, 0, TAU); c.fillStyle = (o.star || []).indexOf(i) > -1 ? '#f2b705' : '#e1edf9'; c.fill(); c.lineWidth = 2; c.strokeStyle = BLUE; c.stroke(); text(c, String(i), q[0], q[1] + 1, 15, { halo: 0, color: '#123f73' }); }
  if (s.rot < 0.5) text(c, '6', P.C6[0], P.C6[1] + 26, 15, { color: '#123f73' });
  return P;
}
var GLC = { 2: 1, 3: 0, 4: 1 }, GAL = { 2: 1, 3: 0, 4: 0 };
var UP = { rot: 0, g: 0, r: 0, c: 0, an: 1 }, SIDE = { rot: 1, g: 0, r: 0, c: 0, an: 1 }, WRAP = { rot: 1, g: 1, r: 0, c: 0, an: 1 }, READY = { rot: 1, g: 1, r: 1, c: 0, an: 1 }, BETA = { rot: 1, g: 1, r: 1, c: 1, an: 1 }, READYA = { rot: 1, g: 1, r: 1, c: 0, an: 0 }, ALPHA = { rot: 1, g: 1, r: 1, c: 1, an: 0 };
function route(list, f) { var n = list.length - 1, i = Math.min(n - 1, Math.floor(f * n)); return lerpS(list[i], list[i + 1], ease(f * n - i)); }

// Mutarotation: one glucose keeps opening and closing while the bar goes from pure alpha to the mixture (36% alpha, 64% beta, under 0.02% open)
var FLIPS = [ALPHA, READYA, READY, BETA, READY, READYA, ALPHA, READYA, READY, BETA];
function mixture(c, f) {
  var s = route(FLIPS, f), open = s.c < 0.5, al = !open && s.an < 0.5, a = lerp(1, 0.36, ease(seg(f, 0.05, 0.9))), x = 20, w = 440, y = 334, h = 28, m = x + w * a;
  sugar(c, GLC, s, { star: [1] });
  text(c, open ? 'open chain: less than 0.02%' : al ? 'α: OH down' : 'β: OH up', 240, 20, 19, { color: BLUE });
  c.fillStyle = '#f6d98a'; c.fillRect(x, y, m - x, h); c.fillStyle = '#bcd9f3'; c.fillRect(m, y, x + w - m, h);
  c.lineWidth = 2; c.strokeStyle = INK; c.strokeRect(x, y, w, h); line(c, m, y, m, y + h, 2);
  text(c, 'α ' + Math.round(a * 100) + '%', (x + m) / 2, y + h / 2 + 1, 18, { halo: 0, color: INK });
  if (a < 0.8) text(c, 'β ' + (100 - Math.round(a * 100)) + '%', (m + x + w) / 2, y + h / 2 + 1, 18, { halo: 0, color: INK });
}
var MIX = { cap: 'This is mutarotation. Each time the ring closes, the new OH can land down (α) or up (β). In water, glucose settles at about 36% α and 64% β. Less than 0.02% is open chain at any moment.', secs: 11, draw: mixture };

var bite = (function () {
  function body(c, a, closed) { return function (P) { alpha(c, a, function () {
    var q = ['C1', 'C2', 'C3', 'C4', 'C5', 'O5'].map(function (k) { return P[k]; });
    c.beginPath(); c.moveTo(q[0][0], q[0][1]); for (var i = 1; i < 5; i++) { var m = mid(q[i], q[i + 1]); c.quadraticCurveTo(q[i][0], q[i][1], m[0], m[1]); } c.lineTo(q[5][0], q[5][1]); if (closed) c.lineTo(q[0][0], q[0][1]);
    c.lineCap = 'round'; c.lineJoin = 'round'; c.lineWidth = 47; c.strokeStyle = '#4f8f3a'; c.stroke(); c.lineWidth = 42; c.strokeStyle = '#cfe8bf'; c.stroke();
  }); }; }
  function face(c, P) { eyes(c, P.C1[0], P.C1[1] - 18, [0, 0.6]); }
  return { name: 'D-Glucose', steps: [
    { cap: 'Meet D-glucose as a snake. The aldehyde, carbon 1, is the head. It has the C=O that will do the biting.', secs: 0.8, draw: function (c, f) { var P = sugar(c, GLC, UP, { star: [1] }); face(c, P); alpha(c, ease(f), function () { text(c, 'head', 318, 66, 20, { color: '#33691e' }); }); } },
    { cap: 'Now find the tail. The tail is the OH on the last chiral carbon. Which OH is it?', secs: 0.4, draw: function (c, f) { var P = sugar(c, GLC, UP); face(c, P); },
      ask: { a: ['OH on carbon 5', 'OH on carbon 6'], ok: 0, right: 'Yes! Carbon 5 is the last chiral carbon. It holds four different groups, and biting its O makes a six-membered ring.', wrong: 'Not this one. Carbon 6 holds two H atoms, so it is not chiral. The last chiral carbon is carbon 5, one step up.' } },
    { cap: 'The snake tips onto its side and curls around, until the head and the tail line up. The CH₂OH swings up, out of the way.', secs: 4.6, draw: function (c, f) { var P = sugar(c, GLC, route([UP, SIDE, WRAP, READY], f), { under: body(c, seg(f, 0, 0.08)) }); face(c, P); alpha(c, seg(f, 0.94, 1), function () { text(c, 'tail', 296, 62, 20, { color: '#33691e' }); }); } },
    { cap: 'The snake bites its own tail! Break 2: one bond of C=O, and the O\u2060–\u2060H bond on carbon 5. Form 2: that O joins carbon 1, and the H moves to the old C=O oxygen.', secs: 3.8, draw: function (c, f) {
      if (f < 0.5) { var g = f / 0.5; sugar(c, GLC, READY, { under: body(c, 1), mid: function (P) { dots(c, P.C1, P.O5, 1); dots(c, P.O1, P.H5, 1); } }); var P = sugarAt(READY); face(c, P); var a = mid(P.C1, P.O1), b = mid(P.O5, P.H5); cross(c, a[0], a[1], seg(g, 0.1, 0.4)); cross(c, b[0], b[1], seg(g, 0.3, 0.6)); }
      else { var s = lerpS(READY, BETA, ease((f - 0.5) / 0.45)), P2 = sugar(c, GLC, s, { under: body(c, 1, f > 0.9), fresh: 1 }); alpha(c, 1 - seg(f, 0.7, 0.8), function () { face(c, P2); }); } } },
    { cap: 'The ring is a cyclic hemiacetal. Carbon 1 now has two oxygens, like goggle eyes, and it is a new chiral carbon: the anomeric carbon. In water, more than 99% of glucose is curled up in a ring.', secs: 0.9, draw: function (c, f) { var P = sugar(c, GLC, BETA, { under: body(c, 1 - f, 1), star: [1] }); eyes(c, P.O5[0], P.O5[1] - 18, [0.8, 1]); eyes(c, P.O1[0], P.O1[1] - 18, [-0.4, 1]); alpha(c, seg(f, 0, 0.35), function () { text(c, 'anomeric', 420, 196, 17, { color: BLUE }); text(c, 'carbon', 420, 216, 17, { color: BLUE }); }); } },
    MIX
  ] };
})();

var toHaworth = { name: 'Fischer to Haworth', steps: [
  { cap: 'Start with the Fischer projection of D-glucose. Carbon 1, the aldehyde, is at the top. On which side is each OH? Carbon 2 right, carbon 3 left, carbon 4 right, carbon 5 right.', secs: 0.4, draw: function (c, f) { sugar(c, GLC, UP); } },
  { cap: 'Predict first. We are about to tip the drawing onto its side, so that carbon 1 is on the right. Which way will the groups on the right side point?', secs: 0.4, draw: function (c, f) { sugar(c, GLC, UP); arrow(c, 330, 70, 420, 90, 420, 190, f); },
    ask: { a: ['Up', 'Down'], ok: 1, right: 'Yes! Right turns into down, and left turns into up.', wrong: 'Watch the turn. When the top swings to the right, the right side swings to the bottom. Right turns into down, and left turns into up.' } },
  { cap: 'Rotate. The C=O end goes to the right. Everything that was on the right is now down, and everything that was on the left is now up.', secs: 2.4, draw: function (c, f) { sugar(c, GLC, route([UP, SIDE], f)); alpha(c, seg(f, 0.85, 1), function () { text(c, 'left is now up', 235, 68, 19, { color: BLUE }); text(c, 'right is now down', 260, 330, 19, { color: BLUE }); }); } },
  { cap: 'Twist. The chain wraps around into a hexagon. Carbon 1 is the right-most point, and carbons 2 and 3 come to the front (the thick line).', secs: 2.6, draw: function (c, f) { sugar(c, GLC, route([SIDE, WRAP], f)); } },
  { cap: 'Turn carbon 5, so its O can reach carbon 1. The CH₂OH ends up pointing up. That is true for every D sugar.', secs: 2.4, draw: function (c, f) { sugar(c, GLC, route([WRAP, READY], f), { star: [5] }); } },
  { cap: 'Close. The O on carbon 5 bonds to carbon 1. Here the new OH points up, on the same side as the CH₂OH. This is β-D-glucose.', secs: 2.2, draw: function (c, f) { sugar(c, GLC, route([READY, BETA], f), { star: [1], fresh: 1 }); alpha(c, seg(f, 0.85, 1), function () { text(c, 'β-D-glucose: OH up', 235, 346, 19, { color: BLUE }); }); } },
  { cap: 'The ring can open, turn, and close the other way. Now the new OH points down, opposite the CH₂OH. This is α-D-glucose. Only carbon 1 changed.', secs: 4, draw: function (c, f) { sugar(c, GLC, route([BETA, READY, READYA, ALPHA], f), { star: [1] }); alpha(c, seg(f, 0.92, 1), function () { text(c, 'α-D-glucose: OH down', 235, 346, 19, { color: BLUE }); }); } },
  { cap: 'Predict first. You dissolve pure α-D-glucose in water and wait a few hours. What is in the beaker?', secs: 0.4, draw: function (c, f) { sugar(c, GLC, ALPHA, { star: [1] }); },
    ask: { a: ['Still all α', 'A mixture of α and β'], ok: 1, right: 'Yes! The rings keep opening and closing, and each one can close as α or as β.', wrong: 'Not for long. The ring can open in water, and when it closes again, the new OH can land up. Some α turns into β.' } },
  MIX
] };
var toFischer = { name: 'Haworth to Fischer', steps: [
  { cap: 'Now go backward with β-D-galactose. Find carbon 1 first. It is the ring carbon with two oxygens, at the right-most point.', secs: 0.4, draw: function (c, f) { var P = sugar(c, GAL, BETA, { star: [1] }); eyes(c, P.O5[0], P.O5[1] - 18, [0.8, 1]); eyes(c, P.O1[0], P.O1[1] - 18, [-0.4, 1]); } },
  { cap: 'Predict first. Look at carbon 4, on the left. Its OH points up in the ring. Which side will it be on in the Fischer projection?', secs: 0.4, draw: function (c, f) { sugar(c, GAL, BETA, { star: [4] }); },
    ask: { a: ['Left', 'Right'], ok: 0, right: 'Yes! Going back, up turns into left, and down turns into right.', wrong: 'Not this time. Up in the ring goes back to the left, and down goes back to the right.' } },
  { cap: 'Open the ring. The bond between carbon 1 and the ring O breaks, and carbon 1 turns back into an aldehyde, C=O.', secs: 2.2, draw: function (c, f) { sugar(c, GAL, route([BETA, READY], f), { star: [1] }); } },
  { cap: 'Turn carbon 5 back, then straighten the chain. Up is still up, and down is still down.', secs: 4, draw: function (c, f) { sugar(c, GAL, route([READY, WRAP, SIDE], f)); } },
  { cap: 'Rotate counterclockwise, so carbon 1 is at the top. Up is now left, and down is now right.', secs: 2.4, draw: function (c, f) { sugar(c, GAL, route([SIDE, UP], f)); } },
  { cap: 'Check it. The CH₂OH was up in the ring, so this is a D sugar, and the OH on carbon 5 is on the right. Carbon 4 has its OH on the left, so this is D-galactose.', secs: 0.8, draw: function (c, f) { sugar(c, GAL, UP, { star: [4, 5] }); alpha(c, ease(f), function () { text(c, 'D-galactose', 400, 190, 20, { color: BLUE }); }); } }
] };

/* 6. Hydrolysis: water scissors. The water molecule is the scissors: O is the pivot, the two H atoms are the handles.
   Condensation runs the same states the other way, without the blades. ------ */
KIND.N = ['#1f4fa8', '#fff', 19]; KIND.OX = [RED, '#fff', 25]; KIND.HX = ['#fff', INK, 25];
function blades(c, P, open, a) { // P: the water atoms; two crossed blades below the pivot O, a finger loop around each H
  var x = P.W[0], y = P.W[1];
  alpha(c, a, function () {
    [[-1, 'Ha', '#a9c4de'], [1, 'Hb', '#d5e4f2']].forEach(function (q) {
      var H = P[q[1]]; line(c, x, y, H[0], H[1], 15, BLUE); c.beginPath(); c.arc(H[0], H[1], 25, 0, TAU); c.fillStyle = '#fff'; c.fill(); c.lineWidth = 7; c.strokeStyle = BLUE; c.stroke();
      c.save(); c.translate(x, y); c.rotate(q[0] * open); c.beginPath(); c.moveTo(-q[0] * 11, 0); c.lineTo(q[0] * 9, 4); c.quadraticCurveTo(q[0] * 11, 60, -q[0] * 3, 104); c.closePath(); c.fillStyle = q[2]; c.fill(); c.lineJoin = 'round'; c.lineWidth = 2.5; c.strokeStyle = BLUE; c.stroke(); c.restore();
    });
  });
}
function glow(c, P, ids, a) { alpha(c, a, function () { ids.forEach(function (k) { c.beginPath(); c.arc(P[k][0], P[k][1], 30, 0, TAU); c.fillStyle = '#a5d4f7'; c.fill(); }); }); }
function openEnds(c, P, sugar, a) { // a dashed stub where the bond used to be
  alpha(c, a, function () { c.save(); c.setLineDash([9, 6]); c.lineWidth = 5; c.lineCap = 'butt'; c.strokeStyle = RED; [[P.C, 1, sugar ? 46 : 20], [P.L, -1, 20]].forEach(function (q) { c.beginPath(); c.moveTo(q[0][0] + q[1] * q[2], q[0][1]); c.lineTo(q[0][0] + q[1] * (q[2] + 33), q[0][1]); c.stroke(); }); c.restore(); });
}
function flash(c, x, y, f) { alpha(c, f <= 0 || f >= 1 ? 0 : 1 - f * f, function () { for (var i = 0; i < 8; i++) { var a = (i + 0.5) * TAU / 8, q = 16 + 20 * f; line(c, x + q * Math.cos(a), y + q * Math.sin(a), x + (q + 13) * Math.cos(a), y + (q + 13) * Math.sin(a), 5, '#e08a00'); } }); }
function linkSet(x) { // every position used by hydrolysis and condensation
  var sugar = !!x.sugar, at = { C: sugar ? ['S', 'glucose'] : ['C', 'C'], L: [x.link, x.link], M2: sugar ? ['S', 'glucose'] : ['G', 'CH₃'], W: ['O', 'O'], Ha: ['H', 'H'], Hb: ['H', 'H'] };
  if (!sugar) { at.M = ['G', 'CH₃']; at.O1 = ['O', 'O']; } if (x.link === 'N') at.Nh = ['H', 'H'];
  function P(l, r, W, Ha, Hb) { var p = { C: [l, 205], L: [r, 205], M2: [r + (sugar ? 94 : 84), 205], W: W, Ha: Ha, Hb: Hb }; if (!sugar) { p.M = [l - 84, 205]; p.O1 = [l, 290]; } if (at.Nh) p.Nh = [r, 266]; return p; }
  var b = ['L-M2', 'W-Ha'].concat(sugar ? [] : ['M-C', 'C-O1:2'], at.Nh ? ['L-Nh'] : []), whole = b.concat('C-L', 'W-Hb'), cutb = b.concat('W-Hb'), capped = b.concat('C-W', 'L-Hb'), l = sugar ? 140 : 170;
  return { at: at,
    far: { p: P(l, 265, [405, 92], [364, 38], [446, 38]), b: whole }, over: { p: P(l, 265, [217, 108], [176, 54], [258, 54]), b: whole }, snip: { p: P(l, 265, [217, 108], [189, 48], [245, 48]), b: whole },
    split: { p: P(l - 35, 310, [217, 108], [189, 48], [245, 48]), b: cutb }, done: { p: P(sugar ? 62 : 125, sugar ? 325 : 345, sugar ? [160, 205] : [200, 205], sugar ? [160, 146] : [200, 146], sugar ? [265, 205] : [284, 205]), b: capped } };
}
function ends(c, x, f, back) { alpha(c, ease(f), function () { text(c, x.left, x.sugar ? 90 : 118, 92, 18, { color: BLUE }); text(c, x.right, 365, 92, 18, { color: BLUE }); }); }
function cutVariant(x) {
  var S = linkSet(x), OP = 0.4;
  return { name: x.name, steps: [
    { cap: x.meet + ' Here comes water, and it works like a pair of scissors. Hydro means water, and lysis means to split.', secs: 1.8, draw: function (c, f) { var P = place(S.far, S.over, ease(f)); blades(c, P, OP, 1); mol(c, S.at, S.far, S.over, f); text(c, x.what, 235, 324, 18, { color: BLUE }); } },
    { cap: 'Predict first. Which bond do the water scissors cut?', secs: 1, draw: function (c, f) { blades(c, S.over.p, OP + 0.07 * Math.sin(f * TAU * 2), 1); mol(c, S.at, S.over, S.over, f); },
      ask: { a: x.a, ok: 0, right: x.yes, wrong: x.no } },
    { cap: 'Snip! ' + x.snip + ' Now there are two pieces, each with an open end.', secs: 2.6, draw: function (c, f) {
      var g = seg(f, 0, 0.32), h = seg(f, 0.42, 1), y = Math.max(0, Math.sin(seg(f, 0, 0.3) * Math.PI)) * 0.1; blades(c, place(S.over, S.snip, ease(g)), lerp(OP, 0.03, ease(g)) + y, 1);
      if (f < 0.42) mol(c, S.at, S.over, S.snip, g); else openEnds(c, mol(c, S.at, S.snip, S.split, h, { cut: [0, 0.1] }), x.sugar, seg(h, 0.7, 1));
      flash(c, 217, 205, seg(f, 0.3, 0.6)); alpha(c, seg(f, 0.3, 0.36), function () { text(c, 'Snip!', 330, 120, 26, { color: '#a85b00' }); }); } },
    { cap: 'Now add the water. It splits into OH and H, and one piece caps each open end. ' + x.cap, secs: 2.8, draw: function (c, f) { blades(c, S.split.p, 0.03, 1 - seg(f, 0, 0.18)); openEnds(c, S.split.p, x.sugar, 1 - seg(f, 0, 0.15)); mol(c, S.at, S.split, S.done, f, { move: [0.18, 0.88], cut: [0.12, 0.3], join: [0.72, 1], under: function (P) { glow(c, P, ['W', 'Ha', 'Hb'], seg(f, 0.05, 0.2)); } }); } },
    { cap: 'One bond cut, one water used. The blue glow shows where the water went. ' + x.end, secs: 0.8, draw: function (c, f) { mol(c, S.at, S.done, S.done, f, { under: function (P) { glow(c, P, ['W', 'Ha', 'Hb'], 1); } }); alpha(c, ease(f), function () { text(c, x.eq, 240, 34, 20); }); ends(c, x, f); } }
  ] };
}
/* 7. Condensation: two molecules join and water leaves ----------------------- */
function joinVariant(x) {
  var S = linkSet(x), away = { p: Object.assign({}, S.over.p, { W: [400, 92], Ha: [363, 48], Hb: [437, 48] }), b: S.over.b };
  function wet(c, a) { return function (P) { glow(c, P, ['W', 'Ha', 'Hb'], a); }; }
  return { name: x.name, steps: [
    { cap: x.meet + ' Condensation joins them into one bigger molecule.', secs: 0.8, draw: function (c, f) { mol(c, S.at, S.done, S.done, f); ends(c, x, 1); } },
    { cap: 'Predict first. To make room for a new bond, something small has to leave. What is it?', secs: 0.8, draw: function (c, f) { mol(c, S.at, S.done, S.done, f); ends(c, x, 1); },
      ask: { a: ['Water, H₂O', 'Oxygen, O₂'], ok: 0, right: 'Yes! OH leaves from one molecule and H leaves from the other. OH and H together make water.', wrong: 'Not this time. Look at the two ends that face each other: OH on one and H on the other. Together they make water, H₂O.' } },
    { cap: 'Remove the water. ' + x.lose + ' Watch the blue glow: OH and H leave together as H₂O.', secs: 3, draw: function (c, f) { var P = mol(c, S.at, S.done, S.split, f, { move: [0.3, 0.92], cut: [0.2, 0.38], join: [0.72, 0.95], under: wet(c, seg(f, 0, 0.15)) }); openEnds(c, P, x.sugar, seg(f, 0.88, 1)); } },
    { cap: 'Two open ends are left, and they join. The new bond is ' + x.bond + '.', secs: 2.2, draw: function (c, f) { openEnds(c, S.split.p, x.sugar, 1 - seg(f, 0, 0.12)); mol(c, S.at, S.split, away, f, { move: [0.08, 0.85], join: [0.7, 1], under: wet(c, 1) }); flash(c, 217, 205, seg(f, 0.78, 1)); } },
    { cap: 'One bond made, one water removed. ' + x.end + ' Hydrolysis is this same reaction run backward.', secs: 0.8, draw: function (c, f) { mol(c, S.at, away, away, f, { under: wet(c, 1) }); alpha(c, ease(f), function () { text(c, x.what, 158, 92, 18, { color: BLUE }); text(c, 'H₂O', 400, 136, 18, { color: BLUE }); text(c, x.eq, 240, 328, 19); }); } }
  ] };
}
/* 8 and 9. Oxidation [O] and reduction [H], counted at the carbon that holds the oxygen ---- */
var spot = { C: [200, 195], M: [112, 195], O: [200, 105], Ho: [256, 78], R: [286, 195], D: [200, 280] };
function count(c, n, x) { // C–O bond meter: three slots, n of them filled
  text(c, 'C–O bonds: ' + n, 392, 268, 18, { color: x || INK });
  for (var i = 0; i < 3; i++) { c.beginPath(); c.rect(338 + i * 38, 284, 32, 18); c.fillStyle = i < n ? RED : '#fff'; c.fill(); c.lineWidth = 2; c.strokeStyle = INK; c.stroke(); }
}
function face(c, P, id, look, mood) { eyes(c, P[id][0], P[id][1] - 23, look, mood); }
function relabel(at, o) { return Object.assign({}, at, o); }
function oxVariant(x) { // x.kind 1, 2 or 3 (primary, secondary, tertiary)
  var k = x.kind, at = { C: ['C', 'C'], M: ['G', 'CH₃'], O: ['O', 'O'], Ho: ['H', 'H'], R: k === 3 ? ['G', 'CH₃'] : ['H', 'H'], D: k === 1 ? ['H', 'H'] : ['G', 'CH₃'], A: ['OX', '[O]'] };
  var hot = Object.assign({}, spot, { A: [400, 92] }), near = Object.assign({}, hot, { A: [322, 122] }), b0 = ['C-M', 'C-O', 'O-Ho', 'C-R', 'C-D'];
  var S0 = { p: hot, b: b0 }, S1 = { p: near, b: b0 }, plain = relabel(at, { A: ['O', 'O'] }), S = [];
  S.push({ cap: x.meet + ' [O] stands for any oxidizing agent.', secs: 0.8, draw: function (c, f) { face(c, mol(c, at, S0, S0, f), 'A', [-1, 0.6]); count(c, 1); text(c, x.start, 170, 28, 20, { color: BLUE }); } });
  if (k === 3) {
    S.push({ cap: 'Predict first. [O] needs an H on the carbon that holds the OH. Can it react here?', secs: 0.8, draw: function (c, f) { face(c, mol(c, at, S0, S0, f), 'A', [-1, 0.6 * Math.sin(f * TAU)]); count(c, 1); }, ask: { a: ['Yes', 'No'], ok: 1, right: 'Right! That carbon holds three carbon groups and no H.', wrong: 'Look again. The carbon with the OH holds three CH₃ groups. It has no H to give up.' } });
    S.push({ cap: '[O] comes in, finds no H on that carbon, and leaves again. No reaction. A tertiary alcohol is not oxidized this way.', secs: 2.6, draw: function (c, f) { var g = f < 0.5 ? ease(f * 2) : 1 - ease(f * 2 - 1); face(c, mol(c, at, { p: place(S0, S1, g), b: b0 }, { p: place(S0, S1, g), b: b0 }, 1), 'A', f < 0.6 ? [-1, 0.8] : [1, -0.3], f < 0.6 ? 0 : 'fear'); count(c, 1); alpha(c, seg(f, 0.3, 0.5), function () { text(c, 'no H on this C', 92, 240, 18, { color: '#a85b00' }); }); alpha(c, seg(f, 0.7, 1), function () { text(c, 'no reaction', 170, 28, 20, { color: BLUE }); }); } });
    return { name: x.name, steps: S };
  }
  var p2 = Object.assign({}, spot, { A: [400, 92], Ho: [362, 50], R: [438, 50] }), b2 = ['C-M', 'C-O:2', 'C-D', 'A-Ho', 'A-R'], S2 = { p: p2, b: b2 };
  S.push({ cap: 'Lose H. [O] takes the two glowing H atoms: the one on the O, and one on the carbon that holds the OH. They leave as water.', secs: 3, draw: function (c, f) { var w = function (a) { return function (P) { glow(c, P, ['Ho', 'R'], a); }; }, P = f < 0.35 ? mol(c, at, S0, S1, f / 0.35, { under: w(seg(f, 0, 0.15)) }) : mol(c, plain, S1, S2, seg(f, 0.35, 1), { move: [0.1, 0.9], cut: [0, 0.3], join: [0.6, 0.95], under: w(1) }); if (f < 0.35) face(c, P, 'A', [-1, 0.5]); count(c, f < 0.9 ? 1 : 2, f < 0.9 ? 0 : BLUE); alpha(c, seg(f, 0.85, 1), function () { text(c, 'H₂O', 400, 130, 18, { color: BLUE }); }); } });
  var at3 = relabel(plain, { B: ['OX', '[O]'] }), q = Object.assign({}, spot, { B: [400, 180] }); delete q.Ho; delete q.R; var a3 = { C: at.C, M: at.M, O: at.O, D: at.D, B: at3.B };
  var T0 = { p: q, b: ['C-M', 'C-O:2', 'C-D'] };
  S.push({ cap: x.mid + ' The carbon now has two bonds to O instead of one. Predict: can [O] do it again?', secs: 0.8, draw: function (c, f) { var P = mol(c, a3, T0, T0, f, { fade: { B: f } }); alpha(c, f, function () { face(c, P, 'B', [-1, 0.2]); }); count(c, 2, BLUE); text(c, x.midName, 170, 28, 20, { color: BLUE }); }, ask: k === 1 ? { a: ['Yes', 'No'], ok: 0, right: 'Yes! That carbon still has an H, so there is one more step.', wrong: 'Look at the C=O carbon again. It still has an H, so [O] can work once more.' } : { a: ['Yes', 'No'], ok: 1, right: 'Right! The C=O carbon has no H left, so a ketone stops here.', wrong: 'Look at the C=O carbon again. It holds two carbon groups and no H, so [O] has nothing to take.' } });
  if (k === 1) {
    var T1 = { p: Object.assign({}, q, { B: [272, 245], D: [200, 280] }), b: T0.b }, T2 = { p: Object.assign({}, q, { B: [272, 245], D: [330, 220] }), b: ['C-M', 'C-O:2', 'C-B', 'B-D'] }, a4 = relabel(a3, { B: ['O', 'O'] });
    S.push({ cap: 'Add O. This time an O goes in between the carbon and its H. The H becomes part of a new OH.', secs: 3, draw: function (c, f) { if (f < 0.35) face(c, mol(c, a3, T0, T1, f / 0.35), 'B', [-1, 0.2]); else mol(c, a4, T1, T2, seg(f, 0.35, 1), { cut: [0, 0.3], join: [0.55, 0.95], under: function (P) { glow(c, P, ['B'], seg(f, 0.35, 0.5)); } }); count(c, f < 0.9 ? 2 : 3, BLUE); } });
    S.push({ cap: 'Acetic acid, a carboxylic acid. The C–O bonds went 1, 2, 3. That is oxidation: gain O, or lose H. No H is left on that carbon, so it stops here.', secs: 0.8, draw: function (c, f) { mol(c, a4, T2, T2, f, { under: function (P) { glow(c, P, ['B'], 1); } }); count(c, 3, BLUE); text(c, x.path, 240, 28, 19, { color: BLUE }); } });
  } else S.push({ cap: 'Secondary alcohol to ketone, one step, and done. That is oxidation: gain O, or lose H. Here the alcohol lost two H atoms.', secs: 0.8, draw: function (c, f) { mol(c, a3, T0, T0, f, { fade: { B: 1 - f } }); alpha(c, f, function () { text(c, 'no H on this C', 92, 240, 18, { color: '#a85b00' }); }); count(c, 2, BLUE); text(c, x.path, 240, 28, 19, { color: BLUE }); } });
  return { name: x.name, steps: S };
}
function redVariant(x) {
  var at = { C: ['C', 'C'], M: ['G', 'CH₃'], O: ['O', 'O'], D: x.ketone ? ['G', 'CH₃'] : ['H', 'H'], X: ['HX', '[H]'], Y: ['HX', '[H]'] }, pl = relabel(at, { X: ['H', 'H'], Y: ['H', 'H'] });
  var S0 = { p: { C: spot.C, M: spot.M, O: spot.O, D: spot.D, X: [356, 92], Y: [424, 92] }, b: ['C-M', 'C-O:2', 'C-D'] }, S1 = { p: Object.assign({}, S0.p, { X: spot.Ho, Y: spot.R }), b: ['C-M', 'C-O', 'C-D', 'O-X', 'C-Y'] };
  return { name: x.name, steps: [
    { cap: x.meet + ' Reduction is oxidation run backward. [H] stands for any reducing agent.', secs: 0.8, draw: function (c, f) { var P = mol(c, at, S0, S0, f); face(c, P, 'X', [-1, 0.6]); face(c, P, 'Y', [-1, 0.6]); count(c, 2); text(c, x.start, 170, 28, 20, { color: BLUE }); } },
    { cap: 'Predict first. One bond of C=O is about to open. Where do the two H atoms go?', secs: 0.8, draw: function (c, f) { var P = mol(c, at, S0, S0, f), k = Math.sin(f * TAU); face(c, P, 'X', [k, 0.6]); face(c, P, 'Y', [-k, 0.6]); count(c, 2); }, ask: { a: ['One on C, one on O', 'Both on C'], ok: 0, right: 'Yes! When one bond of C=O opens, C and O each have room for one new bond.', wrong: 'Not this time. C has room for only one more bond after C=O opens. The other H goes on the O.' } },
    { cap: 'Gain H. One H joins the carbon and one H joins the oxygen. The blue glow marks the new H atoms. C=O becomes C–OH.', secs: 2.6, draw: function (c, f) { var P = mol(c, f < 0.5 ? at : pl, S0, S1, f, { cut: [0.35, 0.6], join: [0.65, 0.95], under: function (P) { glow(c, P, ['X', 'Y'], seg(f, 0.5, 0.65)); } }); if (f < 0.5) { face(c, P, 'X', [-1, 0.6]); face(c, P, 'Y', [-1, 0.6]); } count(c, f < 0.55 ? 2 : 1, f < 0.55 ? 0 : BLUE); } },
    { cap: x.end + ' The C–O bonds went from 2 to 1. That is reduction: gain H, or lose O.', secs: 0.8, draw: function (c, f) { mol(c, pl, S1, S1, f, { under: function (P) { glow(c, P, ['X', 'Y'], 1); } }); count(c, 1, BLUE); text(c, x.path, 240, 28, 19, { color: BLUE }); } }
  ] };
}
var loseO = (function () { // an acid loses an O: the last oxidation step, backward
  var at = { C: ['C', 'C'], M: ['G', 'CH₃'], O: ['O', 'O'], B: ['O', 'O'], D: ['H', 'H'], X: ['HX', '[H]'], Y: ['HX', '[H]'] }, pl = relabel(at, { X: ['H', 'H'], Y: ['H', 'H'] });
  var S0 = { p: { C: spot.C, M: spot.M, O: spot.O, B: [272, 245], D: [330, 220], X: [424, 92], Y: [356, 92] }, b: ['C-M', 'C-O:2', 'C-B', 'B-D'] };
  var S1 = { p: { C: spot.C, M: spot.M, O: spot.O, B: [400, 165], D: [440, 123], X: [360, 123], Y: spot.D }, b: ['C-M', 'C-O:2', 'B-D', 'B-X', 'C-Y'] };
  return { name: 'Remove an O', steps: [
    { cap: 'Meet acetic acid, a carboxylic acid. Its C=O carbon has three bonds to O.', secs: 0.8, draw: function (c, f) { var P = mol(c, at, S0, S0, f); face(c, P, 'X', [-1, 0.6]); face(c, P, 'Y', [-1, 0.6]); count(c, 3); text(c, 'acetic acid', 170, 28, 20, { color: BLUE }); } },
    { cap: 'Lose O. One [H] helps the OH, with the glowing O, leave as water. The other [H] takes its place on the carbon.', secs: 3, draw: function (c, f) { var g = function (P) { glow(c, P, ['B'], seg(f, 0, 0.15)); }, P = mol(c, f < 0.3 ? at : pl, S0, S1, f, { cut: [0.1, 0.35], join: [0.65, 0.95], under: g }); if (f < 0.3) { face(c, P, 'X', [-1, 0.6]); face(c, P, 'Y', [-1, 0.6]); } count(c, f < 0.33 ? 3 : 2, f < 0.33 ? 0 : BLUE); alpha(c, seg(f, 0.85, 1), function () { text(c, 'H₂O', 400, 208, 18, { color: BLUE }); }); } },
    { cap: 'Acetaldehyde, an aldehyde. The carbon lost an O, so this is reduction. In the lab this step is much harder than reducing an aldehyde. The idea to keep: oxidation gains O or loses H, and reduction loses O or gains H.', secs: 0.8, draw: function (c, f) { mol(c, pl, S1, S1, f, { under: function (P) { glow(c, P, ['B'], 1); } }); count(c, 2, BLUE); text(c, 'H₂O', 400, 208, 18, { color: BLUE }); text(c, 'carboxylic acid → aldehyde', 240, 28, 19, { color: BLUE }); } }
  ] };
})();
var ESTER = { link: 'O', what: 'methyl acetate, an ester' }, AMIDE = { link: 'N', what: 'N-methylacetamide, an amide' }, MALT = { link: 'O', sugar: 1, what: 'maltose: two glucose units' };
var cuts = [
  cutVariant(Object.assign({ name: 'Cut an ester', meet: 'Meet an ester.', a: ['C–O next to the C=O', 'The C=O bond'], yes: 'Yes! They cut the single bond between the C=O carbon and the linking O.', no: 'Not this time. The C=O stays whole. The scissors cut the single bond between the C=O carbon and the linking O.', snip: 'The bond between the C=O carbon and the linking O is cut.', cap: 'OH goes on the C=O carbon, and H goes on the O.', left: 'carboxylic acid', right: 'alcohol', eq: 'ester + H₂O → acid + alcohol', end: 'The products are acetic acid and methanol. With acid (H⁺) as the catalyst, this can also run backward.' }, ESTER)),
  cutVariant(Object.assign({ name: 'Cut an amide', meet: 'Meet an amide, the same kind of link that holds proteins together.', a: ['The C–N bond', 'The C=O bond'], yes: 'Yes! They cut the single bond between the C=O carbon and the N.', no: 'Not this time. The C=O stays whole. The scissors cut the single bond between the C=O carbon and the N.', snip: 'The C–N bond is cut.', cap: 'OH goes on the C=O carbon, and H goes on the N.', left: 'carboxylic acid', right: 'amine', eq: 'amide + H₂O → acid + amine', end: 'The products are acetic acid and methylamine. In acid, the amine then picks up H⁺ and becomes an ammonium ion.' }, AMIDE)),
  cutVariant(Object.assign({ name: 'Cut a sugar', meet: 'Meet maltose, two glucose units joined through an O.', a: ['Next to the linking O', 'Inside a ring'], yes: 'Yes! They cut the glycosidic bond, from carbon 1 of the first glucose to the linking O.', no: 'Not this time. Both rings stay whole. The scissors cut the glycosidic bond, next to the linking O.', snip: 'The glycosidic bond is cut.', cap: 'OH goes on carbon 1 of the first glucose, and H goes on the O of the second.', left: 'glucose', right: 'glucose', eq: 'maltose + H₂O → 2 glucose', end: 'This is digestion. The enzyme maltase holds the scissors.' }, MALT))];
var joins = [
  joinVariant(Object.assign({ name: 'Make an ester', meet: 'A carboxylic acid (left) meets an alcohol (right), with an acid catalyst and heat.', left: 'carboxylic acid', right: 'alcohol', lose: 'The acid gives up its OH, and the alcohol gives up its H.', bond: 'an ester link', eq: 'acid + alcohol → ester + H₂O', end: 'The product is methyl acetate, an ester.' }, ESTER)),
  joinVariant(Object.assign({ name: 'Make an amide', meet: 'A carboxylic acid (left) meets an amine (right), with heat.', left: 'carboxylic acid', right: 'amine', lose: 'The acid gives up its OH, and the amine gives up an H.', bond: 'an amide link', eq: 'acid + amine → amide + H₂O', end: 'The product is an amide. In a protein, this link is called a peptide bond.' }, AMIDE)),
  joinVariant(Object.assign({ name: 'Join two sugars', meet: 'Two glucose molecules meet.', left: 'glucose', right: 'glucose', lose: 'One glucose gives up the OH on carbon 1, and the other gives up an H.', bond: 'a glycosidic bond', eq: '2 glucose → maltose + H₂O', end: 'The product is maltose. Starch and glycogen are long chains held together by links like this one.' }, MALT))];
var oxs = [
  oxVariant({ kind: 1, name: 'Primary', meet: 'Meet ethanol, a primary alcohol.', start: 'ethanol (1°)', mid: 'Acetaldehyde, an aldehyde.', midName: 'acetaldehyde', path: '1° alcohol → aldehyde → carboxylic acid' }),
  oxVariant({ kind: 2, name: 'Secondary', meet: 'Meet 2-propanol, a secondary alcohol.', start: '2-propanol (2°)', mid: 'Acetone, a ketone.', midName: 'acetone', path: '2° alcohol → ketone' }),
  oxVariant({ kind: 3, name: 'Tertiary', meet: 'Meet 2-methyl-2-propanol, a tertiary alcohol.', start: '2-methyl-2-propanol (3°)' })];
var reds = [
  redVariant({ name: 'Aldehyde', meet: 'Meet acetaldehyde, an aldehyde.', start: 'acetaldehyde', end: 'Ethanol, a primary alcohol.', path: 'aldehyde → 1° alcohol' }),
  redVariant({ name: 'Ketone', ketone: 1, meet: 'Meet acetone, a ketone.', start: 'acetone', end: '2-Propanol, a secondary alcohol.', path: 'ketone → 2° alcohol' }), loseO];

window.ddRx = { TAU: TAU, INK: INK, BLUE: BLUE, RED: RED, KIND: KIND, ease: ease, seg: seg, lerp: lerp, text: text, line: line, alpha: alpha, eyes: eyes, atom: atom, mol: mol, place: place, doors: doors, cabinet: cabinet, badge: badge, dots: dots, arrow: arrow, glow: glow, flash: flash, face: face, blades: blades }; // for js/anim-rx2.js
window.ddScenes = {
  doors: { w: 480, h: 330, title: 'Addition: open the doors', note: 'These drawings track which bonds change. The pieces do not all move at the same instant in the flask.', variants: [
    doorsVariant({ name: 'Add Br₂', k: 'Br', piece: 'one Br', meet: 'Br₂ is waiting above.', done: 'The product is 1,2-dibromoethane.', prod: 'CH₂=CH₂ + Br₂ → BrCH₂–CH₂Br', pname: '1,2-dibromoethane' }),
    doorsVariant({ name: 'Add H₂', k: 'H', piece: 'one H', meet: 'H₂ is waiting above. This one needs a metal catalyst, such as Pt or Ni.', done: 'The product is ethane, an alkane.', prod: 'CH₂=CH₂ + H₂ → CH₃–CH₃', pname: 'ethane' })] },
  friends: { w: 480, h: 330, title: 'Markovnikov’s rule: hydrogen makes friends', note: 'These drawings track which bonds change. In the flask, the H adds first and the other piece adds after it.', variants: [
    friendsVariant({ name: 'Add HCl', k: 'Cl', meet: 'Propene meets H–Cl.', prod: 'CH₃–CHCl–CH₃', pname: '2-chloropropane' }),
    friendsVariant({ name: 'Add H₂O', k: 'OH', meet: 'Propene meets water, H–OH, with an acid catalyst (H⁺).', cat: 'H⁺ catalyst', prod: 'CH₃–CH(OH)–CH₃', pname: '2-propanol' })] },
  hunt: { w: 480, h: 330, title: 'Zaitsev’s rule: predator and prey', note: 'These drawings track which bonds change. In the flask, acid helps and the bonds change over several smaller steps.', variants: hunt },
  hemiacetal: { w: 480, h: 330, title: 'Hemiacetals: break 2, form 2', note: 'These drawings track which bonds change. In the flask, acid helps and the bonds change over several smaller steps.', variants: [two, ring] },
  snake: { w: 480, h: 364, title: 'Glucose: the snake bites its own tail', note: 'These drawings track which bonds change. In water the change happens in smaller steps, and it can run backward.', variants: [bite] },
  haworth: { w: 480, h: 364, title: 'Fischer to Haworth, and back', note: 'The real ring is puckered, not flat. The Haworth drawing shows which groups are up and which are down.', variants: [toHaworth, toFischer] },
  hydrolysis: { w: 480, h: 336, title: 'Hydrolysis: water scissors', note: 'These drawings track which bonds change. Acid, base or an enzyme helps, and the bonds change over several smaller steps.', variants: cuts },
  condensation: { w: 480, h: 346, title: 'Condensation: remove the water', note: 'These drawings track which bonds change. A catalyst, heat or an enzyme helps, and the bonds change over several smaller steps.', variants: joins },
  oxidation: { w: 480, h: 330, title: 'Oxidation: gain O or lose H', note: '[O] is a shorthand for an oxidizing agent, such as dichromate. It is not a loose oxygen atom.', variants: oxs },
  reduction: { w: 480, h: 330, title: 'Reduction: gain H or lose O', note: '[H] is a shorthand for a reducing agent, such as NaBH₄, or NADH in the body. It is not a loose hydrogen atom.', variants: reds }
};
})();
