// OpenStax-style molar-mass sums in js/fbx.js: node tools/check-mathfmt.js
// Runs fbx.js's own fbxW over the explanation (w) of every item in bank/*.json, with the shared games/brand/mathfmt.v1.js
// set up the way fbx.js sets it up, and again with a host page's own settings (italic variables P V n T R).
// Fails if the wording changes (ddMath.verify), an equation line is empty, a letter is set in italic,
// an explanation WITHOUT an atomic-mass product changes, or one WITH it does not get its centered line.
const fs = require('fs'), path = require('path');
const ddMath = require('../../games/brand/mathfmt.v1.js');
const src = fs.readFileSync(path.join(__dirname, '..', 'js', 'fbx.js'), 'utf8');
const pick = re => { const m = src.match(re); if (!m) { console.log('FAIL: not found in js/fbx.js:', re); process.exit(1); } return m[0]; };
const code = pick(/^const FBX_MM=.*$/m) + '\n' + pick(/^function fbxW\(w\)\{.*$/m) + '\nreturn {FBX_MM, fbxW};';
const window = { ddMath }; const { FBX_MM, fbxW } = new Function('window', code)(window);
const bankDir = path.join(__dirname, '..', 'bank');
let n = 0, mm = 0, eqs = 0, fail = 0; const bad = m => { fail++; if (fail <= 25) console.log('FAIL', m); };
for (const [label, cfg] of [['fbx settings', { vars: [], chem: true }], ['host with variables', { vars: ['P', 'V', 'n', 'T', 'R'], chem: true }]]) {
  ddMath.config(cfg);
  for (const f of fs.readdirSync(bankDir).filter(f => f.endsWith('.json')).sort()) {
    const d = JSON.parse(fs.readFileSync(path.join(bankDir, f), 'utf8')); const items = Array.isArray(d) ? d : (d.items || d.questions || []);
    for (const it of items) {
      const w = it && it.w; if (typeof w !== 'string' || !w) continue; n++;
      const o = fbxW(w), v = ddMath.verify(w, o), id = `${label} ${f} ${it.id}`;
      if (v.length) bad(`${id}: ${v.join('; ')}`);
      if (/<span class="dd-eq">\s*(<span class="dd-nw">\s*<\/span>)?\s*<\/span>/.test(o)) bad(`${id}: empty equation`);
      if (/<i class="dd-v">/.test(o)) bad(`${id}: italic letter`);
      if (FBX_MM.test(w)) { mm++; if (!/class="dd-eq"/.test(o)) bad(`${id}: molar-mass sum not centered`); }
      else if (o !== w) bad(`${id}: changed but has no molar-mass sum`);
      eqs += (o.match(/class="dd-eq"/g) || []).length;
    }
  }
}
console.log(`mathfmt (fbx.js): ${n} explanations checked (2 settings), ${mm} molar-mass sums, ${eqs} centered lines, ${fail} failures`);
process.exit(fail ? 1 : 0);
