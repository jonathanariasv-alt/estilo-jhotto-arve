# sonido.py — FASE DE SONIDO al final de cada edición (todo local y gratis).
# Pone sonidos REALES (librerías del usuario + Openverse CC0) en el cuadro exacto con la skill real-sfx, sobre la
# voz limpia del video (la voz manda: voice-safe, −14 LUFS) y sin duplicar los efectos que ya traía el render:
# la base se reconstruye SOLO con la voz, así los efectos viejos (sintéticos) desaparecen.
#
# Recortes en el diseño: "slice": [inicio, duración] (formato de real-sfx), no [inicio, fin].
# Uso (desde Componentes/):
#   py tools/sonido.py --html videos/<video>_vN.html --render ../Resultados/<video>_vN.mp4 \
#        --trabajo ../Trabajo/<video>/sonido --salida ../Resultados/<video>_vN_sonido.mp4
# Qué hace:
#   1. Momentos: cada <audio> de efecto de la composición (golpe/hit, whoosh, pop, click, rasgado/papel, riser,
#      cámara) + las entradas de B-roll / marcos (data-marco, data-broll) que no tengan ya un sonido a ±150 ms.
#   2. Base: la pista de voz del <video data-has-audio="true"> principal (sin los efectos viejos).
#   3. real-sfx: from_cues.py (--ui library, papel recortado a 0,30 s, golpes con pasa-altos 140 Hz) + mix.py --voice-safe --target-lufs -14.
#   4. Revisión: −14 LUFS ±1, pico ≤ −1 dBTP, nunca dos efectos a la vez, sin repetir el mismo archivo seguido.
#   5. Reporte en español: <trabajo>/reporte_sonido.md (segundo, tipo, sonido, licencia) + escucha de earshot.
# Requisitos: la skill real-sfx (REAL_SFX_DIR o ~/.claude/skills/real-sfx) con su índice construido;
# earshot (opcional, para escuchar): EARSHOT o `earshot` en el PATH.
import argparse, json, os, re, shutil, subprocess, sys
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--html", required=True); ap.add_argument("--render", required=True)
ap.add_argument("--trabajo", required=True); ap.add_argument("--salida", required=True)
ap.add_argument("--plan", action="store_true", help="solo mostrar qué pondría, sin mezclar")
ap.add_argument("--diseno", default=None, help="diseño sonoro PROPIO de este video (JSON): manda sobre los momentos de la composición")
a = ap.parse_args()
sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parent.parent           # Componentes/
SFX = Path(os.environ.get("REAL_SFX_DIR", Path.home() / ".claude" / "skills" / "real-sfx"))
if not (SFX / "scripts" / "mix.py").exists(): sys.exit(f"No encuentro real-sfx en {SFX} (instálala o define REAL_SFX_DIR).")
T = Path(a.trabajo).resolve(); T.mkdir(parents=True, exist_ok=True)
env = dict(os.environ, PYTHONUTF8="1")
def py(script, *args):
    r = subprocess.run([sys.executable, str(SFX / "scripts" / script), *map(str, args)], cwd=SFX, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode: print(r.stdout[-3000:], r.stderr[-3000:]); sys.exit(f"{script} falló")
    return r.stdout + r.stderr

html = open(a.html, encoding="utf8").read()
# ---------- 1. momentos ----------
# Cada video tiene su diseño sonoro: Claude lo escribe en Trabajo/<video>/sonido/diseno.json después de escuchar
# (earshot) y mirar el video, con lo que pide ESTE video. Formato: [{"t": s, "type": whoosh|wipe|hit|thump|riser|drop|
# pop|click|tick|chime|paper|camera|glitch|ambience|..., "len": s, "g": 1.0, "por_que": "..."}].
# Sin --diseno se parte de los efectos que ya trae la composición (solo como borrador para escribir el diseño).
TIPO = [("golpe|hit|impact|slam", "hit"), ("whoosh|swoosh|swipe|barrido", "whoosh"), ("pop|aparece", "pop"),
        ("click|clic|tap", "click"), ("rasgado|papel|paper|page", "paper"), ("riser|subida", "riser"), ("camara|camera|obturador|shutter", "camera")]
eventos = []
for m in re.finditer(r"<audio\b[^>]*>", html):
    tag = m.group(0)
    src = re.search(r'src="([^"]+)"', tag); st = re.search(r'data-start="([\d.]+)"', tag); du = re.search(r'data-duration="([\d.]+)"', tag)
    if not (src and st): continue
    nombre = os.path.basename(src.group(1)).lower()
    tipo = next((t for pat, t in TIPO if re.search(pat, nombre)), None)
    if not tipo: continue                                   # música o voz: no es un efecto
    e = {"t": float(st.group(1)), "type": tipo}
    if tipo in ("whoosh", "riser") and du: e["len"] = float(du.group(1))
    eventos.append(e)
for m in re.finditer(r"<(?:video|img|div)\b[^>]*\b(?:data-marco|data-broll)\b[^>]*>", html):   # entradas de B-roll / marcos
    st = re.search(r'data-start="([\d.]+)"', m.group(0))
    if st and not any(abs(e["t"] - float(st.group(1))) < 0.15 for e in eventos):
        eventos.append({"t": float(st.group(1)), "type": "whoosh", "len": 0.4, "g": 0.7})
mapa_extra = {}
if a.diseno:
    D = json.load(open(a.diseno, encoding="utf8"))
    if isinstance(D, dict):          # {"eventos": [...], "mapa": {tipo: {"ids": [{"id": N, "slice": [a, b]}], "role": ...}}}
        mapa_extra = D.get("mapa", {}); D = D.get("eventos", [])
    eventos = [{k: v for k, v in e.items() if k in ("t", "type", "len", "g", "n")} for e in D]
eventos.sort(key=lambda e: e["t"])
if not eventos: sys.exit("La composición no tiene momentos de efecto (<audio> de efectos ni entradas de B-roll).")
json.dump(eventos, open(T / "eventos.json", "w"), indent=0)
# papel corto (como el rasgado del estilo) y golpes sin graves (pasa-altos 140 Hz: no se suman al pecho de la voz)


json.dump({"paper": {"pick": {"role": "paper"}, "slice": [0, 0.30]}, **mapa_extra}, open(T / "mapa.json", "w"))

# ---------- 2. base = solo la voz ----------
v = re.search(r'<video\b[^>]*data-has-audio="true"[^>]*>', html) or re.search(r"<video\b[^>]*>", html)
src = re.search(r'src="([^"]+)"', v.group(0)).group(1)
off = float((re.search(r'data-start="([\d.]+)"', v.group(0)) or [0, 0])[1]); ms = float((re.search(r'data-media-start="([\d.]+)"', v.group(0)) or [0, 0])[1])
voz = T / "voz.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ms), "-i", str(RAIZ / src), "-vn", "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le", str(voz)], check=True)

# ---------- 3. real-sfx ----------
print(py("from_cues.py", T / "eventos.json", "--video", Path(a.render).resolve(), "--out", T / "cues.json", "--ui", "library", "--map", T / "mapa.json")[-1500:])
# golpes sin graves: pasa-altos 140 Hz en cada hit (no se suman al pecho de la voz); la elección de sonidos no cambia
for c in [e for e in eventos if e["type"] == "hit"]:
    py("sheet.py", "set", T / "cues.json", "--at", f'{c["t"]:.2f}', "highpass=140")
salida = Path(a.salida).resolve()
args = [T / "cues.json", "--out", salida, "--base-audio", f"{voz}@{off}" if off else voz, "--voice-safe", "--target-lufs", "-14"]
txt = py("mix.py", *args, *(["--plan"] if a.plan else []))
print(txt[-2500:])
if a.plan: sys.exit(0)
res = json.load(open(str(salida).replace(".mp4", "_resolved_cues.json"), encoding="utf8"))
cues = res["cues"] if isinstance(res, dict) else res

# ---------- 4. revisión ----------
eb = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(salida), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", eb)[-1]); pico = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", eb)[-1])
def campo(c, *ks, d=None):
    for k in ks:
        if k in c and c[k] is not None: return c[k]
    return d
fila = []
for c in cues:
    t = float(campo(c, "start", "t", "time", d=0)); dur = float(campo(c, "seg", "len", "dur", "length", d=0) or 0)
    sl = c.get("slice")
    if isinstance(sl, list) and len(sl) == 2: dur = float(sl[1])   # real-sfx: slice = [inicio, duración]
    f = campo(c, "file", "path", d="") or ""; g = campo(c, "gain_applied_db", "gain_db", "gain", d="")
    fila.append((t, dur, os.path.basename(str(f)), campo(c, "role", "label", "type", d=""), round(g, 1) if isinstance(g, (int, float)) else g))
pisan = [(x[0], y[0]) for x, y in zip(fila, fila[1:]) if x[1] and x[0] + x[1] > y[0] + 0.08]   # colas con fundido ≤ 80 ms no cuentan
seguidos = [(x[0], x[2]) for x, y in zip(fila, fila[1:]) if x[2] and x[2] == y[2]]
control = {"−14 LUFS (±1)": abs(lufs + 14) <= 1, "pico ≤ −1 dBTP": pico <= -0.9, "nunca dos efectos a la vez": not pisan, "sin repetir el mismo seguido": not seguidos}

# ---------- 5. reporte ----------
cred = {}
for lib in (Path(RAIZ).parent / "Sonidos" / "Openverse" / "creditos.txt",):
    if lib.exists():
        for l in open(lib, encoding="utf8"):
            if " | " in l: cred[os.path.basename(l.split(" | ")[0])] = l.split("licencia: ")[1].split(" | ")[0] if "licencia: " in l else ""
escucha = ""
earshot = os.environ.get("EARSHOT") or shutil.which("earshot") or str(Path.home() / ".venvs" / "earshot" / ("Scripts/earshot.exe" if os.name == "nt" else "bin/earshot"))
if Path(earshot).exists():
    r = subprocess.run([earshot, "timeline", str(salida), "--detail", "normal", "--out", str(T / "earshot_timeline.json")], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode == 0: (T / "earshot_timeline.txt").write_text(r.stdout, encoding="utf8"); escucha = "Escucha de earshot: `earshot_timeline.txt` (qué suena, dónde, a qué nivel y si cae en el corte) y `earshot_timeline.json`."
    else: escucha = "earshot no pudo escuchar: " + (r.stderr or r.stdout)[-300:]
with open(T / "reporte_sonido.md", "w", encoding="utf8") as f:
    f.write(f"# Fase de sonido — {os.path.basename(a.render)}\n\nSalida: `{salida.name}` · {lufs:.1f} LUFS · pico {pico:.1f} dBTP · base: solo la voz (sin los efectos viejos)\n\n")
    f.write("| Punto | Resultado |\n|---|---|\n" + "".join(f"| {k} | {'pasa' if v else 'NO PASA'} |\n" for k, v in control.items()))
    f.write("\n| Segundo | Tipo | Sonido | Ganancia dB | Licencia |\n|---|---|---|---|---|\n")
    base_cred = {os.path.splitext(k)[0]: v for k, v in cred.items()}
    for t, dur, fn, rol, g in fila:
        b = re.sub(r"_\d+_\d+$", "", os.path.splitext(fn)[0])          # recortes de real-sfx: <archivo>_<inicio>_<fin>.wav
        f.write(f"| {t:.2f} | {rol} | {fn} | {g} | {base_cred.get(b, 'propio (CC0)')} |\n")
    if pisan: f.write(f"\nSe pisan: {pisan}\n")
    if escucha: f.write("\n" + escucha + "\n")
print(json.dumps({"salida": str(salida), "lufs": lufs, "pico": pico, "control": {k: ("pasa" if v else "NO PASA") for k, v in control.items()}, "reporte": str(T / "reporte_sonido.md")}, ensure_ascii=False, indent=1))
