# tomas.py — decide si un video va en modo B-roll y clasifica cada toma (todo local: ffmpeg + numpy + OpenCV 4).
# Uso:  py tools/tomas.py <carpeta_o_archivos...> --salida Trabajo/<video>/tomas.json [--hojas Trabajo/<video>/tomas]
#   1 sola toma           → modo "normal" (se edita como siempre, sin B-roll externo).
#   2 o más tomas         → modo "broll" y cada toma queda como:
#     PRINCIPAL     la que más voz tiene con la cara a cámara (su audio manda)
#     OTRO_ANGULO   también habla a cámara y su audio coincide con la principal (se da el desfase para sincronizar)
#     BROLL         casi sin voz o sin cara a cámara (lugares, manos, objetos, acciones, detalles)
#     AMBIGUA       no queda claro: se le pregunta al usuario
# Para cada B-roll: luz, 3 colores dominantes, nitidez/estabilidad por segundo y sus mejores segundos.
import sys, os, json, glob, subprocess, argparse
import numpy as np
import cv2

VIDEO_EXT = (".mp4", ".mov", ".m4v", ".mkv", ".avi", ".webm")
ap = argparse.ArgumentParser()
ap.add_argument("entradas", nargs="+")
ap.add_argument("--salida", required=True)
ap.add_argument("--hojas", default=None, help="carpeta para una hoja de contacto por toma (para mirarlas y etiquetarlas)")
a = ap.parse_args()

archivos = []
for e in a.entradas:
    if os.path.isdir(e): archivos += sorted(f for f in glob.glob(os.path.join(e, "*")) if f.lower().endswith(VIDEO_EXT))
    elif e.lower().endswith(VIDEO_EXT): archivos.append(e)
if not archivos: sys.exit("No encontré videos en: " + ", ".join(a.entradas))

def run(cmd, **kw): return subprocess.run(cmd, capture_output=True, **kw)
def info(f):
    j = json.loads(run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,color_transfer", "-of", "json", f]).stdout)
    v = next((s for s in j["streams"] if s["codec_type"] == "video"), {})
    return float(j["format"]["duration"]), v.get("width", 0), v.get("height", 0), v.get("color_transfer", ""), any(s["codec_type"] == "audio" for s in j["streams"])

def envolvente(f, hz=100):
    # energía de la voz (banda 150–3500 Hz) a 100 muestras/s, en dB
    raw = run(["ffmpeg", "-v", "error", "-i", f, "-vn", "-ac", "1", "-ar", "16000", "-af", "highpass=f=150,lowpass=f=3500", "-f", "s16le", "-"]).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    n = len(x) // (16000 // hz)
    if n == 0: return np.zeros(1)
    rms = np.sqrt((x[: n * (16000 // hz)].reshape(n, -1) ** 2).mean(1) + 1e-10)
    return 20 * np.log10(rms)

def voz(env):
    # fracción del tiempo con voz: más de 18 dB sobre el piso de ruido de la toma y por encima de -45 dBFS
    piso = np.percentile(env, 10)
    hablado = (env > piso + 18) & (env > -45)
    k = np.ones(30) / 30   # se suaviza 0,3 s para no contar golpes sueltos
    return float((np.convolve(hablado.astype(float), k, "same") > 0.5).mean())

cascada = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
def cuadros(f, fps, w=360):
    raw = run(["ffmpeg", "-v", "error", "-i", f, "-vf", f"fps={fps},scale={w}:-2,format=gray", "-f", "rawvideo", "-"]).stdout
    p = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:stream_side_data=rotation", "-of", "json", f]).stdout
    s = json.loads(p)["streams"][0]; W0, H0 = s["width"], s["height"]
    rot = abs(int(next((d.get("rotation", 0) for d in s.get("side_data_list", [])), 0) or 0))
    if rot in (90, 270): W0, H0 = H0, W0
    h = int(round(H0 * w / W0 / 2) * 2)
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w)

def analizar(f):
    dur, W, H, trc, hay_audio = info(f)
    env = envolvente(f) if hay_audio else np.full(int(dur * 100), -90.0)
    g = cuadros(f, 2)
    caras = []
    for fr in g[::2]:   # 1 por segundo
        d = cascada.detectMultiScale(cv2.equalizeHist(fr), 1.1, 6, minSize=(int(0.09 * fr.shape[1]),) * 2)
        caras.append(len(d) > 0)
    # nitidez (varianza del laplaciano) y temblor (diferencia entre cuadros) por segundo
    nit = [float(cv2.Laplacian(fr, cv2.CV_64F).var()) for fr in g]
    mov = [0.0] + [float(np.abs(g[i].astype(int) - g[i - 1]).mean()) for i in range(1, len(g))]
    return {"archivo": f, "dur": round(dur, 2), "res": f"{W}x{H}", "hdr": trc in ("arib-std-b67", "smpte2084"), "es_4k": max(W, H) >= 3000,
            "voz": round(voz(env), 2), "cara": round(float(np.mean(caras)) if caras else 0, 2), "_env": env, "_nit": nit, "_mov": mov}

def desfase(e1, e2, max_s=30):
    # envolventes de voz en escala lineal (100 Hz): se busca el desfase con la mayor correlación de Pearson
    # en la parte que se solapa (mínimo 3 s). Devuelve (desfase de e2 respecto a e1 en s, fuerza 0–1).
    x, y = 10 ** (e1 / 20), 10 ** (e2 / 20)
    mejor = (-1.0, 0)
    for lag in range(-max_s * 100, max_s * 100 + 1, 2):
        xs, ys = (x[lag:], y) if lag >= 0 else (x, y[-lag:])
        m = min(len(xs), len(ys))
        if m < 300: continue
        a_, b_ = xs[:m], ys[:m]
        if a_.std() < 1e-6 or b_.std() < 1e-6: continue
        c = float(np.corrcoef(a_, b_)[0, 1])
        if c > mejor[0]: mejor = (c, lag)
    c, lag = mejor
    for l2 in (lag - 1, lag + 1):   # afina al centésimo
        xs, ys = (x[l2:], y) if l2 >= 0 else (x, y[-l2:]); m = min(len(xs), len(ys))
        if m >= 300:
            c2 = float(np.corrcoef(xs[:m], ys[:m])[0, 1])
            if c2 > c: c, lag = c2, l2
    return round(lag / 100, 2), round(max(c, 0), 2)

def paleta_y_luz(f, dur):
    raw = run(["ffmpeg", "-v", "error", "-i", f, "-vf", "fps=1,scale=96:-2", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]).stdout
    px = np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(np.float32)
    luz = float((0.2126 * px[:, 0] + 0.7152 * px[:, 1] + 0.0722 * px[:, 2]).mean())
    _, et, cen = cv2.kmeans(px[:: max(1, len(px) // 20000)], 3, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0), 3, cv2.KMEANS_PP_CENTERS)
    orden = np.argsort(-np.bincount(et.ravel(), minlength=3))
    return ("oscura" if luz < 70 else "media" if luz < 150 else "clara"), ["#%02x%02x%02x" % tuple(int(v) for v in cen[i]) for i in orden]

def mejores(t):
    # ventanas de 2 s con más nitidez y menos temblor (cuadros a 2 fps)
    nit, mov = np.array(t["_nit"]), np.array(t["_mov"])
    if len(nit) < 4: return [[0, t["dur"]]]
    puntaje = nit / (np.median(nit) + 1e-6) - 0.6 * mov / (np.median(mov) + 1e-6)
    v = np.convolve(puntaje, np.ones(4) / 4, "valid")
    out = []
    for i in np.argsort(-v):
        s = i / 2
        if all(abs(s - o[0]) >= 2 for o in out): out.append([round(float(s), 1), round(float(min(s + 2, t["dur"])), 1)])
        if len(out) == 3: break
    return sorted(out)

T = [analizar(f) for f in archivos]
modo = "normal" if len(T) == 1 else "broll"
habla = [t for t in T if t["voz"] >= 0.35 and t["cara"] >= 0.4]
if modo == "normal":
    T[0]["tipo"] = "PRINCIPAL"
else:
    prin = max(habla or T, key=lambda t: t["voz"] * t["dur"] * (0.5 + t["cara"]))
    for t in T:
        if t is prin: t["tipo"] = "PRINCIPAL"; continue
        if t in habla:
            d, fuerza = desfase(prin["_env"], t["_env"])
            t["sync"] = {"desfase_s": d, "fuerza": fuerza}
            t["tipo"] = "OTRO_ANGULO" if fuerza >= 0.6 else "AMBIGUA"
            if t["tipo"] == "AMBIGUA": t["duda"] = "habla a cámara pero no dice lo mismo que la principal (¿otra parte del guion?)"
        elif t["voz"] < 0.2 or t["cara"] < 0.25:
            t["tipo"] = "BROLL"
        else:
            t["tipo"] = "AMBIGUA"; t["duda"] = "algo de voz y de cara: ¿B-roll con sonido ambiente o una toma hablada?"
for t in T:
    if t["tipo"] in ("BROLL", "AMBIGUA"):
        t["luz"], t["colores"] = paleta_y_luz(t["archivo"], t["dur"])
        t["mejores_s"] = mejores(t)
    if a.hojas:
        os.makedirs(a.hojas, exist_ok=True)
        hoja = os.path.join(a.hojas, os.path.splitext(os.path.basename(t["archivo"]))[0] + ".jpg")
        n = max(1, min(12, int(t["dur"])))
        run(["ffmpeg", "-v", "error", "-y", "-i", t["archivo"], "-vf", f"fps={n}/{t['dur']},scale=200:-2,tile={n}x1", "-frames:v", "1", hoja])
        t["hoja"] = hoja

limpio = [{k: v for k, v in t.items() if not k.startswith("_")} for t in T]
os.makedirs(os.path.dirname(os.path.abspath(a.salida)), exist_ok=True)
json.dump({"modo": modo, "tomas": limpio}, open(a.salida, "w", encoding="utf8"), ensure_ascii=False, indent=1)
sys.stdout.reconfigure(encoding="utf-8")
print("MODO:", modo.upper())
for t in limpio:
    extra = f" · sync {t['sync']['desfase_s']} s (fuerza {t['sync']['fuerza']})" if "sync" in t else ""
    extra += f" · luz {t['luz']} · mejores {t['mejores_s']}" if "mejores_s" in t else ""
    extra += f" · DUDA: {t['duda']}" if "duda" in t else ""
    print(f"{os.path.basename(t['archivo'])}: {t['tipo']} — {t['dur']} s, {t['res']}{' HDR' if t['hdr'] else ''}, voz {int(t['voz']*100)} %, cara {int(t['cara']*100)} %{extra}")
