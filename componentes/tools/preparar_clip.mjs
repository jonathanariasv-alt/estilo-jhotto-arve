// preparar_clip.mjs — toma un clip del usuario de "Material grabado/" y deja en assets/clip_usuario/ todo lo que leen las vitrinas.
// HyperFrames solo sirve archivos que están DENTRO de la carpeta del proyecto (Componentes/), por eso se prepara aquí una copia
// normalizada; el original en "Material grabado/" nunca se toca.
//
// Uso (desde Componentes/):
//   node tools/preparar_clip.mjs                      → usa el video más reciente de ../Material grabado/
//   node tools/preparar_clip.mjs "../Material grabado/mi_clip.mov"
//   node tools/preparar_clip.mjs <clip> --sin-recortes   → no quita el fondo (clip sin persona, o para probar rápido)
//   node tools/preparar_clip.mjs <clip> --solo-base      → solo base.mp4, cuadros y fotogramas gl (lo que usa la vitrina 0-prueba)
//
// Necesita ffmpeg/ffprobe en el PATH y npx (Node). Todo local y gratis.
import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";

const HF = "hyperframes@0.9.102";
const LARGO = 30.6;                       // las vitrinas recorren 30,6 s de clip
const args = process.argv.slice(2);
const SIN_RECORTES = args.includes("--sin-recortes"), SOLO_BASE = args.includes("--solo-base");
let clip = args.find((a) => !a.startsWith("--"));
const OUT = "assets/clip_usuario", G3 = OUT + "/g3", GL = OUT + "/gl";

function corre(cmd, a, opc = {}) {
  const r = spawnSync(cmd, a, { encoding: "utf8", shell: process.platform === "win32" && cmd === "npx", ...opc });
  if (r.status !== 0) { console.error((r.stderr || r.stdout || "").slice(-2000)); throw new Error(`falló: ${cmd} ${a.slice(0, 6).join(" ")}`); }
  return r.stdout;
}
const ff = (a) => corre("ffmpeg", ["-v", "error", "-y", ...a]);
const BT709 = ["-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709"];

if (!fs.existsSync("hyperframes.json")) throw new Error("Corre este script desde la carpeta Componentes/.");
if (!clip) {
  const M = "../Material grabado";
  const vids = fs.existsSync(M) ? fs.readdirSync(M).filter((f) => /\.(mov|mp4|m4v|mkv|webm)$/i.test(f)).map((f) => path.join(M, f)) : [];
  if (!vids.length) throw new Error('No hay videos en "Material grabado/".');
  clip = vids.sort((a, b) => fs.statSync(b).mtimeMs - fs.statSync(a).mtimeMs)[0];
}
console.log("Clip:", clip);
fs.mkdirSync(G3, { recursive: true }); fs.mkdirSync(GL, { recursive: true });

// ---- 1. base.mp4: SDR Rec.709, 1080×1920, 30 p, repetido hasta 30,6 s ----
const info = JSON.parse(corre("ffprobe", ["-v", "error", "-show_streams", "-of", "json", clip]));
const v = info.streams.find((s) => s.codec_type === "video"), tieneAudio = info.streams.some((s) => s.codec_type === "audio");
const hdr = /arib-std-b67|smpte2084/.test(v.color_transfer || "");
const tono = hdr ? "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv," : "";
const encuadre = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30";
ff(["-stream_loop", "-1", "-i", clip, ...(tieneAudio ? [] : ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]),
  "-t", String(LARGO), "-map", "0:v:0", "-map", tieneAudio ? "0:a:0" : "1:a:0",
  "-vf", tono + encuadre + ",format=yuv420p", "-c:v", "libx264", "-crf", "16", "-g", "30", ...BT709,
  "-c:a", "aac", "-b:a", "192k", "-ar", "48000", OUT + "/base.mp4"]);
console.log(hdr ? "base.mp4 listo (HDR → SDR)" : "base.mp4 listo");
const base = OUT + "/base.mp4";

// ---- 2. cuadros reales (93, 101, 102) y fotogramas de las transiciones gl ----
[3.0, 11.0, 26.0].forEach((t, i) => ff(["-ss", String(t), "-i", base, "-frames:v", "1", "-vf", "crop=1080:1080:0:430,scale=500:500", "-q:v", "3", `${OUT}/cuadro_${i + 1}.jpg`]));
const A_ = "scale=1080:1920", B_ = "crop=800:1422:140:224,scale=1080:1920";
for (let i = 0; i < 20; i++) {
  const t = 0.8 + 1.5 * i, de = i % 2 === 0 ? A_ : B_, a = i % 2 === 0 ? B_ : A_;
  ff(["-ss", t.toFixed(3), "-i", base, "-frames:v", "1", "-vf", de, "-q:v", "3", `${GL}/de_${i}.jpg`]);
  ff(["-ss", (t + 0.4).toFixed(3), "-i", base, "-frames:v", "1", "-vf", a, "-q:v", "3", `${GL}/a_${i}.jpg`]);
}
for (let i = 0; i < 4; i++) ff(["-ss", (0.8 + 1.5 * i).toFixed(3), "-i", base, "-frames:v", "1", "-q:v", "3", `${GL}/fix_de_${i}.jpg`]);
// fotogramas exactos del punto de corte de la vitrina 0-prueba (125 en 5,6 s: plano medio → cerrado 1,35)
ff(["-ss", "5.6", "-i", base, "-frames:v", "1", "-vf", A_, "-q:v", "3", `${GL}/prueba_de.jpg`]);
ff(["-ss", "6.0", "-i", base, "-frames:v", "1", "-vf", B_, "-q:v", "3", `${GL}/prueba_a.jpg`]);
console.log("cuadros y fotogramas gl listos");
if (SOLO_BASE) { console.log("Listo (--solo-base)."); process.exit(0); }

// ---- 3. derivados del grupo 3 (trama, congelados, look) con la paleta de estilo/estilo.css ----
ff(["-i", base, "-vf", "scale=540:960,gblur=sigma=9,format=yuv420p", "-an", "-c:v", "libx264", "-crf", "22", "-g", "30", ...BT709, OUT + "/base_desenfocado.mp4"]);
const css = fs.readFileSync("estilo/estilo.css", "utf8"), col = (n) => (css.match(new RegExp(`--${n}:\\s*#([0-9a-fA-F]{6})`)) || [])[1];
const P2 = [col("base-oscura"), col("papel")], P5 = [col("base-oscura"), col("base-clara"), col("papel"), col("acento-1"), col("acento-2")];
for (const [n, cols] of [[2, P2], [5, P5]]) {
  const raw = Buffer.alloc(256 * 3);
  for (let i = 0; i < 256; i++) { const c = cols[i % cols.length]; for (let k = 0; k < 3; k++) raw[i * 3 + k] = parseInt(c.slice(k * 2, k * 2 + 2), 16); }
  fs.writeFileSync(`${G3}/p${n}.raw`, raw);
  ff(["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "16x16", "-i", `${G3}/p${n}.raw`, `${G3}/pal${n}_256.png`]);
  fs.rmSync(`${G3}/p${n}.raw`);
  ff(["-ss", "8.1", "-t", "2.5", "-i", base, "-i", `${G3}/pal${n}_256.png`, "-filter_complex",
    "[0:v]scale=270:480:flags=area,format=rgb24[s];[s][1:v]paletteuse=dither=bayer:bayer_scale=2,scale=1080:1920:flags=neighbor,format=yuv420p",
    "-an", "-c:v", "libx264", "-crf", "16", "-g", "30", ...BT709, `${G3}/trama${n}.mp4`]);
}
ff(["-ss", "7.52", "-i", base, "-frames:v", "1", `${G3}/congelado_752.png`]);
ff(["-ss", "16.2", "-i", base, "-frames:v", "1", `${G3}/congelado_162.png`]);
ff(["-ss", "20.5", "-t", "2.5", "-i", base, "-vf", "eq=contrast=0.78:brightness=0.07:saturation=0.62,format=yuv420p", "-an", "-c:v", "libx264", "-crf", "16", "-g", "30", ...BT709, `${G3}/plano_lechoso.mp4`]);
ff(["-ss", "20.5", "-t", "2.5", "-i", base, "-vf", "curves=all='0/0 0.25/0.21 0.75/0.74 1/0.92',eq=contrast=1.08:saturation=1.05,vignette=angle=PI/5,format=yuv420p", "-an", "-c:v", "libx264", "-crf", "16", "-g", "30", ...BT709, `${G3}/plano_look.mp4`]);
ff(["-f", "lavfi", "-i", "nullsrc=s=512x512,geq=lum='128+120*(random(1)-0.5)':cb=128:cr=128,format=gray", "-frames:v", "1", `${G3}/grano.png`]);
console.log("derivados del grupo 3 listos");

// ---- 4. tramos y recortes de la persona (fondo quitado en local) ----
const TRAMOS = [["10", 2.5], ["13.1", 2.5], ["18.0", 2.5], ["23.5", 2.366667], ["28.2", 2.3]];   // nombres que leen las vitrinas
for (const [nombre, d] of TRAMOS) {
  const t = Number(nombre);
  const tramo = `${OUT}/tramo_${nombre}.mp4`;
  ff(["-ss", String(t), "-i", base, "-t", String(d), "-an", "-c:v", "libx264", "-crf", "14", "-g", "30", ...BT709, tramo]);
  if (SIN_RECORTES) continue;
  console.log(`quitando el fondo de ${tramo} (puede tardar 1–2 min)…`);
  corre("npx", ["--yes", HF, "remove-background", tramo, "-o", `${OUT}/recorte_${nombre}.webm`, "--quality", "best"]);
}

// ---- 5. fotogramas "a" de las transiciones corregidas (salen de la vitrina de datos en modo tarjeta) ----
{
  const idx = "index.html", respaldo = fs.existsSync(idx) ? fs.readFileSync(idx, "utf8") : null;
  fs.writeFileSync(idx, fs.readFileSync("vitrinas/8-datos.html", "utf8").replace("</style>", "  .etiqueta { display: none !important; }\n  </style>"));
  const tmp = "_tmp/fix_gl"; fs.rmSync(tmp, { recursive: true, force: true }); fs.mkdirSync(tmp, { recursive: true });
  try {
    corre("npx", ["--yes", HF, "snapshot", ".", "-o", tmp, "--at", "1.6,7.9,14.2,20.3", "--no-end", "--keep"]);
    ["1.6", "7.9", "14.2", "20.3"].forEach((t, i) => ff(["-i", `${tmp}/at-${t}s.png`, "-q:v", "3", `${GL}/fix_a_${i}.jpg`]));
  } finally { if (respaldo !== null) fs.writeFileSync(idx, respaldo); else fs.rmSync(idx, { force: true }); }
}
console.log("Listo: assets/clip_usuario/ tiene todo lo que leen las vitrinas.");
