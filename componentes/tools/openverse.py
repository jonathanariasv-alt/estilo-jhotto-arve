# openverse.py — arma una librería de efectos de sonido desde Openverse (https://api.openverse.org, sin clave),
# SOLO con licencia CC0 o dominio público (pdm): no hay que dar crédito, pero igual se anota todo en creditos.txt.
# Uso: py tools/openverse.py --destino ../Sonidos/Openverse [--por-tipo 5]
# Cada sonido queda en <destino>/<tipo>/<tipo>_NN_<id8>.<ext> y una línea en creditos.txt (título, autor, fuente,
# licencia, URL de la página y del archivo). No se vuelve a bajar lo que ya está (se reconoce por el id de Openverse).
import argparse, json, os, re, time, urllib.parse, urllib.request

TIPOS = {   # carpeta: (búsqueda, duración mín. y máx. en s)
    "whoosh": ("whoosh", 0.2, 4), "swoosh": ("swoosh", 0.2, 4), "riser": ("riser", 1, 12),
    "hit": ("hit cinematic", 0.1, 6), "impact": ("impact", 0.1, 6), "pop": ("pop", 0.03, 2),
    "click": ("click", 0.01, 2), "page_turn": ("page turn", 0.2, 5), "camera_shutter": ("camera shutter", 0.05, 3),
    "ambiente_ciudad": ("city ambience", 10, 180), "ambiente_cafe": ("cafe ambience", 10, 180),
    "ambiente_lluvia": ("rain ambience", 10, 180),
    "avion_cabina": ("airplane cabin ambience", 8, 180), "burbujas": ("underwater bubbles", 0.5, 20),
    "agua_salpicar": ("water splash", 0.3, 6), "fichas_tablero": ("split flap", 0.2, 8),
    "parrilla": ("sizzle grill", 2, 60), "marcador": ("marker writing", 0.3, 8),
    "pasos_madera": ("footsteps wood", 1, 20), "carretera_noche": ("car interior road", 8, 180),
    "velas_fuego": ("candle fire crackle", 3, 120),
}
UA = {"User-Agent": "editor-video-local/1.0"}   # cliente genérico, sin datos personales

def pedir(url):
    for intento in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r: return r.read()
        except Exception as e:
            if intento == 3: raise
            time.sleep(3 * (intento + 1))

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--destino", required=True); ap.add_argument("--por-tipo", type=int, default=5)
    a = ap.parse_args()
    os.makedirs(a.destino, exist_ok=True)
    cred = os.path.join(a.destino, "creditos.txt")
    vistos = set(re.findall(r"openverse_id=([0-9a-f-]{36})", open(cred, encoding="utf8").read())) if os.path.exists(cred) else set()
    nuevas = []
    for tipo, (q, dmin, dmax) in TIPOS.items():
        carpeta = os.path.join(a.destino, tipo); os.makedirs(carpeta, exist_ok=True)
        ya = len([f for f in os.listdir(carpeta) if not f.startswith(".")])
        res = []
        for pag in (1, 2):   # sin clave: máximo 20 por página
            url = "https://api.openverse.org/v1/audio/?" + urllib.parse.urlencode({"q": q, "license": "cc0,pdm", "page_size": 20, "page": pag, "mature": "false"})
            try: res += json.loads(pedir(url))["results"]
            except Exception as e: print("búsqueda", q, "página", pag, e); break
            time.sleep(1)
        for r in res:
            if ya >= a.por_tipo: break
            if r["id"] in vistos or r.get("license") not in ("cc0", "pdm"): continue
            dur = (r.get("duration") or 0) / 1000
            ext = (r.get("filetype") or os.path.splitext(urllib.parse.urlparse(r["url"]).path)[1].lstrip(".") or "mp3").lower()
            if not (dmin <= dur <= dmax) or ext not in ("mp3", "wav", "flac", "ogg", "oga", "m4a"): continue
            try: datos = pedir(r["url"])
            except Exception as e: print("no se pudo bajar", r["url"], e); continue
            if len(datos) < 2000: continue
            ya += 1
            nombre = f"{tipo}_{ya:02d}_{r['id'][:8]}.{ext}"
            open(os.path.join(carpeta, nombre), "wb").write(datos)
            vistos.add(r["id"])
            lic = "CC0 1.0" if r["license"] == "cc0" else "Dominio público (Public Domain Mark)"
            nuevas.append(f"{tipo}/{nombre} | «{r.get('title','')}» | autor: {r.get('creator') or 'desconocido'} | fuente: {r.get('source')} | licencia: {lic} | "
                          f"página: {r.get('foreign_landing_url')} | archivo: {r['url']} | duración: {dur:.2f} s | openverse_id={r['id']}")
            print("ok", tipo, nombre, f"{dur:.1f}s", r.get("source"))
            time.sleep(0.4)
        if ya < a.por_tipo: print(f"AVISO: {tipo} quedó con {ya} de {a.por_tipo} (pocos resultados CC0/dominio público)")
    nuevo_archivo = not os.path.exists(cred)
    with open(cred, "a", encoding="utf8") as f:
        if nuevo_archivo:
            f.write("SONIDOS DE OPENVERSE — créditos\n================================\nBajados de https://api.openverse.org (sin clave), filtro license=cc0,pdm.\n"
                    "Solo CC0 o dominio público: uso libre, también comercial, sin obligación de dar crédito. Se anota igual por orden.\n\n")
        for l in nuevas: f.write(l + "\n")
    print(f"{len(nuevas)} sonidos nuevos -> {a.destino}")

if __name__ == "__main__":
    main()
