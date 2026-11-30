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

def detectar(g):
    g = cv2.equalizeHist(g)
    for c in (frontal, alt, perfil):
        f = c.detectMultiScale(g, scaleFactor=1.08, minNeighbors=5, minSize=(30, 30))
        if len(f) == 0 and c is perfil: f = c.detectMultiScale(cv2.flip(g, 1), 1.08, 5, minSize=(30, 30)); f = [(W - x - w, y, w, h) for x, y, w, h in f]
        if len(f):
            # la más grande cerca del centro horizontal (la persona que habla)
            return max(f, key=lambda b: b[2] * b[3] - 2 * abs(b[0] + b[2] / 2 - W / 2))
    return None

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
    y0, y1 = y - 0.40 * h - 24, y + 1.12 * h + 24          # pelo arriba, mentón abajo
    dura = [round(x0), round(y0), round(x1 - x0), round(y1 - y0)]
    pro = [round(x0 - 86), round(y0 - 150), round(x1 - x0 + 172), round(y1 - y0 + 236)]
    res.append({"t": round(i * paso, 2), "cara_px": [x, y, w, h], "dura_px": dura, "prohibida_px": pro, "estimada": estimada})
json.dump(res, open(salida, "w", encoding="utf8"), indent=0)
print(f"{len(res)} muestras, {sum(r['estimada'] for r in res)} estimadas por vecinas -> {salida}")
