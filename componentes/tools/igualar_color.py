# igualar_color.py — iguala el color de una toma (B-roll u otro ángulo) a la toma principal, para que todo parezca
# de la misma grabación. Transferencia de media y contraste por canal en Lab (Reinhard), escrita como LUT 3D .cube
# que se aplica con ffmpeg (lut3d). Todo local: ffmpeg + numpy + OpenCV.
# Uso: py tools/igualar_color.py <principal_con_look.mp4> <toma.mp4> <salida.cube> [--fuerza 0.8]
#   y luego: ffmpeg -i toma.mp4 -vf "lut3d=salida.cube" ...   (las dos tomas ya en SDR: las HDR se convierten antes)
import sys, subprocess, argparse
import numpy as np
import cv2

ap = argparse.ArgumentParser()
ap.add_argument("principal"); ap.add_argument("toma"); ap.add_argument("salida")
ap.add_argument("--fuerza", type=float, default=0.7, help="0 = nada, 1 = igual a la principal (0,7 deja algo del carácter de la toma)")
a = ap.parse_args()

def muestras(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", "fps=2,scale=160:-2", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    px = np.frombuffer(raw, np.uint8).reshape(1, -1, 3)
    return cv2.cvtColor(px, cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float32)

P, T = muestras(a.principal), muestras(a.toma)
# se ignoran negros y blancos quemados para medir (no deben mandar)
def util(L): return L[(L[:, 0] > 8) & (L[:, 0] < 247)]
mp, sp = util(P).mean(0), util(P).std(0) + 1e-3
mt, st = util(T).mean(0), util(T).std(0) + 1e-3
k = np.clip(sp / st, 0.6, 1.6)          # nunca exagerar el contraste
N = 33
g = np.linspace(0, 1, N)
b_, g_, r_ = np.meshgrid(g, g, g, indexing="ij")   # .cube: el rojo cambia más rápido
rgb = np.stack([r_, g_, b_], -1).reshape(-1, 3)
lab = cv2.cvtColor((rgb[:, ::-1] * 255).astype(np.uint8).reshape(1, -1, 3), cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float32)
nuevo = (lab - mt) * k + mp
lab2 = lab + (nuevo - lab) * a.fuerza
out = cv2.cvtColor(np.clip(lab2, 0, 255).astype(np.uint8).reshape(1, -1, 3), cv2.COLOR_LAB2BGR).reshape(-1, 3)[:, ::-1] / 255.0
with open(a.salida, "w") as f:
    f.write(f"TITLE \"igualar a la principal\"\nLUT_3D_SIZE {N}\n")
    for r, gg, b in out: f.write(f"{r:.5f} {gg:.5f} {b:.5f}\n")
print(f"LUT -> {a.salida}  (media L/a/b toma {mt.round(1).tolist()} -> principal {mp.round(1).tolist()}, fuerza {a.fuerza})")
