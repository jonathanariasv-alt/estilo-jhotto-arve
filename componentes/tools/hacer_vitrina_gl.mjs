// Genera vitrinas/12-gl-a.html (109–128) y vitrinas/12-gl-b.html (129–148).
// Cada transición dura 0,4 s (regla del estilo) y va del plano medio (A) al cerrado (B) o al revés,
// con los cuadros exactos del video en el punto de corte (assets/clip_usuario/gl/de_i.jpg → assets/clip_usuario/gl/a_i.jpg).
import fs from "fs";
const cat = fs.readFileSync("../catalogo.md", "utf8");
const filas = [...cat.matchAll(/^\| (1[0-4]\d) \| `([A-Za-z]+)` \| ([^|]+) \|$/gm)].map(m => ({ num: m[1], name: m[2], des: m[3].trim() }))
  .filter(f => +f.num >= 109 && +f.num <= 148);
if (filas.length !== 40) throw new Error("esperaba 40 transiciones, hay " + filas.length);

// Colores: paleta de ejemplo (normalizada 0–1)
const P = { osc: [0.141, 0.122, 0.137, 1], cla: [0.933, 0.922, 0.906, 1], pap: [0.863, 0.835, 0.804, 1], rojo: [0.914, 0.035, 0.169, 1], azul: [0.204, 0.286, 0.490, 1] };
const v3 = c => c.slice(0, 3);
const COLORES = {
  CircleIris: { backColor: P.osc },
  ColorPanelWipe: { color1: P.pap, color2: P.rojo, color3: P.azul },
  ComicPanels: { gutterColor: P.cla, borderColor: P.osc },
  Crumple: { paper: P.pap },
  FilmLeader: { leaderColor: P.pap, inkColor: P.osc, count: 1 }, // la cuenta regresiva trae números: al mínimo
  FilmStrip: { filmColor: P.osc, holeColor: P.cla },
  GeometricCollage: { color1: P.rojo, color2: P.pap, color3: P.azul },
  Halftone: { paper: P.cla },
  LensFlare: { color: v3(P.cla) },
  LightWipe: { color: v3(P.cla) },
  PaperFold: { paper: P.pap },
  PaperLayers: { paper: P.pap },
  PaperTear: { paper: P.cla },
  PhotoDevelop: { card: P.cla },
  SketchDissolve: { paper: P.cla, ink: P.osc },
  SlideProjector: { lampColor: P.cla },
  Snapshot: { borderColor: P.cla },
  SpeedLines: { lineColor: P.cla },
  StopMotion: { backColor: P.pap, rimColor: P.cla },
  TvTurnOff: { color: P.osc },
  WatercolorDissolve: { paper: P.cla },
};

function pagina(id, grupo, titulo, opts = {}) {
  const pref = opts.pref || "", HOLD = opts.hold || 0, COL = JSON.parse(JSON.stringify(COLORES));
  for (const [n, p] of Object.entries(opts.params || {})) COL[n] = Object.assign(COL[n] || {}, p);
  const T = i => +(0.8 + 1.5 * i).toFixed(3);
  const audios = grupo.map((f, i) => `  <audio id="w${i}" class="clip" src="assets/sonidos/whoosh_1.wav" data-start="${(T(i) - 0.05).toFixed(2)}" data-duration="0.45" data-track-index="${10 + (i % 3)}" data-volume="0.3"></audio>`).join("\n");
  const imgs = grupo.map((f, i) => `<img id="de${i}" src="assets/clip_usuario/gl/${pref}de_${i}.jpg"><img id="a${i}" src="assets/clip_usuario/gl/${pref}a_${i}.jpg">`).join("");
  return `<!doctype html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <title>${titulo}</title>
  <link rel="stylesheet" href="assets/fuentes.css" />
  <link rel="stylesheet" href="estilo/estilo.css" />
  <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
  <script src="assets/gl_40.js"></script>
  <style>
    html, body { margin: 0; background: #241f23; }
    #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; }
    #cam { position: absolute; inset: 0; overflow: hidden; transform-origin: 50% 45%; }
    #cam video { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
    #gl { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; opacity: 0; }
    #fotos { position: absolute; width: 1px; height: 1px; overflow: hidden; opacity: 0; }
  </style>
</head>
<body>
<div id="root" data-composition-id="${id}" data-width="1080" data-height="1920" data-duration="30.55" data-fps="30">
  <div id="cam"><video id="v1" class="clip" src="assets/clip_usuario/base.mp4" data-start="0" data-duration="30.55" data-track-index="0" data-has-audio="true" playsinline></video></div>
  <canvas id="gl" width="1080" height="1920"></canvas>
  <div id="fotos">${imgs}</div>
  <div id="etq" class="etiqueta clip" data-start="0" data-duration="30.55" data-track-index="9"><div class="etiqueta-in"><div class="etiqueta-papel papel papel-sombra"></div><div class="etiqueta-num" id="e-num">${grupo[0].num}</div><div class="etiqueta-nom" id="e-nom">${grupo[0].name}</div><div class="etiqueta-des" id="e-des"></div></div></div>
${audios}
</div>
<script src="estilo/estilo.js"></script>
<script>
(function () {
  "use strict";
  var A = window.ESTILO, DUR = 30.55, DT = 0.4, tl = gsap.timeline({ paused: true });
  window.__timelines = window.__timelines || {};
  A.rasgar(".etiqueta-papel", 7, 12, 1001);
  A.etiqueta(tl, "etq", 0, DUR, 1);
  var GRUPO = ${JSON.stringify(grupo)}, COLORES = ${JSON.stringify(COL)}, HOLD = ${HOLD};
  var T = GRUPO.map(function (f, i) { return +(0.8 + 1.5 * i).toFixed(3); });

  // Etiqueta: cambia 0,5 s antes de cada transición
  GRUPO.forEach(function (f, i) { var t = Math.max(0, T[i] - 0.5); tl.set("#e-num", { textContent: f.num }, t); tl.set("#e-nom", { textContent: f.name }, t); tl.set("#e-des", { textContent: f.des }, t); });
  // Plano: medio (1,0) ↔ cerrado (1,35), cambia al terminar cada transición
  tl.set("#cam", { scale: 1 }, 0);
  ${opts.fijo ? "" : "T.forEach(function (t, i) { tl.set(\"#cam\", { scale: i % 2 === 0 ? 1.35 : 1 }, t + DT); });"}

  // ---- WebGL ----
  var cv = document.getElementById("gl"), gl = cv.getContext("webgl", { preserveDrawingBuffer: true, premultipliedAlpha: false });
  var VS = "attribute vec2 _p; varying vec2 _uv; void main(){ gl_Position = vec4(_p,0.0,1.0); _uv = _p*0.5+0.5; }";
  function FS(src) { return "precision highp float; varying vec2 _uv; uniform sampler2D from, to; uniform float progress, ratio;\\n" +
    "vec4 getFromColor(vec2 uv){ return texture2D(from, uv); } vec4 getToColor(vec2 uv){ return texture2D(to, uv); }\\n" + src +
    "\\nvoid main(){ gl_FragColor = transition(_uv); }"; }
  function comp(type, src) { var s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; }
  var buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  var progs = {}, texs = {};
  function prog(name) {
    if (progs[name]) return progs[name];
    var t = window.GL40.find(function (x) { return x.name === name; });
    var p = gl.createProgram(); gl.attachShader(p, comp(gl.VERTEX_SHADER, VS)); gl.attachShader(p, comp(gl.FRAGMENT_SHADER, FS(t.glsl)));
    gl.bindAttribLocation(p, 0, "_p"); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
    return (progs[name] = { p: p, t: t });
  }
  function tex(id) {
    if (texs[id]) return texs[id];
    var img = document.getElementById(id); if (!img.complete || !img.naturalWidth) return null;
    var x = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, x); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img);
    [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T].forEach(function (k) { gl.texParameteri(gl.TEXTURE_2D, k, gl.CLAMP_TO_EDGE); });
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    return (texs[id] = x);
  }
  function draw(i, pr) {
    var P = prog(GRUPO[i].name), p = P.p, t = P.t, a = tex("de" + i), b = tex("a" + i); if (!a || !b) return false;
    gl.useProgram(p); gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, a); gl.uniform1i(gl.getUniformLocation(p, "from"), 0);
    gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, b); gl.uniform1i(gl.getUniformLocation(p, "to"), 1);
    gl.uniform1f(gl.getUniformLocation(p, "progress"), pr); gl.uniform1f(gl.getUniformLocation(p, "ratio"), 1080 / 1920);
    var over = COLORES[t.name] || {};
    Object.keys(t.paramsTypes).forEach(function (k) {   // todos los parámetros, siempre (por defecto o de la paleta)
      var ty = t.paramsTypes[k], v = [].concat(over[k] !== undefined ? over[k] : t.defaultParams[k]).map(Number), n = v.length, L = gl.getUniformLocation(p, k);
      if (/^(int|bool|ivec|bvec)/.test(ty)) gl["uniform" + n + "iv"](L, v); else if (ty.indexOf("mat") === 0) gl["uniformMatrix" + Math.sqrt(n) + "fv"](L, false, v); else gl["uniform" + n + "fv"](L, v);
    });
    gl.viewport(0, 0, 1080, 1920); gl.drawArrays(gl.TRIANGLES, 0, 3); return true;
  }
  A.driver(tl, 0, DUR, function (t) {
    var i = -1; for (var k = 0; k < T.length; k++) if (t >= T[k] && t < T[k] + DT + HOLD) i = k;
    if (i < 0) { cv.style.opacity = 0; return; }
    var pr = Math.min(1, Math.max(0, (t - T[i]) / DT));
    cv.style.opacity = draw(i, pr) ? 1 : 0;
  });

  tl.set({}, {}, DUR);
  window.__timelines["${id}"] = tl;
})();
</script>
</body>
</html>
`;
}
fs.writeFileSync("vitrinas/12-gl-a.html", pagina("vitrina-gl-a", filas.slice(0, 20), "Vitrina 9A — Transiciones gl (109–128)"));
fs.writeFileSync("vitrinas/12-gl-b.html", pagina("vitrina-gl-b", filas.slice(20), "Vitrina 9B — Transiciones gl (129–148)"));
// Correcciones (27 nov): 120, 122, 125, 126 con parámetros más fuertes, de la persona a una escena de modo tarjeta (cambio de idea real)
const fix = ["BrushWipe", "FilmDissolve", "PhotoDevelop", "Snapshot"].map(n => filas.find(f => f.name === n));
fs.writeFileSync("vitrinas/12-gl-fix.html", pagina("vitrina-gl-fix", fix, "Transiciones gl — correcciones 120, 122, 125, 126", { pref: "fix_", hold: 0.8, fijo: true,
  params: { BrushWipe: { strokes: 3, roughness: 1, waviness: 0.8 }, FilmDissolve: { overlap: 1, smoothness: 0.15 }, PhotoDevelop: { wash: 0.65, tint: 0.35 }, Snapshot: { border: 0.08, flash: 1, tilt: 0.6, shadow: 0.7 } } }));
console.log("ok", filas[0].name, filas[19].name, filas[20].name, filas[39].name);
