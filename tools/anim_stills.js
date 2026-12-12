// Print pictures for the four animations: PW=<path to node_modules/playwright> node tools/anim_stills.js
const path = require('path'), { chromium } = require(process.env.PW);
(async () => {
  const b = await chromium.launch(), root = path.resolve(__dirname, '..');
  for (const [a, w, h] of [['bilayer', 500, 380], ['ventilation', 600, 400], ['insulin', 480, 360], ['atp', 500, 450]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 3 });
    await p.goto('file://' + root + '/anim.html?a=' + a + '&still');
    await p.screenshot({ path: root + '/figures/anim/' + a + '.png' });
  }
  await b.close();
})();
