# Mide por segundo: caja de la cara (piel), caja de la cabeza (cara + pelo), zona prohibida y estampado blanco del outfit.
# Uso: python cara.py <carpeta_cuadros> <n_segundos> <salida.json>
# Cuadros: c_<t>.rgb, 270x480 rgb24 (escala 1:4 de 1080x1920). Solo numpy (sin opencv).
import sys, json
import numpy as np

W, H, K = 270, 480, 4  # K = factor a 1080x1920
carpeta, n, salida = sys.argv[1], int(sys.argv[2]), sys.argv[3]

def ycc(a):
    r, g, b = [a[..., i].astype(float) for i in range(3)]
    y = 0.299 * r + 0.587 * g + 0.114 * b
    cr = (r - y) * 0.713 + 128
    cb = (b - y) * 0.564 + 128
    return y, cr, cb

def tramo_mayor(v, umbral):
    # el tramo contiguo más largo donde v >= umbral
    mejor, ini = (0, 0), None
    for i, x in enumerate(list(v) + [0]):
        if x >= umbral and ini is None: ini = i
        if x < umbral and ini is not None:
            if i - ini > mejor[1] - mejor[0]: mejor = (ini, i)
            ini = None
    return mejor

res = []
for t in range(n):
    a = np.fromfile(f"{carpeta}/c_{t}.rgb", np.uint8).reshape(H, W, 3)
    y, cr, cb = ycc(a)
    r, g, b = [a[..., i].astype(int) for i in range(3)]
    # piel: tono cálido no saturado (la camiseta roja tiene Cr muy alto y G muy bajo)
    piel = (cr > 136) & (cr < 172) & (cb > 85) & (cb < 128) & (y > 70) & (g > 0.45 * r)
    zona = np.zeros_like(piel); zona[90:300, 60:210] = True   # la cara vive en esta región (y 360–1200, x 240–840)
    p = piel & zona
    y0, y1 = tramo_mayor(p.sum(1), 6)
    x0, x1 = tramo_mayor(p[y0:y1].sum(0), max(3, (y1 - y0) // 6))
    cara = [x0 * K, y0 * K, (x1 - x0) * K, (y1 - y0) * K]
    # la piel detectada incluye el cuello: el mentón queda ~60 px arriba del borde inferior; el pelo, ~80 px sobre la frente
    menton = cara[1] + cara[3] - 60; pelo = cara[1] - 80
    cabeza = [cara[0] - int(0.06 * cara[2]), pelo, int(cara[2] * 1.12), menton - pelo]
    # zona prohibida: cabeza + 8 % del ancho (86 px) a los lados y abajo; 150 px sobre el pelo
    pro = [cabeza[0] - 86, pelo - 150, cabeza[2] + 172, (menton + 86) - (pelo - 150)]
    # estampado: blanco/gris claro poco saturado dentro de la camiseta (debajo del cuello, centro)
    bl = (y > 150) & (np.abs(r - g) < 40) & (np.abs(g - b) < 40)
    z2 = np.zeros_like(bl); z2[300:450, 70:200] = True
    q = bl & z2
    if q.sum() > 40:
        ys, xs = np.where(q)
        est = [int(np.percentile(xs, 2)) * K, int(np.percentile(ys, 2)) * K, int(np.percentile(xs, 98) - np.percentile(xs, 2)) * K, int(np.percentile(ys, 98) - np.percentile(ys, 2)) * K]
    else:
        est = None
    pct = lambda bx: [round(bx[0] / 10.8, 1), round(bx[1] / 19.2, 1), round(bx[2] / 10.8, 1), round(bx[3] / 19.2, 1)]
    res.append({"t": t, "cara_px": cara, "cabeza_px": cabeza, "prohibida_px": pro, "estampado_px": est,
                "cara_pct": pct(cara), "prohibida_pct": pct(pro)})
json.dump(res, open(salida, "w"), indent=0)
for r_ in res:
    print(r_["t"], "cara", r_["cara_px"], "prohibida", r_["prohibida_px"], "estampado", r_["estampado_px"])
