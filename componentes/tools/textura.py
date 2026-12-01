# textura.py — da la siguiente textura de un tipo para un video, rotando y SIN repetir la misma dos veces seguidas.
# Igual que los papeles fotografiados: cuando el tipo es "papel", los fotografiados del usuario (tx-foto-*) van primero.
# Lleva la cuenta en Trabajo/<video>/texturas_usadas.json (orden de uso en ese video).
# Uso (desde Componentes/):
#   py tools/textura.py --video IMG_0300 --tipo papel            → assets/papel/gio/papel/gio_papel_04.jpg
#   py tools/textura.py --video IMG_0300 --tipo pared --orient vertical --tono claro
#   py tools/textura.py --lista                                   → tipos y cantidades
import argparse, json, os, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent                      # Componentes/
GIO = RAIZ / "assets" / "papel" / "gio"
FOTOS = ["assets/papel/papel_foto_1_cuadricula_arrugada.jpg", "assets/papel/papel_foto_2_cuadricula_crema.jpg", "assets/papel/papel_foto_3_cuadricula_amarilla.jpg"]
ap = argparse.ArgumentParser()
ap.add_argument("--video"); ap.add_argument("--tipo"); ap.add_argument("--orient", choices=["vertical", "horizontal"])
ap.add_argument("--tono", choices=["claro", "oscuro"]); ap.add_argument("--lista", action="store_true")
ap.add_argument("--solo-gio", action="store_true", help="sin los papeles fotografiados (pruebas del pack)")
ap.add_argument("--color", help="filtra por nombre de color dominante (ej. naranja, verde)")
a = ap.parse_args()
sys.stdout.reconfigure(encoding="utf-8")
idx = json.load(open(GIO / "indice.json", encoding="utf8"))
if a.lista:
    from collections import Counter
    for t, n in Counter(f["tipo"] for f in idx).items(): print(f"{t}: {n}")
    sys.exit(0)
if not (a.video and a.tipo): sys.exit("Falta --video y --tipo (o --lista).")

def luz(hexa):
    h = hexa.lstrip("#"); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4)); return 0.2126 * r + 0.7152 * g + 0.0722 * b

cand = [f for f in idx if f["tipo"] == a.tipo and (not a.orient or f["orient"] == a.orient)
        and (not a.tono or (luz(f["hex"][0]) > 128) == (a.tono == "claro")) and (not a.color or a.color in f["color"])]
rutas = [f"assets/papel/gio/{f['archivo']}" for f in cand]
fotos = [p for p in FOTOS if (RAIZ / p).exists()] if a.tipo == "papel" and a.tono != "oscuro" and not a.solo_gio else []
if not rutas and not fotos: sys.exit(f"No hay texturas de tipo {a.tipo} con esos filtros.")

reg = RAIZ.parent / "Trabajo" / a.video / "texturas_usadas.json"
usadas = json.load(open(reg, encoding="utf8")) if reg.exists() else []
ultima = usadas[-1] if usadas else None
# primero los papeles fotografiados que aún no se usaron en este video; luego la menos usada; nunca la última
orden = [p for p in fotos if p not in usadas] + sorted(rutas + fotos, key=lambda p: (usadas.count(p), rutas.index(p) if p in rutas else -1))
elegida = next((p for p in orden if p != ultima), None)
if not elegida: sys.exit("Solo hay una textura con esos filtros y ya fue la última: cambia de tipo para no repetirla seguida.")
usadas.append(elegida)
reg.parent.mkdir(parents=True, exist_ok=True); json.dump(usadas, open(reg, "w", encoding="utf8"), ensure_ascii=False, indent=0)
print(elegida)
