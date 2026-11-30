// aplicar.mjs — crea la versión siguiente de la composición con los cambios guardados en el panel.
// Uso: node panel/aplicar.mjs --video MI_VIDEO
// Lee Trabajo/<video>/panel.json y escribe videos/<base>_v(N+1).html (con panel/ajustes.js y los cambios dentro).
// Después: tools/textos.mjs, render y medir.py (control de 7 puntos) antes de entregar.
import { readFileSync, writeFileSync, existsSync } from "node:fs";
import { join, resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const arg = (n) => { const i = process.argv.indexOf("--" + n); return i > 0 ? process.argv[i + 1] : null; };
const COMP = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const VIDEO = arg("video");
const pj = join(COMP, "..", "Trabajo", VIDEO || "", "panel.json");
if (!VIDEO || !existsSync(pj)) { console.error("No encuentro " + pj); process.exit(1); }
const P = JSON.parse(readFileSync(pj, "utf8"));
let html = readFileSync(join(COMP, P.composicion), "utf8");
const m = P.composicion.match(/^(.*)_v(\d+)\.html$/);
const n = m ? +m[2] + 1 : 2, base = m ? m[1] : P.composicion.replace(/\.html$/, "");
let salida = `${base}_v${n}.html`;
while (existsSync(join(COMP, salida))) salida = `${base}_v${n + 1}.html`;
const nv = salida.match(/_v(\d+)\.html$/)[1];
const id = (html.match(/data-composition-id="([^"]+)"/) || [])[1];
if (id) { const nid = id.replace(/-v\d+$/, "") + "-v" + nv; html = html.split(`"${id}"`).join(`"${nid}"`); }
html = html.replace(/<title>([^<]*)<\/title>/, (_, t) => `<title>${t.replace(/ v\d+.*$/, "")} v${nv} — cambios del panel</title>`);
const inj = `<script>window.__PANEL=${JSON.stringify({ cambios: P.cambios })};</script><script src="panel/ajustes.js"></script>`;
html = html.replace(/<\/body>(?![\s\S]*<\/body>)/, inj + "\n</body>");
writeFileSync(join(COMP, salida), html);
console.log(JSON.stringify({ composicion: salida, cambios: P.cambios.length }));
