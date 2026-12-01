# optimizar_texturas.py — copias optimizadas de un pack de texturas para video vertical (los originales no se tocan).
# Lado largo ≤ 2160 px (nunca agranda) · fotos → JPG calidad 85 progresivo · PNG con transparencia real → PNG
# comprimido (con paleta si hace falta para quedar < 5 MB) · PNG sin transparencia → JPG · sin metadatos (EXIF, ICC
# se convierte a sRGB) · ningún archivo > 5 MB.
# Uso: py tools/optimizar_texturas.py <carpeta_origen> <carpeta_destino> [--patron "Texture pack gio*"]
import sys, os, glob, io, json, argparse
from PIL import Image, ImageOps, ImageCms

ap = argparse.ArgumentParser(); ap.add_argument("origen"); ap.add_argument("destino"); ap.add_argument("--patron", default="*")
a = ap.parse_args()
os.makedirs(a.destino, exist_ok=True)
LADO, MAX = 2160, 5 * 1024 * 1024
srgb = ImageCms.createProfile("sRGB")

def a_srgb(im):
    icc = im.info.get("icc_profile")
    if icc:
        try: im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), srgb, outputMode=im.mode if im.mode in ("RGB", "RGBA") else "RGB")
        except Exception: pass
    return im

def guardar_jpg(im, ruta):
    im = im.convert("RGB")
    for q in (85, 80, 75, 70):
        b = io.BytesIO(); im.save(b, "JPEG", quality=q, optimize=True, progressive=True, subsampling="4:2:0")
        if b.tell() <= MAX: break
    open(ruta, "wb").write(b.getvalue()); return q

def guardar_png(im, ruta):
    b = io.BytesIO(); im.save(b, "PNG", optimize=True, compress_level=9)
    modo = "png"
    if b.tell() > MAX:   # demasiado grande: paleta de 256 colores con alfa (sigue viéndose bien en texturas)
        b = io.BytesIO(); im.quantize(256, method=Image.Quantize.FASTOCTREE).save(b, "PNG", optimize=True); modo = "png-paleta"
    open(ruta, "wb").write(b.getvalue()); return modo

rep = []
for f in sorted(glob.glob(os.path.join(a.origen, a.patron))):
    if not os.path.isfile(f): continue
    im = Image.open(f); im = ImageOps.exif_transpose(im); im = a_srgb(im)
    w, h = im.size; k = min(1.0, LADO / max(w, h))
    if k < 1: im = im.resize((round(w * k), round(h * k)), Image.Resampling.LANCZOS)
    alfa = False
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA"); alfa = im.getchannel("A").getextrema()[0] < 250   # transparencia de verdad
    base = os.path.splitext(os.path.basename(f))[0]
    if alfa:
        ruta = os.path.join(a.destino, base + ".png"); modo = guardar_png(im, ruta)
    else:
        ruta = os.path.join(a.destino, base + ".jpg"); modo = "jpg q%d" % guardar_jpg(im, ruta)
    rep.append({"origen": os.path.basename(f), "salida": os.path.basename(ruta), "de": [w, h], "a": list(im.size), "modo": modo, "mb": round(os.path.getsize(ruta) / 1048576, 2)})
    print(rep[-1]["origen"], "->", rep[-1]["salida"], rep[-1]["a"], modo, rep[-1]["mb"], "MB", flush=True)
json.dump(rep, open(os.path.join(a.destino, "_optimizacion.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
tot = sum(r["mb"] for r in rep)
print(f"{len(rep)} texturas · total {tot:.1f} MB · mayor {max(r['mb'] for r in rep):.2f} MB · PNG con transparencia: {sum(1 for r in rep if r['modo'].startswith('png'))}")
