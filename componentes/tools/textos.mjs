// textos.mjs — control de legibilidad (punto 4) y texto vertical / zona segura medidos en el DOM real.
// Abre la composición en Chrome headless (sin dependencias: Node 22+ y el Chrome de HyperFrames),
// recorre la línea de tiempo cada --paso s y mide la caja real de cada texto visible:
//   - cortado: el texto se sale del cuadro 1080×1920 o lo recorta un contenedor (overflow hidden)
//   - pisado: dos textos distintos se tocan o quedan a menos de 20 px (separación mínima entre líneas)
//   - vertical: texto con giro de ~90° o caja mucho más alta que ancha (letras apiladas)
//   - rostro: con --cara Trabajo/<video>/cara.json, la zona prohibida (cara + pelo + margen) se lleva por el
//     movimiento real de la cámara (#cam); con --pantalla 1 las cajas ya vienen del video final (medir.py) y ningún texto puede tocarla; las cajas quedan en "caras" para medir.py
//   - zona: texto en y < 270, y > 1500, x < 60, x > 1020 o x > 930 con y > 900
// Solo cuenta textos con opacidad efectiva ≥ 0,9 (el "cuadro final", no la animación de entrada).
// Uso: node tools/textos.mjs --html videos/X.html [--cara cara_fina.json [--pantalla 1]] [--paso 0.25] [--dur 29.7] [--salida X.json]
import { spawn } from "node:child_process";
import { createServer } from "node:http";
import { readFileSync, existsSync, readdirSync, writeFileSync, mkdtempSync, rmSync } from "node:fs";
import { join, extname, resolve, dirname } from "node:path";
import { homedir, tmpdir, platform } from "node:os";
import { fileURLToPath } from "node:url";

const args = Object.fromEntries(process.argv.slice(2).reduce((acc, v, i, arr) => (v.startsWith("--") ? acc.concat([[v.slice(2), arr[i + 1]]]) : acc), []));
const RAIZ = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const HTML = resolve(args.html);
const PASO = parseFloat(args.paso || "0.25");
const SEP = 20;
const ZS = { arriba: 270, abajo: 1500, lado: 60, bx: 930, by: 900 };

function buscarChrome() {
  if (process.env.CHROME && existsSync(process.env.CHROME)) return process.env.CHROME;
  const base = join(homedir(), ".cache", "hyperframes", "chrome", "chrome-headless-shell");
  if (existsSync(base)) for (const v of readdirSync(base)) for (const d of readdirSync(join(base, v))) {
    for (const n of ["chrome-headless-shell.exe", "chrome-headless-shell"]) { const p = join(base, v, d, n); if (existsSync(p)) return p; }
  }
  const fijos = platform() === "darwin"
    ? ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    : ["C:/Program Files/Google/Chrome/Application/chrome.exe", "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe", join(homedir(), "AppData/Local/Google/Chrome/Application/chrome.exe")];
  for (const p of fijos) if (existsSync(p)) return p;
  throw new Error("No encontré Chrome. Corre: npx hyperframes browser ensure");
}

const TIPOS = { ".html": "text/html", ".js": "text/javascript", ".mjs": "text/javascript", ".css": "text/css", ".woff2": "font/woff2", ".woff": "font/woff", ".ttf": "font/ttf", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml", ".webp": "image/webp", ".json": "application/json" };
const fuente = readFileSync(HTML, "utf8");
const srv = createServer((req, res) => {
  let p = decodeURIComponent(req.url.split("?")[0]);
  if (p === "/__medir.html") { res.writeHead(200, { "content-type": "text/html" }); return res.end(fuente); }
  const ext = extname(p).toLowerCase();
  if ([".mp4", ".mov", ".webm", ".m4a", ".wav", ".mp3"].includes(ext)) { res.writeHead(404); return res.end(); } // el video no hace falta para medir textos
  const f = join(RAIZ, p);
  if (!f.startsWith(RAIZ) || !existsSync(f)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { "content-type": TIPOS[ext] || "application/octet-stream" }); res.end(readFileSync(f));
});
await new Promise((r) => srv.listen(0, "127.0.0.1", r));
const PUERTO = srv.address().port;

const perfil = mkdtempSync(join(tmpdir(), "textos-"));
const ch = spawn(buscarChrome(), ["--headless", "--remote-debugging-port=0", `--user-data-dir=${perfil}`, "--no-first-run", "--hide-scrollbars", "--mute-audio", "about:blank"], { stdio: ["ignore", "ignore", "pipe"] });
const wsUrl = await new Promise((ok, mal) => {
  let buf = ""; const to = setTimeout(() => mal(new Error("Chrome no arrancó")), 20000);
  ch.stderr.on("data", (d) => { buf += d; const m = buf.match(/ws:\/\/\S+/); if (m) { clearTimeout(to); ok(m[0]); } });
});
const ws = new WebSocket(wsUrl);
await new Promise((r) => ws.addEventListener("open", r));
let id = 0; const pend = new Map();
ws.addEventListener("message", (e) => { const m = JSON.parse(e.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); } });
const cdp = (method, params = {}, sessionId) => new Promise((r) => { const i = ++id; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });
const { result: { targetId } } = await cdp("Target.createTarget", { url: "about:blank" });
const { result: { sessionId: S } } = await cdp("Target.attachToTarget", { targetId, flatten: true });
await cdp("Emulation.setDeviceMetricsOverride", { width: 1080, height: 1920, deviceScaleFactor: 1, mobile: false }, S);
await cdp("Page.enable", {}, S);
await cdp("Page.navigate", { url: `http://127.0.0.1:${PUERTO}/__medir.html` }, S);
const ev = async (expr) => { const r = await cdp("Runtime.evaluate", { expression: expr, awaitPromise: true, returnByValue: true }, S); if (r.result?.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails).slice(0, 400)); return r.result?.result?.value; };
for (let k = 0; k < 100; k++) { if (await ev("!!(window.__timelines && Object.keys(window.__timelines).length) && document.readyState==='complete'")) break; await new Promise((r) => setTimeout(r, 200)); }
await ev("document.fonts.ready.then(()=>1)");
// cabeza "dura": el mentón sale de la proporción de la cara (1,3 × ancho de la frente), no de la piel,
// porque la mano o el cuello bajo la barbilla inflan la caja de piel. 60 px sobre el pelo y 30 px a los lados y bajo el mentón.
function cabezaDura([x, y, w]) { const x0 = x - 0.06 * w - 30, y0 = y - 80 - 60, x1 = x + 1.06 * w + 30, y1 = y + 1.3 * w + 30; return [x0, y0, x1 - x0, y1 - y0]; }
const CARA = args.cara && existsSync(args.cara) ? JSON.parse(readFileSync(args.cara, "utf8")).map((c) => ({ t: c.t, p: c.prohibida_px, h: c.dura_px || (c.cara_px && cabezaDura(c.cara_px)) })).filter((c) => c.p && c.h) : null;
await ev("window.__cara = " + JSON.stringify(CARA) + "; window.__pantalla = " + (args.pantalla === "1" ? "true" : "false"));
const dur = parseFloat(args.dur || (await ev("Math.max(...Object.values(window.__timelines).map(t=>t.duration()))")));

const MEDIR = `(${function (t, ZS) {
  for (const tl of Object.values(window.__timelines)) tl.seek(t, false);
  const vivo = (el) => { // clips con data-start / data-duration: visibles solo en su tramo (como el runtime de HyperFrames)
    for (let e = el; e && e.nodeType === 1; e = e.parentElement) {
      const s = e.getAttribute("data-start"), d = e.getAttribute("data-duration");
      if (s !== null && d !== null && !(t >= +s && t < +s + +d)) return false;
    }
    return true;
  };
  const opac = (el) => { let o = 1; for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const c = getComputedStyle(e); if (c.display === "none" || c.visibility === "hidden") return 0; o *= parseFloat(c.opacity); } return o; };
  const giro = (el) => { // giro acumulado en grados (del transform de cada ancestro)
    let g = 0; for (let e = el; e && e.nodeType === 1; e = e.parentElement) { const m = getComputedStyle(e).transform; if (m && m !== "none") { const v = m.match(/matrix\(([^)]+)\)/); if (v) { const [a, b] = v[1].split(",").map(Number); g += Math.atan2(b, a) * 180 / Math.PI; } } const wm = getComputedStyle(e).writingMode; if (wm && wm.startsWith("vertical")) g += 90; }
    return g;
  };
  // zona prohibida del rostro llevada al cuadro final: caja medida en el video × transform real del video en pantalla
  let cara = null, margen = null;
  const tapado = [...document.querySelectorAll(".fondo-plano")].some((e) => vivo(e) && opac(e) > 0.5);
  const vid = document.querySelector("#cam video") || document.querySelector("video");
  if (window.__cara && window.__cara.length && (window.__pantalla || (vid && !tapado))) {
    const tv = window.__pantalla ? t : t - parseFloat(vid.getAttribute("data-start") || 0) + parseFloat(vid.getAttribute("data-media-start") || 0);
    const C = window.__cara; let a = C[0], b = C[C.length - 1];
    for (let i = 0; i < C.length - 1; i++) if (C[i].t <= tv && C[i + 1].t >= tv) { a = C[i]; b = C[i + 1]; break; }
    const u = b.t > a.t ? Math.min(1, Math.max(0, (tv - a.t) / (b.t - a.t))) : 0;
    if (Math.min(Math.abs(tv - a.t), Math.abs(tv - b.t)) > 0.5) a.h = null;   // sin cara real cerca: nada que proteger
    const rv = window.__pantalla ? { left: 0, top: 0, width: 1080, height: 1920 } : vid.getBoundingClientRect(), sx = window.__pantalla ? 1 : rv.width / (vid.offsetWidth || 1080), sy = window.__pantalla ? 1 : rv.height / (vid.offsetHeight || 1920);
    const mapa = (q) => [rv.left + q[0] * sx, rv.top + q[1] * sy, rv.left + (q[0] + q[2]) * sx, rv.top + (q[1] + q[3]) * sy].map((v) => Math.round(v));
    // duro: cabeza (pelo → mentón) + 30 px a los lados y abajo, 60 px sobre el pelo · aviso: zona prohibida completa (+86 px, 150 px sobre el pelo)
    if (a.h) { cara = mapa(a.h.map((v, k) => v + (b.h[k] - v) * u));
    margen = mapa(a.p.map((v, k) => v + (b.p[k] - v) * u)); }
  }
  // tomas dentro de marcos (data-marco): qué parte del marco se ve, cómo se ajusta la imagen y en qué segundo de la toma va
  const marcos = [];
  // data-marco-tarjeta: el video de la cámara cuenta como marco solo mientras está recortado en tarjeta (clip-path inset)
  for (const m of document.querySelectorAll("video[data-marco], img[data-marco], video[data-marco-tarjeta]")) {
    if (!vivo(m) || opac(m) < 0.5) continue;
    const r = m.getBoundingClientRect(); if (r.width < 4 || r.height < 4) continue;
    let cx0 = 0, cy0 = 0, cx1 = 1080, cy1 = 1920, enTarjeta = false;
    for (let e = m.parentElement; e && e !== document.body; e = e.parentElement) {
      const c = getComputedStyle(e), b = e.getBoundingClientRect();
      if (c.overflow !== "visible") { cx0 = Math.max(cx0, b.left); cy0 = Math.max(cy0, b.top); cx1 = Math.min(cx1, b.right); cy1 = Math.min(cy1, b.bottom); }
      const ins = (c.clipPath || "").match(/^inset(([^)]*?)(?:s+round[^)]*)?)/);
      if (ins) {
        const v = ins[1].trim().split(/s+/).map((x, k) => { const n = parseFloat(x); return x.endsWith("%") ? n / 100 * (k % 2 ? b.width : b.height) : n * (k % 2 ? b.width / (e.offsetWidth || b.width) : b.height / (e.offsetHeight || b.height)); });
        const [it, ir, ib, il] = [v[0], v[1] ?? v[0], v[2] ?? v[0], v[3] ?? v[1] ?? v[0]];
        if (it + ir + ib + il > 2) enTarjeta = true;
        cx0 = Math.max(cx0, b.left + il); cy0 = Math.max(cy0, b.top + it); cx1 = Math.min(cx1, b.right - ir); cy1 = Math.min(cy1, b.bottom - ib);
      }
    }
    if (m.hasAttribute("data-marco-tarjeta") && !enTarjeta) continue;
    const cs = getComputedStyle(m), cl = m.closest("[data-start]") === m ? m : m;
    const ts = parseFloat(m.getAttribute("data-start") || (m.closest("[data-start]") || m).getAttribute("data-start") || 0);
    marcos.push({ src: m.getAttribute("src"), rect: [r.left, r.top, r.width, r.height].map((v) => Math.round(v * 10) / 10),
      visible: [Math.max(r.left, cx0), Math.max(r.top, cy0), Math.min(r.right, cx1), Math.min(r.bottom, cy1)].map((v) => Math.round(v)),
      ajuste: cs.objectFit, posicion: cs.objectPosition, t_toma: Math.round((t - ts + parseFloat(m.getAttribute("data-media-start") || 0)) * 100) / 100 });
  }
  const out = [];
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const porEl = new Map();
  for (let n; (n = w.nextNode());) { if (!n.textContent.trim()) continue; const el = n.parentElement; if (!el || ["SCRIPT", "STYLE", "TITLE"].includes(el.tagName) || el.closest(".etiqueta")) continue; /* .etiqueta = nombre de vitrina */ if (!porEl.has(el)) porEl.set(el, []); porEl.get(el).push(n); }
  for (const [el, nodos] of porEl) {
    if (!vivo(el)) continue;
    const o = opac(el); if (o < 0.9) continue;
    const r = document.createRange(); let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
    // caja de TINTA (no la del interlineado): se recorta arriba y abajo con las métricas reales de la fuente
    const cs = getComputedStyle(el);
    const cv = (window.__cv ||= document.createElement("canvas").getContext("2d"));
    cv.font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`;
    for (const n of nodos) {
      const m = cv.measureText(n.textContent.trim() || "x");
      const fa = m.fontBoundingBoxAscent, fd = m.fontBoundingBoxDescent, aa = m.actualBoundingBoxAscent, ad = m.actualBoundingBoxDescent;
      r.selectNodeContents(n);
      for (const q of r.getClientRects()) {
        if (q.width < 1 || q.height < 1) continue;
        const s = q.height / (fa + fd || q.height);
        const top = q.top + Math.max(0, fa - aa) * s, bot = q.bottom - Math.max(0, fd - ad) * s;
        x0 = Math.min(x0, q.left); y0 = Math.min(y0, top); x1 = Math.max(x1, q.right); y1 = Math.max(y1, bot);
      }
    }
    if (x0 > x1) continue;
    // recorte por contenedores con overflow (y por el cuadro 1080×1920)
    let cx0 = 0, cy0 = 0, cx1 = 1080, cy1 = 1920;
    for (let e = el.parentElement; e && e !== document.body; e = e.parentElement) { const c = getComputedStyle(e); const ins = (c.clipPath || "").match(/^inset(([^)]*?)(?:s+round[^)]*)?)/);
      if (c.overflow !== "visible" || c.overflowX !== "visible" || c.overflowY !== "visible" || ins) { const b = e.getBoundingClientRect(); if (b.width > 0 && b.height > 0) {
        let [it, ir, ib, il] = [0, 0, 0, 0];
        if (ins) { const v = ins[1].trim().split(/s+/).map((x, k) => { const n = parseFloat(x); return x.endsWith("%") ? n / 100 * (k % 2 ? b.width : b.height) : n * (k % 2 ? b.width / (e.offsetWidth || b.width) : b.height / (e.offsetHeight || b.height)); }); [it, ir, ib, il] = [v[0], v[1] ?? v[0], v[2] ?? v[0], v[3] ?? v[1] ?? v[0]]; }
        cx0 = Math.max(cx0, b.left + il); cy0 = Math.max(cy0, b.top + it); cx1 = Math.min(cx1, b.right - ir); cy1 = Math.min(cy1, b.bottom - ib); } } }
    if (cx1 - cx0 < 2 || cy1 - cy0 < 2 || Math.min(x1, cx1) - Math.max(x0, cx0) < 2 || Math.min(y1, cy1) - Math.max(y0, cy0) < 2) continue; // tapado del todo por su máscara
    const tol = 3;
    const cortado = x0 < cx0 - tol || y0 < cy0 - tol || x1 > cx1 + tol || y1 > cy1 + tol;
    const texto = nodos.map((n) => n.textContent).join("").trim();
    const g = Math.abs(((giro(el) % 180) + 180) % 180);
    const vertical = (g > 45 && g < 135) || (texto.length >= 3 && (y1 - y0) > 2.2 * (x1 - x0));
    const id = el.id || (el.closest("[id]") ? el.closest("[id]").id : el.tagName.toLowerCase());
    const vis = [Math.max(x0, cx0), Math.max(y0, cy0), Math.min(x1, cx1), Math.min(y1, cy1)].map((v) => Math.round(v));
    out.push({ id, texto: texto.slice(0, 40), caja: [x0, y0, x1, y1].map((v) => Math.round(v)), vis, cortado, vertical });
  }
  // agrupar por id (palabras partidas en spans letra a letra cuentan como un solo texto)
  const grupos = new Map();
  for (const o of out) { const k = o.id; if (!grupos.has(k)) grupos.set(k, { ...o, texto: o.texto }); else { const g = grupos.get(k); g.texto = (g.texto + o.texto).slice(0, 40); g.caja = [Math.min(g.caja[0], o.caja[0]), Math.min(g.caja[1], o.caja[1]), Math.max(g.caja[2], o.caja[2]), Math.max(g.caja[3], o.caja[3])]; g.vis = [Math.min(g.vis[0], o.vis[0]), Math.min(g.vis[1], o.vis[1]), Math.max(g.vis[2], o.vis[2]), Math.max(g.vis[3], o.vis[3])]; g.cortado ||= o.cortado; g.vertical ||= o.vertical; } }
  const T = [...grupos.values()];
  const pisados = [];
  for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) {
    const a = T[i].caja, b = T[j].caja;
    if (T[i].texto === T[j].texto) continue;                 // capas de la misma palabra (prisma, sombra, contorno)
    const hx = Math.min(a[2], b[2]) - Math.max(a[0], b[0]);   // traslape horizontal
    const gy = Math.max(a[1], b[1]) - Math.min(a[3], b[3]);   // separación vertical (negativa = se pisan)
    const hy = Math.min(a[3], b[3]) - Math.max(a[1], b[1]);
    const gx = Math.max(a[0], b[0]) - Math.min(a[2], b[2]);
    if ((hx > 0 && gy < ZS.sep) || (hy > 0 && gx < 0)) pisados.push({ a: T[i].texto, b: T[j].texto, separacion_px: Math.round(hx > 0 ? gy : gx) });
  }
  const zona = T.filter((o) => { const [x0, y0, x1, y1] = o.vis; if (x1 <= x0 || y1 <= y0) return false; return y0 < ZS.arriba || y1 > ZS.abajo || x0 < ZS.lado || x1 > 1080 - ZS.lado || (x1 > ZS.bx && y1 > ZS.by); }).map((o) => ({ texto: o.texto, caja: o.vis }));
  const rostro = cara ? T.filter((o) => { const v = o.vis; return v[2] > cara[0] && v[0] < cara[2] && v[3] > cara[1] && v[1] < cara[3]; }).map((o) => ({ texto: o.texto, caja: o.vis })) : [];
  const enMargen = margen ? T.filter((o) => { const v = o.vis; return v[2] > margen[0] && v[0] < margen[2] && v[3] > margen[1] && v[1] < margen[3]; }).length : 0;
  const escena = [...document.querySelectorAll(".fondo-escena")].some((e) => vivo(e) && opac(e) > 0.5);
  return { escena, marcos, cara, margen, enMargen, rostro, textos: T.length, cortados: T.filter((o) => o.cortado).map((o) => ({ texto: o.texto, caja: o.caja })), verticales: T.filter((o) => o.vertical).map((o) => o.texto), pisados, zona };
}})`;

const rep = { cortados: [], pisados: [], verticales: [], zona: [], rostro: [], caras: [], marcos: [], escenas: [], muestras: 0 };
for (let t = 0.25; t < dur - 0.02; t += PASO) {
  const tt = Math.round(t * 100) / 100;
  const r = await ev(`${MEDIR}(${tt}, ${JSON.stringify({ ...ZS, sep: SEP })})`);
  rep.muestras++;
  if (r.cara) rep.caras.push({ t: tt, caja: r.cara, margen: r.margen }); if (r.enMargen) rep.avisos_margen = (rep.avisos_margen || 0) + 1;
  if (r.escena) rep.escenas.push(tt);
  for (const m of r.marcos) rep.marcos.push({ t: tt, ...m });
  for (const k of ["cortados", "pisados", "zona", "rostro"]) for (const x of r[k]) rep[k].push({ t: tt, ...x });
  for (const x of r.verticales) rep.verticales.push({ t: tt, texto: x });
}
// un texto "cortado" solo cuenta si sigue cortado ≥ 0,5 s (las entradas con máscara duran menos)
const porTexto = new Map(); for (const c of rep.cortados) { if (!porTexto.has(c.texto)) porTexto.set(c.texto, []); porTexto.get(c.texto).push(c.t); }
const largos = new Set(); for (const [tx, ts] of porTexto) { let run = 1, best = 1; for (let i = 1; i < ts.length; i++) { run = ts[i] - ts[i - 1] <= PASO + 0.01 ? run + 1 : 1; best = Math.max(best, run); } if ((best - 1) * PASO >= 0.5) largos.add(tx); }
rep.cortados_en_entrada = rep.cortados.filter((c) => !largos.has(c.texto)).length;
rep.cortados = rep.cortados.filter((c) => largos.has(c.texto));
rep.pasa = { rostro: CARA ? !rep.rostro.length : null, legibilidad: !rep.cortados.length && !rep.pisados.length, vertical: !rep.verticales.length, zona: !rep.zona.length };
ws.close(); ch.kill(); srv.close(); try { rmSync(perfil, { recursive: true, force: true }); } catch {}
const txt = JSON.stringify(rep, null, 1);
if (args.salida) writeFileSync(args.salida, txt);
console.log(txt);
process.exit(0);
