/* Animations for anim.html. Each scene: {w, h, secs, title, alt, draw(ctx, u)}; u runs 0 to 1 and loops. */
(function () {
'use strict';
var INS = {"A":[[1,-7.0,6.7,-2.6,0.5,-2.0,-1.2],[2,-4.8,3.7,-1.8,-0.4,-2.2,-1.0],[3,-7.7,1.3,-1.8,-0.3,-1.2,-2.1],[4,-8.7,2.3,-5.3,1.1,-1.1,-1.8],[5,-5.1,2.1,-6.5,1.2,-1.9,-0.7],[6,-4.0,-1.1,-4.8,-0.5,-2.3,0.3],[7,-7.0,-3.1,-3.8,-1.0,-1.4,-1.7],[8,-9.6,-2.4,-6.5,0.3,-0.9,-2.2],[9,-6.8,-2.3,-9.0,1.6,-0.6,1.7],[10,-3.3,-3.8,-9.2,1.1,2.1,-0.0],[11,-0.8,-2.2,-6.8,1.6,-0.6,-1.7],[12,2.7,-1.1,-7.6,0.5,1.3,2.0],[13,5.9,-0.3,-5.7,0.0,2.2,1.0],[14,5.7,3.2,-7.0,-0.8,1.6,1.6],[15,2.3,3.8,-5.5,-0.2,0.6,2.3],[16,3.0,2.1,-2.2,0.7,1.5,1.8],[17,6.0,4.3,-1.6,-0.0,2.2,1.0],[18,3.8,7.3,-2.0,-1.0,1.2,1.8],[19,2.5,6.3,1.4,0.6,-0.3,2.3],[20,5.7,5.9,3.3,-0.0,2.4,-0.1],[21,6.6,8.7,5.8,2.1,-0.2,-1.1]],"B":[[1,4.9,-9.2,-3.7,-2.1,1.2,0.3],[2,3.7,-5.7,-4.5,-1.7,1.1,-1.4],[3,2.4,-6.2,-8.1,-1.3,-1.8,-0.9],[4,-1.1,-7.6,-7.3,-0.8,1.9,1.3],[5,-4.4,-6.8,-5.8,0.5,-1.4,1.9],[6,-3.7,-6.0,-2.1,-1.2,1.9,0.7],[7,-6.6,-5.4,0.2,0.7,-1.4,1.8],[8,-7.0,-5.1,4.0,2.3,0.4,0.3],[9,-4.2,-6.8,6.0,2.3,-0.1,-0.7],[10,-2.5,-7.7,2.7,1.9,1.3,-0.7],[11,-2.1,-4.0,1.8,2.0,1.1,0.8],[12,-1.0,-3.0,5.3,2.4,-0.1,0.5],[13,1.6,-5.8,5.2,2.2,0.6,-0.8],[14,3.0,-4.6,1.9,1.8,1.6,0.1],[15,3.2,-1.0,3.2,2.1,0.6,1.0],[16,5.0,-2.3,6.2,2.4,0.0,-0.2],[17,7.5,-4.3,4.2,2.0,1.1,-0.8],[18,8.1,-1.6,1.6,1.7,1.6,0.4],[19,8.4,1.4,3.9,1.7,0.9,1.4],[20,10.7,-0.1,6.6,-1.1,1.3,1.7],[21,11.8,2.2,9.3,-0.6,2.2,0.7],[22,10.2,5.2,7.5,-2.0,1.0,1.0],[23,6.8,3.8,8.5,-0.4,0.8,-2.2],[24,3.7,4.7,6.6,-1.5,0.5,1.8],[25,0.2,6.0,6.7,-0.8,-0.9,-2.1],[26,-2.8,3.9,5.8,-1.9,0.8,1.2],[27,-5.9,5.8,4.8,-1.0,-0.1,-2.2],[28,-8.6,3.6,3.3,-1.8,0.5,-1.5],[29,-11.3,6.3,3.3,-0.1,1.5,-1.8],[30,-9.1,9.2,2.1,0.9,0.4,-2.2]]};
var TAU = Math.PI * 2, INK = '#1d2b36';
function font(c, px, bold) { c.font = (bold ? '700 ' : '500 ') + px + 'px Inter,Helvetica,Arial,sans-serif'; }
function text(c, s, x, y, px, o) {
  o = o || {}; font(c, px, o.bold); c.textAlign = o.align || 'center'; c.textBaseline = 'middle';
  if (o.halo) { c.lineWidth = 5; c.lineJoin = 'round'; c.strokeStyle = o.halo; c.strokeText(s, x, y); }
  c.fillStyle = o.color || INK; c.fillText(s, x, y);
}
function ball(c, x, y, r, fill, stroke, w) { c.beginPath(); c.arc(x, y, r, 0, TAU); c.fillStyle = fill; c.fill(); if (stroke) { c.lineWidth = w || 1.5; c.strokeStyle = stroke; c.stroke(); } }
function ease(x) { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); }
function seg(u, a, b) { return Math.max(0, Math.min(1, (u - a) / (b - a))); }
function mix(a, b, f) { // colors as [r,g,b]
  return 'rgb(' + a.map(function (v, i) { return Math.round(v + (b[i] - v) * f); }).join(',') + ')';
}

/* 1. Lipid bilayer ------------------------------------------------------- */
function bilayer(c, u) {
  var n = 11, x0 = 24, dx = 45.2, i, k;
  c.fillStyle = '#dcecf8'; c.fillRect(0, 0, 500, 380);
  c.fillStyle = '#fff6dc'; c.fillRect(0, 106, 500, 168);
  for (i = 0; i < 34; i++) { // water
    var top = i % 2, wx = (i * 97.3) % 500 + 9 * Math.sin(TAU * (u * (1 + i % 3) + i * 0.37)),
        wy = (top ? 14 : 324) + (i * 41.7) % 42 + 5 * Math.cos(TAU * (u * (1 + i % 2) + i * 0.21));
    if (Math.abs(wx - 250) < 66) continue; // keep the labels clear
    ball(c, wx, wy, 3.4, '#4d93cc'); ball(c, wx - 3.4, wy + 2.6, 1.9, '#a9cdeb'); ball(c, wx + 3.4, wy + 2.6, 1.9, '#a9cdeb');
  }
  for (k = 0; k < 2; k++) for (i = 0; i < n; i++) {
    var ph = i * 1.71 + k * 2.9, s = k ? -1 : 1, kink = (i * 3 + k * 2) % 5 === 1,
        hx = x0 + i * dx + 7 * Math.sin(TAU * (u + ph)) + 3 * Math.sin(TAU * (2 * u + ph * 1.3)),
        hy = (k ? 290 : 90) + 4 * Math.sin(TAU * (2 * u + ph * 0.7));
    for (var t = -1; t < 2; t += 2) {
      c.beginPath(); c.moveTo(hx + t * 7, hy + s * 9);
      for (var j = 1; j <= 8; j++) {
        var bend = (j / 8) * 7 * Math.sin(TAU * ((1 + i % 2) * u + ph + t * 0.13 + j * 0.06)),
            z = (j % 2 ? 2.4 : -2.4), kk = kink && t > 0 && j > 4 ? (j - 4) * 3.4 : 0;
        c.lineTo(hx + t * 8 + bend + z + kk, hy + s * (9 + j * 9.6));
      }
      c.lineWidth = 4; c.lineJoin = 'round'; c.lineCap = 'round'; c.strokeStyle = '#5b5f66'; c.stroke();
    }
    ball(c, hx, hy, 13.5, '#c9452f', '#7d2415', 1.5);
  }
  text(c, 'Water', 250, 18, 19, { bold: 1, halo: '#dcecf8' });
  text(c, 'Water', 250, 362, 19, { bold: 1, halo: '#dcecf8' });
  c.fillStyle = '#fff6dc'; c.fillRect(178, 176, 144, 28); text(c, 'Nonpolar tails', 250, 190, 19, { bold: 1 });
  text(c, 'Polar heads', 250, 54, 19, { bold: 1 }); text(c, 'Polar heads', 250, 327, 19, { bold: 1 });
}

/* 2. Ventilator and alveoli --------------------------------------------- */
function ventilation(c, u) {
  // breath: 0 to 0.4 air goes in, 0.4 to 0.5 hold, 0.5 to 0.9 air goes out, 0.9 to 1 rest
  var v = u < 0.4 ? ease(u / 0.4) : u < 0.5 ? 1 : u < 0.9 ? 1 - ease((u - 0.5) / 0.4) : 0;
  var inn = u < 0.4, out = u >= 0.5 && u < 0.9;
  c.fillStyle = '#fff'; c.fillRect(0, 0, 600, 400);
  // body
  c.fillStyle = '#e6eaee'; c.beginPath(); c.ellipse(150, 74, 34, 42, 0, 0, TAU); c.fill();
  c.beginPath(); c.moveTo(132, 104); c.lineTo(168, 104); c.lineTo(172, 134); c.quadraticCurveTo(246, 140, 254, 196); c.lineTo(258, 356); c.lineTo(42, 356); c.lineTo(46, 196); c.quadraticCurveTo(54, 140, 128, 134); c.closePath(); c.fill();
  // lungs
  var g = 1 + 0.16 * v;
  [-1, 1].forEach(function (s) {
    c.save(); c.translate(150 + s * 14, 176); c.scale(s * g, g);
    c.beginPath(); c.moveTo(4, 14); c.bezierCurveTo(20, -26, 56, 20, 62, 92); c.bezierCurveTo(64, 112, 30, 104, 10, 92); c.bezierCurveTo(4, 70, 4, 40, 4, 14); c.closePath();
    c.fillStyle = mix([222, 160, 160], [246, 196, 190], v); c.fill(); c.lineWidth = 2 / g; c.strokeStyle = '#9c4a4a'; c.stroke(); c.restore();
  });
  // diaphragm
  c.beginPath(); c.moveTo(66, 318 + 14 * v); c.quadraticCurveTo(150, 278 + 34 * v, 234, 318 + 14 * v); c.lineWidth = 7; c.lineCap = 'round'; c.strokeStyle = '#8a5a44'; c.stroke();
  // airway and ventilator tube
  c.lineWidth = 7; c.strokeStyle = '#3b6ea5'; c.lineJoin = 'round';
  c.beginPath(); c.moveTo(64, 62); c.quadraticCurveTo(100, 62, 128, 88); c.quadraticCurveTo(150, 100, 150, 130); c.lineTo(150, 188); c.moveTo(150, 186); c.lineTo(132, 204); c.moveTo(150, 186); c.lineTo(168, 204); c.stroke();
  // ventilator: a piston pushes the air
  c.fillStyle = '#35414c'; c.fillRect(6, 24, 62, 74); c.fillStyle = '#dfeaf4'; c.fillRect(13, 31, 48, 60);
  var px = 18 + 28 * v; c.fillStyle = '#35414c'; c.fillRect(px, 36, 6, 50); c.fillRect(13, 58, px - 13, 6);
  text(c, 'Ventilator', 6, 12, 17, { bold: 1, align: 'left' });
  text(c, 'Diaphragm', 150, 342, 16, { bold: 1 });
  // magnifier
  c.strokeStyle = '#7b8894'; c.lineWidth = 1.5; c.strokeRect(192, 236, 16, 16); c.beginPath(); c.moveTo(208, 236); c.lineTo(290, 32); c.moveTo(208, 252); c.lineTo(290, 352); c.stroke();
  c.save(); c.beginPath(); c.rect(290, 32, 304, 320); c.clip(); c.fillStyle = '#f3f5f7'; c.fillRect(290, 32, 304, 320);
  // alveoli: stem plus three sacs
  var r = 62 + 15 * v, X = 440, Y = 196, air = mix([228, 240, 250], [176, 214, 244], v);
  var sacs = [[X - 78, Y - 66, r * 0.52], [X + 80, Y - 62, r * 0.52], [X, Y, r]];
  function stem(w, col) { c.lineWidth = w; c.strokeStyle = col; c.lineCap = 'butt'; c.beginPath(); c.moveTo(X, 20); c.lineTo(X, Y - 30); c.moveTo(X, 92); c.lineTo(X - 66, Y - 72); c.moveTo(X, 92); c.lineTo(X + 68, Y - 68); c.stroke(); }
  stem(30, '#b77b74'); sacs.forEach(function (a) { ball(c, a[0], a[1], a[2] + 3, '#b77b74'); }); stem(23, air); sacs.forEach(function (a) { ball(c, a[0], a[1], a[2], air); });
  // capillary hugging the lower half of the large sac
  var cr = r + 17;
  c.lineWidth = 25; var gr = c.createLinearGradient(X - cr, 0, X + cr, 0); gr.addColorStop(0, '#5c6fb1'); gr.addColorStop(0.45, '#8a5a94'); gr.addColorStop(1, '#cf3b35');
  c.strokeStyle = gr; c.beginPath(); c.moveTo(X - cr - 70, Y - 4); c.lineTo(X - cr, Y - 4); c.arc(X, Y, cr, Math.PI, 0, true); c.lineTo(X + cr + 70, Y - 4); c.stroke();
  for (var i = 0; i < 9; i++) { // red blood cells
    var a = Math.PI - ((i / 9 + u) % 1) * Math.PI;
    c.save(); c.translate(X + cr * Math.cos(a), Y + cr * Math.sin(a)); c.rotate(-a); c.beginPath(); c.ellipse(0, 0, 5, 8, 0, 0, TAU); c.fillStyle = a > 1.6 ? '#7d2f4f' : '#a81f1c'; c.fill(); c.restore();
  }
  // gases: O2 sac to blood, CO2 blood to sac, all through the breath
  for (i = 0; i < 4; i++) {
    var f = (u * 2 + i / 4) % 1, a1 = 0.35 + i * 0.2, a2 = Math.PI - 0.35 - i * 0.2, d1 = r * 0.45 + f * (cr - r * 0.45), d2 = cr - f * (cr - r * 0.45);
    c.globalAlpha = Math.min(1, 5 * Math.min(f, 1 - f));
    ball(c, X + d1 * Math.cos(a1), Y + d1 * Math.sin(a1), 6, '#1b5fa8', '#fff', 1); ball(c, X + d2 * Math.cos(a2), Y + d2 * Math.sin(a2), 6, '#3d4650', '#fff', 1);
    c.globalAlpha = 1;
  }
  text(c, 'CO', X - 38, Y - 12, 20, { bold: 1 }); text(c, '2', X - 17, Y - 5, 14, { bold: 1 });
  text(c, 'O', X + 26, Y - 12, 20, { bold: 1, color: '#154c88' }); text(c, '2', X + 39, Y - 5, 14, { bold: 1, color: '#154c88' });
  text(c, 'Alveolus', X, Y - 40, 17, { bold: 1 });
  text(c, 'Blood', X, 330, 18, { bold: 1, halo: '#f3f5f7' });
  if (inn || out) { var ay = inn ? 1 : -1; c.strokeStyle = INK; c.fillStyle = INK; c.lineWidth = 4; c.beginPath(); c.moveTo(X, 62 - ay * 16); c.lineTo(X, 62 + ay * 8); c.stroke(); c.beginPath(); c.moveTo(X, 62 + ay * 20); c.lineTo(X - 9, 62 + ay * 6); c.lineTo(X + 9, 62 + ay * 6); c.fill(); }
  c.restore(); c.strokeStyle = '#7b8894'; c.lineWidth = 1.5; c.strokeRect(290, 32, 304, 320);
  text(c, inn ? 'Air in: the ventilator pushes air into the lungs' : u < 0.5 ? 'The lungs are full' : 'Air out: the lungs spring back', 300, 378, 20, { bold: 1 });
}

/* 3. Insulin, from the real coordinates ---------------------------------- */
var RIB = null;
function ribbon() {
  // secondary structure from the PDB HELIX records; B24-B28 is the strand that pairs in the insulin dimer
  function ss(ch, n) { if (ch === 'A') return (n <= 7 || (n >= 12 && n <= 18)) ? 'h' : 'c'; return (n >= 8 && n <= 20) ? 'h' : (n >= 24 && n <= 28) ? 's' : 'c'; }
  function cr(a, b, c, d, t) { return 0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t * t * t); }
  var all = [], N = 8;
  ['A', 'B'].forEach(function (ch) {
    var R = INS[ch], prev = null, side = R.map(function (r, i) {
      var q = R[Math.min(i + 1, R.length - 1)], p = i + 1 < R.length ? r : R[i - 1], t = [q[1] - p[1], q[2] - p[2], q[3] - p[3]], o = [r[4], r[5], r[6]];
      var d = (t[0] * o[0] + t[1] * o[1] + t[2] * o[2]) / (t[0] * t[0] + t[1] * t[1] + t[2] * t[2]);
      o = o.map(function (v, k) { return v - d * t[k]; }); var l = Math.hypot(o[0], o[1], o[2]) || 1; o = o.map(function (v) { return v / l; });
      if (prev && o[0] * prev[0] + o[1] * prev[1] + o[2] * prev[2] < 0) o = o.map(function (v) { return -v; });
      prev = o; return o;
    });
    // strands zigzag: smooth their centers and sides
    var P = R.map(function (r, i) { var s = ss(ch, r[0]); if (s !== 's' || !i || i === R.length - 1) return [r[1], r[2], r[3]]; return [1, 2, 3].map(function (k) { return (R[i - 1][k] + 2 * r[k] + R[i + 1][k]) / 4; }); });
    side = side.map(function (o, i) { if (ss(ch, R[i][0]) === 'h' || !i || i === R.length - 1) return o; return o.map(function (v, k) { return (side[i - 1][k] + 2 * v + side[i + 1][k]) / 4; }); });
    side = [0, 1, 2].reduce(function (S) { return S.map(function (o, i) { if (ss(ch, R[i][0]) !== 'h') return o; var a = S[Math.max(0, i - 1)], b = S[Math.min(S.length - 1, i + 1)]; a = ss(ch, R[Math.max(0, i - 1)][0]) === 'h' ? a : o; b = ss(ch, R[Math.min(S.length - 1, i + 1)][0]) === 'h' ? b : o; return o.map(function (v, k) { return (a[k] + v + b[k]) / 3; }); }); }, side);
    side = side.map(function (o) { var l = Math.hypot(o[0], o[1], o[2]) || 1; return o.map(function (v) { return v / l; }); });
    var pts = [];
    for (var i = 0; i < R.length - 1; i++) for (var j = 0; j < N; j++) {
      var t = j / N, g = function (A, k) { return cr(A[Math.max(0, i - 1)][k], A[i][k], A[i + 1][k], A[Math.min(R.length - 1, i + 2)][k], t); };
      var k1 = ss(ch, R[i][0]), k2 = ss(ch, R[i + 1][0]), k = k1 === k2 ? k1 : 'c', n = R[i][0] + t, w = k === 'h' ? 1.5 : 0;
      if (k === 's') w = n < 26.4 ? 1.2 : 2.3 * (28 - n) / 1.6;
      pts.push({ p: [g(P, 0), g(P, 1), g(P, 2)], s: [g(side, 0), g(side, 1), g(side, 2)], k: k, w: w });
    }
    for (i = 0; i < pts.length - 1; i++) all.push([pts[i], pts[i + 1]]);
  });
  return all;
}
function insulin(c, u) {
  RIB = RIB || ribbon();
  c.fillStyle = '#10151b'; c.fillRect(0, 0, 480, 360);
  var a = TAU * u, ca = Math.cos(a), sa = Math.sin(a), tl = 0.25, ct = Math.cos(tl), st = Math.sin(tl);
  function rot(v) { var x = v[0] * ca + v[2] * sa, z = -v[0] * sa + v[2] * ca; return [x, v[1] * ct - z * st, v[1] * st + z * ct]; }
  function pr(v) { var f = 12.8 * 70 / (70 - v[2]); return [240 + v[0] * f, 168 - v[1] * f]; }
  var L = [];
  RIB.forEach(function (e) {
    var A = rot(e[0].p), B = rot(e[1].p), k = e[0].k; L.push({ z: (A[2] + B[2]) / 2, A: A, B: B, k: k, e: e });
  });
  L.sort(function (x, y) { return x.z - y.z; });
  L.forEach(function (q) {
    var dep = 0.62 + 0.38 * Math.max(0, Math.min(1, (q.z + 14) / 28));
    if (q.k === 'c') {
      var a1 = pr(q.A), b1 = pr(q.B); c.lineCap = 'round';
      c.beginPath(); c.moveTo(a1[0], a1[1]); c.lineTo(b1[0], b1[1]); c.lineCap = 'butt'; c.lineWidth = 9; c.strokeStyle = '#10151b'; c.stroke(); c.lineCap = 'round';
      c.beginPath(); c.moveTo(a1[0], a1[1]); c.lineTo(b1[0], b1[1]); c.lineWidth = 5.5; c.strokeStyle = 'rgb(' + [236, 239, 242].map(function (v) { return Math.round(v * dep); }) + ')'; c.stroke(); return;
    }
    var s1 = rot(q.e[0].s), s2 = rot(q.e[1].s), w1 = q.e[0].w, w2 = q.e[1].k === q.k ? q.e[1].w : w1;
    function off(P, s, w) { return [P[0] + s[0] * w, P[1] + s[1] * w, P[2] + s[2] * w]; }
    var C = [off(q.A, s1, w1), off(q.B, s2, w2), off(q.B, s2, -w2), off(q.A, s1, -w1)], d = [q.B[0] - q.A[0], q.B[1] - q.A[1], q.B[2] - q.A[2]],
        nz = (d[0] * s1[1] - d[1] * s1[0]) / ((Math.hypot(d[0], d[1], d[2]) || 1) * (Math.hypot(s1[0], s1[1], s1[2]) || 1)),
        sh = dep * (0.55 + 0.45 * Math.abs(nz)), col = q.k === 'h' ? [232, 62, 74] : [244, 196, 48], Q = C.map(pr);
    c.beginPath(); c.moveTo(Q[0][0], Q[0][1]); for (var i = 1; i < 4; i++) c.lineTo(Q[i][0], Q[i][1]); c.closePath();
    c.fillStyle = 'rgb(' + col.map(function (v) { return Math.round(v * sh); }) + ')'; c.strokeStyle = c.fillStyle; c.lineWidth = 1.6; c.lineJoin = 'round'; c.fill(); c.stroke();
  });
  [['#e83e4a', 'α-helix', 74], ['#f4c430', 'β-strand', 206], ['#eceff2', 'random coil', 344]].forEach(function (k) {
    c.fillStyle = k[0]; c.fillRect(k[2] - 30, 336, 20, 10); text(c, k[1], k[2] - 4, 341, 17, { bold: 1, align: 'left', color: '#fff' });
  });
}

/* 4. ATP synthase, F1 head ----------------------------------------------- */
var OPEN = [226, 232, 238], LOOSE = [190, 216, 240], TIGHT = [250, 214, 150];
function pill(c, x, y, s, fill, col, al) {
  c.globalAlpha = al; font(c, 19, 1); var w = c.measureText(s).width + 20;
  c.beginPath(); c.moveTo(x - w / 2 + 15, y - 15); c.lineTo(x + w / 2 - 15, y - 15); c.arc(x + w / 2 - 15, y, 15, -Math.PI / 2, Math.PI / 2); c.lineTo(x - w / 2 + 15, y + 15); c.arc(x - w / 2 + 15, y, 15, Math.PI / 2, Math.PI * 1.5); c.closePath();
  c.fillStyle = fill; c.fill(); c.lineWidth = 1.5; c.strokeStyle = INK; c.stroke(); text(c, s, x, y + 1, 19, { bold: 1, color: col }); c.globalAlpha = 1;
}
function atp(c, u) {
  var T = u * 3, k = Math.floor(T) % 3, f = T - Math.floor(T), X = 250, Y = 218, R = 150;
  // one third of a turn: stalk turns (0.05 to 0.35), ATP leaves (0.4 to 0.6), ADP and Pi enter (0.65 to 0.9)
  var turn = ease(seg(f, 0.05, 0.35)), cols = [OPEN, LOOSE, TIGHT], names = ['open', 'loose', 'tight'];
  c.fillStyle = '#fff'; c.fillRect(0, 0, 500, 450);
  for (var i = 0; i < 3; i++) {
    // site i sits at angle -90 + 120 i degrees; the stalk reaches site k+1 during step k, opening it
    var mid = -Math.PI / 2 + i * TAU / 3, st = ((k - i) % 3 + 3) % 3, nx = (st + 1) % 3; // states run open 0, loose 1, tight 2, open 0
    c.beginPath(); c.moveTo(X, Y); c.arc(X, Y, R, mid - TAU / 6, mid + TAU / 6); c.closePath(); c.fillStyle = mix(cols[st], cols[nx], turn); c.fill(); c.lineWidth = 2.5; c.strokeStyle = INK; c.stroke();
    var s = turn < 0.5 ? st : nx, cx = Math.cos(mid), cy = Math.sin(mid), tx = X + 66 * cx, ty = Y + 66 * cy;
    text(c, names[s], tx + (i === 0 ? 0 : cx * 4), ty + (i === 0 ? 8 : -6), 18, { bold: 1 });
    var bx = X + (i ? 96 : 112) * cx, by = Y + 112 * cy;
    if (i) by += 12; // keep the lower molecules clear of the state names
    function adp(x, y, al, near) { pill(c, x + 30 - 14 * (near || 0), y, 'Pᵢ', '#fff', INK, al); pill(c, x - 20 + 8 * (near || 0), y, 'ADP', '#fff', INK, al); }
    if (st === 0) adp(bx, by, 1);                                   // open, filled in the last step, closes to loose
    if (st === 1) { if (turn < 0.5) adp(bx, by, 1, turn * 2); else pill(c, bx, by, 'ATP', '#b3261e', '#fff', 1); } // loose to tight: ATP forms
    if (st === 2) {                                                 // tight to open: ATP leaves, then ADP and Pi come in
      var o = ease(seg(f, 0.4, 0.6)), n2 = ease(seg(f, 0.65, 0.9));
      if (o < 1) pill(c, bx + 100 * o * cx, by + 78 * o * cy, 'ATP', '#b3261e', '#fff', 1 - seg(f, 0.52, 0.6));
      if (n2 > 0) adp(bx + 90 * (1 - n2) * cx, by + 70 * (1 - n2) * cy, Math.min(1, n2 * 2));
    }
  }
  // gamma stalk points at the open site; clockwise
  var ang = -Math.PI / 2 + (k + turn) * TAU / 3;
  c.save(); c.translate(X, Y); c.rotate(ang); c.fillStyle = '#111'; c.beginPath(); c.moveTo(44, 0); c.lineTo(12, -13); c.arc(0, 0, 18, -0.8, 0.8, true); c.lineTo(12, 13); c.closePath(); c.fill(); c.restore(); text(c, 'γ', X, Y, 19, { bold: 1, color: '#fff' });
  var msg = f < 0.38 ? 'The stalk turns: ADP and Pᵢ become ATP' : f < 0.62 ? 'The open site lets go of its ATP' : 'New ADP and Pᵢ enter the open site';
  text(c, msg, 250, 430, 20, { bold: 1 });
}

var A = {
  bilayer: { w: 500, h: 380, secs: 9, still: 0.2, draw: bilayer, title: 'Animation: lipid bilayer', alt: 'Animated cross-section of a lipid bilayer. Two layers of phospholipids lie between water above and below. The round polar heads face the water and the nonpolar tails point inward. Each molecule jostles and drifts a little from side to side, and the tails sway, but the two layers stay together.' },
  ventilation: { w: 600, h: 400, secs: 7, still: 0.3, draw: ventilation, title: 'Animation: a ventilator fills the lungs', alt: 'Animation of a breath given by a ventilator. The ventilator pushes air through a tube into the lungs, which swell, and the diaphragm moves down. A close-up shows an alveolus swelling with air while oxygen passes from the alveolus into the blood and carbon dioxide passes from the blood into the alveolus. Then the lungs spring back and the air flows out.' },
  insulin: { w: 480, h: 360, secs: 14, still: 0.04, draw: insulin, title: 'Animation: rotating insulin model', alt: 'Rotating ribbon model of a human insulin monomer: three alpha helices as red coiled ribbons, one beta strand as a yellow arrow, and random coils as thin white tubes joining them.' },
  atp: { w: 500, h: 450, secs: 18, still: 0.16, draw: atp, title: 'Animation: how the F1 head of ATP synthase makes ATP', alt: 'Animation of the F1 head of ATP synthase seen end on: a circle with three sites around a central stalk labeled gamma. The sites are named open, loose and tight. Each third of a turn of the stalk changes every site: in the site that goes from loose to tight, ADP and Pi become ATP; the site that goes from tight to open lets go of its ATP, and new ADP and Pi enter it. One full turn makes 3 ATP.' }
};
/* Player for stepped scenes (js/anim-rx.js): Back and Next, a caption for each step, and a prediction question on some steps. */
function stepped() {
  var $ = function (i) { return document.getElementById(i); }, v = Math.min(S.variants.length - 1, parseInt(q.get('v'), 10) || 0), n = Math.max(0, (parseInt(q.get('step'), 10) || 1) - 1), f = 0, t0 = 0, calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.body.className += ' steps';
  function st() { return S.variants[v].steps[n]; }
  function draw() { var k = cv.width / S.w; if (!k) return; ctx.setTransform(k, 0, 0, k, 0, 0); ctx.globalAlpha = 1; ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, S.w, S.h); st().draw(ctx, f); }
  function fit() { stage.style.flex = innerWidth <= 600 && !still ? '0 1 ' + Math.ceil(stage.clientWidth * S.h / S.w) + 'px' : ''; var k = Math.min(stage.clientWidth / S.w, stage.clientHeight / S.h), d = window.devicePixelRatio || 1; if (!(k > 0)) return; cv.style.width = S.w * k + 'px'; cv.style.height = S.h * k + 'px'; cv.width = Math.round(S.w * k * d); cv.height = Math.round(S.h * k * d); draw(); }
  function run(t) { if (!t0) t0 = t; f = Math.min(1, (t - t0) / 1000 / st().secs); draw(); if (f < 1) raf = requestAnimationFrame(run); }
  function show(anim) {
    var s = st(), last = n === S.variants[v].steps.length - 1; cancelAnimationFrame(raf); t0 = 0; f = anim && !calm ? 0 : 1;
    cv.setAttribute('aria-label', 'Drawing for this step. ' + s.cap); $('count').textContent = 'Step ' + (n + 1) + ' of ' + S.variants[v].steps.length; $('cap').textContent = s.cap; $('say').textContent = ''; $('say').className = '';
    $('note').textContent = last && S.note ? S.note : ''; $('ask').innerHTML = ''; if (s.ask) s.ask.a.forEach(function (a, i) { var x = document.createElement('button'); x.type = 'button'; x.className = 'line'; x.textContent = a; x.onclick = function () { var ok = i === s.ask.ok; $('say').textContent = ok ? s.ask.right : s.ask.wrong; $('say').className = ok ? 'ok' : 'no'; fit(); }; $('ask').appendChild(x); });
    $('back').disabled = n === 0; $('next').textContent = last ? 'Start over' : 'Next'; [].forEach.call($('vars').children, function (x, i) { x.setAttribute('aria-pressed', i === v); });
    fit(); if (f < 1) raf = requestAnimationFrame(run);
  }
  if (still) { f = parseFloat(q.get('still')) || 1; fit(); window.addEventListener('resize', fit); return; }
  $('ttl').textContent = S.title;
  if (S.variants.length > 1) S.variants.forEach(function (o, i) { var x = document.createElement('button'); x.type = 'button'; x.className = 'line'; x.textContent = o.name; x.onclick = function () { v = i; n = 0; show(true); }; $('vars').appendChild(x); });
  $('back').onclick = function () { if (n) { n--; show(true); } }; $('again').onclick = function () { show(true); };
  $('next').onclick = function () { n = (n + 1) % S.variants[v].steps.length; show(true); };
  window.addEventListener('resize', fit); show(true);
  window.ddAnim = { go: function (V, N, F) { v = V; n = N; show(false); f = F; draw(); }, state: function () { return { v: v, n: n, f: f }; } };
}
if (window.ddScenes) for (var sk in window.ddScenes) A[sk] = window.ddScenes[sk];
var q = new URLSearchParams(window.ddQuery || location.search), S = A[q.get('a')] || A.bilayer, cv = document.getElementById('c'), ctx = cv.getContext('2d'), b = document.getElementById('b'), stage = document.getElementById('stage');
var still = q.has('still'), u = still ? (parseFloat(q.get('still')) || S.still) : S.still, last = 0, raf = 0, playing = false;
document.title = S.title; var h1 = document.querySelector('h1'); if (h1) h1.textContent = S.title; cv.setAttribute('aria-label', S.alt);
if (still) document.body.className = 'still';
if (S.variants && window.ddSecText) { S.note = ddSecText(S.note); S.variants.forEach(function (o) { o.steps.forEach(function (p) { p.cap = ddSecText(p.cap); if (p.ask) { p.ask.right = ddSecText(p.ask.right); p.ask.wrong = ddSecText(p.ask.wrong); } }); }); }
if (S.variants) { stepped(); return; }
function paint() { var k = cv.width / S.w; ctx.setTransform(k, 0, 0, k, 0, 0); S.draw(ctx, u); }
function size() {
  var w = stage.clientWidth, h = stage.clientHeight, k = Math.min(w / S.w, h / S.h), d = window.devicePixelRatio || 1; if (!(k > 0)) return;
  cv.style.width = S.w * k + 'px'; cv.style.height = S.h * k + 'px'; cv.width = Math.round(S.w * k * d); cv.height = Math.round(S.h * k * d); paint();
}
function tick(t) { if (!playing) return; if (last) u = (u + Math.min(0.1, (t - last) / 1000) / S.secs) % 1; last = t; paint(); raf = requestAnimationFrame(tick); }
function set(p) { playing = p; last = 0; cancelAnimationFrame(raf); b.textContent = p ? '❚❚ Pause' : '\u25B6\uFE0E Play'; b.setAttribute('aria-label', p ? 'Pause animation' : 'Play animation'); if (p) raf = requestAnimationFrame(tick); }
b.addEventListener('click', function () { set(!playing); });
window.addEventListener('resize', size); size();
if (!still) set(!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches));
window.ddAnim = { go: function (x) { set(false); u = x; paint(); }, state: function () { return { u: u, playing: playing }; } };
})();
