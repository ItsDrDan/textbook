/* Batch GJ: three older word maps redrawn (11.7.2, 13.7.2, 15.9.1). Each is short enough that its labels print at 6 pt or more under LibreTexts' 3 inch limit.
   node tools/batchGJ_draw.js [outdir] -> figures/batchGJ/*.svg. Alt text: batchGJ_alts.json. */
const fs = require('fs'), path = require('path');
const Z = require('./batchFZ_draw.js'), G = require('./glycolysis.js'), PF = require('./printfix.js'), B = require('./batchGB_draw.js'), K = require('./batchGH_draw.js'), ALT = require('./batchGJ_alts.json');
const { line, textW, svgWrap, INK, MUTED } = G.H, { t, sweep } = Z, { L, title, rect, arrow, bend, mito, ov } = B, { it, enz, ON } = K, OUT = {};
const save = (n, W, H, s) => { OUT[n] = PF.fixSvg(svgWrap(W, H, s, ALT[n])); };
const node = (x, y, rows, w0, c = ['#fff', '#8fa6b8', INK]) => { const w = w0 || Math.max(...rows.map(q => textW(q, 15.5))) + 24, h = rows.length * 20 + 14; return rect(x - w / 2, y - h / 2, w, h, 11, c[0], c[1]) + rows.map((q, i) => t(x, y + (i - (rows.length - 1) / 2) * 20, q, 15.5, { weight: 900, color: c[2] })).join(''); };
const GR = ['#d9f0e3', '#5fa882', '#1c5c3c'], PU = ['#efe4f7', '#a986c4', '#5b3a72'], AM = ['#fff3d6', '#d9b75c', '#6f5210'];
const num = (x, y, n) => `<circle cx="${x}" cy="${y}" r="13" fill="#eef2f8" stroke="#9fb0c8" stroke-width="1.6"/>` + t(x, y, String(n), 14.5, { weight: 900 });
const names = (x, y, rows, o = {}) => rows.map((q, i) => it(x, y + i * 18, q, Object.assign({}, o))).join('');

/* 1. where the urea cycle happens (15.9.1) */
{ const W = 900, H = 480; let s = title('The urea cycle: where each step happens') + rect(10, 46, 880, 426, 18, '#f4f7fc', '#cfd9e8', 1.5);
  s += mito(22, 58, 474, 462, [110, 250, 390], [110, 215, 320], 14, 14) + L(58, 114, 'Mitochondrion', 16, { weight: 900, color: '#8a4a1a' }) + L(796, 70, 'Cytosol', 16, { weight: 900, color: '#3b4a63' });
  s += node(136, 156, ['NH_4^+ + HCO_3^−'], 150, PU) + arrow(110, 175, 110, 304) + node(124, 332, ['Carbamoyl', 'phosphate'], 110);
  s += names(124, 206, ['carbamoyl phosphate', 'synthetase (ligase)'], { anchor: 'start' }) + t(124, 256, '2 ATP → 2 ADP + Ⓟ_i', 14.5, { anchor: 'start', color: '#8a4a0e' });
  s += node(390, 156, ['Citrulline'], 100) + node(390, 400, ['Ornithine'], 100) + arrow(390, 381, 390, 178) + bend([180, 332], [280, 332], [372, 330], [388, 268]) + sweep([390, 218], [0, -1], [1, 0], { out: 'Ⓟ_i', d: 16, h: 24 }) + num(416, 262, 1) + names(262, 362, ['ornithine trans-', 'carbamoylase', '(transferase)']);
  s += arrow(442, 156, 690, 156) + node(760, 156, ['Arginino-', 'succinate'], 128) + num(500, 184, 2) + names(520, 184, ['argininosuccinate', 'synthetase (ligase)'], { anchor: 'start' }) + sweep([552, 156], [1, 0], [0, -1], { in: 'aspartate', d: 24, h: 34 }) + sweep([645, 156], [1, 0], [0, -1], { in: 'ATP', out: 'AMP + PP_i', d: 36, h: 34 });
  s += arrow(760, 184, 760, 378) + node(760, 400, ['Arginine'], 100) + num(734, 262, 3) + names(712, 254, ['argininosuccinate', 'lyase (lyase)'], { anchor: 'end' }) + sweep([760, 262], [0, 1], [1, 0], { out: 'fumarate', d: 20, h: 24 }) + names(791, 302, ['to the citric', 'acid cycle'], { anchor: 'start' });
  s += arrow(708, 400, 442, 400) + num(536, 374, 4) + names(556, 366, ['arginase', '(hydrolase)'], { anchor: 'start' }) + sweep([626, 400], [-1, 0], [0, 1], { in: 'H_2O', out: 'urea (to the kidneys)', d: 58, h: 32 });
  save('urea-cycle-map', W, H, s); }

/* 2. storing and releasing glucose (13.7.2) */
{ const W = 900, H = 470; let s = title('Glycogen: storing glucose and releasing it') + rect(10, 46, 742, 186, 16, '#eef8f3', '#bfdccb', 1.5) + rect(10, 240, 742, 222, 16, '#fdf1ef', '#e6c7c1', 1.5) + L(24, 68, 'Storing: glycogenesis', 16, { weight: 900, color: '#1c6344' }) + L(24, 261, 'Releasing: glycogenolysis', 16, { weight: 900, color: '#8f3b2c' });
  s += rect(766, 46, 124, 416, 20, '#fff3d6', '#d9b75c', 2.2) + t(828, 243, 'Glycogen', 17, { weight: 900, color: '#6f5210' }) + t(828, 265, '(in the cell)', 14.5, { color: '#6f5210' });
  s += node(70, 152, ['Glucose'], 92, GR) + arrow(118, 152, 194, 152) + node(248, 152, ['Glucose', '6-phosphate'], 106) + arrow(303, 152, 379, 152) + node(433, 152, ['Glucose', '1-phosphate'], 106) + arrow(488, 152, 564, 152) + node(618, 152, ['UDP-', 'glucose'], 106) + arrow(673, 152, 764, 152);
  s += sweep([152, 152], [1, 0], [0, -1], { in: 'ATP', out: 'ADP', d: 25, h: 32 }) + sweep([522, 152], [1, 0], [0, -1], { in: 'UTP', out: 'PP_i', d: 25, h: 32 }) + sweep([710, 152], [1, 0], [0, -1], { out: 'UDP', d: 8, h: 32 });
  s += names(156, 196, ['hexokinase', '(liver: glucokinase)']) + names(341, 196, ['phospho-', 'glucomutase']) + names(526, 196, ['UDP-glucose', 'pyrophosphorylase']) + names(684, 196, ['glycogen synthase,', 'branching enzyme']);
  const y = 326, z = 428;
  s += arrow(764, y, 640, y) + node(550, y, ['Glucose 1-phosphate', '(about 90%)'], 172) + arrow(462, y, 392, y) + node(336, y, ['Glucose', '6-phosphate'], 106) + arrow(281, y, 170, y) + node(94, y, ['Glucose', '(liver, to blood)'], 140, GR);
  s += sweep([706, y], [-1, 0], [0, -1], { in: 'Ⓟ_i', d: 18, h: 26 }) + names(690, y + 24, ['glycogen', 'phosphorylase']) + names(427, y + 38, ['phospho-', 'glucomutase']) + names(226, y + 24, ['glucose 6-', 'phosphatase']) + sweep([230, y], [-1, 0], [0, -1], { in: 'H_2O', out: 'Ⓟ_i', d: 26, h: 26 });
  s += arrow(336, y + 29, 336, z - 28) + node(336, z, ['Glycolysis', '(muscle)'], 106, GR) + arrow(764, z, 603, z) + node(538, z, ['Free glucose', '(about 10%)'], 122, GR) + it(677, z - 22, 'debranching enzyme') + it(677, z + 20, 'at branch points');
  save('glycogen-map', W, H, s); }

/* 3. hormones switch the glycogen enzymes (11.7.2) */
{ const W = 900, H = 480; let s = title('One phosphate group switches both enzymes') + rect(10, 46, 880, 208, 16, '#fdf1ef', '#e6c7c1', 1.5) + rect(10, 264, 880, 208, 16, '#eef8f3', '#bfdccb', 1.5) + L(26, 70, 'Fasting or stress', 17, { weight: 900, color: '#8f3b2c' }) + L(26, 288, 'After a meal', 17, { weight: 900, color: '#1c6344' });
  const Pc = (x, y) => `<circle cx="${x}" cy="${y}" r="14" fill="#fbe0b8" stroke="#c97b22" stroke-width="2"/>` + t(x, y, 'P', 14.5, { color: '#8a4a0e', weight: 900 });
  const en = (x, y, name, on, p) => rect(x - 116, y - 30, 232, 60, 22, on ? '#cfead9' : '#e9ebef', on ? ON : '#8b93a0', on ? 3 : 2) + t(x - 30, y - 10, 'glycogen', 15.5, { weight: 900 }) + t(x - 30, y + 10, name, 15.5, { weight: 900 }) + (p ? Pc(x + 104, y - 26) : '') + rect(x + 42, y - 14, 58, 28, 14, on ? ON : '#6b7482', '#fff', 2) + t(x + 71, y, on ? 'ON' : 'OFF', 15, { color: '#fff', weight: 900 });
  const lane = (y, up) => { const E = 590; let q = up ? ov(98, y, 78, 28, '', '#fff', '#7a5ba8', 15) + t(98, y - 10, 'glucagon or', 15) + t(98, y + 10, 'epinephrine', 15) + arrow(178, y, 206, y) + t(238, y - 10, 'cAMP', 15.5, { weight: 900 }) + t(238, y + 10, 'rises', 15.5, { weight: 900 }) + arrow(268, y, 296, y) + enz(362, y, ['protein', 'kinase A on'], 128) : ov(98, y, 60, 24, 'insulin', '#fff', '#7a5ba8', 16) + arrow(160, y, 296, y) + enz(362, y, ['phosphatases', 'on'], 128);
    q += bend([428, y - 10], [446, y - 14], [444, y - 42], [472, y - 42]) + bend([428, y + 10], [446, y + 14], [444, y + 42], [472, y + 42]);
    return q + en(E, y - 42, 'phosphorylase', up, up) + en(E, y + 42, 'synthase', !up, up) + arrow(712, y, 746, y); };
  s += lane(152, true) + lane(370, false);
  s += t(362, 206, 'adds P to both', 14.5, { color: '#8a4a0e' }) + t(362, 226, 'ATP → ADP', 14.5, { color: '#8a4a0e' }) + t(362, 424, 'remove P from both', 14.5, { color: '#8a4a0e' });
  s += t(818, 126, 'Glycogen is', 16, { weight: 900, color: '#8f3b2c' }) + t(818, 148, 'broken down.', 16, { weight: 900, color: '#8f3b2c' }) + t(818, 174, 'Glucose is', 15) + t(818, 194, 'released.', 15) + t(818, 344, 'Glycogen', 16, { weight: 900, color: '#1c6344' }) + t(818, 366, 'is built.', 16, { weight: 900, color: '#1c6344' }) + t(818, 392, 'Glucose is', 15) + t(818, 412, 'stored.', 15);
  s += L(26, 448, 'P = phosphate group', 14.5, { color: MUTED });
  save('glycogen-hormones', W, H, s); }

const dir = process.argv[2] || path.join(__dirname, '..', 'figures', 'batchGJ'); fs.mkdirSync(dir, { recursive: true });
for (const [k, v] of Object.entries(OUT)) fs.writeFileSync(path.join(dir, k + '.svg'), v); console.log(Object.keys(OUT).length, 'figures');
