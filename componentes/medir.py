# medir.py — control final de un video (CLAUDE.md §6). Reutilizable en cada video.
# Uso:
#   python medir.py --video ../Resultados/X.mp4 --html videos/X.html [--proyecto .] [--paso 0.5]
# Reporta:
#   (a) tramo más largo sin un cambio significativo (corte, punch-in, gráfico que entra/sale)
#   (b) % de tiempo con encuadre quieto (sin zoom/movimiento de cámara) y el tramo quieto más largo
#   (c) rostro: textos y gráficos de DELANTE sobre la cabeza (pelo → mentón + 24 px). La cara se detecta con
#       OpenCV sobre el video final (tools/cara_fina.py), así ya trae la cámara aplicada (punch-in, modo tarjeta)
#   (d) % del tiempo con elementos de papel (elementos marcados data-papel en la composición)
#   (e) LUFS integrado y pico real
#   (f) textos y gráficos (delante y detrás) fuera de la zona segura de Reels 1080×1920:
#       nada en y < 270, y > 1500, x < 60, x > 1020, ni en x > 930 cuando y > 900 (botones de la derecha)
#   (g) texto en vertical (prohibido): writing-mode, giros de 90°, letras apiladas (código y cajas reales del DOM)
#   (m) sujeto dentro del marco: en cada toma con data-marco (B-roll, polaroid, tarjeta, carrusel, página editorial)
#       la persona (cabeza completa con aire hasta los hombros) o el objeto principal se ve completo (tools/encuadre.py)
#   (k) legibilidad en el DOM real (tools/textos.mjs): textos cortados, pisados o a menos de 20 px entre líneas
#   (h) fondo de color plano: total en segundos (máximo 1,5 s; el modo tarjeta no cuenta)
#   (i) hojas de revisión visual: 1 cuadro cada 0,5 s, para mirarlas TODAS y calificar con la rúbrica
#   Al final imprime el CONTROL DE CALIDAD de 7 puntos (pasa / no pasa). Nada se entrega si algo no pasa.
# Convención: las capas que no son de delante llevan id sombra, fondo, gl, rasgo o fotos; una imagen que ES el video
# (foto congelada) lleva data-es-video y el fondo de papel de una escena lleva class="fondo-escena". Ninguna cuenta como "algo sobre el rostro".
# numpy<2 + opencv-contrib-python 4.11 + mediapipe 0.10.21 + ffmpeg + Node 22 + el CLI de HyperFrames (todo local y gratis).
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
html = html.replace("</style>", "  #sombra, #fondo, #gl, #rasgo, #fotos, [data-es-video], .fondo-plano, .fondo-escena { opacity: 0 !important; } html, body, #root { background: #000 !important; }\n  </style>", 1)
idx = os.path.join(proy, "index.html"); respaldo = open(idx, encoding="utf8").read() if os.path.exists(idx) else None
open(idx, "w", encoding="utf8").write(html)
HF = "hyperframes@0.9.102"   # versión fija del Estilo Jhotto Arve (la de las vitrinas aprobadas)
SNAP = f'npx --yes {HF} snapshot "{proy}" -o "{{SALIDA}}" --at {",".join(map(str, tiempos))} --no-end --keep --timeout 170000'
r = sh(SNAP.replace("{SALIDA}", tmp), cwd=proy)
if respaldo is not None: open(idx, "w", encoding="utf8").write(respaldo)

choques = []
FW, FH = 270, 480; K = 1080 / FW
AQUI = os.path.dirname(os.path.abspath(__file__))
cara_json = os.path.join(proy, "_tmp", "cara_final.json")
sh(f'"{sys.executable}" "{os.path.join(AQUI, "tools", "cara_fina.py")}" "{a.video}" "{cara_json}"')   # el mismo Python que corre medir.py (Windows y Mac)
CARAS = json.load(open(cara_json, encoding="utf8")) if os.path.exists(cara_json) else []
REALES = [c for c in CARAS if not c.get("estimada")]
def dura_en(t):
    # una cara "estimada" (no detectada en ese cuadro) solo cuenta si hay una real a menos de 0,5 s
    # (en B-roll sin personas no hay rostro que proteger; en un video hablado, un texto que tapa la cara sí se atrapa)
    if not REALES: return None
    c = min(REALES, key=lambda c: abs(c["t"] - t))
    if abs(c["t"] - t) > 0.5: return None
    x, y, w, h = c["dura_px"]; return (x, y, x + w, y + h)
for t in tiempos:
    zona = dura_en(t)
    if not zona: continue
    cand = glob.glob(os.path.join(tmp, f"at-{('%g' % t)}s.png"))
    if not cand: continue
    ovb = subprocess.run(f'ffmpeg -v error -i "{cand[0]}" -vf scale={FW}:{FH},format=gray -f rawvideo -', shell=True, capture_output=True).stdout
    o = np.frombuffer(ovb, np.uint8).reshape(FH, FW)
    zx0, zy0, zx1, zy1 = [int(max(0, v / K)) for v in zona]
    sub = o[zy0:zy1, zx0:zx1] > 40
    if sub.size and sub.mean() > 0.01:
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

# ---------- (g) texto en vertical ----------
fuente = open(a.html, encoding="utf8").read()
vertical = []
for m_ in re.finditer(r"writing-mode\s*:\s*vertical[^;]*|text-orientation\s*:[^;]*|rotation\s*:\s*-?(?:90|270)\b|transform\s*:[^;>]*rotate\(\s*-?(?:90|270)deg", fuente):
    vertical.append(m_.group(0))
for m_ in re.finditer(r"#([\w-]+)\s+span\s*\{[^}]*display\s*:\s*block", fuente):   # letras sueltas apiladas
    el = re.search(r'id="' + re.escape(m_.group(1)) + r'"[^>]*>(.*?)</div>', fuente, re.S)
    if el and len(re.findall(r"<span[^>]*>\s*\S\s*</span>", el.group(1))) >= 3: vertical.append("#" + m_.group(1) + ": letras apiladas")
for m_ in re.finditer(r"\.style\.top\s*=\s*\([^)]*[\s(]i\s*\*", fuente):          # letras colocadas una debajo de otra por código
    vertical.append("letras apiladas por código: " + m_.group(0))

# ---------- (k) legibilidad, texto vertical y rostro medidos en el DOM real ----------
tx_json = os.path.join(proy, "_tmp", "textos.json")
cara_reales = os.path.join(proy, "_tmp", "cara_final_reales.json")
json.dump(REALES, open(cara_reales, "w", encoding="utf8"))
sh(f'node "{os.path.join(AQUI, "tools", "textos.mjs")}" --html "{os.path.abspath(a.html)}" --cara "{cara_reales}" --pantalla 1 --dur {dur} --salida "{tx_json}"', cwd=proy)
TX = json.load(open(tx_json, encoding="utf8")) if os.path.exists(tx_json) else None
if TX:
    vertical += [f'{v["t"]} s: {v["texto"]}' for v in TX["verticales"]]
    for z in TX["zona"]: fuera.append({"t": z["t"], "texto": z["texto"], "caja": z["caja"]})
    for c in TX["rostro"]: choques.append({"t": c["t"], "texto": c["texto"], "caja": c["caja"]})

# ---------- (m) sujeto dentro del marco ----------
marcos_mal, marcos_revisados = [], 0
if TX and TX.get("marcos"):
    sys.path.insert(0, os.path.join(AQUI, "tools"))
    os.environ.setdefault("GLOG_minloglevel", "3")
    from encuadre import sujeto, _dims
    dims = {}
    for m in TX["marcos"][::2]:                                   # cada 0,5 s
        f = os.path.join(proy, m["src"])
        if not os.path.exists(f): continue
        if f not in dims: dims[f] = _dims(f)
        vw, vh = dims[f]
        rx, ry, rw, rh = m["rect"]; X0, Y0, X1, Y1 = m["visible"]
        cubre = m.get("ajuste", "cover") != "contain"
        esc = (max if cubre else min)(rw / vw, rh / vh)
        px, py_ = [float(v.strip("%")) / 100 if v.strip().endswith("%") else 0.5 for v in (m.get("posicion") or "50% 50%").split()[:2]]
        offx, offy = (rw - vw * esc) * px, (rh - vh * esc) * py_
        region = [(X0 - rx - offx) / esc, (Y0 - ry - offy) / esc, (X1 - rx - offx) / esc, (Y1 - ry - offy) / esc]
        side = f + ".encuadre.json"   # toma preparada con encuadre.py: se usa la caja del sujeto que guardó
        if os.path.exists(side):
            enc = json.load(open(side, encoding="utf8")); cj = enc["sujeto_en_salida"]
            su = {"tipo": enc["tipo"], "caja": cj[min(len(cj) - 1, max(0, int(m["t_toma"] * 5)))], "cortado": False}
        else:
            raw = subprocess.run(f'ffmpeg -v error -ss {max(0, m["t_toma"])} -i "{f}" -frames:v 1 -f rawvideo -pix_fmt rgb24 -', shell=True, capture_output=True).stdout
            if len(raw) != vw * vh * 3: continue
            su = sujeto(np.frombuffer(raw, np.uint8).reshape(vh, vw, 3).copy())
        marcos_revisados += 1
        if not su:
            marcos_mal.append({"t": m["t"], "src": m["src"], "problema": "no se ve sujeto (persona u objeto) en el marco"}); continue
        x0, y0, x1, y1 = su["caja"]; tol = 0.02 * max(vw, vh)
        # la caja trae aire y hombros; se exige la cabeza/objeto completos (la caja sin márgenes extra de los hombros)
        fuera = [n for n, ok_ in (("arriba", y0 >= region[1] - tol), ("izquierda", x0 >= region[0] - tol), ("derecha", x1 <= region[2] + tol), ("abajo", y1 <= region[3] + tol)) if not ok_]
        if su.get("cortado") or fuera:
            marcos_mal.append({"t": m["t"], "src": m["src"], "tipo": su["tipo"], "cortado_por": fuera or ["la toma misma"]})

# el punto 2 cuida a la persona que habla; una cara DENTRO de un marco (B-roll, foto) la revisa el punto 8
if TX and TX.get("marcos") and CARAS:
    reales = [c for c in CARAS if not c.get("estimada")]
    def _cara_en_marco(t):
        c = min(CARAS, key=lambda c: abs(c["t"] - t))
        if c.get("estimada"):   # no hay cara en ese cuadro: se mira la cara real más cercana
            if not reales: return True
            c = min(reales, key=lambda r: abs(r["t"] - t)); t = c["t"]
        rects = [m["visible"] for m in TX["marcos"] if abs(m["t"] - t) < 0.13]
        x, y, w, h = c["cara_px"]; cx, cy = x + w / 2, y + h / 2
        return any(r[0] <= cx <= r[2] and r[1] <= cy <= r[3] for r in rects)
    choques = [c for c in choques if not _cara_en_marco(c["t"])]
# mientras una escena de papel (class="fondo-escena") cubre la pantalla, la toma de abajo no se ve: su cara no cuenta
if TX and TX.get("escenas"):
    esc = TX["escenas"]
    choques = [c for c in choques if not any(abs(c["t"] - e) <= 0.13 for e in esc)]

# ---------- (h) fondo de color plano (total) ----------
plano = 0.0
for m_ in re.finditer(r'class="[^"]*fondo-plano', fuente):
    antes = [x for x in re.finditer(r'data-start="([\d.]+)"\s+data-duration="([\d.]+)"', fuente[:m_.start()])]
    if antes: plano += float(antes[-1].group(2))

# ---------- (i) hojas de revisión visual: 1 cuadro cada 0,5 s ----------
hojas_dir = os.path.join(os.path.dirname(os.path.abspath(a.salida)) if a.salida else proy, "revision")
shutil.rmtree(hojas_dir, ignore_errors=True); os.makedirs(hojas_dir, exist_ok=True)
sh(f'ffmpeg -v error -i "{a.video}" -vf "fps=2,scale=216:384,tile=8x2" "{os.path.join(hojas_dir, "hoja_%02d.jpg")}"')  # hoja n = segundos 8(n-1) a 8n, de 0,5 en 0,5
hojas = sorted(glob.glob(os.path.join(hojas_dir, "hoja_*.jpg")))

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
_l, _p = re.findall(r"I:\s+(-?[\d.]+) LUFS", eb), re.findall(r"Peak:\s+(-?[\d.]+) dBFS", eb)
lufs, pico = (_l[-1], _p[-1]) if _l else ("nan", "nan")   # sin audio (vitrinas)

rep = {"duracion_s": dur,
       "a_tramo_mas_largo_sin_cambio_s": round(mayor[1] - mayor[0], 2), "a_donde": mayor,
       "b_pct_encuadre_quieto": round(pct_quieto, 1), "b_tramo_quieto_mas_largo_s": mayor_quieto,
       "c_choques_con_la_cara": choques, "c_muestras": len(tiempos),
       "d_pct_papel": round(pct_papel, 1),
       "f_fuera_de_zona_segura": fuera, "e_lufs": float(lufs) if lufs != "nan" else None, "e_pico_real_dbfs": float(pico) if pico != "nan" else None,
       "g_texto_vertical": vertical, "h_fondo_plano_s": round(plano, 2), "i_hojas_revision": hojas,
       "m_marcos_revisados": marcos_revisados, "m_sujeto_cortado": marcos_mal,
       "k_textos_cortados": TX["cortados"] if TX else "sin medir", "k_textos_pisados": TX["pisados"] if TX else "sin medir"}
ok = lambda b: "pasa" if b else "NO PASA"
rep["control"] = {
 "1 zona segura Reels": ok(not fuera),
 "2 rostro libre": ok(not choques),
 "3 texto horizontal": ok(not vertical),
 "4 legibilidad (completo, sin pisarse, >= 20 px)": ok(bool(TX) and not TX["cortados"] and not TX["pisados"]),
 "5 ritmo (<= 3 s sin cambio; plano <= 1,5 s)": ok(mayor[1] - mayor[0] <= 3 and plano <= 1.5),
 "6 volumen -14 LUFS": ok(abs(float(lufs) + 14) <= 1) if lufs != "nan" else "sin audio",
 "8 sujeto dentro del marco": ok(not marcos_mal),
 "7 revisión visual con rúbrica (todo >= 4)": "Claude mira TODAS las hojas de (i), califica cada recurso y anota la nota aquí antes de entregar"}
if a.salida: json.dump(rep, open(a.salida, "w", encoding="utf8"), ensure_ascii=False, indent=1)
sys.stdout.reconfigure(encoding="utf-8")
print(json.dumps(rep, ensure_ascii=False, indent=1))
if vertical: print("ATENCIÓN: texto en vertical (prohibido):", vertical)
if fuera: print("ATENCIÓN: hay textos o gráficos fuera de la zona segura de Reels en", [float(f["t"]) for f in fuera], "-> corrige y vuelve a renderizar antes de entregar.")
