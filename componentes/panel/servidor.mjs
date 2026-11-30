// servidor.mjs — panel local de edición del Estilo Jhotto Arve (solo 127.0.0.1, sin dependencias, Windows y Mac).
// Uso: node panel/servidor.mjs --video MI_VIDEO [--html videos/mi_video_v2.html] [--puerto 4317]
// Abre http://127.0.0.1:4317 · Guardar escribe Trabajo/<video>/panel.json (no renderiza: eso lo hace Claude después).
import { createServer } from "node:http";
import { readFileSync, writeFileSync, existsSync, readdirSync, statSync, createReadStream, mkdirSync } from "node:fs";
import { join, extname, resolve, dirname, relative, sep } from "node:path";
import { fileURLToPath } from "node:url";
import { spawnSync } from "node:child_process";
import { platform } from "node:os";

const arg = (n, d) => { const i = process.argv.indexOf("--" + n); return i > 0 ? process.argv[i + 1] : d; };
const COMP = resolve(dirname(fileURLToPath(import.meta.url)), "..");      // carpeta Componentes
const RAIZ = resolve(COMP, "..");                                          // carpeta Editar
const VIDEO = arg("video");
const PUERTO = +arg("puerto", 4317);
if (!VIDEO) { console.error("Falta --video <nombre>, por ejemplo --video MI_VIDEO"); process.exit(1); }
const TRABAJO = join(RAIZ, "Trabajo", VIDEO);
mkdirSync(TRABAJO, { recursive: true });

// composición: la indicada o la versión más alta de videos/<nombre>*.html
function ultima() {
  const base = VIDEO.toLowerCase().replace(/[^a-z0-9]/g, "");
  const c = readdirSync(join(COMP, "videos")).filter((f) => f.endsWith(".html") && f.replace(/[^a-z0-9]/g, "").startsWith(base));
  const v = (f) => +((f.match(/_v(\d+)\.html$/) || [0, 1])[1]);
  c.sort((a, b) => v(a) - v(b));
  if (!c.length) throw new Error("No hay composición de " + VIDEO + " en Componentes/videos");
  return "videos/" + c[c.length - 1];
}
const HTML = arg("html", ultima());
const fuente = () => readFileSync(join(COMP, HTML), "utf8");

// paleta medida (variables de color del :root), fuentes y efectos aprobados (catalogo.md)
function paleta() {
  const root = (fuente().match(/:root\s*\{([^}]*)\}/) || [, ""])[1];
  const vistos = new Set();
  return [...root.matchAll(/--([\w-]+)\s*:\s*(#[0-9a-fA-F]{3,8})/g)].filter((m) => !vistos.has(m[2].toLowerCase()) && vistos.add(m[2].toLowerCase())).map((m) => ({ nombre: m[1], valor: m[2] }));
}
function fuentes() {
  const cat = [join(RAIZ, "catalogo.md"), join(COMP, "estilo", "catalogo.md")].find(existsSync);
  if (!cat) return ["Inter Tight", "Instrument Serif", "Anton", "Special Elite", "Caveat"];
  return [...readFileSync(cat, "utf8").matchAll(/^\|\s*\d+\s*\|\s*([^|]+?)\s*\|\s*`@fontsource\//gm)].map((m) => m[1]);
}
const EFECTOS = [
  { id: "original", nombre: "Original de la composición" },
  { id: "74", nombre: "74 · Palabras que suben (per-word-rise)" },
  { id: "63", nombre: "63 · Golpe (caption-kinetic-slam, máx. 1,12)" },
  { id: "64", nombre: "64 · Barrido de izquierda a derecha (caption-clip-wipe)" },
  { id: "76", nombre: "76 · Máquina de escribir (typewriter)" },
];

// caras: Trabajo/<video>/cara_fina.json (coordenadas del video del corte). Si no existe, se mide una vez.
function caras() {
  const f = join(TRABAJO, "cara_fina.json");
  if (!existsSync(f)) {
    const src = (fuente().match(/<video[^>]*\ssrc="([^"]+)"/) || [])[1];
    if (src) for (const py of platform() === "win32" ? ["py", "python", "python3"] : ["python3", "python"]) {
      const r = spawnSync(py, [join(COMP, "tools", "cara_fina.py"), join(COMP, src), f], { stdio: "inherit" });
      if (!r.error && r.status === 0) break;
    }
  }
  return existsSync(f) ? JSON.parse(readFileSync(f, "utf8")) : [];
}
let CARAS = null;
const panelJson = join(TRABAJO, "panel.json");
let borrador = existsSync(panelJson) ? JSON.parse(readFileSync(panelJson, "utf8")).cambios || [] : [];

const TIPOS = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".mjs": "text/javascript", ".css": "text/css", ".json": "application/json", ".woff2": "font/woff2", ".woff": "font/woff", ".ttf": "font/ttf", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml", ".webp": "image/webp", ".mp4": "video/mp4", ".mov": "video/quicktime", ".webm": "video/webm", ".wav": "audio/wav", ".mp3": "audio/mpeg", ".m4a": "audio/mp4" };
function estatico(req, res, f) {
  if (!f.startsWith(COMP) || !existsSync(f) || statSync(f).isDirectory()) { res.writeHead(404); return res.end(); }
  const tam = statSync(f).size, tipo = TIPOS[extname(f).toLowerCase()] || "application/octet-stream";
  const r = req.headers.range && req.headers.range.match(/bytes=(\d*)-(\d*)/);
  if (r) {   // rangos: el video se puede adelantar y atrasar en la vista previa
    const a = r[1] ? +r[1] : 0, b = r[2] ? +r[2] : tam - 1;
    res.writeHead(206, { "content-type": tipo, "content-range": `bytes ${a}-${b}/${tam}`, "accept-ranges": "bytes", "content-length": b - a + 1 });
    return createReadStream(f, { start: a, end: b }).pipe(res);
  }
  res.writeHead(200, { "content-type": tipo, "content-length": tam, "accept-ranges": "bytes" });
  createReadStream(f).pipe(res);
}
// proxy solo para la vista previa: 540 px y un keyframe cada 0,25 s, así la vista salta al instante
// (el render final sigue usando el video original)
function conProxy(html) {
  return html.replace(/(<video[^>]*\ssrc=")([^"]+)(")/g, (m, a, src, b) => {
    const orig = join(COMP, src), dst = join(COMP, "_tmp", "panel", src.replace(/[\\/]/g, "_").replace(/\.\w+$/, "") + "_proxy.mp4");
    if (!existsSync(orig)) return m;
    if (!existsSync(dst) || statSync(dst).mtimeMs < statSync(orig).mtimeMs) {
      mkdirSync(dirname(dst), { recursive: true });
      console.log("Preparando la vista previa de " + src + " (una sola vez)…");
      spawnSync("ffmpeg", ["-v", "error", "-y", "-i", orig, "-vf", "scale=540:-2", "-c:v", "libx264", "-preset", "veryfast", "-crf", "26", "-g", "8", "-keyint_min", "8", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", dst], { stdio: "inherit" });
    }
    return existsSync(dst) ? a + relative(COMP, dst).split(sep).join("/") + b : m;
  });
}
const cuerpo = (req) => new Promise((ok) => { let d = ""; req.on("data", (c) => (d += c)); req.on("end", () => ok(d)); });
const json = (res, o, st = 200) => { res.writeHead(st, { "content-type": "application/json; charset=utf-8" }); res.end(JSON.stringify(o)); };

createServer(async (req, res) => {
  const url = new URL(req.url, "http://127.0.0.1");
  const p = decodeURIComponent(url.pathname);
  try {
    if (p === "/" || p === "/index.html") { res.writeHead(200, { "content-type": TIPOS[".html"] }); return res.end(readFileSync(join(COMP, "panel", "panel.html"))); }
    if (p === "/api/info") {
      if (!CARAS) CARAS = caras();
      const dur = +((fuente().match(/data-duration="([\d.]+)"[^>]*>/) || fuente().match(/DUR\s*=\s*([\d.]+)/) || [, 30])[1]);
      return json(res, { video: VIDEO, html: HTML, dur, paleta: paleta(), fuentes: fuentes(), efectos: EFECTOS, caras: CARAS, cambios: borrador });
    }
    if (p === "/api/borrador" && req.method === "POST") { borrador = JSON.parse(await cuerpo(req)).cambios || []; return json(res, { ok: true }); }
    if (p === "/api/guardar" && req.method === "POST") {
      const b = JSON.parse(await cuerpo(req));
      if (b.problemas && b.problemas.length) return json(res, { ok: false, error: "Hay cambios bloqueados: " + b.problemas.join("; ") }, 400);
      borrador = b.cambios || [];
      writeFileSync(panelJson, JSON.stringify({ video: VIDEO, composicion: HTML, guardado: new Date().toISOString(), cambios: borrador }, null, 1));
      return json(res, { ok: true, archivo: relative(RAIZ, panelJson) });
    }
    if (p === "/c/index.html") {   // la composición con los cambios del borrador aplicados (igual que el render)
      const inj = `<script>window.__PANEL=${JSON.stringify({ cambios: borrador })};window.__EN_PANEL=true;</script><script src="panel/ajustes.js"></script>`;
      res.writeHead(200, { "content-type": TIPOS[".html"], "cache-control": "no-store" });
      return res.end(conProxy(fuente()).replace(/<\/body>(?![\s\S]*<\/body>)/, inj + "</body>"));
    }
    if (p.startsWith("/c/")) return estatico(req, res, resolve(COMP, "." + p.slice(2)));
    res.writeHead(404); res.end();
  } catch (e) { json(res, { ok: false, error: String(e.message || e) }, 500); }
}).listen(PUERTO, "127.0.0.1", () => {
  console.log(`Panel de ${VIDEO} (${HTML}) listo en http://127.0.0.1:${PUERTO}`);
  console.log(`Guardar escribe ${relative(RAIZ, panelJson)}`);
});
