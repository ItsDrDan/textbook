// Changed questions in the real Try It widget at phone width, from the local files (drafts/bank over bank/). No outside network.
// Usage: node check_bank.js <batch>   Answers each question with the keyed choice, and saves before/after pictures of changed drawings.
const NM = '/Users/dan/Desktop/Study Games/github/node_modules/';
const { chromium } = require(NM + 'playwright'); const fs = require('fs'), path = require('path');
const D = __dirname, ROOT = path.join(D, '../../..'), n = process.argv[2], log = JSON.parse(fs.readFileSync(`${D}/batch${n}_bank.json`, 'utf8'));
const type = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png' };
const drawn = l => JSON.stringify([l.old.s, l.old.cs, l.old.f]) !== JSON.stringify([l.new.s, l.new.cs, l.new.f]);
(async () => {
  const b = await chromium.launch(); let ok = 0; const bad = []; fs.mkdirSync(`${D}/shots`, { recursive: true });
  const page = async over => {
    const ctx = await b.newContext({ viewport: { width: 390, height: 1100 }, deviceScaleFactor: 1.5 });
    await ctx.route('**/*', r => {
      const u = new URL(r.request().url()); if (u.host !== 'book.test') return r.abort();
      const rel = decodeURIComponent(u.pathname).replace(/^\/textbook\//, ''), d = `${D}/${rel}`, f = over && /^(bank|js|t)\/|^anim/.test(rel) && fs.existsSync(d) ? d : path.join(ROOT, rel);
      return fs.existsSync(f) ? r.fulfill({ path: f, contentType: type[path.extname(f)] || 'application/octet-stream' }) : r.fulfill({ status: 404, body: '' });
    });
    return ctx.newPage();
  };
  const pn = await page(true), po = await page(false);
  for (const l of log) {
    for (const [k, p] of [['new', pn], ['old', po]]) {
      if (k === 'old' && !drawn(l)) continue;
      const errs = []; const on = e => errs.push(String(e).slice(0, 120)); p.on('pageerror', on);
      try {
        await p.goto(`http://book.test/textbook/practice.html?ids=${l.id}&key=t${k}${l.id}&preview=1`); await p.waitForSelector('.fbx-opt', { timeout: 8000 });
        const r = await p.evaluate(() => {
          const g = s => document.querySelector(s), q = g('.fbx-q').textContent.trim().slice(0, 60); const wide = document.documentElement.scrollWidth > innerWidth + 2;
          g('.fbx-hintb').click(); const hint = g('.fbx-hint').textContent.length; g('.fbx-opt[data-k="0"]').click(); g('.fbx-check').click(); const fb = g('.fbx-fb').textContent;
          return { q, wide, hint, good: fb.includes('Correct!'), undef: /undefined|NaN/.test(fb + q) };
        });
        if (k === 'new') { if (r.good && r.hint > 5 && !r.wide && !r.undef && !errs.length) ok++; else bad.push({ id: l.id, r, errs }); }
        if (drawn(l)) await p.screenshot({ path: `${D}/shots/${l.id}-${k}.jpg`, type: 'jpeg', quality: 70, fullPage: true });
      } catch (e) { bad.push({ id: l.id, k, e: String(e).slice(0, 150) }); }
      p.off('pageerror', on);
    }
    const o = l.new; if (o.c.length !== l.old.c.length || !o.w || !o.h || new Set(o.c).size !== o.c.length || (o.x || []).slice(1).filter(Boolean).length < o.c.length - 1) bad.push({ id: l.id, text: 'choices or reasons missing' });
  }
  await b.close(); console.log('changed questions', log.length, '| answered right in the widget', ok, '| problems', bad.length); bad.forEach(x => console.log(JSON.stringify(x)));
})();
