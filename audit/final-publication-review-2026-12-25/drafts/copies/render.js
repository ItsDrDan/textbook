/* node render.js <folder with copies> <chromium|webkit> : draw and answer every question in each copy. Tracking blocked, preview mode. */
const { chromium, webkit } = require('playwright'), fs = require('fs'), path = require('path'), http = require('http');
const DIR = process.argv[2], EN = process.argv[3], SHOT = process.argv[4];
const TY = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.css': 'text/css', '.png': 'image/png', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, r) => { const f = path.join(DIR, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f.endsWith('/') ? f + 'index.html' : f, (e, b) => { r.writeHead(e ? 404 : 200, { 'content-type': TY[path.extname(f)] || 'text/html' }); r.end(b || ''); }); });
const GAMES = { carbohydrates: 'itsdrdan-carbs-exam-v1', aminoacids: 'itsdrdan-amino-exam-v1', functionalgroups: 'itsdrdan-groups-exam-v1', organicreactions: 'itsdrdan-orgrxn-exam-v1' };
(async () => {
  await new Promise(r => srv.listen(0, r)); const base = 'http://127.0.0.1:' + srv.address().port;
  const br = await (EN === 'webkit' ? webkit : chromium).launch(); let bad = 0;
  const open = async (r, w) => { const c = await br.newContext({ viewport: { width: w || 1200, height: 900 } }); await c.route(/script\.google|googleapis\.com\/(v1|identitytoolkit)|firebase|firestore|google-analytics/, x => x.abort());
    const p = await c.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message)); await p.goto(`${base}/${r}/index.html?preview=1&mute=1`, { waitUntil: 'load' }); await p.waitForTimeout(700); return { c, p, errs }; };
  await Promise.all([...Object.keys(GAMES).map(async r => {
    const { c, p, errs } = await open(r, 390);
    const out = await p.evaluate(() => { const d = JSON.parse(document.getElementById('fbxItems').textContent), bad = []; let n = 0, lab = 0; const box = document.createElement('div'); box.className = 'fbx'; box.style.width = '360px'; document.body.appendChild(box);
      const J = /undefined|NaN|\[object/;
      for (const q of d.items) { n++; try {
        const s = window.FBX.qHTML(q) + [0, 1, 2, 3].map(k => FBX.optHTML(q, k)).join(''); if (J.test(s)) bad.push(q.id + ' bad text');
        (q.f || []).forEach(f => { const h = FBX.figBlock([f]); if (!(f.type === 'eq' ? h.replace(/<[^>]+>/g, '').trim().length > 2 : /<svg|<table/.test(h))) bad.push(q.id + ' empty ' + f.type); });
        const L = q.c.map((x, k) => FBX.optLabel(q, k, 'ABCD'[k])); if (q.c.some(x => String(x).startsWith('§'))) { lab++; if (new Set(L.map(x => String(x).replace(/^.*?: /, ''))).size < 4) bad.push(q.id + ' choices sound alike'); if (L.some((x, k) => !x && String(q.c[k]).startsWith('§'))) bad.push(q.id + ' no label'); }
        const host = document.createElement('div'); box.replaceChildren(host); FBX.mount(host, [q], { topics: d.topics, storageKey: 'test-' + q.id });
        const b = k => host.querySelector(`.fbx-opt[data-k="${k}"]`), go = () => host.querySelector('.fbx-check').click();
        b(1).click(); go(); if (!host.querySelector('.fbx-fb').innerHTML.length || !/Not quite/.test(host.textContent)) bad.push(q.id + ' wrong answer not caught');
        b(0).click(); go(); const t = host.querySelector('.fbx-fb').textContent; if (!/second try/.test(t)) bad.push(q.id + ' right answer not accepted'); if (host.querySelectorAll('.fbx-why li').length !== 3) bad.push(q.id + ' reasons ' + host.querySelectorAll('.fbx-why li').length);
        if (J.test(host.innerHTML)) bad.push(q.id + ' bad text in feedback');
      } catch (e) { bad.push(q.id + ' threw ' + e.message); } }
      Object.keys(localStorage).filter(k => k.startsWith('test-')).forEach(k => localStorage.removeItem(k)); box.remove(); return { n, lab, bad }; });
    /* a student who had a removed question saved */
    const old = await p.evaluate(k => { const d = JSON.parse(document.getElementById('fbxItems').textContent); localStorage.setItem(k, JSON.stringify({ deck: ['fb-3B-0778', d.items[3].id, d.items[4].id], cur: 'fb-3B-0778', stats: {} })); const h = document.createElement('div'); document.body.appendChild(h); try { FBX.mount(h, d.items, { topics: d.topics, storageKey: k }); const ok = h.querySelectorAll('.fbx-opt').length === 4; h.remove(); return ok ? 'ok' : 'no question'; } catch (e) { return 'threw ' + e.message; } }, GAMES[r]);
    bad += out.bad.length + errs.length + (old === 'ok' ? 0 : 1);
    console.log(EN, r, out.n, 'questions;', out.lab, 'with drawn choices; old saved deck:', old, '; problems:', out.bad.slice(0, 8), 'page errors:', errs.slice(0, 3)); await c.close(); }),
  (async () => { const { c, p, errs } = await open('finalexam');
    const o = await p.evaluate(async () => { const bad = []; let n = 0, figs = 0; const J = /undefined|NaN|\[object/;
      for (const k of ['3B', '3A', '1A', '1B', '28A', '28B']) { const B = await (await fetch('data/bank-' + k + '.json')).json(); B.forEach((q, i) => { if (k !== '3B' && !(q.f || []).some(f => ['plot', 'path', 'cycle', 'enzyme'].includes(f.type))) return; n++; try { const s = qHTML(q) + (k === '3B' ? [0, 1, 2, 3].map(j => optHTML(q, j)).join('') : ''); if (J.test(s)) bad.push(k + '-' + i + ' bad text ' + s.match(/.{40}(undefined|NaN|\[object).{20}/)); (q.f || []).forEach(f => { const h = figBlock([f]); if (['plot', 'path', 'cycle', 'enzyme'].includes(f.type)) { figs++; const l = (h.match(/aria-label="([^"]*)"/) || [])[1] || ''; if (l.length < 25) bad.push(k + '-' + i + ' short label ' + f.type + ': ' + l); } if (!(f.type === 'eq' ? h.replace(/<[^>]+>/g, '').trim().length > 2 : /<svg|<table/.test(h))) bad.push(k + '-' + i + ' empty ' + f.type); }); } catch (e) { bad.push(k + '-' + i + ' threw ' + e.message); } }); }
      return { n, figs, bad }; });
    bad += o.bad.length + errs.length; console.log(EN, 'finalexam', o.n, 'questions;', o.figs, 'described figures; problems:', o.bad.length, o.bad.slice(0, 8), 'page errors:', errs.slice(0, 3)); await c.close(); })()]);
  await br.close(); srv.close(); console.log(EN, bad ? 'PROBLEMS ' + bad : 'all clean'); process.exit(bad ? 1 : 0);
})();
