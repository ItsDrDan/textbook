/* Batch GD: older pictures of Chapter 12 redrawn (12.2, 12.4, 12.6, 12.7, 12.8, 12.9) in the style of batches FZ and GA.
   node tools/batchGD_draw.js [outdir] -> figures/batchGD/*.svg. Alt text: batchGD_alts.json.
   Checked while drawing: atom counts and valence of every structure, base pairs, codon/anticodon pairs, and amino acids from the genetic code.
   The LibreTexts PDF holds every picture to 216 pt high, so word labels obey: font px * min(216 / H, 522 / W) >= 6 pt. */
const fs = require('fs'), path = require('path');
const Z = require('./batchFZ_draw.js'), G = require('./glycolysis.js'), PF = require('./printfix.js'), ALT = require('./batchGD_alts.json');
const { label, line, dbl, head, textW, firstW, r1, svgWrap, INK, RED, MUTED, HL, HL_ST, GREEN } = G.H, { t, deg, bilayer } = Z;
const PURPLE = '#5b4790', NAVY = '#3b4a63', BLUE = '#2c5f9c', OUT = {};
const save = (n, W, H, s) => { if (!ALT[n]) console.log('NO ALT', n); const k = Math.min(216 / H, 522 / W), f = Math.min(...[...s.matchAll(/<text[^>]*font-size="([\d.]+)"[^>]*>([^<]*)/g)].filter(m => /[A-Za-z]{3}/.test(m[2])).map(m => +m[1])); console.log(n, W + 'x' + H, 'smallest word', f, 'px =', (f * k).toFixed(1), 'pt'); OUT[n] = PF.fixSvg(svgWrap(W, H, s, ALT[n] || '')); };
const L = (x, y, s, f = 15, o = {}) => t(x, y, s, f, Object.assign({ anchor: 'start' }, o)), R_ = (x, y, s, f = 15, o = {}) => t(x, y, s, f, Object.assign({ anchor: 'end' }, o));
const it = (x, y, s, o = {}) => t(x, y, s, 15, Object.assign({ color: MUTED, weight: 700, italic: true }, o));
const title = s => L(18, 24, s, 19, { weight: 900, color: PURPLE });
const rect = (x, y, w, h, rx, fill, st, sw = 2) => `<rect x="${r1(x)}" y="${r1(y)}" width="${r1(w)}" height="${r1(h)}" rx="${rx}" fill="${fill}" stroke="${st}" stroke-width="${sw}"/>`;
const circ = (x, y, r, fill, st, sw = 1.8) => `<circle cx="${r1(x)}" cy="${r1(y)}" r="${r}" fill="${fill}" stroke="${st}" stroke-width="${sw}"/>`;
const P_ = (d, c = INK, w = 2.4, o = '') => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"${o}/>`;
const arrow = (x1, y1, x2, y2, o = {}) => { const a = Math.atan2(y2 - y1, x2 - x1), c = o.c || INK, w = o.w || 3.2; return line(x1, y1, x2 - Math.cos(a) * 6, y2 - Math.sin(a) * 6, w, c).replace('/>', o.dash ? ' stroke-dasharray="7 6"/>' : '/>') + head(x2, y2, deg(x2 - x1, y2 - y1), c, o.h || 13); };
const bend = (a, c, d, b, o = {}) => { const k = Math.hypot(b[0] - d[0], b[1] - d[1]) || 1; return P_(`M${a.map(r1).join(' ')}C${c.map(r1).join(' ')} ${d.map(r1).join(' ')} ${r1(b[0] - (b[0] - d[0]) / k * 6)} ${r1(b[1] - (b[1] - d[1]) / k * 6)}`, o.c || MUTED, o.w || 2.6, o.dash ? ' stroke-dasharray="7 6"' : '') + head(...b, deg(b[0] - d[0], b[1] - d[1]), o.c || MUTED, 12); };
const num = (x, y, n) => circ(x, y, 13, '#eef2f8', '#9fb0c8', 1.6) + t(x, y, String(n), 15, { weight: 900 });
const g = (x, y, s, b) => `<g transform="translate(${r1(x)} ${r1(y)}) scale(${s})">${b}</g>`;

/* ---------- sequence rules ---------- */
const BASES = 'UCAG', AAS = 'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG';
const THREE = { F: 'Phe', L: 'Leu', S: 'Ser', Y: 'Tyr', '*': 'Stop', C: 'Cys', W: 'Trp', P: 'Pro', H: 'His', Q: 'Gln', R: 'Arg', I: 'Ile', M: 'Met', T: 'Thr', N: 'Asn', K: 'Lys', V: 'Val', A: 'Ala', D: 'Asp', E: 'Glu', G: 'Gly' };
const aa = c => THREE[AAS[BASES.indexOf(c[0]) * 16 + BASES.indexOf(c[1]) * 4 + BASES.indexOf(c[2])]];
const comp = (s, rna) => [...s].map(b => ({ A: rna ? 'U' : 'T', T: 'A', U: 'A', G: 'C', C: 'G' }[b])).join('');
const must = (a, b, w) => { if (a !== b) throw Error(`${w}: ${a} is not ${b}`); };
const BC = { A: ['#ffe0b8', '#b96a12'], U: ['#e6d9f7', '#7a55ad'], T: ['#e6d9f7', '#7a55ad'], G: ['#cdebd6', '#2f7d58'], C: ['#cfe0f7', '#2c5f9c'], '·': ['#fff', '#fff'] };
const tile = (x, y, b, w = 20, h = 22, f = 15, hl) => rect(x - w / 2, y - h / 2, w, h, 4, hl ? HL : BC[b][0], hl ? '#8a6a00' : BC[b][1], hl ? 2.6 : 1.4) + t(x, y, b, f, { color: INK, weight: 900 });

/* ---------- molecules (same system as batch GA: atoms id: [element, x, y, label, hydrogens, charge, side]) ---------- */
const VAL = { C: 4, N: 3, O: 2, P: 5 };
function molecule(name, at, bo, want) { const n = {}; let ch = 0; for (const [k, a] of Object.entries(at)) { const v = bo.filter(b => b[0] === k || b[1] === k).reduce((q, b) => q + b[2], 0); let h = a[4]; ch += a[5] || 0; if (a[0] === 'R') continue; const need = VAL[a[0]] + (a[0] === 'O' && a[5] === -1 ? -1 : 0); if (h === undefined) h = need - v; if (h < 0 || v + h !== need) throw Error(`${name} valence ${k} ${v}+${h} != ${need}`); n[a[0]] = (n[a[0]] || 0) + 1; n.H = (n.H || 0) + h; }
  const f = ['C', 'H', 'N', 'O', 'P'].map(e => n[e] ? e + n[e] : '').join('') + ' ' + ch; if (want && f !== want) throw Error(`${name} is ${f}, want ${want}`); console.log(name, f);
  let s = ''; const cut = (a, b) => { const p = at[a], q = at[b], d = Math.hypot(q[1] - p[1], q[2] - p[2]), k = p[3] ? 10.5 : 0; return [p[1] + (q[1] - p[1]) / d * k, p[2] + (q[2] - p[2]) / d * k]; };
  for (const [a, b, o, c] of bo) { const p = cut(a, b), q = cut(b, a), W = 2.3; if (o === 1) s += line(...p, ...q, W); else if (!c) s += dbl(...p, ...q, 3); else { s += line(...p, ...q, W); const dx = q[0] - p[0], dy = q[1] - p[1], l = Math.hypot(dx, dy); let nx = -dy / l, ny = dx / l; if ((c[0] - p[0]) * nx + (c[1] - p[1]) * ny < 0) { nx = -nx; ny = -ny; } s += line(p[0] + nx * 6 + dx * .13, p[1] + ny * 6 + dy * .13, q[0] + nx * 6 - dx * .13, q[1] + ny * 6 - dy * .13, 2.1); } }
  for (const a of Object.values(at)) if (a[3]) { const e = a[0], left = a[6] === 'l'; s += label(left ? a[1] + firstW(e, 16) / 2 : a[1] - firstW(a[3], 16) / 2, a[2], a[3], 16, { anchor: left ? 'end' : 'start', color: e === 'O' ? RED : e === 'N' ? BLUE : e === 'P' ? '#8a4a0e' : INK }).svg; }
  return s; }
const add = (at, bo, P, x, y, A, B) => { for (const [k, a] of Object.entries(A)) at[P + k] = [a[0], a[1] + x, a[2] + y, ...a.slice(3)]; for (const b of B) bo.push([P + b[0], P + b[1], b[2], b[3] && [b[3][0] + x, b[3][1] + y]]); };
/* bases standing up: the nitrogen that holds the sugar (N9 or N1) is at (0, 0) and the ring rises above it */
const PUR = { N9: ['N', 0, 0, 'N'], C4: ['C', 32.3, -10.5], C5: ['C', 32.3, -44.5], N7: ['N', 0, -55, 'N'], C8: ['C', -20, -27.5], C6: ['C', 61.7, -61.5], N1: ['N', 91.2, -44.5, 'N'], C2: ['C', 91.2, -10.5], N3: ['N', 61.7, 6.5, 'N'] }, pb = [['N7', 'C8', 2, [8, -27]], ['C4', 'C5', 2, [61, -27]], ['C8', 'N9', 1], ['N9', 'C4', 1], ['C5', 'N7', 1], ['C5', 'C6', 1], ['N3', 'C4', 1]];
const PYR = { N1: ['N', 0, 0, 'N'], C2: ['C', 29.4, -17], N3: ['N', 29.4, -51, 'N'], C4: ['C', 0, -68], C5: ['C', -29.4, -51], C6: ['C', -29.4, -17], O2: ['O', 60, 0, 'O'] }, yb = [['N1', 'C2', 1], ['C2', 'N3', 1], ['C2', 'O2', 2], ['C5', 'C6', 2, [0, -34]], ['C6', 'N1', 1], ['C4', 'C5', 1]];
const BASE = {
  A: [{ ...PUR, N6: ['N', 61.7, -97, 'NH_2', 2] }, [...pb, ['C6', 'N1', 2, [61, -27]], ['N1', 'C2', 1], ['C2', 'N3', 2, [61, -27]], ['C6', 'N6', 1]], 'adenine (A)', 45],
  G: [{ ...PUR, N1: ['N', 91.2, -44.5, 'NH', 1], O6: ['O', 61.7, -97, 'O'], N2: ['N', 121, 6, 'NH_2', 2] }, [...pb, ['C6', 'N1', 1], ['N1', 'C2', 1], ['C2', 'N3', 2, [61, -27]], ['C6', 'O6', 2], ['C2', 'N2', 1]], 'guanine (G)', 45],
  T: [{ ...PYR, N3: ['N', 29.4, -51, 'NH', 1], O4: ['O', 0, -103, 'O'], M: ['C', -59, -68, 'H_3C', 3, 0, 'l'] }, [...yb, ['N3', 'C4', 1], ['C4', 'O4', 2], ['C5', 'M', 1]], 'thymine (T)', 0],
  U: [{ ...PYR, N3: ['N', 29.4, -51, 'NH', 1], O4: ['O', 0, -103, 'O'] }, [...yb, ['N3', 'C4', 1], ['C4', 'O4', 2]], 'uracil (U)', 0],
  C: [{ ...PYR, N4: ['N', 0, -103, 'NH_2', 2] }, [...yb, ['N3', 'C4', 2, [0, -34]], ['C4', 'N4', 1]], 'cytosine (C)', 0] };
const SUG = rna => [{ C1: ['C', 0, 0], C2: ['C', 38, 24], C3: ['C', 26, 66], C4: ['C', -22, 66], O4: ['O', -36, 24, 'O'], C5: ['C', -44, 94], ...(rna ? { O2: ['O', 74, 14, 'OH', 1] } : {}) }, [['C1', 'C2', 1], ['C2', 'C3', 1], ['C3', 'C4', 1], ['C4', 'O4', 1], ['O4', 'C1', 1], ['C4', 'C5', 1], ...(rna ? [['C2', 'O2', 1]] : [])]];
function strand(name, seq, rna, want, ttl, W, H) {
  const at = {}, bo = [], S = 214, sc = .97, X = 150, Y = 226; let bg = '', names = '', pr = '';
  [...seq].forEach((b, i) => { const x = i * S; add(at, bo, 's' + i, x, 0, ...SUG(rna)); add(at, bo, 'b' + i, x, -36, ...BASE[b]); bo.push([`s${i}C1`, `b${i}${/[AG]/.test(b) ? 'N9' : 'N1'}`, 1]);
    const px = x - 96, py = 94; Object.assign(at, { ['p' + i]: ['P', px, py, 'P', 0], ['u' + i]: ['O', px, py - 38, 'O'], ['d' + i]: ['O', px, py + 36, 'O^−', 0, -1], ['e' + i]: ['O', px + 34, py, 'O'] }); bo.push([`p${i}`, `u${i}`, 2], [`p${i}`, `d${i}`, 1], [`p${i}`, `e${i}`, 1], [`e${i}`, `s${i}C5`, 1]);
    if (i) { at['f' + i] = ['O', px - 36, py, 'O']; bo.push([`p${i}`, `f${i}`, 1], [`s${i - 1}C3`, `f${i}`, 1]); bg += rect(px - 50, py - 14, 98, 28, 13, HL, HL_ST, 1.6); } else { at.f0 = ['O', px - 34, py, '^−O', 0, -1, 'l']; bo.push(['p0', 'f0', 1]); }
    if (rna) bg += rect(x + 61, 1, 34, 26, 11, '#dff1ff', '#5b93bf', 1.6);
    names += t(X + sc * (x + (/[AG]/.test(b) ? 40 : 0)), 60, BASE[b][2], 16.5, { weight: 900, color: BC[b][1] }); pr += t(x - 34, 108, '5′', 13, { color: MUTED }) + t(x + 14, 80, '3′', 13, { color: MUTED }) + (rna ? '' : ''); });
  const n = seq.length - 1, ex = n * S + 26; at.end = ['O', ex + 34, 94, 'OH', 1]; bo.push([`s${n}C3`, 'end', 1]);
  let s = title(ttl) + g(X, Y, sc, bg + molecule(name, at, bo, want) + pr); s += names;
  s += t(X - 93, Y + 154, '5′ end', 17, { weight: 900, color: RED }) + t(X + sc * (ex + 48), Y + 122, '3′ end', 17, { weight: 900, color: RED });
  s += L(160, H - 48, 'Read and write the bases from the 5′ end to the 3′ end:', 16) + t(668, H - 48, `5′-${seq}-3′`, 17, { weight: 900 }) + arrow(740, H - 48, 900, H - 48);
  s += rect(160, H - 27, 30, 18, 9, HL, HL_ST, 1.6) + L(198, H - 18, 'phosphodiester link (3′ to 5′)', 15) + (rna ? rect(470, H - 27, 30, 18, 9, '#dff1ff', '#5b93bf', 1.6) + L(508, H - 18, 'OH on C2′: RNA has it, DNA does not', 15) : L(470, H - 18, 'Backbone: sugar, phosphate, sugar, phosphate', 15));
  save(name, W, H, s);
}
strand('dna-strand', 'GTAC', false, 'C39H46N15O25P4 -5', 'A strand of DNA', 960, 456);
strand('rna-strand', 'UCAG', true, 'C38H44N15O29P4 -5', 'A strand of RNA', 960, 456);

/* ---------- base pairs (12.2) ---------- */
{ const W = 900, H = 402; const hex = [[17, -29.4], [34, 0], [17, 29.4], [-17, 29.4], [-34, 0], [-17, -29.4]], D = 172;
  // pyrimidine: N3 at the right corner; purine: N1 at the left corner, five-membered ring fused on C4-C5
  const py = (T) => [{ C4: ['C', ...hex[0]], N3: ['N', ...hex[1], 'N', T ? 1 : 0], C2: ['C', ...hex[2]], N1: ['N', ...hex[3], 'N'], C6: ['C', ...hex[4]], C5: ['C', ...hex[5]], X4: T ? ['O', 35, -60, 'O'] : ['N', 35, -60, 'N', 2], O2: ['O', 35, 60, 'O'], S: ['R', -35, 60, ''], ...(T ? { M: ['C', -35, -60, 'H_3C', 3, 0, 'l'] } : {}) }, [['C4', 'N3', T ? 1 : 2, [0, 0]], ['N3', 'C2', 1], ['C2', 'N1', 1], ['N1', 'C6', 1], ['C6', 'C5', 2, [0, 0]], ['C5', 'C4', 1], ['C4', 'X4', T ? 2 : 1], ['C2', 'O2', 2], ['N1', 'S', 1], ...(T ? [['C5', 'M', 1]] : [])]];
  const pu = (A) => { const c5 = [17, -29.4], c4 = [34, 0], m = [25.5, -14.7], u = [.866, -.5], v = [-.5, -.866], q = (a, b) => [m[0] + u[0] * a + v[0] * b, m[1] + u[1] * a + v[1] * b]; return [{ N1: ['N', -34, 0, 'N', A ? 0 : 1], C6: ['C', -17, -29.4], C5: ['C', ...c5], C4: ['C', ...c4], N3: ['N', 17, 29.4, 'N'], C2: ['C', -17, 29.4], N7: ['N', ...q(32.3, 27.5), 'N'], C8: ['C', ...q(52.3, 0)], N9: ['N', ...q(32.3, -27.5), 'N'], S: ['R', ...q(52, -58), ''], X6: A ? ['N', -35, -60, 'N', 2] : ['O', -35, -60, 'O'], ...(A ? {} : { N2: ['N', -35, 60, 'N', 2] }) },
    [['N1', 'C6', A ? 2 : 1, [0, 0]], ['C6', 'C5', 1], ['C5', 'C4', 2, [0, 0]], ['C4', 'N3', 1], ['N3', 'C2', 2, [0, 0]], ['C2', 'N1', 1], ['C5', 'N7', 1], ['N7', 'C8', 2, q(24, 0)], ['C8', 'N9', 1], ['N9', 'C4', 1], ['N9', 'S', 1], ['C6', 'X6', A ? 1 : 2], ...(A ? [] : [['C2', 'N2', 1]])]]; };
  const pair = (cx, k, nm, f1, f2, T) => { const at = {}, bo = [], [p, pb] = py(T), [q, qb] = pu(T); let e = ''; const dash = (x1, x2, y) => P_(`M${x1} ${y}H${x2}`, '#c2452d', 3.4, ' stroke-dasharray="2 7"');
    add(at, bo, 'a', 0, 0, p, pb); add(at, bo, 'b', D, 0, q, qb); const HH = (x, y, x2, y2) => line(x + (x2 - x) * .32, y + (y2 - y) * .32, x + (x2 - x) * .68, y + (y2 - y) * .68, 2.3) + t(x2, y2, 'H', 16, { color: INK });
    // donors: N-H on the donor side, then dots to the acceptor
    const don = (x, y, dir, ax) => { const hx = x + dir * 31; return HH(x, y, hx, y) + dash(...(dir > 0 ? [hx + 12, ax - 13] : [ax + 13, hx - 12]), y); }; let n = 0; const DN = (...a) => { n++; e += don(...a); };
    if (T) { DN(D - 35, -60, -1, 35); DN(34, 0, 1, D - 34); e += HH(D - 35, -60, D - 35, -92); } else { DN(35, -60, 1, D - 35); DN(D - 34, 0, -1, 34); DN(D - 35, 60, -1, 35); e += HH(35, -60, 35, -92) + HH(D - 35, 60, D - 35, 92); }
    must(n, T ? 2 : 3, 'hydrogen bonds');
    const A1 = {}, B1 = []; for (const [k2, a] of Object.entries(at)) (k2[0] === 'a' ? A1 : B1)[k2] = a; const sub = P => [Object.fromEntries(Object.entries(at).filter(z => z[0][0] === P)), bo.filter(z => z[0][0] === P)];
    const s1 = [at.aS[1], at.aS[2]], s2 = [at.bS[1], at.bS[2]], sb = (x, y) => rect(x - 31, y - 13, 62, 26, 9, '#fbe6d8', '#c98a5c', 1.6) + t(x, y, 'sugar', 15, { color: '#7a4316' });
    const yb = 122; let o = molecule(nm[0], ...sub('a'), f1) + molecule(nm[1], ...sub('b'), f2) + e + sb(s1[0] - 6, s1[1] + 13) + sb(s2[0] + 4, s2[1] + 13);
    o += line(s1[0] - 6, s1[1] + 32, s1[0] - 6, yb + 10, 1.8, MUTED) + line(s2[0] + 4, s2[1] + 32, s2[0] + 4, yb + 10, 1.8, MUTED) + arrow(105, yb, s1[0] - 4, yb, { c: MUTED, w: 2.2, h: 11 }) + arrow(105, yb, s2[0] + 2, yb, { c: MUTED, w: 2.2, h: 11 }) + rect(68, yb - 13, 76, 26, 6, '#fff', '#fff', 0) + t(106, yb, '1.08 nm', 16, { weight: 900 });
    console.log(k, 'sugar to sugar', r1(s2[0] - s1[0]));
    return g(cx - 104 * 1.08, 211, 1.08, o) + t(cx, 62, `(${k}) ${nm[0]} and ${nm[1]}`, 17, { weight: 900 }) + t(cx, 84, `${T ? 2 : 3} hydrogen bonds`, 16, { color: '#a5361f', weight: 900 }); };
  let s = title('The two base pairs of DNA') + line(450, 50, 450, 354, 1.5, '#d6dde8') + pair(214, 'a', ['thymine', 'adenine'], 'C5H5N2O2 0', 'C5H4N5 0', true) + pair(676, 'b', ['cytosine', 'guanine'], 'C4H4N3O1 0', 'C5H4N5O1 0', false);
  s += P_('M60 384H92', '#c2452d', 3.4, ' stroke-dasharray="2 7"') + L(102, 384, 'hydrogen bond', 15) + L(262, 384, 'One pyrimidine (left) + one purine (right) = the same width every time', 15);
  save('base-pairs', W, H, s); }

/* ---------- double helix (12.2) ---------- */
{ const W = 900, H = 500, x0 = 70, x1 = 830, cy = 160, A = 62, turns = 2, ph = 2.3, seq = 'GTACCGATTGCA', co = comp(seq); let s = title('The DNA double helix'), back = '', front = '', rung = '';
  const th = x => (x - x0) / (x1 - x0) * turns * 2 * Math.PI - 1.15, y = (x, p) => cy + A * Math.sin(th(x) + p), z = (x, p) => Math.cos(th(x) + p); const N = 240;
  for (const [p, c, c2] of [[0, '#4f7fc0', '#a9c3e6'], [ph, '#c9773a', '#efc6a4']]) for (const f of [0, 1]) { let d = '', on = false; for (let i = 0; i <= N; i++) { const x = x0 + (x1 - x0) * i / N, q = z(x, p) >= 0 ? 1 : 0; if (q === f) { d += (on ? 'L' : 'M') + r1(x) + ' ' + r1(y(x, p)); on = true; } else { if (on) d += 'L' + r1(x) + ' ' + r1(y(x, p)); on = false; } } const o = P_(d, f ? c : c2, 15).replace(/round/g, 'butt').replace('linejoin="butt"', 'linejoin="round"'); if (f) front += o; else back += o; }
  for (let i = 0; i < 20; i++) { const x = x0 + 19 + i * 38, a = y(x, 0), b = y(x, ph), m = (a + b) / 2, k = seq[i % 12], gg = Math.sign(b - a) * 3; if (Math.abs(b - a) < 30) continue; rung += line(x, a, x, m - gg, 7, BC[k][1]) + line(x, b, x, m + gg, 7, BC[comp(k)][1]); }
  s += rect(10, 42, 880, 208, 16, '#f6f8fc', '#d6dde8', 1.5) + back + rung + front + L(24, 62, '(a) Two strands twist around each other', 16, { weight: 900 }) + t(42, y(x0, 0), '5′', 17, { color: BLUE, weight: 900 }) + t(42, y(x0, ph), '3′', 17, { color: '#a5561d', weight: 900 }) + t(858, y(x1, 0), '3′', 17, { color: BLUE, weight: 900 }) + t(858, y(x1, ph), '5′', 17, { color: '#a5561d', weight: 900 });
  s += rect(10, 258, 880, 232, 16, '#fff', '#d6dde8', 1.5) + L(24, 278, '(b) The same strands, untwisted', 16, { weight: 900 }); const yt = 340, yb = 424, px = 56, X = 112;
  s += rect(X - 34, yt - 32, 12 * px + 12, 15, 7, '#4f7fc0', '#365f9b', 1.4) + rect(X - 34, yb + 17, 12 * px + 12, 15, 7, '#d98f58', '#a5561d', 1.4);
  [...seq].forEach((b, i) => { const x = X + i * px, n = /[AT]/.test(b) ? 2 : 3; s += line(x, yt - 17, x, yt - 13, 3) + line(x, yb + 13, x, yb + 17, 3) + tile(x, yt, b, 32, 28, 18) + tile(x, yb, co[i], 32, 28, 18); for (let k = 0; k < n; k++) s += P_(`M${x + (k - (n - 1) / 2) * 9} ${yt + 19}V${yb - 18}`, '#c2452d', 2.8, ' stroke-dasharray="1 6"'); });
  s += t(54, yt - 24, '5′', 17, { color: BLUE, weight: 900 }) + t(54, yb + 24, '3′', 17, { color: '#a5561d', weight: 900 }) + t(X + 12 * px - 6, yt - 24, '3′', 17, { color: BLUE, weight: 900 }) + t(X + 12 * px - 6, yb + 24, '5′', 17, { color: '#a5561d', weight: 900 });
  s += R_(876, 292, 'sugar–phosphate backbone on the outside', 15) + arrow(700, 300, 690, yt - 33, { c: MUTED, w: 2, h: 9 }) + it(824, 366, 'bases') + it(824, 384, 'inside');
  s += L(24, 474, 'Dots: hydrogen bonds. A with T has 2; G with C has 3. The strands run in opposite directions.', 15.5);
  save('double-helix', W, H, s); }

/* ---------- three types of RNA (12.4) ---------- */
const bead = (x, y, n, k = 0, r = 19) => circ(x, y, r, ['#bcd6f2', '#d8c6ee', '#c5e6d2', '#f6cfd6', '#ffe3a3', '#cfe9ee'][k % 6], '#5f7893', 1.8) + (n ? t(x, y, n, 15, { color: INK, weight: 900 }) : '');
const AAK = { Met: 0, Ala: 1, Asn: 2, Glu: 3, Cys: 4, Phe: 5, Val: 1 };
const ribo = (x, y, w, h1, h2, gap) => `<path d="M${x + 6} ${y}V${y - h1 + 46}Q${x + 6} ${y - h1} ${x + Math.min(60, w / 2 - 6)} ${y - h1}H${x + w - Math.min(60, w / 2 - 6)}Q${x + w - 6} ${y - h1} ${x + w - 6} ${y - h1 + 46}V${y}Q${x + w - 6} ${y + 10} ${x + w - 20} ${y + 10}H${x + 20}Q${x + 6} ${y + 10} ${x + 6} ${y}z" fill="#e2f3ea" stroke="#6bae8d" stroke-width="2.4"/>` + rect(x + 16, y + gap, w - 32, h2, Math.min(26, h2 / 2), '#cfe9dc', '#6bae8d', 2.4);
{ const W = 900, H = 366; let s = title('Three types of RNA help make a protein'); for (const x of [10, 306, 602]) s += rect(x, 44, 288, 312, 16, '#f6f8fc', '#d6dde8', 1.5);
  const hd = (x, a, b) => t(x, 66, a, 17, { weight: 900, color: PURPLE }) + t(x, 88, b, 16);
  s += hd(154, 'Messenger RNA (mRNA)', 'carries the message') + hd(450, 'Transfer RNA (tRNA)', 'brings one amino acid') + hd(746, 'Ribosomal RNA (rRNA)', 'builds the ribosome');
  // mRNA
  const m = 'AUGGCUAAU'; s += line(42, 176, 266, 176, 9, '#3b4a63'); [...m].forEach((b, i) => { const x = 52 + i * 24 + Math.floor(i / 3) * 6; s += line(x, 180, x, 190, 3) + tile(x, 202, b, 22, 24, 16); }); s += t(25, 176, '5′', 16, { color: RED, weight: 900 }) + t(284, 176, '3′', 16, { color: RED, weight: 900 });
  for (let k = 0; k < 3; k++) { const x = 40 + k * 78; s += P_(`M${x} 222v8h72v-8`, MUTED, 2.2) + t(x + 36, 246, 'codon', 15, { color: MUTED }); } s += t(154, 288, 'a single strand;', 15.5) + t(154, 308, '3 bases = 1 codon', 15.5);
  // tRNA cloverleaf, turned so the anticodon loop reads 3' to 5' from left to right, as in codons-anticodons: CGA pairs with the codon GCU (Ala) in the mRNA panel
  must(comp('CGA', true), 'GCU', 'Ala anticodon'); must(aa('GCU'), 'Ala', 'GCU');
  { const c = 450, y = 203, T = '#2f7d58', w = 4.4, rr = (x1, y1, x2, y2) => line(x1, y1, x2, y2, 2.4, '#86c4a7'); let q = '';
    for (let k = 0; k < 5; k++) q += rr(c - 9, y - 62 + k * 11, c + 9, y - 62 + k * 11); for (let k = 0; k < 3; k++) q += rr(c - 26 - k * 10, y, c - 26 - k * 10, y + 18) + rr(c + 26 + k * 10, y, c + 26 + k * 10, y + 18); for (let k = 0; k < 4; k++) q += rr(c - 9, y + 34 + k * 10, c + 9, y + 34 + k * 10);
    q += P_(`M${c - 9} ${y - 68}V${y - 6}Q${c - 9} ${y} ${c - 16} ${y}H${c - 50}A17 17 0 1 0 ${c - 50} ${y + 18}H${c - 16}Q${c - 9} ${y + 18} ${c - 9} ${y + 26}V${y + 66}A19 19 0 1 0 ${c + 9} ${y + 66}V${y + 26}Q${c + 9} ${y + 18} ${c + 16} ${y + 18}H${c + 50}A17 17 0 1 0 ${c + 50} ${y}H${c + 16}Q${c + 9} ${y} ${c + 9} ${y - 6}V${y - 78}`, T, w);
    s += `<g transform="translate(${2 * c} 0) scale(-1 1)">${q}</g>` + t(c + 24, y - 64, '5′', 16, { color: RED, weight: 900 }) + t(c - 26, y - 58, '3′', 16, { color: RED, weight: 900 });
    ['C', 'G', 'A'].forEach((b, i) => s += line(c - 24 + i * 24, y + 98 + (i === 1 ? 2 : 0), c - 24 + i * 24, y + 106, 3) + tile(c - 24 + i * 24, y + 116, b, 22, 22, 16));
    s += t(c - 46, y + 116, '3′', 15, { color: RED, weight: 900 }) + t(c + 46, y + 116, '5′', 15, { color: RED, weight: 900 }) + bead(c - 9, y - 84, 'Ala', 1, 18) + R_(c - 34, y - 84, 'amino acid', 15) + L(c + 60, y + 116, 'anticodon', 15, { weight: 900 }) + R_(c - 60, y + 116, '3 bases:', 15) + t(c, y + 139, 'pairs with the codon G C U', 15); }
  // ribosome
  s += ribo(650, 214, 192, 104, 48, 22) + P_('M682 194q10-22 20 0t20 0 20 0 20 0 20 0 20 0M690 158q10-22 20 0t20 0 20 0 20 0 20 0', '#3f8f6b', 3.6) + P_('M690 262q9-18 18 0t18 0 18 0 18 0 18 0 18 0', '#3f8f6b', 3.6) + line(626, 224, 866, 224, 7, '#3b4a63') + t(633, 246, 'mRNA', 15, { color: NAVY });
  s += t(746, 304, 'rRNA (the lines) + proteins', 15.5) + t(746, 324, '= a ribosome', 15.5);
  save('rna-types', W, H, s); }

/* ---------- transcription in the cell (12.4) ---------- */
{ const W = 900, H = 520, code = 'ATGGCTAATGAA', temp = comp(code), rna = comp(temp, true).slice(0, 9); must(rna, code.slice(0, 9).replace(/T/g, 'U'), 'mRNA matches the coding strand');
  let s = title('Transcription: from DNA to mRNA') + rect(10, 42, 880, 468, 24, '#fff9ec', '#e6d7ae', 1.5);
  s += `<g>${bilayer(858, 44, 508)}</g>`;
  // nuclear envelope: two lines with pores
  s += rect(22, 54, 650, 444, 60, '#efe8f8', '#8a6fb8', 3.2) + rect(32, 64, 630, 424, 52, '#f7f3fc', '#8a6fb8', 2.2);
  const pore = y => rect(656, y - 26, 22, 52, 0, '#fdf6ee', '#fdf6ee', 0) + [-1, 1].map(k => rect(652, y + k * 32 - 9, 30, 18, 8, '#b4c8ee', '#4f6fa8', 1.8)).join(''); s += pore(414) + pore(170);
  s += L(82, 88, 'Nucleus', 17, { weight: 900, color: PURPLE }) + L(700, 72, 'Cytoplasm', 17, { weight: 900, color: MUTED });
  // DNA: helix, bubble, helix
  const hel = (x, w) => { let q = ''; const p = k => { let d = ''; for (let i = 0; i <= 40; i++) d += (i ? 'L' : 'M') + r1(x + w * i / 40) + ' ' + r1(177 + (k ? 17 : -17) * Math.cos(i / 40 * Math.PI * 3)); return d; }; for (let i = 1; i < 12; i++) { const a = 17 * Math.cos(i / 12 * Math.PI * 3); if (Math.abs(a) > 5) q += line(x + w * i / 12, 177 - a, x + w * i / 12, 177 + a, 3, '#a9b6c8'); } return q + P_(p(0), '#4f7fc0', 5) + P_(p(1), '#c9773a', 5); };
  const X = 196, d = 25, yc = 130, yr = 196, yt = 222;
  s += `<ellipse cx="372" cy="178" rx="96" ry="86" fill="#dfe9fb" stroke="#7f9fd6" stroke-width="2.2"/>`;
  s += hel(62, 96) + hel(528, 96) + P_(`M158 194C170 208 172 238 188 240H484C500 238 510 160 528 160`, '#c9773a', 5) + P_(`M158 160C170 150 172 112 188 112H484C500 112 510 194 528 194`, '#4f7fc0', 5);
  [...code].forEach((b, i) => { s += tile(X + i * d, yc, b, 22, 22, 15.5) + tile(X + i * d, yt, temp[i], 22, 22, 15.5); if (i < 9) s += tile(X + i * d, yr - 1, rna[i], 22, 22, 15.5); });
  s += P_(`M${X - 12} ${yr - 16}H${X + 8 * d + 12}`, '#3b4a63', 5) + t(X - 22, yr - 2, '5′', 16, { color: RED, weight: 900 }) + t(X + 9 * d + 1, yr - 2, '3′', 16, { color: RED, weight: 900 });
  s += t(170, 116, '5′', 16, { color: BLUE, weight: 900 }) + t(504, 116, '3′', 16, { color: BLUE, weight: 900 }) + t(174, 252, '3′', 16, { color: '#a5561d', weight: 900 }) + t(500, 252, '5′', 16, { color: '#a5561d', weight: 900 });
  s += R_(158, 122, 'coding strand', 15, { color: BLUE }) + R_(158, 238, 'template', 15, { color: '#a5561d' }) + R_(158, 256, 'strand', 15, { color: '#a5561d' }) + L(478, 78, 'RNA polymerase', 15.5, { weight: 900 }) + bend([474, 80], [456, 82], [446, 92], [434, 108]) + L(540, 230, 'moves this', 15, { color: MUTED }) + L(540, 248, 'way', 15, { color: MUTED }) + arrow(572, 249, 624, 249, { c: MUTED, w: 2.6 });
  s += num(70, 290, 1) + L(90, 290, 'Transcription: the template is read 3′ to 5′; RNA grows 5′ to 3′.', 15.5, { weight: 800 });
  // pre-mRNA to mature mRNA
  const ex = (x, y, w, n) => rect(x, y - 11, w, 22, 5, '#cfe0f7', '#3b4a63', 1.8) + t(x + w / 2, y, n, 15); s += arrow(92, 306, 92, 326);
  s += line(84, 346, 470, 346, 5, '#3b4a63') + ex(100, 346, 70, 'exon 1') + ex(238, 346, 70, 'exon 2') + ex(376, 346, 70, 'exon 3') + it(204, 330, 'intron') + it(342, 330, 'intron') + t(70, 346, '5′', 16, { color: RED, weight: 900 }) + t(486, 346, '3′', 16, { color: RED, weight: 900 }) + L(506, 346, 'pre-mRNA', 15.5, { weight: 900 });
  s += arrow(110, 364, 110, 396) + num(142, 380, 2) + L(162, 380, 'Processing: introns come out, exons are joined.', 15.5);
  s += line(84, 416, 330, 416, 5, '#3b4a63') + ex(100, 416, 70, 'exon 1') + ex(170, 416, 70, 'exon 2') + ex(240, 416, 70, 'exon 3') + t(70, 416, '5′', 16, { color: RED, weight: 900 }) + t(346, 416, '3′', 16, { color: RED, weight: 900 }) + L(364, 416, 'mRNA', 15.5, { weight: 900 }) + arrow(424, 414, 694, 414) + num(440, 446, 3) + L(460, 446, 'mRNA leaves through', 15.5) + L(460, 465, 'a nuclear pore.', 15.5);
  s += ribo(712, 414, 98, 62, 34, 20) + line(700, 424, 818, 424, 6, '#3b4a63') + num(704, 318, 4) + L(722, 310, 'A ribosome', 15.5) + L(722, 329, 'reads it.', 15.5) + t(761, 484, 'ribosome', 15, { weight: 900 }) + t(745, 136, 'nuclear pore', 15) + bend([706, 146], [698, 152], [694, 156], [686, 166]) + t(764, 236, 'cell membrane', 15) + bend([770, 248], [780, 268], [800, 274], [822, 274]);
  save('transcription-in-the-cell', W, H, s); }

/* ---------- tRNA on the ribosome, shared by 12.4 and 12.6 ---------- */
/* x: middle of the codon, y: middle of the anticodon tiles; the amino acid sits at y - h */
const trna = (x, y, anti, d, h, o = {}) => { const w = d * 3 + 2; return `<path d="M${x - w / 2} ${y - 13}Q${x - w / 2} ${y - 26} ${x - 13} ${y - 32}L${x - 11} ${y - h + 22}H${x + 11}L${x + 13} ${y - 32}Q${x + w / 2} ${y - 26} ${x + w / 2} ${y - 13}z" fill="${o.fill || '#d9ecf7'}" stroke="#3f7fa6" stroke-width="2.2"/>` + (o.empty ? '' : line(x, y - h + 22, x, y - h + 14, 3)) + [...anti].map((b, i) => tile(x + (i - 1) * d, y, b, d - 2, d, o.f || 15)).join(''); };
const codonRow = (x, y, seq, d, gap, f) => seq.match(/.../g).map((c, k) => [...c].map((b, i) => tile(x + k * (d * 3 + gap) + (i - 1) * d, y, b, d - 2, d, f)).join('')).join('');

/* ---------- codons and anticodons (12.4) ---------- */
{ const W = 900, H = 520, M_ = 'AUGGCUAAUGAAUGCUUUGUC', cod = M_.match(/.../g), d = 28, gap = 20, pit = d * 3 + gap, X = 138, ym = 404, ya = 362; const x = k => X + k * pit; let s = title('Translation: codons and anticodons');
  ['Met', 'Ala', 'Asn', 'Glu', 'Cys', 'Phe', 'Val'].forEach((a, i) => must(aa(cod[i]), a, cod[i])); const an = k => comp(cod[k], true);
  s += ribo(x(1) - 88, 380, pit + 176, 250, 66, 38) + line(56, ym + 22, 860, ym + 22, 8, '#3b4a63') + codonRow(X, ym, M_, d, gap, 17);
  s += t(38, ym + 20, '5′', 18, { color: RED, weight: 900 }) + t(878, ym + 20, '3′', 18, { color: RED, weight: 900 }) + t(38, ym - 6, 'mRNA', 15.5, { weight: 900 });
  cod.forEach((c, k) => { s += P_(`M${x(k) - 42} ${ym + 33}v8h84v-8`, MUTED, 2.2) + (k > 2 || k < 1 ? t(x(k), ym + 58, k ? 'codon ' + (k + 1) : 'codon 1', 15, { color: MUTED }) : t(x(k), ym + 58, 'codon ' + (k + 1), 15, { color: '#23704f', weight: 900 })); });
  s += trna(x(1), ya, an(1), d, 150, { f: 17 }) + trna(x(2), ya, an(2), d, 150, { f: 17 }) + bead(x(1), ya - 154, 'Ala', AAK.Ala, 21) + line(x(1) - 15, ya - 170, x(1) - 27, ya - 184, 3) + bead(x(1) - 42, ya - 199, 'Met', AAK.Met, 21) + bead(x(2), ya - 154, 'Asn', AAK.Asn, 21);
  s += bend([x(1) + 16, ya - 176], [x(1) + 34, ya - 204], [x(2) - 34, ya - 204], [x(2) - 14, ya - 176]) + t((x(1) + x(2)) / 2 + 22, 144, 'the chain moves here', 15) ;
  s += R_(x(1) - 74, 118, 'growing', 15.5, { weight: 900 }) + R_(x(1) - 74, 137, 'protein chain', 15.5, { weight: 900 }) + bend([x(1) - 72, 142], [x(1) - 66, 148], [x(1) - 66, 150], [x(1) - 60, 154]);
  s += trna(76, 296, an(0), d, 120, { empty: 1, f: 17, fill: '#eef3f6' }) + t(76, 332, 'empty tRNA', 15) + t(76, 350, 'leaves', 15) + arrow(66, 192, 34, 164, { c: MUTED, w: 2.6 });
  s += trna(x(4) + 24, 276, an(3), d, 130, { f: 17 }) + bead(x(4) + 24, 142, 'Glu', AAK.Glu, 21) + bend([x(4) - 26, 290], [x(3) + 30, 300], [x(3) + 6, 316], [x(3), 370 + 12]) + L(x(4) + 56, 142, 'amino acid', 15.5) + L(x(4) + 74, 276, 'anticodon', 15.5, { weight: 900 }) + L(x(4) + 44, 210, 'tRNA', 15.5, { weight: 900 }) + L(x(3) + 60, 332, 'next tRNA pairs with codon 4', 15);
  s += L(x(2) + 92, 184, 'ribosome', 15.5, { color: GREEN, weight: 900 }) + arrow(700, 84, 850, 84, { c: MUTED }) + R_(690, 84, 'the ribosome moves toward the 3′ end', 15.5);
  s += L(18, 500, 'The mRNA reads 5′ to 3′ from left to right. Each anticodon is printed 3′ to 5′ so that it lines up with its codon.', 15);
  save('codons-anticodons', W, H, s); }

/* ---------- the codon wheel (12.4) ---------- */
{ const W = 900, H = 520, cx = 262, cy = 260; let s = ''; const full = { Phe: 'Phenylalanine', Leu: 'Leucine', Ser: 'Serine', Tyr: 'Tyrosine', Stop: 'STOP', Cys: 'Cysteine', Trp: 'Tryptophan', Pro: 'Proline', His: 'Histidine', Gln: 'Glutamine', Arg: 'Arginine', Ile: 'Isoleucine', Met: 'Methionine', Thr: 'Threonine', Asn: 'Asparagine', Lys: 'Lysine', Val: 'Valine', Ala: 'Alanine', Asp: 'Aspartic acid', Glu: 'Glutamic acid', Gly: 'Glycine' };
  const pt = (a, r) => [cx + r * Math.sin(a), cy - r * Math.cos(a)], Q = Math.PI * 2, wedge = (a0, a1, r0, r1_, f, st = '#fff', w = 1.2) => { const [p, q, u, v] = [pt(a0, r0), pt(a0, r1_), pt(a1, r1_), pt(a1, r0)].map(z => z.map(r1).join(' ')), l = a1 - a0 > Math.PI ? 1 : 0; return `<path d="M${p}L${q}A${r1_} ${r1_} 0 ${l} 1 ${u}L${v}A${r0} ${r0} 0 ${l} 0 ${p}z" fill="${f}" stroke="${st}" stroke-width="${w}"/>`; };
  const R0 = 62, R1 = 102, R2 = 140, R3 = 254, list = []; let n = 0; s += circ(cx, cy, R3, '#fff', '#8fa6b8', 2);
  for (let i = 0; i < 4; i++) { const b = BASES[i]; s += wedge(Q * i / 4, Q * (i + 1) / 4, 0, R0, BC[b][0], '#6d7f92', 1.6); s += t(...pt(Q * (i + .5) / 4, 37), b, 27, { weight: 900, color: INK });
    for (let j = 0; j < 4; j++) { const c = BASES[j], a0 = Q * (i * 4 + j) / 16; s += wedge(a0, a0 + Q / 16, R0, R1, BC[c][0], '#6d7f92', 1.6) + t(...pt(a0 + Q / 32, 83), c, 20, { weight: 900, color: INK });
      for (let k = 0; k < 4; k++) { const e = BASES[k], b0 = Q * n / 64; n++; s += wedge(b0, b0 + Q / 64, R1, R2, BC[e][0], '#8a99aa', 1) + t(...pt(b0 + Q / 128, 125), e, 15, { weight: 900, color: INK }); const w = aa(b + c + e), l = list[list.length - 1]; if (l && l[0] === w && l[2] === Math.floor((n - 1) / 16)) l[3] = n; else list.push([w, n - 1, Math.floor((n - 1) / 16), n]); } } }
  for (const [w, a, , b] of list) { const a0 = Q * a / 64, a1 = Q * b / 64, m = (a0 + a1) / 2; if (w === 'Stop') s += wedge(a0, a1, R2, R3, '#f9d5d0', '#8fa6b8', 1.4); if (w === 'Met') s += wedge(a0, a1, R2, R3, '#d7efdf', '#8fa6b8', 1.4); s += line(...pt(a0, R2), ...pt(a0, R3), 1.4, '#8fa6b8') + line(...pt(a1, R2), ...pt(a1, R3), 1.4, '#8fa6b8'); const right = m < Math.PI, [x, y] = pt(m, (R2 + R3) / 2 + 1), nm = full[w]; s += `<text x="0" y="0" transform="translate(${r1(x)} ${r1(y)}) rotate(${r1(deg(...[Math.sin(m), -Math.cos(m)]) + (right ? 0 : 180))}) translate(0 5.4)" text-anchor="middle" font-family="${G.H.FONT}" font-size="${nm === 'Aspartic acid' || nm === 'Phenylalanine' || nm === 'Glutamic acid' ? 15 : 15.5}" font-weight="700" fill="${INK}">${nm}</text>`; }
  must(list.filter(l => l[0] === 'Stop').reduce((q, l) => q + l[3] - l[1], 0), 3, 'stop codons');
  s += L(546, 38, 'How to read the wheel', 19, { weight: 900, color: PURPLE }) + L(546, 70, 'Start at the center (5′) and', 16) + L(546, 91, 'move out to the edge (3′).', 16);
  [['1', 'first base: the center'], ['2', 'second base: the next ring'], ['3', 'third base: the small ring'], ['4', 'the amino acid is at the edge']].forEach(([a, b], i) => s += num(560, 126 + i * 32, a) + L(582, 126 + i * 32, b, 16));
  s += rect(546, 250, 336, 116, 14, '#f6f8fc', '#d6dde8', 1.5) + L(562, 272, 'Example', 16, { weight: 900 }) + t(574, 308, '5′', 16, { color: RED, weight: 900 }) + ['U', 'G', 'G'].map((b, i) => tile(604 + i * 30, 308, b, 28, 28, 18)).join('') + t(694, 308, '3′', 16, { color: RED, weight: 900 }) + arrow(712, 308, 748, 308) + L(758, 308, 'Tryptophan', 16, { weight: 900 }) + L(562, 344, 'U in the center, then G, then G', 15.5); must(aa('UGG'), 'Trp', 'UGG');
  s += rect(546, 386, 26, 22, 5, '#d7efdf', '#8fa6b8', 1.4) + L(582, 397, 'AUG: methionine, and the start signal', 15.5) + rect(546, 418, 26, 22, 5, '#f9d5d0', '#8fa6b8', 1.4) + L(582, 429, 'UAA, UAG, UGA: stop signals', 15.5) + L(546, 466, 'Serine, arginine and leucine appear', 15.5, { color: MUTED }) + L(546, 486, 'in two places.', 15.5, { color: MUTED });
  save('codon-wheel', W, H, s); }

/* ---------- elongation in four steps (12.6) ---------- */
{ const W = 900, H = 520, M_ = 'AUGGCUAAUGAAUGCUUUGUCCGUAAGCC', cod = M_.match(/.../g), names = ['Met', 'Ala', 'Asn', 'Glu', 'Cys', 'Phe', 'Val', 'Arg', 'Lys']; names.forEach((a, i) => must(aa(cod[i]), a, cod[i]));
  const d = 20, gap = 8, pit = 68, win = [3, 4, 5, 6, 7], ch = names.slice(0, 6); let s = title('Elongation: adding one amino acid to the chain');
  const pan = (px, py, k, ttl, f) => { const X = px + 94, x = i => X + (i - 3) * pit, ym = py + 190, ya = py + 166; let q = rect(px, py, 434, 232, 14, '#fff', '#d6dde8', 1.5) + num(px + 20, py + 20, k) + L(px + 40, py + 20, ttl, 16.5, { weight: 900 }); q += f(x, ym, ya); return q; };
  const base = (x, ym, P) => ribo(x(P) - 48, ym - 14, pit + 96, 114, 27, 25) + line(x(3) - 44, ym + 15, x(7) + 38, ym + 15, 6, '#3b4a63') + codonRow(x(3), ym, win.map(i => cod[i]).join(''), d, gap, 15) + t(x(3) - 58, ym + 13, '5′', 16, { color: RED, weight: 900 }) + t(x(7) + 52, ym + 13, '3′', 16, { color: RED, weight: 900 }) + t(x(P), ym + 25, 'P', 16, { color: GREEN, weight: 900 }) + t(x(P + 1), ym + 25, 'A', 16, { color: GREEN, weight: 900 });
  const chain = (n, X, Y) => { const p = [[0, 0], [-33, -15], [-69, -21], [-104, -17], [-135, -2], [-163, 18]], L_ = ch.slice(0, n).reverse(); if (n > 5) p.splice(0, 6, [0, 0], [-33, -14], [-67, -23], [-102, -26], [-137, -23], [-171, -14]); return L_.slice(1).map((_, i) => line(X + p[i][0], Y + p[i][1], X + p[i + 1][0], Y + p[i + 1][1], 3)).join('') + L_.map((a, i) => bead(X + p[i][0], Y + p[i][1], a, AAK[a], 17)).join(''); };
  const an = i => comp(cod[i], true), hh = 88;
  s += pan(10, 42, 'a', 'The next tRNA arrives', (x, ym, ya) => base(x, ym, 4) + trna(x(4), ya, an(4), d, hh) + chain(5, x(4), ya - hh - 4) + trna(x(7) + 4, ya - 26, an(5), d, hh - 4) + bead(x(7) + 4, ya - 26 - hh, 'Phe', AAK.Phe, 17) + bend([x(7) - 32, ya - 40], [x(6) + 14, ya - 52], [x(5) + 16, ya - 44], [x(5) + 2, ya - 12]));
  s += pan(456, 42, 'b', 'A peptide bond forms', (x, ym, ya) => base(x, ym, 4) + trna(x(4), ya, an(4), d, hh) + trna(x(5), ya, an(5), d, hh) + line(x(4), ya - hh - 4, x(5), ya - hh - 4, 5, '#c2452d') + chain(5, x(4), ya - hh - 4) + bead(x(5), ya - hh - 4, 'Phe', AAK.Phe, 17) + L(x(6) - 6, ya - hh - 34, 'new peptide bond', 15, { color: '#a5361f', weight: 900 }) + bend([x(6) - 10, ya - hh - 34], [x(5) - 10, ya - hh - 40], [x(4) + 38, ya - hh - 38], [x(4) + 34, ya - hh - 10], { c: '#a5361f' }));
  s += pan(10, 280, 'c', 'The empty tRNA leaves', (x, ym, ya) => base(x, ym, 4) + trna(x(3) - 14, ya - 8, an(4), d, hh - 18, { empty: 1, fill: '#eef3f6' }) + trna(x(5), ya, an(5), d, hh) + chain(6, x(5), ya - hh - 4) + bend([x(4) + 10, ya - 6], [x(4) + 6, ya - 34], [x(4) - 8, ya - 46], [x(3) + 24, ya - 40]) + L(x(6) - 6, ya - hh + 2, 'the chain is now', 15) + L(x(6) - 6, ya - hh + 21, 'on the Phe tRNA', 15));
  s += pan(456, 280, 'd', 'The ribosome moves one codon', (x, ym, ya) => base(x, ym, 5) + trna(x(5), ya, an(5), d, hh) + chain(6, x(5), ya - hh - 4) + trna(x(7) + 16, ya - 34, an(6), d, hh - 14) + bead(x(7) + 16, ya - 24 - hh, 'Val', AAK.Val, 17) + bend([x(7) - 14, ya - 46], [x(6) + 34, ya - 58], [x(6) + 14, ya - 46], [x(6) + 2, ya - 12]) + arrow(x(3) - 8, ya - 30, x(4) + 6, ya - 30, { c: GREEN, w: 4 }));
  save('elongation-four-steps', W, H, s); }

/* ---------- mutations (12.7) ---------- */
{ const W = 900, H = 520; let s = title('Three types of mutation'); const d = 22, gap = 9, pit = d * 3 + gap;
  const pan = (px, py, ttl, sub, dna, aas, changed, hl, arrowTxt) => { const X = px + 118 + d / 2, m = comp(dna, true), c = m.match(/.../g); let q = rect(px, py, 434, 232, 14, '#fff', '#d6dde8', 1.5) + L(px + 14, py + 22, ttl, 17, { weight: 900, color: PURPLE }) + L(px + 14, py + 45, sub, 15);
    [...dna].forEach((b, i) => { const x = X + i * d + Math.floor(i / 3) * gap; q += tile(x, py + 88, b, 20, 24, 15.5, i === hl) + line(x, py + 102, x, py + 112, 2, '#9aa8ba') + tile(x, py + 126, m[i], 20, 24, 15.5, i === hl); if (i === hl) q += head(x, py + 74, 90, '#8a6a00', 13); });
    c.forEach((k, i) => { must(aa(k), aas[i], ttl + ' ' + k); const x = X + i * pit + d, ch = changed.includes(i); q += line(x - 32, py + 144, x + 32, py + 144, 2.4, MUTED) + (i ? line(x - pit + 27, py + 176, x - 27, py + 176, 3) : '') + rect(x - 28, py + 159, 56, 34, 17, ch ? HL : '#dbe8f6', ch ? '#8a6a00' : '#5f7893', ch ? 2.8 : 1.8) + t(x, py + 176, aas[i], 16, { color: INK, weight: 900 }) + (ch ? t(x, py + 209, 'changed', 15, { color: '#6f5210' }) : ''); });
    const xe = X + 11 * d + 3 * gap + 23; return q + L(px + 12, py + 88, 'DNA', 15.5, { weight: 900 }) + t(px + 101, py + 88, '3′', 16, { color: RED, weight: 900 }) + t(xe, py + 88, '5′', 16, { color: RED, weight: 900 }) + L(px + 12, py + 126, 'mRNA', 15.5, { weight: 900 }) + t(px + 101, py + 126, '5′', 16, { color: RED, weight: 900 }) + t(xe, py + 126, '3′', 16, { color: RED, weight: 900 }) + L(px + 12, py + 167, 'amino', 15.5, { weight: 900 }) + L(px + 12, py + 185, 'acids', 15.5, { weight: 900 }); };
  const nor = 'AAAATGCTTCTC', next = 'C', sub = nor.slice(0, 6) + 'T' + nor.slice(7), ins = (nor.slice(0, 6) + 'C' + nor.slice(6)).slice(0, 12), del = (nor.slice(0, 3) + nor.slice(4) + next).slice(0, 12); must(sub, 'AAAATGTTTCTC', 'sub'); must(ins, 'AAAATGCCTTCT', 'ins'); must(del, 'AAATGCTTCTCC', 'del');
  s += pan(10, 42, 'Normal gene', 'The template strand of DNA is shown.', nor, ['Phe', 'Tyr', 'Glu', 'Glu'], [], -1);
  s += pan(456, 42, 'Substitution (point mutation)', 'C is replaced by T: one codon changes.', sub, ['Phe', 'Tyr', 'Lys', 'Glu'], [2], 6);
  s += pan(10, 280, 'Insertion', 'An extra C goes in: every later codon shifts.', ins, ['Phe', 'Tyr', 'Gly', 'Arg'], [2, 3], 6);
  s += pan(456, 280, 'Deletion', 'An A is lost here: every later codon shifts.', del, ['Phe', 'Thr', 'Lys', 'Arg'], [1, 2, 3], -1);
  { const x = 456 + 118 + 3 * d + gap / 2; s += `<path d="M${x} ${280 + 72}L${x - 9} ${280 + 58}H${x + 9}z" fill="#8a6a00"/>` + line(x, 280 + 74, x, 280 + 140, 2.6, '#8a6a00').replace('/>', ' stroke-dasharray="5 4"/>'); }
  save('mutations', W, H, s); }

/* ---------- retrovirus life cycle (12.8) ---------- */
{ const W = 900, H = 520; let s = title('Life cycle of a retrovirus') + `<path d="M12 162H888V490Q888 510 868 510H32Q12 510 12 490z" fill="#fff9ec" stroke="#e6d7ae" stroke-width="1.5"/>`;
  const RNA = '#b5493f', DNA = '#2c5f9c', wav = (x, y, n = 3, c = RNA, w = 3) => P_(`M${x} ${y}` + [...Array(n)].map((_, i) => `q5 ${i % 2 ? 8 : -8} 10 0`).join(''), c, w);
  const virus = (x, y, k = 1) => { let q = ''; for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6, c = Math.cos(a), u = Math.sin(a); q += line(x + c * 34, y + u * 34, x + c * 43, y + u * 43, 3, '#6d4a94') + circ(x + c * 45, y + u * 45, 4.4, '#a98ad0', '#6d4a94', 1.4); } return q + circ(x, y, 34, '#eadff7', '#6d4a94', 3) + (k ? `<path d="M${x - 20} ${y - 13}Q${x} ${y - 24} ${x + 20} ${y - 13}L${x + 13} ${y + 17}Q${x} ${y + 24} ${x - 13} ${y + 17}z" fill="#ffe3a3" stroke="#b98a28" stroke-width="2"/>` + wav(x - 14, y - 6, 3) + wav(x - 11, y + 6, 2) : ''); };
  s += `<g transform="translate(0 162) rotate(-90)">${bilayer(0, 12, 888)}</g>`;
  s += L(700, 24, 'Outside the cell', 16, { weight: 900, color: MUTED }) + L(28, 492, 'Cytoplasm', 16, { weight: 900, color: MUTED });
  s += virus(96, 88) + num(164, 60, 1) + L(184, 60, 'The virus binds to', 15.5) + L(184, 79, 'the cell membrane.', 15.5);
  s += arrow(96, 140, 96, 212) + num(126, 212, 2) + L(146, 212, 'Its RNA goes in.', 15.5) + wav(66, 232, 6) + L(134, 236, 'viral RNA', 15, { color: RNA });
  s += arrow(96, 248, 96, 326) + num(126, 276, 3) + L(146, 268, 'Reverse transcriptase', 15.5, { weight: 900 }) + L(146, 287, 'copies RNA into DNA.', 15.5);
  s += wav(66, 342, 6, DNA) + wav(66, 352, 6, DNA) + t(96, 376, 'viral DNA', 15, { color: DNA });
  // nucleus
  s += rect(236, 332, 424, 164, 60, '#efe8f8', '#8a6fb8', 3) + rect(244, 340, 408, 148, 52, '#f7f3fc', '#8a6fb8', 2) + rect(232, 340 + 24, 18, 40, 0, '#fff9ec', '#fff9ec', 0) + rect(646, 364, 18, 40, 0, '#fff9ec', '#fff9ec', 0) + [360, 408].map(y => rect(228, y - 7, 26, 14, 6, '#b4c8ee', '#4f6fa8', 1.6) + rect(642, y - 7, 26, 14, 6, '#b4c8ee', '#4f6fa8', 1.6)).join('');
  s += L(290, 358, 'Nucleus', 16, { weight: 900, color: PURPLE }) + bend([136, 348], [170, 350], [250, 370], [308, 410], { c: INK, w: 3 });
  const hx = (x, w, c, c2, n) => { let a = '', b = ''; for (let i = 0; i <= 60; i++) { const X = x + w * i / 60, u = 9 * Math.sin(i / 60 * Math.PI * n); a += (i ? 'L' : 'M') + r1(X) + ' ' + r1(428 + u); b += (i ? 'L' : 'M') + r1(X) + ' ' + r1(428 - u); } return P_(a, c, 4) + P_(b, c2, 4); };
  s += rect(312, 414, 112, 28, 13, HL, HL_ST, 1.6) + hx(262, 56, '#7b8798', '#a9b3c0', 2) + hx(318, 100, DNA, '#7fb0e0', 4) + hx(418, 196, '#7b8798', '#a9b3c0', 7) + num(282, 464, 4) + L(302, 464, 'Integrase joins viral DNA to host DNA.', 15.5) + t(368, 402, 'viral DNA', 15, { color: DNA }) + t(520, 402, 'host DNA', 15, { color: '#5a6478' });
  // out
  s += bend([426, 414], [470, 368], [560, 372], [688, 384], { c: INK, w: 3 }) + wav(696, 384, 6) + L(764, 384, 'viral RNA', 15, { color: RNA }) + num(696, 424, 5) + L(716, 416, 'The cell makes viral', 15.5) + L(716, 435, 'RNA and proteins.', 15.5);
  s += arrow(726, 366, 726, 312) + virus(726, 254) + num(792, 238, 6) + L(812, 230, 'New', 15.5) + L(812, 249, 'viruses', 15.5) + L(812, 268, 'form.', 15.5) + arrow(726, 204, 726, 142) + virus(726, 88) + num(790, 70, 7) + L(810, 62, 'They', 15.5) + L(810, 81, 'leave.', 15.5);
  s += rect(380, 212, 252, 92, 14, '#fff', '#d6dde8', 1.5) + L(396, 234, 'Usual direction:', 15.5) + L(396, 253, 'DNA to RNA to protein', 15.5, { weight: 900 }) + L(396, 274, 'Retrovirus, step 3:', 15.5) + L(396, 293, 'RNA to DNA', 15.5, { weight: 900, color: '#a5361f' });
  save('retrovirus-cycle', W, H, s); }

/* ---------- recombinant DNA (12.9) ---------- */
{ const W = 900, H = 520, GN = '#e8963c', GL = '#a55b10', PL = '#4f7fc0'; let s = title('Recombinant DNA: cut, paste, copy, express'); const pan = (px, py, n, ttl) => rect(px, py, 434, 232, 14, '#fff', '#d6dde8', 1.5) + num(px + 20, py + 20, n) + L(px + 40, py + 20, ttl, 16.5, { weight: 900 });
  const arc = (cx, cy, r, a0, a1, c, w) => { const p = a => [cx + r * Math.cos(a * Math.PI / 180), cy + r * Math.sin(a * Math.PI / 180)].map(r1).join(' '); return P_(`M${p(a0)}A${r} ${r} 0 ${a1 - a0 > 180 ? 1 : 0} 1 ${p(a1)}`, c, w).replace('linecap="round"', 'linecap="butt"'); };
  const ring = (cx, cy, r, gene, w = 5) => arc(cx, cy, r, -40, 220, PL, w) + arc(cx, cy, r - w - 3, -40, 220, PL, w) + (gene ? arc(cx, cy, r, 220, 320, GN, w + 1) + arc(cx, cy, r - w - 3, 220, 320, GN, w + 1) : gene === null ? '' : arc(cx, cy, r, 220, 320, PL, w) + arc(cx, cy, r - w - 3, 220, 320, PL, w));
  // open plasmid: outer strand longer on one side, inner strand longer on the other (sticky ends)
  const open = (cx, cy, r) => arc(cx, cy, r, -40, 200, PL, 5) + arc(cx, cy, r - 8, -20, 220, PL, 5);
  const frag = (x, y) => line(x, y, x + 78, y, 6, GN) + line(x + 20, y + 9, x + 98, y + 9, 6, GN);
  // 1 cut
  { const x = 10, y = 42; s += pan(x, y, 1, 'Cut: a restriction enzyme'); const top = 'GAATTC'; must(comp(top), [...top].reverse().join(''), 'EcoRI site is a palindrome'); [...top].forEach((b, i) => s += tile(x + 52 + i * 24, y + 62, b, 22, 24, 15.5) + tile(x + 52 + i * 24, y + 100, comp(b), 22, 24, 15.5));
    s += t(x + 26, y + 62, '5′', 16, { color: RED, weight: 900 }) + t(x + 198, y + 62, '3′', 16, { color: RED, weight: 900 }) + t(x + 26, y + 100, '3′', 16, { color: RED, weight: 900 }) + t(x + 198, y + 100, '5′', 16, { color: RED, weight: 900 }) + P_(`M${x + 64} ${y + 44}V${y + 81}H${x + 160}V${y + 118}`, '#c2452d', 3.4, ' stroke-dasharray="6 5"') + L(x + 214, y + 62, 'The cut is staggered. It', 15) + L(x + 214, y + 81, 'leaves sticky ends: short', 15) + L(x + 214, y + 100, 'single strands (AATT).', 15);
    s += frag(x + 40, y + 164) + t(x + 89, y + 194, 'human insulin gene', 15, { color: GL }) + t(x + 89, y + 213, 'with sticky ends', 15, { color: GL }) + open(x + 252, y + 182, 34) + L(x + 298, y + 160, 'plasmid (circle', 15, { color: PL.replace('4f7fc0', '2c5f9c') }) + L(x + 298, y + 179, 'of bacterial DNA),', 15, { color: BLUE }) + L(x + 298, y + 198, 'cut open by the', 15, { color: BLUE }) + L(x + 298, y + 217, 'same enzyme', 15, { color: BLUE }); }
  // 2 paste
  { const x = 456, y = 42; s += pan(x, y, 2, 'Paste: DNA ligase'); s += frag(x + 38, y + 70) + t(x + 87, y + 100, '+', 20) + open(x + 87, y + 156, 40) + arrow(x + 152, y + 130, x + 250, y + 130) + t(x + 200, y + 110, 'DNA ligase', 15.5, { weight: 900 }) + ring(x + 330, y + 122, 52, true) + t(x + 330, y + 50, 'gene', 15.5, { color: GL, weight: 900 }) + t(x + 330, y + 122, 'plasmid', 15, { color: BLUE }) + t(x + 330, y + 196, 'recombinant DNA', 16, { weight: 900 }) + L(x + 14, y + 217, 'Sticky ends pair, then ligase joins the backbones.', 15); }
  // 3 copy
  const bac = (cx, cy, k) => rect(cx - 50 * k, cy - 27 * k, 100 * k, 54 * k, 27 * k, '#e2f3ea', '#4f9f7a', 2.6) + P_(`M${cx - 34 * k} ${cy + 3 * k}q${7 * k} ${-16 * k} ${14 * k} 0t${14 * k} 0`, '#7b8798', 3) + ring(cx + 24 * k, cy, 15 * k, true, 2.6);
  { const x = 10, y = 280; s += pan(x, y, 3, 'Copy: bacteria divide'); s += ring(x + 48, y + 72, 25, true, 4) + bend([x + 78, y + 72], [x + 96, y + 74], [x + 104, y + 84], [x + 112, y + 98]) + bac(x + 118, y + 132, 1) + t(x + 118, y + 178, 'one cell', 15) + arrow(x + 178, y + 132, x + 214, y + 132) + bac(x + 262, y + 94, .84) + bac(x + 262, y + 164, .84) + arrow(x + 312, y + 132, x + 346, y + 132) + [62, 106, 150, 194].map(q => bac(x + 390, y + q - 6, .7)).join('') + L(x + 14, y + 214, 'Every new cell gets the recombinant plasmid.', 15); }
  // 4 express
  { const x = 456, y = 280; s += pan(x, y, 4, 'Express: the cell makes the protein'); s += rect(x + 24, y + 50, 386, 132, 60, '#e2f3ea', '#4f9f7a', 2.6) + line(x + 58, y + 104, x + 126, y + 104, 6, GN) + line(x + 58, y + 113, x + 126, y + 113, 6, GN) + t(x + 92, y + 136, 'gene', 15.5, { color: GL, weight: 900 }) + arrow(x + 138, y + 108, x + 180, y + 108) + P_(`M${x + 192} ${y + 108}q8 -13 16 0t16 0 16 0`, '#3b4a63', 4.4) + t(x + 216, y + 136, 'mRNA', 15.5, { weight: 900 }) + arrow(x + 252, y + 108, x + 294, y + 108) + [0, 1, 2, 3, 4].map(i => bead(x + 312 + i * 17, y + 108 + (i % 2 ? 9 : -5), '', i, 10)).join('') + t(x + 344, y + 140, 'insulin', 15.5, { weight: 900 }) + it(x + 158, y + 80, 'transcription', {}) + it(x + 284, y + 80, 'translation') + L(x + 14, y + 214, 'The insulin is collected and purified.', 15); }
  save('recombinant-dna', W, H, s); }

/* ---------- PCR (12.9) ---------- */
{ const W = 900, H = 520, OLD = '#3b4a63', NEW = '#e8963c', PR = '#7a55ad'; let s = title('Polymerase chain reaction (PCR)');
  const tk = (x0, x1, y, dir, c) => { let q = ''; for (let x = x0 + 8; x < x1 - 2; x += 14) q += line(x, y + dir * 4, x, y + dir * 12, 2.6, c); return q; }, st = (x0, x1, y, dir, c) => tk(x0, x1, y, dir, c) + line(x0, y, x1, y, 6, c);
  const e5 = (x, y, v) => t(x, y, v, 16, { color: RED, weight: 900 }), pan = (px, n, a, b) => rect(px, 42, 288, 238, 14, '#fff', '#d6dde8', 1.5) + num(px + 20, 62, n) + L(px + 40, 62, a, 16.5, { weight: 900 }) + R_(px + 276, 62, b, 15.5, { color: '#a5361f', weight: 900 });
  s += pan(10, 1, 'Denature', 'about 95 °C') + pan(306, 2, 'Anneal', 'about 55 °C') + pan(602, 3, 'Extend', 'about 72 °C'); const yT = 118, yB = 206;
  const temps = (x) => st(x + 38, x + 250, yT, 1, OLD) + st(x + 38, x + 250, yB, -1, OLD) + e5(x + 22, yT, '5′') + e5(x + 266, yT, '3′') + e5(x + 22, yB, '3′') + e5(x + 266, yB, '5′');
  s += temps(10) + arrow(154, 150, 154, 132, { c: MUTED, w: 2.6, h: 10 }) + arrow(154, 172, 154, 190, { c: MUTED, w: 2.6, h: 10 }) + L(24, 240, 'Heat breaks the hydrogen', 15) + L(24, 260, 'bonds. The strands separate.', 15);
  // the primer pairs with the 3' end of each template
  s += temps(306) + st(306 + 194, 306 + 250, yT + 19, -1, PR) + st(306 + 38, 306 + 94, yB - 19, 1, PR) + t(306 + 162, yT + 28, 'primer', 15, { color: PR, weight: 900 }) + t(306 + 126, yB - 28, 'primer', 15, { color: PR, weight: 900 }) + e5(306 + 268, yT + 22, '5′') + e5(306 + 20, yB - 21, '5′') + L(320, 240, 'Short primers pair with the', 15) + L(320, 260, 'ends of the DNA segment.', 15);
  s += temps(602) + st(602 + 194, 602 + 250, yT + 19, -1, PR) + st(602 + 38, 602 + 94, yB - 19, 1, PR) + st(602 + 92, 602 + 194, yT + 19, -1, NEW) + st(602 + 94, 602 + 196, yB - 19, 1, NEW) + head(602 + 78, yT + 19, 180, NEW, 16) + head(602 + 210, yB - 19, 0, NEW, 16) + e5(602 + 62, yT + 21, '3′') + e5(602 + 226, yB - 21, '3′') + e5(602 + 268, yT + 22, '5′') + e5(602 + 20, yB - 21, '5′') + t(602 + 144, 162, 'new DNA', 15, { color: '#a55b10', weight: 900 }) + L(616, 240, 'DNA polymerase adds', 15) + L(616, 260, 'nucleotides, 5′ to 3′.', 15);
  // doubling
  s += rect(10, 290, 880, 220, 14, '#f6f8fc', '#d6dde8', 1.5) + L(24, 310, 'Each cycle doubles the DNA', 16.5, { weight: 900 }); const cy = 392;
  const mol = (x, y, a, b, w = 62) => line(x - w / 2, y - 5, x + w / 2, y - 5, 5, a ? OLD : NEW) + line(x - w / 2, y + 5, x + w / 2, y + 5, 5, b ? OLD : NEW); let gen = [[1, 1]]; const X = [72, 236, 400, 598], sp = [0, 60, 36, 36];
  for (let k = 0; k < 4; k++) { gen.forEach((m, i) => s += k < 3 ? mol(X[k], cy + (i - (gen.length - 1) / 2) * sp[k], ...m) : mol(X[3] + (i < 4 ? -38 : 38), cy + (i % 4 - 1.5) * sp[3], ...m)); must(gen.length, 2 ** k, 'copies'); s += t(X[k], 480, k ? `${2 ** k} copies` : '1 molecule', 16, { weight: 900 }) + (k ? it((X[k - 1] + 46 + X[k] - (k > 2 ? 86 : 46)) / 2, cy - 18, 'cycle ' + k) + arrow(X[k - 1] + 46, cy, X[k] - (k > 2 ? 86 : 46), cy) : ''); gen = gen.flatMap(([a, b]) => [[a, 0], [0, b]]); }
  s += arrow(X[3] + 86, cy, 744, cy, { dash: 1 }) + t(820, cy - 24, '30 cycles:', 16) + t(820, cy, 'about 1 billion', 16.5, { weight: 900, color: PURPLE }) + t(820, cy + 24, 'copies', 16.5, { weight: 900, color: PURPLE });
  s += line(330, 309, 362, 309, 5, OLD) + L(372, 309, 'original strand', 15) + line(510, 309, 542, 309, 5, NEW) + L(552, 309, 'new strand', 15);
  save('pcr', W, H, s); }

const dir = process.argv[2] || path.join(__dirname, '..', 'figures', 'batchGD'); fs.mkdirSync(dir, { recursive: true });
for (const [k, v] of Object.entries(OUT)) fs.writeFileSync(path.join(dir, k + '.svg'), v); console.log(Object.keys(OUT).length, 'figures');
