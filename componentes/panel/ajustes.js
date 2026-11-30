// ajustes.js — aplica los cambios del panel (Trabajo/<video>/panel.json) dentro de la composición.
// Se carga después del script de la composición, así la vista previa del panel y el render final son idénticos.
// Cada cambio: { sel, texto?, fuente?, color?, tamano?, dx?, dy?, efecto?, inicio?, duracion? }
//   sel      selector del texto (o del clip, para los tiempos)
//   efecto   "original" o uno aprobado del catálogo: 74 per-word-rise, 63 caption-kinetic-slam,
//            64 caption-clip-wipe, 76 typewriter
//   inicio / duracion  mueven el clip y TODAS sus animaciones juntas
(function () {
  "use strict";
  var P = window.__PANEL;
  if (!P || !P.cambios || !P.cambios.length) return;
  var tl = window.__timelines && window.__timelines[Object.keys(window.__timelines)[0]];
  var F = 1 / 30;
  function tweensDe(raiz) {
    if (!tl) return [];
    return tl.getChildren(true, true, false).filter(function (tw) {
      return (tw.targets() || []).some(function (t) { return t && t.nodeType === 1 && (t === raiz || raiz.contains(t)); });
    });
  }
  function clipDe(el) { return el.hasAttribute("data-start") ? el : el.closest("[data-start]"); }
  P.cambios.forEach(function (c) {
    var el = document.querySelector(c.sel);
    if (!el) return;
    if (c.texto != null && c.texto !== "") el.textContent = c.texto;
    if (c.fuente) el.style.setProperty("font-family", '"' + c.fuente + '", sans-serif', "important");
    if (c.color) el.style.setProperty("color", c.color, "important");
    if (c.tamano) { el.style.setProperty("font-size", c.tamano + "px", "important"); el.style.setProperty("line-height", "1", "important"); }
    if (c.dx || c.dy) el.style.setProperty("translate", (c.dx || 0) + "px " + (c.dy || 0) + "px");
    var clip = clipDe(el);
    if (clip && (c.inicio != null || c.duracion != null)) {
      var s0 = +clip.getAttribute("data-start"), d0 = +clip.getAttribute("data-duration");
      var s1 = c.inicio != null ? +c.inicio : s0, d1 = c.duracion != null ? +c.duracion : d0, delta = s1 - s0;
      if (delta) tweensDe(clip).forEach(function (tw) { tw.startTime(Math.max(0, tw.startTime() + delta)); });
      clip.setAttribute("data-start", s1.toFixed(2)); clip.setAttribute("data-duration", d1.toFixed(2));
    }
    if (c.efecto && c.efecto !== "original" && tl) {
      // el efecto nuevo arranca cuando entraba el texto original (su primera animación después del inicio del clip)
      var cl = clipDe(el), ini = cl ? +cl.getAttribute("data-start") : 0, viejos = tweensDe(el), t0 = ini + 2 * F;
      var desde = viejos.map(function (tw) { return tw.startTime(); }).filter(function (x) { return x >= ini - 0.01; });
      if (desde.length) t0 = Math.max(t0, Math.min.apply(null, desde));
      viejos.forEach(function (tw) { tl.remove(tw); });
      // el texto y sus contenedores quedan visibles: la entrada nueva la pone el efecto
      for (var p = el; p && p !== cl; p = p.parentElement) p.style.setProperty("opacity", "1", "important");
      el.style.removeProperty("opacity");
      if (c.efecto === "74") tl.fromTo(el, { opacity: 0, y: 24, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 5 * F, ease: "power2.out", immediateRender: false }, t0);
      else if (c.efecto === "63") { [1.12, 1.07, 1.03, 1].forEach(function (s, k) { tl.set(el, { opacity: 1, scale: s }, t0 + k / 12); }); tl.set(el, { opacity: 0 }, 0); }
      else if (c.efecto === "64") tl.fromTo(el, { opacity: 1, clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: 0.36, ease: "power2.inOut", immediateRender: false }, t0);
      else if (c.efecto === "76") { var tx = el.textContent, n = tx.length; tl.set(el, { opacity: 1, textContent: "" }, t0); for (var i = 1; i <= n; i++) tl.set(el, { textContent: tx.slice(0, i) }, t0 + i * Math.min(0.05, 0.6 / n)); tl.set(el, { opacity: 0 }, 0); }
    }
  });
})();
