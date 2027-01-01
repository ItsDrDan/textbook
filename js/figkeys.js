/* Try It boxes: a question picture wider than the box scrolls sideways. Make it reachable from the keyboard while it does (WCAG 2.1.1). */
(function () {
  var host = document.getElementById('host'); if (!host) return;
  function run() {
    [].forEach.call(document.querySelectorAll('.fbx-fig'), function (f) {
      var wide = f.scrollWidth > f.clientWidth + 1;
      if (wide === (f.getAttribute('tabindex') === '0')) return;
      if (wide) { f.setAttribute('tabindex', '0'); f.setAttribute('role', 'group'); f.setAttribute('aria-label', 'Picture, scrolls sideways'); }
      else { f.removeAttribute('tabindex'); f.removeAttribute('role'); f.removeAttribute('aria-label'); }
    });
  }
  if (window.MutationObserver) new MutationObserver(run).observe(host, { childList: true, subtree: true });
  window.addEventListener('resize', run); run();
})();
