/* ESTILO — utilidades comunes para adaptar los efectos a estilo.md.
   Todo determinista (semillas fijas), todo en función del tiempo del timeline. */
(function () {
  "use strict";
  var F = 1 / 30;

  // Generador con semilla (mulberry32)
  function azar(seed) {
    var s = seed | 0;
    return function () {
      s = (s + 0x6d2b79f5) | 0;
      var t = Math.imul(s ^ (s >>> 15), 1 | s);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  // Borde rasgado irregular: polígono para clip-path (w×h px, a = profundidad del rasgado)
  function rasgado(w, h, a, paso, seed) {
    var r = azar(seed || 7), p = [], x, y;
    paso = paso || 12;
    for (x = 0; x <= w; x += paso) p.push([x, r() * a]);
    for (y = paso; y <= h; y += paso) p.push([w - r() * a, y]);
    for (x = w; x >= 0; x -= paso) p.push([x, h - r() * a]);
    for (y = h - paso; y > 0; y -= paso) p.push([r() * a, y]);
    return "polygon(" + p.map(function (q) { return q[0].toFixed(1) + "px " + q[1].toFixed(1) + "px"; }).join(",") + ")";
  }
  function rasgar(sel, a, paso, seed) {
    document.querySelectorAll(sel).forEach(function (el, i) {
      el.style.clipPath = rasgado(el.offsetWidth, el.offsetHeight, a || 7, paso || 12, (seed || 11) + i * 17);
    });
  }

  // Entrada stop motion de papel: pop 0→110→100 % en saltos de 12 posiciones/s (≈7 cuadros)
  function entraPapel(tl, sel, t, giro) {
    giro = giro || 0;
    tl.set(sel, { opacity: 0 }, 0);
    tl.set(sel, { opacity: 1, scale: 0.55, rotation: giro - 4 }, t);
    tl.set(sel, { scale: 1.1, rotation: giro + 2 }, t + 1 / 12);
    tl.set(sel, { scale: 1, rotation: giro }, t + 2 / 12);
  }
  // Salida stop motion: 3 saltos (≈0,25 s)
  function salePapel(tl, sel, t, giro) {
    giro = giro || 0;
    tl.set(sel, { scale: 1.06, rotation: giro + 2 }, t);
    tl.set(sel, { scale: 0.6, rotation: giro - 3 }, t + 1 / 12);
    tl.set(sel, { opacity: 0 }, t + 2 / 12);
  }
  // Vaivén stop motion (boil): 10 posiciones/s, ±2°, ±1,5 px
  function vaiven(tl, sel, t0, t1, giro, seed, dy) {
    var r = azar(seed || 3);
    giro = giro || 0; dy = dy || 0;
    for (var t = t0; t < t1 - 1e-6; t += 0.1) {
      tl.set(sel, { x: (r() - 0.5) * 3, y: dy + (r() - 0.5) * 3, rotation: giro + (r() - 0.5) * 4 }, t);
    }
  }

  // Etiqueta de la vitrina (papel abajo, stop motion)
  function etiqueta(tl, id, t0, t1, seed) {
    var sel = "#" + id + " .etiqueta-in";
    var g = ((seed || 1) % 2 ? -1.5 : 1.5);
    entraPapel(tl, sel, t0 + 0.02, g);
    vaiven(tl, sel, t0 + 0.02 + 2 / 12, t1, g, seed);
  }

  // Driver seguro para seek: llama fn(t) en cada render, también al saltar en el tiempo
  function driver(tl, at, dur, fn) {
    var o = {}, v = 0;
    Object.defineProperty(o, "t", { get: function () { return v; }, set: function (n) { v = n; fn(n); } });
    tl.fromTo(o, { t: 0 }, { t: dur, duration: dur, ease: "none", immediateRender: false }, at);
    return o;
  }

  window.ESTILO = {
    F: F, azar: azar, rasgado: rasgado, rasgar: rasgar,
    entraPapel: entraPapel, salePapel: salePapel, vaiven: vaiven,
    etiqueta: etiqueta, driver: driver,
    paleta: { baseOscura: "#241F23", baseClara: "#EEEBE7", papel: "#DCD5CD", acento1: "#E9092B", acento1Papel: "#B5071F", acento2: "#34497D" },
  };
})();
