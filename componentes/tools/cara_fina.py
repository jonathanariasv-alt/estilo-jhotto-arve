# cara_fina.py — caja de la cara con un detector real (OpenCV Haar, local y gratis), cada 0,25 s.
# La piel sola falla cuando hay una mano en la barbilla o el cuello a la vista; el detector no.
# Uso: py tools/cara_fina.py <video_del_corte.mp4> <salida.json> [--paso 0.25]
# Salida por muestra: t, cara_px (detector), dura_px (cabeza: pelo → mentón + 24 px; NADA puede tocarla)
# y prohibida_px (dura + 86 px a los lados y abajo, 150 px sobre el pelo: zona de aviso).
import sys, json, subprocess
import numpy as np
import cv2

video, salida = sys.argv[1], sys.argv[2]
paso = float(sys.argv[sys.argv.index("--paso") + 1]) if "--paso" in sys.argv else 0.25
W, H, K = 540, 960, 2
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video], capture_output=True, text=True).stdout.strip())
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vf", f"fps={1/paso},scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
cuadros = np.frombuffer(raw, np.uint8).reshape(-1, H, W)
frontal = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
alt = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_alt2.xml")
perfil = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_profileface.xml")

try:   # MediaPipe (más preciso, pocos falsos positivos en follaje, texto o agua); si no está, Haar de OpenCV
    import os as _os; _os.environ.setdefault("GLOG_minloglevel", "3")
    import mediapipe as _mp
    _MPF = _mp.solutions.face_detection.FaceDetection(model_selection=1, min_detection_confidence=0.6)
except Exception:
    _MPF = None

def detectar_mp(rgb):
    r = _MPF.process(rgb)
    if not r.detections: return None
    caras = []
    for d in r.detections:
        b = d.location_data.relative_bounding_box
        caras.append((b.xmin * W, b.ymin * H, b.width * W, b.height * H))
    caras = [c for c in caras if c[2] > 12]
    # descarta luces (bombillos, sol, velas): una "cara" con más de un cuarto de píxeles quemados no es una cara
    def quemada(c):
        x, y, w, h = [int(round(v)) for v in c]
        z = rgb[max(0, y):max(0, y) + max(1, h), max(0, x):max(0, x) + max(1, w)]
        if not z.size: return False
        m = z.astype(float).mean(axis=2)
        if float((m > 205).mean()) > 0.2 or float((m > 230).mean()) > 0.06: return True   # luz muy brillante o un punto de luz
        b = m[m > 180]   # bombillo: mancha clara y plana (sin textura de piel) sobre fondo oscuro
        return b.size > 0 and float((m > 180).mean()) > 0.12 and float(b.std()) < 18
    caras = [c for c in caras if not quemada(c)]
    return max(caras, key=lambda b: b[2] * b[3] - 2 * abs(b[0] + b[2] / 2 - W / 2)) if caras else None

def detectar(g):
    g = cv2.equalizeHist(g)
    for c in (frontal, alt, perfil):
        f = c.detectMultiScale(g, scaleFactor=1.08, minNeighbors=5, minSize=(30, 30))
        if len(f) == 0 and c is perfil: f = c.detectMultiScale(cv2.flip(g, 1), 1.08, 5, minSize=(30, 30)); f = [(W - x - w, y, w, h) for x, y, w, h in f]
        if len(f):
            # la más grande cerca del centro horizontal (la persona que habla)
            return max(f, key=lambda b: b[2] * b[3] - 2 * abs(b[0] + b[2] / 2 - W / 2))
    return None

if _MPF:
    raw_c = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vf", f"fps={1/paso},scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    color = np.frombuffer(raw_c, np.uint8).reshape(-1, H, W, 3)
    det = [detectar_mp(np.ascontiguousarray(c)) for c in color]
else:
    det = [detectar(g) for g in cuadros]
# huecos: se rellenan con la detección más cercana en el tiempo (la cara no salta)
ok = [i for i, d in enumerate(det) if d is not None]
res = []
for i in range(len(cuadros)):
    if det[i] is None:
        if not ok: continue
        j = min(ok, key=lambda k: abs(k - i)); d = det[j]; estimada = True
    else:
        d = det[i]; estimada = False
    x, y, w, h = [int(v) * K for v in d]
    x0, x1 = x - 0.12 * w - 24, x + 1.12 * w + 24
    # pelo arriba, mentón abajo: la caja de MediaPipe ya llega a la barbilla; la de Haar se queda en la boca
    y0, y1 = (y - 0.45 * h - 24, y + 1.0 * h + 24) if _MPF else (y - 0.40 * h - 24, y + 1.12 * h + 24)
    dura = [round(x0), round(y0), round(x1 - x0), round(y1 - y0)]
    pro = [round(x0 - 86), round(y0 - 150), round(x1 - x0 + 172), round(y1 - y0 + 236)]
    res.append({"t": round(i * paso, 2), "cara_px": [x, y, w, h], "dura_px": dura, "prohibida_px": pro, "estimada": estimada})
json.dump(res, open(salida, "w", encoding="utf8"), indent=0)
print(f"{len(res)} muestras, {sum(r['estimada'] for r in res)} estimadas por vecinas -> {salida}")
