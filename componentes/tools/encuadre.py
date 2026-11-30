# encuadre.py — prepara una toma para meterla en un marco (B-roll, polaroid, tarjeta, carrusel, página editorial).
# Todo local y gratis: MediaPipe 0.10.21 (caras, malla para los ojos, silueta de persona) + saliencia de OpenCV
# (objeto principal cuando no hay persona) + ffmpeg.
#
# 1. ELIGE EL TRAMO: analiza la toma a 6 cuadros/s y escoge el tramo de --dur segundos donde el sujeto está siempre,
#    nítido (laplaciano dentro del sujeto) y, si es persona, con los ojos abiertos.
# 2. RECORTA CON PUNTO DE INTERÉS para la proporción del marco (--aspecto 824:574 horizontal, 464:724 vertical, 1:1…):
#    persona → cabeza completa con aire arriba (pelo y gorros: silueta de MediaPipe), ojos en el tercio superior, hombros;
#    objeto → completo, centrado y con margen. Nunca al centro de la imagen.
#    Si no cabe en esa proporción → sale con código 3 y dice qué proporción sí sirve (cambia de variante o de toma).
# 3. SIGUE AL SUJETO suavemente si se mueve (media móvil de 0,5 s, siempre dentro de los límites que lo dejan completo).
# Uso:
#   py tools/encuadre.py <toma> --aspecto 824:574 --dur 3.6 --ancho 824 --salida assets/<video>/broll_a.mp4
#      [--desde 0 --hasta 99] [--tipo auto|persona|objeto]
#   Escribe <salida> (ya recortada a la proporción: en el HTML va con object-fit: cover y sin más recorte)
#   y <salida>.encuadre.json (tramo elegido, tipo, cajas del sujeto por cuadro). En el HTML el <video> lleva data-marco.
# Como módulo: from encuadre import sujeto  → caja del sujeto en un cuadro (lo usa medir.py, punto 8).
import sys, os, json, subprocess, argparse, math
import numpy as np
import cv2
os.environ.setdefault("GLOG_minloglevel", "3"); os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")
import mediapipe as mp

_fd = mp.solutions.face_detection.FaceDetection(model_selection=1, min_detection_confidence=0.55)
_ss = mp.solutions.selfie_segmentation.SelfieSegmentation(model_selection=0)
_fm = mp.solutions.face_mesh.FaceMesh(static_image_mode=True, max_num_faces=1, refine_landmarks=False)
_sal = cv2.saliency.StaticSaliencyFineGrained_create()
OJO_I, OJO_D = (33, 160, 158, 133, 153, 144), (362, 385, 387, 263, 373, 380)

def _ear(p, idx):
    a, b, c, d, e, f = [p[i] for i in idx]
    return (np.linalg.norm(b - f) + np.linalg.norm(c - e)) / (2 * np.linalg.norm(a - d) + 1e-6)

def sujeto(rgb, tipo="auto"):
    """Caja del sujeto en un cuadro RGB (px del cuadro). Devuelve dict o None.
    persona: caja = cabeza completa (+ aire) hasta los hombros; 'ojos_y', 'ojos_abiertos', 'cara'.
    objeto : caja = objeto principal con margen."""
    H, W = rgb.shape[:2]
    if tipo in ("auto", "persona"):
        r = _fd.process(rgb)
        if r.detections:
            d = max(r.detections, key=lambda d: d.location_data.relative_bounding_box.width)
            bb = d.location_data.relative_bounding_box
            fx, fy, fw, fh = bb.xmin * W, bb.ymin * H, bb.width * W, bb.height * H
            if fw > 0.04 * W:
                m = _ss.process(rgb).segmentation_mask > 0.5
                c0, c1 = int(max(0, fx - 0.25 * fw)), int(min(W, fx + 1.25 * fw))
                filas = np.where(m[:, c0:c1].any(1))[0]
                tope = filas.min() if len(filas) else fy - 0.5 * fh
                tope = min(tope, fy - 0.45 * fh)                       # pelo / gorro: lo que diga la silueta, mínimo 0,45 cara
                ojos_y, abiertos = fy + 0.38 * fh, None
                mm = _fm.process(rgb)
                if mm.multi_face_landmarks:
                    p = np.array([[l.x * W, l.y * H] for l in mm.multi_face_landmarks[0].landmark])
                    ojos_y = float((p[159, 1] + p[386, 1]) / 2)
                    abiertos = bool((_ear(p, OJO_I) + _ear(p, OJO_D)) / 2 > 0.18)
                aire = 0.22 * fh
                caja = [fx - 0.45 * fw, tope - aire, fx + 1.45 * fw, fy + fh + 1.05 * fh]   # hombros ≈ 1 cara bajo el mentón
                return {"tipo": "persona", "caja": [float(v) for v in caja], "cara": [fx, fy, fw, fh], "ojos_y": ojos_y, "ojos_abiertos": abiertos,
                        "cortado": bool(fx < 2 or fy < 2 or fx + fw > W - 2 or tope < 1)}
        if tipo == "persona": return None
    if W != 360:   # el objeto se busca siempre a 360 px de ancho (mismo resultado en cualquier resolución)
        r_ = _objeto(cv2.resize(rgb, (360, int(round(H * 360 / W))), interpolation=cv2.INTER_AREA))
        if not r_: return None
        f_ = W / 360; r_["caja"] = [v * f_ for v in r_["caja"]]; return r_
    return _objeto(rgb)

def _objeto(rgb):
    H, W = rgb.shape[:2]
    ok, s = _sal.computeSaliency(cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR))
    if not ok: return None
    s = cv2.normalize(s.astype(np.float32), None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)   # el mapa puede venir en 0–1 o 0–255
    _, b = cv2.threshold(cv2.GaussianBlur(s, (9, 9), 0), 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    b = cv2.morphologyEx(b, cv2.MORPH_CLOSE, np.ones((int(W * 0.015) | 1,) * 2, np.uint8))
    n, et, st, _ = cv2.connectedComponentsWithStats(b)
    # zonas salientes que no tocan el borde; la principal = más saliencia × cercanía al centro
    zonas = []
    for i in range(1, n):
        x, y, w, h, area = st[i]
        if area < 0.004 * W * H or x <= 1 or y <= 1 or x + w >= W - 1 or y + h >= H - 1: continue
        masa = float(s[et == i].sum())
        cx, cy = (x + w / 2 - W / 2) / W, (y + h / 2 - H / 2) / H
        zonas.append([masa * (1 - 0.8 * math.hypot(cx, cy)), [x, y, x + w, y + h]])
    if not zonas: return None
    zonas.sort(key=lambda z: -z[0])
    x0, y0, x1, y1 = zonas[0][1]
    cerca = 0.04 * max(W, H)
    cambio = True
    while cambio:   # se le suma lo que está pegado (las partes del mismo objeto)
        cambio = False
        for _, (a0, b0, a1, b1) in zonas[1:]:
            if a0 < x1 + cerca and a1 > x0 - cerca and b0 < y1 + cerca and b1 > y0 - cerca and not (a0 >= x0 and b0 >= y0 and a1 <= x1 and b1 <= y1):
                x0, y0, x1, y1 = min(x0, a0), min(y0, b0), max(x1, a1), max(y1, b1); cambio = True
    if (x1 - x0) * (y1 - y0) > 0.8 * W * H: return None
    # el objeto completo: el contorno más grande (hasta 6 veces la zona y medio cuadro) que encierra la zona saliente (marco, borde del producto)
    gris = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    bordes = cv2.dilate(cv2.Canny(cv2.GaussianBlur(gris, (5, 5), 0), 40, 120), np.ones((3, 3), np.uint8))
    cont, _ = cv2.findContours(bordes, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    semilla = (x1 - x0) * (y1 - y0); mejor_c = None
    for c in cont:
        cx_, cy_, cw_, ch_ = cv2.boundingRect(c)
        if cx_ <= x0 + 1 and cy_ <= y0 + 1 and cx_ + cw_ >= x1 - 1 and cy_ + ch_ >= y1 - 1 and cw_ * ch_ <= min(6 * semilla, 0.5 * W * H):
            if mejor_c is None or cw_ * ch_ > mejor_c[2] * mejor_c[3]: mejor_c = (cx_, cy_, cw_, ch_)   # el mayor que no se coma la escena
    if mejor_c: x0, y0, x1, y1 = mejor_c[0], mejor_c[1], mejor_c[0] + mejor_c[2], mejor_c[1] + mejor_c[3]
    x, y, w, h = x0, y0, x1 - x0, y1 - y0; mg = 0.12 * max(w, h)
    return {"tipo": "objeto", "caja": [x - mg, y - mg, x + w + mg, y + h + mg], "cortado": bool(x < 2 or y < 2 or x + w > W - 2 or y + h > H - 2)}

def _dims(f):
    s = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:stream_side_data=rotation", "-of", "json", f], capture_output=True).stdout)["streams"][0]
    W, H = s["width"], s["height"]
    if abs(int(next((d.get("rotation", 0) for d in s.get("side_data_list", [])), 0) or 0)) in (90, 270): W, H = H, W
    return W, H

def _leer(f, fps, w, desde=0, hasta=None):
    W, H = _dims(f); h = int(round(H * w / W / 2) * 2)
    cmd = ["ffmpeg", "-v", "error", "-ss", str(desde), "-i", f] + (["-t", str(hasta - desde)] if hasta else []) + ["-vf", f"fps={fps},scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3), W, H

def _rellenar(v, tipo):
    # cuadros sin detección (o con otro tipo de sujeto) toman la detección válida más cercana en el tiempo
    ok = [i for i, d in enumerate(v) if d and d["tipo"] == tipo]
    return [v[i] if i in ok else v[min(ok, key=lambda j: abs(j - i))] for i in range(len(v))]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("toma"); ap.add_argument("--aspecto", required=True); ap.add_argument("--dur", type=float, required=True)
    ap.add_argument("--ancho", type=int, default=1080); ap.add_argument("--salida", required=True)
    ap.add_argument("--desde", type=float, default=0); ap.add_argument("--hasta", type=float, default=None)
    ap.add_argument("--tipo", default="auto", choices=["auto", "persona", "objeto"])
    a = ap.parse_args()
    aw, ah = [float(v) for v in a.aspecto.split(":")]; AS = aw / ah
    FPS = 6
    AW = min(540, _dims(a.toma)[0]) // 2 * 2          # nunca se amplía para analizar
    cu, W, H = _leer(a.toma, FPS, AW, a.desde, a.hasta); k = W / AW
    det = []
    for fr in cu:
        s = sujeto(fr, a.tipo)
        if s:
            s["caja"] = [v * k for v in s["caja"]]
            g = cv2.cvtColor(fr, cv2.COLOR_RGB2GRAY); x0, y0, x1, y1 = [int(max(0, v / k)) for v in s["caja"]]
            zona = g[y0:max(y0 + 2, y1), x0:max(x0 + 2, x1)]
            s["nitidez"] = float(cv2.Laplacian(zona, cv2.CV_64F).var()) if zona.size else 0
            if s["tipo"] == "persona": s["ojos_y"] *= k
        det.append(s)
    n = max(1, int(round(a.dur * FPS)))
    if len(det) < n: sys.exit(f"La toma dura menos que {a.dur} s en el rango pedido.")
    # tipo dominante de la toma
    tipos = [d["tipo"] for d in det if d]; tipo = max(set(tipos), key=tipos.count) if tipos else None
    if not tipo: sys.exit("No encontré sujeto (persona u objeto) en la toma. Usa otra toma.");
    med = np.median([d["nitidez"] for d in det if d and d["tipo"] == tipo]) + 1e-6
    mejor, pm = None, -1e9
    for i in range(0, len(det) - n + 1):
        v = det[i:i + n]
        buenos = [d for d in v if d and d["tipo"] == tipo]
        if len(buenos) < 0.8 * n or any(d["cortado"] for d in buenos): continue   # hasta 20 % de cuadros sin detección se rellenan
        v = _rellenar(v, tipo)
        p = np.mean([d["nitidez"] / med for d in v])
        if tipo == "persona":
            ab = [d["ojos_abiertos"] for d in v if d["ojos_abiertos"] is not None]
            p += 2 * (np.mean(ab) if ab else 0.5)
        # menos movimiento de la caja = más estable
        cs = np.array([[(d["caja"][0] + d["caja"][2]) / 2, (d["caja"][1] + d["caja"][3]) / 2] for d in v])
        p -= 0.002 * float(np.abs(np.diff(cs, axis=0)).sum()) / max(1, n) * FPS
        if p > pm: mejor, pm = i, p
    if mejor is None: sys.exit("En ningún tramo el sujeto aparece completo todo el tiempo. Usa otra toma o un tramo más corto.")
    v = _rellenar(det[mejor:mejor + n], tipo)
    # tamaño del recorte: lo que pida la caja más grande; persona con la cara ~30 % del alto como máximo
    bw = max(d["caja"][2] - d["caja"][0] for d in v); bh = max(d["caja"][3] - d["caja"][1] for d in v)
    Hc = max(bh, bw / AS) * 1.06
    if tipo == "persona": Hc = max(Hc, max(d["cara"][3] * k for d in v) / 0.30)
    Hmax = min(H, W / AS)
    if max(bh, bw / AS) > Hmax + 1:
        bueno = (bw / bh) if bh else 1
        print(json.dumps({"cabe": False, "tipo": tipo, "motivo": "el sujeto no cabe completo en esa proporción",
                          "proporcion_sugerida": f"{bueno:.2f}:1 (más {'horizontal' if bueno > AS else 'vertical'})"}, ensure_ascii=False))
        sys.exit(3)
    Hc = min(Hc, Hmax); Wc = Hc * AS
    # posición ideal por cuadro y su rango permitido (el sujeto siempre completo)
    ideal, lo, hi = [], [], []
    for d in v:
        x0, y0, x1, y1 = d["caja"]
        cx = (x0 + x1) / 2
        top = (d["ojos_y"] - Hc / 3) if tipo == "persona" else (y0 + y1) / 2 - Hc / 2
        left = cx - Wc / 2
        lo.append([max(0, x1 - Wc), max(0, y1 - Hc)]); hi.append([min(W - Wc, x0), min(H - Hc, y0)])
        ideal.append([left, top])
    ideal, lo, hi = np.array(ideal), np.array(lo), np.array(hi)
    if (lo > hi + 1).any():
        print(json.dumps({"cabe": False, "tipo": tipo, "motivo": "el sujeto se mueve más de lo que el marco permite"}, ensure_ascii=False)); sys.exit(3)
    k3 = max(1, int(FPS * 0.5)) | 1
    suave = np.stack([np.convolve(np.pad(ideal[:, j], (k3 // 2,) * 2, mode="edge"), np.ones(k3) / k3, "valid") for j in (0, 1)], 1)
    pos = np.clip(suave, lo, np.maximum(lo, hi))
    # salida a 30 fps, recorte interpolado cuadro a cuadro
    t0 = a.desde + mejor / FPS
    full, _, _ = _leer(a.toma, 30, W, t0, t0 + a.dur)
    full = full[: int(round(a.dur * 30))]
    ow = a.ancho - a.ancho % 2; oh = int(round(ow / AS / 2) * 2)
    os.makedirs(os.path.dirname(os.path.abspath(a.salida)), exist_ok=True)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{ow}x{oh}", "-r", "30", "-i", "-",
                            "-c:v", "libx264", "-crf", "18", "-g", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart", a.salida], stdin=subprocess.PIPE)
    cajas = []
    for i, fr in enumerate(full):
        u = min(len(pos) - 1.0, i / 30 * FPS); j = int(u); f = u - j; j2 = min(j + 1, len(pos) - 1)
        x, y = pos[j] * (1 - f) + pos[j2] * f
        x, y = int(round(min(max(0, x), W - Wc))), int(round(min(max(0, y), H - Hc)))
        enc.stdin.write(cv2.resize(fr[y:y + int(Hc), x:x + int(Wc)], (ow, oh), interpolation=cv2.INTER_AREA).tobytes())
        c = v[min(j, len(v) - 1)]["caja"]; e = ow / Wc
        cajas.append([round((c[0] - x) * e), round((c[1] - y) * e), round((c[2] - x) * e), round((c[3] - y) * e)])
    enc.stdin.close(); enc.wait()
    ampl = ow / Wc
    if ampl > 2: print(f"AVISO: la toma se amplía {ampl:.1f} veces para este marco y se verá suave; mejor una toma más cerrada o de más resolución.", file=sys.stderr)
    info = {"cabe": True, "ampliacion": round(ampl, 2), "toma": a.toma, "tipo": tipo, "desde_s": round(t0, 2), "dur_s": a.dur, "aspecto": a.aspecto, "salida": a.salida,
            "recorte_px": [int(Wc), int(Hc)], "sujeto_en_salida": cajas[:: 6]}
    json.dump(info, open(a.salida + ".encuadre.json", "w", encoding="utf8"), ensure_ascii=False)
    print(json.dumps({k_: info[k_] for k_ in ("cabe", "tipo", "desde_s", "recorte_px", "salida")}, ensure_ascii=False))

if __name__ == "__main__":
    main()
