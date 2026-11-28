// clip_prueba.mjs — genera con FFmpeg un clip de prueba SIN persona (fondo liso de la paleta + textos) para verificar la instalación
// cuando el usuario todavía no tiene un clip suyo. Los efectos con persona (rim flash 149, texto detrás de la cabeza) no se
// pueden probar con este clip: se prueban con su primer video.
// Uso (desde Componentes/):  node tools/clip_prueba.mjs   → ../Material grabado/clip_prueba.mp4 (8 s, 1080×1920, 30 p)
import fs from "node:fs";
import { spawnSync } from "node:child_process";

const css = fs.readFileSync("estilo/estilo.css", "utf8");
const col = (n) => "0x" + (css.match(new RegExp(`--${n}:\\s*#([0-9a-fA-F]{6})`)) || [, "777777"])[1];
// Fuente del sistema para drawtext (FFmpeg no lee .woff2): la primera que exista
const fuentes = ["C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/arial.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
  "/System/Library/Fonts/Supplemental/Arial.ttf", "/Library/Fonts/Arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"];
const f = fuentes.find((p) => fs.existsSync(p));
const esc = (p) => p.replace(/\\/g, "/").replace(/:/g, "\\:");
const txt = (t, y, size, color, a, b) => f ? `,drawtext=fontfile='${esc(f)}':text='${t}':fontsize=${size}:fontcolor=${color}:x=(w-text_w)/2:y=${y}:enable='between(t,${a},${b})'` : "";

fs.mkdirSync("../Material grabado", { recursive: true });
const vf = `drawbox=x=0:y=1180:w=1080:h=740:color=${col("acento-2")}@1:t=fill,drawbox=x=0:y=0:w=1080:h=110:color=${col("acento-1")}@1:t=fill` +
  txt("CLIP DE PRUEBA", 640, 80, col("base-oscura"), 0, 8) +
  txt("sin persona", 740, 56, col("acento-1"), 0.5, 8) +
  txt("1", 860, 200, col("base-oscura"), 0, 2.67) + txt("2", 860, 200, col("base-oscura"), 2.67, 5.33) + txt("3", 860, 200, col("base-oscura"), 5.33, 8) +
  ",format=yuv420p";
const r = spawnSync("ffmpeg", ["-v", "error", "-y", "-f", "lavfi", "-i", `color=c=${col("papel")}:s=1080x1920:r=30:d=8`,
  "-f", "lavfi", "-i", "sine=frequency=220:sample_rate=48000:duration=8,volume=0.05",
  "-vf", vf, "-c:v", "libx264", "-crf", "18", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
  "-c:a", "aac", "-shortest", "../Material grabado/clip_prueba.mp4"], { encoding: "utf8" });
if (r.status !== 0) { console.error(r.stderr); process.exit(1); }
console.log("Listo: Material grabado/clip_prueba.mp4" + (f ? "" : " (sin textos: no encontré una fuente del sistema)"));
