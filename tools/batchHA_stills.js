/* Print pictures for the stepped reaction animations (js/anim-rx.js): a few key moments in one PNG each, figures/anim-rx/*.png.
   Serve the repo, then: NODE_PATH=<node_modules with playwright> node tools/batchHA_stills.js http://127.0.0.1:8898/ [scene ...] */
const { chromium } = require('playwright'), fs = require('fs'), base = process.argv[2];
const P = { // [variant, step, f, caption]; cols; crop [x, y, w, h] of the 480-wide stage
  doors: [3, [66, 15, 412, 308], [[0, 0, 1, '1. The doors are closed'], [0, 1, 1, '2. Open the doors'], [0, 2, 1, '3. One Br on each door']]],
  friends: [3, [60, 22, 340, 302], [[0, 1, 1, '1. H counts its friends'], [0, 2, 0.5, '2. The doors open'], [0, 2, 1, '3. H joins the most H']]],
  hunt: [3, [18, 28, 444, 298], [[0, 1, 1, '1. Find the smaller herd'], [0, 2, 1, '2. OH takes one H'], [0, 3, 1, '3. The doors close']]],
  hemiacetal: [2, [50, 28, 400, 284], [[0, 0, 1, '1. Opposite charges attract'], [0, 1, 1, '2. Break 2, form 2'], [0, 2, 1, '3. A hemiacetal'], [0, 4, 1, '4. A second alcohol: the acetal']]],
  snake: [2, [80, 5, 380, 350], [[0, 0, 1, '1. The aldehyde is the head'], [0, 2, 1, '2. Curl: head meets tail'], [0, 3, 0.45, '3. Bite: break 2, form 2'], [0, 4, 0.4, '4. The ring is closed']]],
  haworth: [2, [38, 5, 424, 350], [[1, 0, 1, '1. Find carbon 1'], [1, 2, 1, '2. Open the ring'], [1, 3, 1, '3. Straighten the chain'], [1, 5, 1, '4. Rotate: carbon 1 on top']]],
  hydrolysis: [3, [10, 5, 460, 330], [[0, 1, 1, '1. The water scissors line up'], [0, 2, 1, '2. Snip! Two open ends'], [0, 4, 1, '3. OH and H cap the ends']]],
  condensation: [3, [10, 5, 460, 338], [[0, 0, 1, '1. OH and H face each other'], [0, 2, 1, '2. They leave as water'], [0, 4, 1, '3. The open ends join']]],
  oxidation: [3, [34, 10, 440, 312], [[0, 0, 1, '1. One C–O bond'], [0, 1, 1, '2. Lose two H'], [0, 4, 1, '3. Gain an O']]],
  reduction: [2, [60, 10, 410, 312], [[0, 0, 1, '1. An aldehyde meets [H]'], [0, 3, 1, '2. It gained two H'], [2, 0, 1, '3. An acid meets [H]'], [2, 2, 1, '4. It lost an O']]] };
const only = process.argv.slice(3);
(async () => {
  const b = await chromium.launch(), out = {};
  await Promise.all(Object.keys(P).filter(a => !only.length || only.includes(a)).map(async a => {
    const p = await b.newPage({ viewport: { width: 760, height: 900 }, deviceScaleFactor: 3 }), [cols, crop, S] = P[a];
    await p.goto(base + 'anim.html?a=' + a);
    const url = await p.evaluate(async ([cols, [x, y, w, h], S]) => {
      const k = 2.5, cap = 34, gap = 10, rows = Math.ceil(S.length / cols), W = cols * w + (cols - 1) * gap, H = rows * (h + cap) + (rows - 1) * gap, o = document.createElement('canvas'), c = o.getContext('2d'), src = document.getElementById('c');
      o.width = W * k; o.height = H * k; c.scale(k, k); c.fillStyle = '#fff'; c.fillRect(0, 0, W, H);
      S.forEach(([v, n, f, t], i) => { ddAnim.go(v, n, f); const q = src.width / 480, X = (i % cols) * (w + gap), Y = Math.floor(i / cols) * (h + cap + gap);
        c.drawImage(src, x * q, y * q, w * q, h * q, X, Y + cap, w, h); c.strokeStyle = '#a9b3bc'; c.lineWidth = 1.2; c.strokeRect(X + 0.6, Y + 0.6, w - 1.2, h + cap - 1.2); c.fillStyle = '#1d2b36'; c.font = '700 20px Inter,Helvetica,Arial,sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(t, X + w / 2, Y + cap / 2 + 3); });
      return o.toDataURL('image/png');
    }, [cols, crop, S]);
    fs.writeFileSync('figures/anim-rx/' + a + '.png', Buffer.from(url.split(',')[1], 'base64')); await p.close();
  }));
  await b.close();
})();
