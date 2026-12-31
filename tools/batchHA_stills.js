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
  reduction: [2, [60, 10, 410, 312], [[0, 0, 1, '1. An aldehyde meets [H]'], [0, 3, 1, '2. It gained two H'], [2, 0, 1, '3. An acid meets [H]'], [2, 2, 1, '4. It lost an O']]],
  soap: [2, [0, 0, 480, 366], [[0, 0, 1, '1. A fat and three NaOH'], [0, 2, 1, '2. Three snips, one at each ester'], [0, 4, 1, '3. Glycerol and three soaps'], [2, 4, 1, '4. Soap surrounds the grease']]],
  disulfide: [2, [0, 6, 480, 356], [[0, 0, 1, '1. Two –SH groups meet [O]'], [0, 3, 1, '2. Lose H: a disulfide bond'], [2, 0, 1, '3. Straight hair'], [2, 4, 1, '4. New S–S bonds hold the curl']]],
  transamination: [3, [0, 8, 480, 374], [[0, 0, 1, '1. NH₃⁺ on the left, O on the right'], [0, 2, 0.5, '2. They trade places'], [0, 3, 1, '3. A new keto acid and amino acid']]],
  betaox: [2, [0, 4, 480, 362], [[0, 1, 1, '1. Lose H: close the doors'], [0, 2, 1, '2. Add water: open the doors'], [0, 3, 1, '3. Lose H again: close the doors'], [0, 6, 1, '4. Cut: two carbons leave']]],
  amine: [3, [30, 14, 430, 306], [[0, 1, 1, '1. A base meets an acid'], [0, 2, 1, '2. The lone pair receives H⁺'], [2, 3, 1, '3. OH⁻ sets the amine free']]],
  benzene: [2, [30, 14, 440, 306], [[0, 0, 1, '1. Benzene and Br₂'], [0, 3, 1, '2. One Br replaces one H'], [1, 0, 1, '3. An alkene and Br₂'], [1, 4, 1, '4. Both Br add']]],
  denature: [3, [0, 4, 480, 336], [[0, 0, 1, '1. Folded'], [0, 3, 1, '2. Heat: the weak forces let go'], [1, 3, 1, '3. Water scissors: every link cut']]],
  enzyme: [2, [0, 6, 480, 352], [[0, 1, 1, '1. The substrate fits the active site'], [0, 4, 1, '2. Products leave, enzyme unchanged'], [1, 2, 1, '3. Competitive: the spot is taken'], [2, 3, 1, '4. Noncompetitive: the spot changed']]],
  aaph: [2, [0, 4, 480, 360], [[1, 2, 1, '1. Low pH: add H, net charge +1'], [1, 0, 1, '2. At the pI: zwitterion, net 0'], [1, 4, 1, '3. High pH: remove H, net charge –1'], [2, 1, 1, '4. Lysine in your blood: net +1']]],
  protein: [2, [0, 4, 480, 350], [[0, 4, 0.5, '1. RNA polymerase copies the template'], [0, 6, 0.5, '2. The mRNA leaves the nucleus'], [1, 3, 1, '3. A tRNA adds the next amino acid'], [2, 3, 1, '4. One letter changes the protein']]],
  glycolysis: [2, [0, 0, 480, 366], [[1, 1, 1, '1. Spend: ATP adds a phosphate'], [1, 5, 1, '2. Cut: two three-carbon pieces'], [2, 1, 1, '3. Oxidize: NADH is made'], [2, 6, 1, '4. Earn: ADP becomes ATP']]],
  cac: [2, [0, 0, 480, 368], [[1, 1, 1, '1. Two carbons join: open the doors'], [1, 6, 1, '2. Oxidize the alcohol'], [2, 2, 1, '3. Lose H: close the doors'], [2, 4, 1, '4. Add water: open the doors']]],
  etc: [2, [0, 4, 480, 354], [[0, 2, 1, '1. NADH drops off two electrons'], [0, 4, 1, '2. Oxygen takes them: water'], [0, 6, 0.6, '3. H⁺ spins ATP synthase'], [2, 2, 1, '4. Cyanide: electrons stop, no ATP']]],
  // pictures of one version: the last item names the scene (the key is the file name)
  'join-amide': [3, [10, 5, 460, 338], [[1, 0, 1, '1. An acid meets an amine'], [1, 2, 1, '2. OH and H leave as water'], [1, 4, 1, '3. A new amide link']], 'condensation'],
  'cut-amide': [3, [10, 5, 460, 330], [[1, 1, 1, '1. The water scissors line up'], [1, 2, 1, '2. Snip! Two open ends'], [1, 4, 1, '3. OH and H cap the ends']], 'hydrolysis'],
  'join-sugars': [3, [10, 5, 460, 338], [[2, 0, 1, '1. Two glucose molecules'], [2, 2, 1, '2. OH and H leave as water'], [2, 4, 1, '3. Maltose']], 'condensation'],
  'cut-sugar': [3, [10, 5, 460, 330], [[2, 1, 1, '1. The water scissors line up'], [2, 2, 1, '2. Snip! Two open ends'], [2, 4, 1, '3. Two glucose molecules']], 'hydrolysis'],
  digest: [3, [0, 0, 480, 366], [[0, 2, 1, '1. Carbohydrate: cut at the linking O'], [1, 2, 1, '2. Fat: cut the two outer esters'], [2, 2, 0.45, '3. Protein: cut the peptide bonds']]],
  replication: [2, [0, 0, 480, 356], [[0, 1, 1, '1. Helicase unzips the DNA'], [0, 4, 1, '2. Two copies: one old, one new'], [1, 3, 1, '3. The fork: leading and lagging'], [1, 4, 1, '4. Ligase seals the gaps']]] };
const ed = process.argv.includes('ed=pr'), only = process.argv.slice(3).filter(a => a !== 'ed=pr'); // ed=pr: section numbers of the Properties and Reactions Edition, saved as <scene>-pr.png
(async () => {
  const b = await chromium.launch(), out = {};
  await Promise.all(Object.keys(P).filter(a => !only.length || only.includes(a)).map(async a => {
    const p = await b.newPage({ viewport: { width: 760, height: 900 }, deviceScaleFactor: 3 }), [cols, crop, S, scene] = P[a];
    await p.goto(base + 'anim.html?a=' + (scene || a) + (ed ? '&ed=pr' : ''));
    const url = await p.evaluate(async ([cols, [x, y, w, h], S]) => {
      const k = 2.5, cap = 34, gap = 10, rows = Math.ceil(S.length / cols), W = cols * w + (cols - 1) * gap, H = rows * (h + cap) + (rows - 1) * gap, o = document.createElement('canvas'), c = o.getContext('2d'), src = document.getElementById('c');
      o.width = W * k; o.height = H * k; c.scale(k, k); c.fillStyle = '#fff'; c.fillRect(0, 0, W, H);
      S.forEach(([v, n, f, t], i) => { ddAnim.go(v, n, f); const q = src.width / 480, X = (i % cols) * (w + gap), Y = Math.floor(i / cols) * (h + cap + gap);
        c.drawImage(src, x * q, y * q, w * q, h * q, X, Y + cap, w, h); c.strokeStyle = '#a9b3bc'; c.lineWidth = 1.2; c.strokeRect(X + 0.6, Y + 0.6, w - 1.2, h + cap - 1.2); c.fillStyle = '#1d2b36'; c.font = '700 20px Inter,Helvetica,Arial,sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(t, X + w / 2, Y + cap / 2 + 3); });
      return o.toDataURL('image/png');
    }, [cols, crop, S]);
    fs.writeFileSync('figures/anim-rx/' + a + (ed ? '-pr' : '') + '.png', Buffer.from(url.split(',')[1], 'base64')); await p.close();
  }));
  await b.close();
})();
