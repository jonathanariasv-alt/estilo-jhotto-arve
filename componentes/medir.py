# medir.py — control final de un video (CLAUDE.md §6). Reutilizable en cada video.
# Uso:
#   python medir.py --video ../Resultados/X.mp4 --html videos/X.html [--proyecto .] [--paso 0.5]
# Reporta:
#   (a) tramo más largo sin un cambio significativo (corte, punch-in, gráfico que entra/sale)
#   (b) % de tiempo con encuadre quieto (sin zoom/movimiento de cámara) y el tramo quieto más largo
#   (c) gráficos de DELANTE dentro de la zona prohibida (cara + pelo + margen del estilo)
#   (d) % del tiempo con elementos de papel (elementos marcados data-papel en la composición)
#   (e) LUFS integrado y pico real
#   (f) textos y gráficos (delante y detrás) fuera de la zona segura de Reels 1080×1920:
#       nada en y < 270, y > 1500, x < 60, x > 1020, ni en x > 930 cuando y > 900 (botones de la derecha)
# Solo numpy + ffmpeg + HyperFrames 0.9.102 por npx (local, gratis). Sin opencv.
# Convención: las capas que NO son de delante llevan id sombra, fondo, gl, rasgo o fotos.
import argparse, json, os, re, shutil, subprocess, sys, glob
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("--video", required=True)
ap.add_argument("--html", required=True, help="composición fuente (para las capas de delante y el papel)")
ap.add_argument("--proyecto", default=".")
ap.add_argument("--paso", type=float, default=0.5)
ap.add_argument("--salida", default=None)
a = ap.parse_args()

def sh(cmd, **kw):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True, **kw)

dur = float(sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{a.video}"').stdout.strip())
W, H = 90, 160  # escala de análisis (1:12)

def cuadros(fps):
    raw = subprocess.run(f'ffmpeg -v error -i "{a.video}" -vf fps={fps},scale={W}:{H},format=gray -f rawvideo -', shell=True, capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)

# ---------- (a) cambios significativos ----------
g = cuadros(10)
d = np.abs(g[1:] - g[:-1]).mean(axis=(1, 2))
UMBRAL = 3.0                       # gris 0–255; hablar ≈ 0,5–1,5; cortes, punch-ins y gráficos > 3
ev = [0.0] + [round((i + 1) / 10, 2) for i, v in enumerate(d) if v > UMBRAL] + [dur]
gaps = [(ev[i], ev[i + 1]) for i in range(len(ev) - 1)]
mayor = max(gaps, key=lambda x: x[1] - x[0])

# ---------- (b) encuadre quieto: mejor escala entre t y t+0,5 s ----------
def escala(img, s):
    # zoom alrededor del origen de cámara (50 % 45 %), interpolación bilineal
    cy, cx = 0.45 * (H - 1), 0.5 * (W - 1)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    sy, sx = cy + (yy - cy) / s, cx + (xx - cx) / s
    y0, x0 = np.clip(np.floor(sy).astype(int), 0, H - 2), np.clip(np.floor(sx).astype(int), 0, W - 2)
    fy, fx = np.clip(sy - y0, 0, 1), np.clip(sx - x0, 0, 1)
    return (img[y0, x0] * (1 - fy) * (1 - fx) + img[y0 + 1, x0] * fy * (1 - fx) + img[y0, x0 + 1] * (1 - fy) * fx + img[y0 + 1, x0 + 1] * fy * fx)
paso = 5  # 0,5 s en cuadros de 10 fps
ESC = [0.97, 0.98, 0.99, 0.995, 1.0, 1.005, 1.01, 1.02, 1.03]
quieto = []
borde = np.zeros((H, W), bool); borde[:int(0.22 * H)] = True; borde[:, :12] = True; borde[:, -12:] = True   # fondo: techo y lados
for i in range(0, len(g) - paso, paso):
    A_, B_ = g[i], g[i + paso]
    errs = [np.abs(escala(A_, s)[borde] - B_[borde]).mean() for s in ESC]
    s_best = ESC[int(np.argmin(errs))]
    corte = np.abs(A_ - B_).mean() > 12
    quieto.append((not corte) and s_best == 1.0)
pct_quieto = 100.0 * sum(quieto) / max(1, len(quieto))
run, mejor_run = 0, 0
for q in quieto:
    run = run + 1 if q else 0; mejor_run = max(mejor_run, run)
mayor_quieto = mejor_run * 0.5

# ---------- (c) gráficos de delante en la zona prohibida ----------
tiempos = [round(t, 2) for t in np.arange(0.25, dur - 0.05, a.paso)]
proy = os.path.abspath(a.proyecto)
tmp = os.path.join(proy, "_tmp", "medir_delante"); shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp, exist_ok=True)
html = open(a.html, encoding="utf8").read()
html = html.replace("</style>", "  #sombra, #fondo, #gl, #rasgo, #fotos { opacity: 0 !important; } html, body, #root { background: #000 !important; }\n  </style>", 1)
idx = os.path.join(proy, "index.html"); respaldo = open(idx, encoding="utf8").read() if os.path.exists(idx) else None
open(idx, "w", encoding="utf8").write(html)
HF = "hyperframes@0.9.102"   # versión fija del Estilo Jhotto Arve (la de las vitrinas aprobadas)
SNAP = f'npx --yes {HF} snapshot "{proy}" -o "{{SALIDA}}" --at {",".join(map(str, tiempos))} --no-end --keep --timeout 170000'
r = sh(SNAP.replace("{SALIDA}", tmp), cwd=proy)
if respaldo is not None: open(idx, "w", encoding="utf8").write(respaldo)

def piel_caja(fr):
    # cara = primer bloque de piel desde arriba, en el centro del cuadro; ancho medido en la franja de la frente,
    # alto = 1,58 × ancho (cara + cuello, proporción medida en la Fase 1 con cara.py)
    r_, g_, b_ = [fr[..., k].astype(float) for k in range(3)]
    y = 0.299 * r_ + 0.587 * g_ + 0.114 * b_; cr = (r_ - y) * 0.713 + 128; cb = (b_ - y) * 0.564 + 128
    p = (cr > 136) & (cr < 172) & (cb > 85) & (cb < 128) & (y > 70) & (g_ > 0.45 * r_)
    Hh, Ww = p.shape
    p[: int(0.15 * Hh)] = False; p[:, : int(0.2 * Ww)] = False; p[:, int(0.8 * Ww):] = False
    filas = p.sum(1)
    ys = np.where(filas >= 6)[0]
    if len(ys) == 0: return None
    y0 = int(ys.min()); banda = p[y0: y0 + int(0.05 * Hh)]
    xs = np.where(banda.sum(0) >= 2)[0]
    if len(xs) < 5: return None
    x0, x1 = int(np.percentile(xs, 3)), int(np.percentile(xs, 97))
    w = x1 - x0
    return [x0, y0, w, int(1.58 * w)]

choques = []
FW, FH = 270, 480; K = 1080 / FW
for t in tiempos:
    fr = np.frombuffer(subprocess.run(f'ffmpeg -v error -ss {t} -i "{a.video}" -frames:v 1 -vf scale={FW}:{FH} -f rawvideo -pix_fmt rgb24 -', shell=True, capture_output=True).stdout, np.uint8)
    if fr.size != FW * FH * 3: continue
    caja = piel_caja(fr.reshape(FH, FW, 3))
    if not caja: continue
    x, y, w, h = [v * K for v in caja]
    menton, pelo = y + h - 60 * (w / 270), y - 80 * (w / 270)          # misma regla que cara.py, escalada al tamaño de la cara
    m = 86 * (w / 270); arriba = 150 * (w / 270)
    zona = (x - m, pelo - arriba, x + w + m, menton + m)
    cand = glob.glob(os.path.join(tmp, f"at-{('%g' % t)}s.png"))
    if not cand: continue
    ovb = subprocess.run(f'ffmpeg -v error -i "{cand[0]}" -vf scale={FW}:{FH},format=gray -f rawvideo -', shell=True, capture_output=True).stdout
    o = np.frombuffer(ovb, np.uint8).reshape(FH, FW)
    zx0, zy0, zx1, zy1 = [int(max(0, v / K)) for v in zona]
    sub = o[zy0:zy1, zx0:zx1] > 40
    if sub.size and sub.mean() > 0.004:
        choques.append({"t": t, "pixeles_%": round(100 * sub.mean(), 2), "zona_px": [round(v) for v in zona]})

# ---------- (f) zona segura de Reels (textos y gráficos de delante y de detrás, sin el video) ----------
# Prohibido: y < 270 (usuario y "Audio original"), y > 1500 (descripción), x < 60 o x > 1020 (márgenes),
# y x > 930 cuando y > 900 (columna de botones). El video se oculta y el fondo queda gris medio.
# Los fondos de color plano a pantalla completa llevan class="fondo-plano" y tampoco cuentan. Las transiciones a pantalla completa (≤ 0,4 s) llevan id fuga, ht o gl y no cuentan.
ZS = {"arriba": 270, "abajo": 1500, "lado": 60, "botones_x": 930, "botones_y": 900}
tmp2 = os.path.join(proy, "_tmp", "medir_zona"); shutil.rmtree(tmp2, ignore_errors=True); os.makedirs(tmp2, exist_ok=True)
html2 = open(a.html, encoding="utf8").read()
html2 = html2.replace("</style>", "  video, video ~ img, #fondo, #gl, #fotos, #fuga, #ht, .velo, .fondo-plano { opacity: 0 !important; } #sombra { filter: none !important; } #cam, html, body, #root { background: #808080 !important; }" + chr(10) + "  </style>", 1)
open(idx, "w", encoding="utf8").write(html2)
r2 = sh(SNAP.replace("{SALIDA}", tmp2), cwd=proy)
if respaldo is not None: open(idx, "w", encoding="utf8").write(respaldo)
fuera = []
def k_(v): return int(round(v / K))
for t in tiempos:
    cand = glob.glob(os.path.join(tmp2, f"at-{('%g' % t)}s.png"))
    if not cand: continue
    ovb = subprocess.run(f'ffmpeg -v error -i "{cand[0]}" -vf scale={FW}:{FH},format=gray -f rawvideo -', shell=True, capture_output=True).stdout
    o = np.abs(np.frombuffer(ovb, np.uint8).reshape(FH, FW).astype(int) - 128) > 40   # fondo gris: se ven textos claros y oscuros
    zonas = {"arriba": o[:k_(ZS["arriba"])], "abajo": o[k_(ZS["abajo"]):], "izquierda": o[:, :k_(ZS["lado"])],
             "derecha": o[:, k_(1080 - ZS["lado"]):], "botones": o[k_(ZS["botones_y"]):, k_(ZS["botones_x"]):]}
    malos = {n: int(z.sum()) for n, z in zonas.items() if z.sum() >= 12}
    if malos: fuera.append({"t": t, "pixeles": malos})

# ---------- (d) papel ----------
tramos = set()
for m_ in re.finditer(r'<[^>]*data-papel[^>]*>', open(a.html, encoding="utf8").read()):
    s = re.search(r'data-start="([\d.]+)"', m_.group(0)); dd = re.search(r'data-duration="([\d.]+)"', m_.group(0))
    if s and dd: tramos.add((round(float(s.group(1)), 2), round(float(s.group(1)) + float(dd.group(1)), 2)))
papel, fin = 0.0, -1.0                      # unión de tramos: dos elementos de papel a la vez cuentan una sola vez
for t0, t1 in sorted(tramos):
    if t1 > fin: papel += t1 - max(t0, fin); fin = t1
pct_papel = 100 * papel / dur

# ---------- (e) sonido ----------
eb = sh(f'ffmpeg -hide_banner -nostats -i "{a.video}" -af ebur128=peak=true -f null -').stderr
lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", eb)[-1]; pico = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", eb)[-1]

rep = {"duracion_s": dur,
       "a_tramo_mas_largo_sin_cambio_s": round(mayor[1] - mayor[0], 2), "a_donde": mayor,
       "b_pct_encuadre_quieto": round(pct_quieto, 1), "b_tramo_quieto_mas_largo_s": mayor_quieto,
       "c_choques_con_la_cara": choques, "c_muestras": len(tiempos),
       "d_pct_papel": round(pct_papel, 1),
       "f_fuera_de_zona_segura": fuera, "e_lufs": float(lufs), "e_pico_real_dbfs": float(pico)}
if a.salida: json.dump(rep, open(a.salida, "w", encoding="utf8"), ensure_ascii=False, indent=1)
sys.stdout.reconfigure(encoding="utf-8")
print(json.dumps(rep, ensure_ascii=False, indent=1))
if fuera: print("ATENCIÓN: hay textos o gráficos fuera de la zona segura de Reels en", [float(f["t"]) for f in fuera], "-> corrige y vuelve a renderizar antes de entregar.")
