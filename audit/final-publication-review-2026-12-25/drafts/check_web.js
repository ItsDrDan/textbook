// Draft pages against live pages at phone width: axe before/after, sideways overflow, broken pictures, label size of batchGV figures.
// Usage: node check_web.js   (no network: only local repo pictures are served)
const NM = '/Users/dan/Desktop/Study Games/github/node_modules/';
const { chromium } = require(NM + 'playwright'); const fs = require('fs'), path = require('path');
const axe = fs.readFileSync(NM + 'axe-core/axe.min.js', 'utf8'), D = __dirname, ROOT = path.join(D, '../../..');
const ids = fs.readdirSync(D + '/pages').map(f => f.slice(0, 6)).sort();
const css = '<style>body{font:16px/1.5 Arial;margin:0 10px}img{max-width:100%}.showprint{display:none}</style>';
const wrap = t => '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>t</title>' + css + '</head><body><main class="mt-content-container"><h1>Page title</h1>' + t + '</main></body></html>';
const ty = { '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.gif': 'image/gif' };
(async () => {
  const b = await chromium.launch(); let i = 0; const out = {}, small = [];
  const run = async () => {
    const x = await b.newContext({ viewport: { width: 390, height: 900 } });
    await x.route('**/*', r => {
      const u = new URL(r.request().url());
      if (u.host === 'itsdrdan.github.io' && u.pathname.startsWith('/textbook/')) {
        const f = path.join(ROOT, decodeURIComponent(u.pathname.slice(10)));
        if (ty[path.extname(f)] && fs.existsSync(f)) return r.fulfill({ path: f, contentType: ty[path.extname(f)] });
      }
      return r.abort();
    });
    const p = await x.newPage();
    while (i < ids.length) {
      const id = ids[i++]; out[id] = {};
      for (const [k, f] of [['before', ROOT + '/pages/live/' + id + '.html'], ['after', D + '/pages/' + id + '.html']]) {
        await p.setContent(wrap(fs.readFileSync(f, 'utf8')), { waitUntil: 'load' });
        await p.evaluate(() => document.querySelectorAll('details').forEach(d => { d.open = true; }));
        await p.waitForTimeout(150); await p.evaluate(axe);
        out[id][k] = await p.evaluate(async () => {
          const r = await axe.run(document, { resultTypes: ['violations'], iframes: false, rules: { 'color-contrast': { enabled: false } }, runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'best-practice'] } });
          return { ax: Object.fromEntries(r.violations.map(v => [v.id, v.nodes.length])), wide: document.documentElement.scrollWidth, broken: [...document.images].filter(m => /batchG[VW]/.test(m.src) && !m.naturalWidth).map(m => m.src) };
        });
      }
      const im = await p.$$eval('img[src*="batchGV"],img[src*="batchGW"]', L => L.map(m => ({ src: m.src.split('/').slice(-2).join('/'), w: m.getBoundingClientRect().width })));
      for (const m of im) {
        const t = fs.readFileSync(ROOT + '/figures/' + m.src, 'utf8'), vb = +t.match(/viewBox="[-\d.]+ [-\d.]+ ([\d.]+)/)[1];
        const z = [...t.matchAll(/font-size="([\d.]+)"/g)].map(v => +v[1]).filter(v => v >= 12.5);
        const px = Math.min(...z) * m.w / vb; if (px < 10) small.push(`${id} ${m.src} shown ${Math.round(m.w)} px, smallest label ${px.toFixed(1)} px`);
      }
    }
    await x.close();
  };
  await Promise.all(Array.from({ length: 8 }, run)); await b.close();
  for (const [id, o] of Object.entries(out)) {
    for (const [r, n] of Object.entries(o.after.ax)) if (n > (o.before.ax[r] || 0)) console.log('AXE WORSE', id, r, o.before.ax[r] || 0, '->', n);
    if (o.after.wide > 392 && o.after.wide > o.before.wide) console.log('WIDE', id, o.before.wide, '->', o.after.wide);
    if (o.after.broken.length) console.log('BROKEN', id, o.after.broken);
  }
  console.log('pages', ids.length, '\nlabels under 10 px on a phone:', small.length); small.forEach(s => console.log(' ', s));
})();
