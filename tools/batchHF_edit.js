/* Batch HF (2026-12-30): phone fixes for both CHEM 3B editions. Pure function: live page source in, edited source out.
   D = tools/batchHF_2026-12-30.json. 1 swipe hint before every wide figure that has none; 2 swipe hint before every equation wider than a phone;
   3 stacked bonds typeset by centering instead of hand spacing; 4 page 13.1: box headings line up with the box text. Running it twice changes nothing.
   Also done by hand: page 600280 had no .fig-scroll rule at all, so it got the full rule from 597177. */
function batchHF(src, D) {
  var log = { fig: 0, eq: 0, bonds: 0, heads: 0, css: 0 }, t = src;
  var norm = function (x) { return x.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&nbsp;|\u00a0/g, ' ').replace(/&amp;/g, '&'); };
  var hint = function (w) { return '<span class="fig-scroll-hint" style="display:none">Swipe sideways to see the whole ' + w + '.</span>'; };
  var css = '<style type="text/css">/*<![CDATA[*/.fig-scroll-hint { display: none !important; } @media screen and (max-width: 600px) { .fig-scroll-hint { display: block !important; font-size: 0.8em; color: #5a6478; margin: 0 0 4px; } }/*]]>*/</style>';
  /* 1 */
  var prev = 0, out = '', last = 0, m, re = /<(?:div|span)\b[^>]*class="[^"]*\bfig-scroll(?!-hint)[^"]*"[^>]*>/g;
  while ((m = re.exec(t))) {
    var has = t.slice(prev, m.index).indexOf('class="fig-scroll-hint"') >= 0; prev = m.index;
    if (has || m[0].indexOf('Key terms') >= 0) continue;
    out += t.slice(last, m.index) + hint('figure'); last = m.index; log.fig++;
  }
  t = out + t.slice(last);
  /* 2 */
  var wide = {}; D.wide.forEach(function (x) { wide[norm(x)] = 1; });
  var at = [], q = /\\\([\s\S]*?\\\)|\\\[[\s\S]*?\\\]/g;
  while ((m = q.exec(t))) if (wide[norm(m[0])]) {
    var p = t.lastIndexOf('<p', m.index), inside = t.slice(p, m.index);
    if (p < 0 || inside.indexOf('</p>') >= 0) { log.loose = (log.loose || 0) + 1; continue; }
    if (/Swipe sideways to see the whole equation\.<\/p>\s*$/.test(t.slice(Math.max(0, p - 160), p)) || at.indexOf(p) >= 0) continue;
    at.push(p);
  }
  at.reverse().forEach(function (p) { t = t.slice(0, p) + '<p class="fig-scroll-hint" style="display:none">' + 'Swipe sideways to see the whole equation.</p>\n' + t.slice(p); log.eq++; });
  /* 3 */
  D.equations.forEach(function (e) { var n = t.split(e[0]).length - 1; if (n) { t = t.split(e[0]).join(e[1]); log.bonds += n; } });
  /* 4 */
  if (t.indexOf('Clarifications on oxidation-reduction processes</h5>') >= 0)
    t = t.replace(/(<section class="box-(?:note|definition)">\s*(?:<span id="[^"]*"><\/span>)?\s*(?:<div class="mt-section"[^>]*>)?\s*<h[2-6] class="box-legend[^"]*")>/g, function (a, b) { log.heads++; return b + ' style="padding-left:11px">'; });
  if (log.eq && !/p:has\(> mjx-container\)/.test(t)) { css = css.replace(' } }/*]]>', ' } } .mt-content-container p:has(> mjx-container) { overflow-x: auto; overflow-y: hidden; -webkit-overflow-scrolling: touch; max-width: 100%; padding-bottom: 2px; }/*]]>'); log.slide = 1; }
  if ((log.fig || log.eq) && !/\.fig-scroll-hint ?\{ ?display: block/.test(t)) { var i = t.search(/<(?:p|span) class="fig-scroll-hint"/); t = t.slice(0, i) + css + t.slice(i); log.css = 1; }
  return { t: t, log: log };
}
if (typeof module !== 'undefined') module.exports = batchHF;
