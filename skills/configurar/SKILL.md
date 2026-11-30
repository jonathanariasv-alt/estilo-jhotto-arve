---
name: configurar
description: Instala y verifica todo lo que necesita el Estilo Jhotto Arve (FFmpeg, Node, Python con numpy y OpenCV, HyperFrames 0.9.102, transcripción local Parakeet, recorte de persona, gl-transitions y fuentes), copia las reglas y la biblioteca de componentes a la carpeta de trabajo del usuario y termina con un render de prueba. Úsala la primera vez, cuando el usuario diga "configurar", "instalar el estilo", o cuando falte alguna herramienta.
---

# Configurar el Estilo Jhotto Arve

Haz TÚ todo el trabajo: el usuario nunca abre una terminal ni corre comandos. Háblale en español, con frases cortas, y avísale en una línea antes de cada paso largo. Si un comando pide permiso, explica en una frase para qué es.

**Versión fija de HyperFrames: `0.9.102`** (la de las vitrinas aprobadas). Llámala SIEMPRE así: `npx --yes hyperframes@0.9.102 <comando>`. Nunca `hyperframes@latest` ni el lanzador genérico.

`PLUGIN` = `${CLAUDE_PLUGIN_ROOT}` (la carpeta de este plugin). `TRABAJO` = la carpeta de trabajo actual del usuario (donde abrió Claude Code). Confírmala con él en una línea si no está claro.

## 1. Detecta el sistema
- Windows: usa `winget`. Mac: usa Homebrew (`brew`). Linux: el gestor de paquetes del sistema (apt, dnf).
- Revisa primero qué ya existe: `ffmpeg -version`, `ffprobe -version`, `node -v` (necesita ≥ 18), `npm -v`, `python --version` o `python3 --version`. Instala solo lo que falte.
- FFmpeg debe traer el filtro `zscale` (pasa los clips HDR del iPhone a SDR en la Fase 1 y en `preparar_clip.mjs`): `ffmpeg -hide_banner -filters` debe listar `zscale`. Las versiones de winget (Gyan) y Homebrew lo traen; en Linux, si falta, instala un FFmpeg estático completo (johnvansickle.com).

## 2. Instala lo que falte (todo gratis)
| Herramienta | Windows (winget) | Mac (Homebrew) |
|---|---|---|
| FFmpeg (con ffprobe) | `winget install -e --id Gyan.FFmpeg --accept-source-agreements --accept-package-agreements` | `brew install ffmpeg` |
| Node.js LTS (trae npm y npx) | `winget install -e --id OpenJS.NodeJS.LTS --accept-source-agreements --accept-package-agreements` | `brew install node` |
| Python 3.12 | `winget install -e --id Python.Python.3.12 --accept-source-agreements --accept-package-agreements` | `brew install python@3.12` |

- En Windows, después de instalar con winget la terminal actual no ve los programas nuevos: recarga el PATH en el mismo comando (`$env:Path = [Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [Environment]::GetEnvironmentVariable("Path","User")`) o usa la ruta completa.
- En Mac, si no hay Homebrew: pídele al usuario que escriba en Claude (no en una terminal) la línea `! /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"`, porque pide su contraseña. Espera a que diga que terminó.
- Python: `python -m pip uninstall -y opencv-python-headless opencv-python` (si existen) y `python -m pip install --user "numpy<2" "opencv-contrib-python==4.11.0.86" "mediapipe==0.10.21"` (en Mac `python3 -m pip …`). Todo gratis y local: OpenCV detecta la cara del control (`tools/cara_fina.py`) y la saliencia de objetos; MediaPipe 0.10.21 trae sus modelos dentro (caras, ojos, silueta) para encuadrar tomas en marcos (`tools/encuadre.py`). Las versiones nuevas de MediaPipe ya no los traen y obligarían a descargarlos aparte.

## 3. Copia el sistema a la carpeta de trabajo
Antes de copiar, mira si ya existe cada destino. **Nunca sobrescribas** `CLAUDE.md`, `aprendizajes.md`, ni nada dentro de `Material grabado/`, `Trabajo/` o `Resultados/` sin preguntar: si existen, pregunta si los reemplaza o los deja.

| Desde `PLUGIN/` | Hacia `TRABAJO/` |
|---|---|
| `recursos/CLAUDE.md`, `recursos/estilo.md`, `recursos/aprendizajes.md`, `recursos/catalogo.md` | raíz |
| `recursos/biblioteca.md` | `Componentes/biblioteca.md` |
| `componentes/` (todo) | `Componentes/` |
| `recursos/sonidos/` | `Recursos/sonidos/` y `Componentes/assets/sonidos/` |
| `recursos/texturas/` | `Recursos/texturas/` y `Componentes/assets/papel/` |
| `recursos/mascaras/` | `Componentes/assets/texture-mask-text/` |
| `recursos/mapa/mundo_110m.js` | `Componentes/assets/mundo_110m.js` |

Crea además: `Material grabado/`, `Trabajo/`, `Resultados/`, `Recursos/recortes/` y `Componentes/_tmp/`.

Crea (o completa sin borrar lo que haya) `TRABAJO/.claude/settings.json` con
```json
{ "env": { "HYPERFRAMES_STANDALONE_CLI_VERSION": "0.9.102" } }
```
para que las skills de HyperFrames también usen la versión fija.

## 4. HyperFrames, gl-transitions y fuentes
Dentro de `TRABAJO/Componentes/`:
1. `npm install --no-audit --no-fund` → instala `gl-transitions@3.4.0` y las 64 fuentes `@fontsource/*@5.3.0` (con sus licencias).
2. Copia `node_modules/gl-transitions/skills/gl-transitions` a `TRABAJO/.claude/skills/gl-transitions` (skill de las transiciones).
3. `npx --yes hyperframes@0.9.102 --version` → debe decir `0.9.102`.
4. `npx --yes hyperframes@0.9.102 skills` → instala las skills de HyperFrames (hyperframes, hyperframes-cli, hyperframes-registry, media-use…).
5. `npx --yes hyperframes@0.9.102 doctor` → revisa Chrome para render y FFmpeg. Si falta el navegador de render: `npx --yes hyperframes@0.9.102 browser ensure`.
6. Las fuentes ya vienen como `.woff2` en `assets/fonts/` con `assets/fuentes.css` (funcionan sin internet). Verifica que `fuentes.css` tenga 64 familias distintas (más `Bagnard Sans`, incluida aparte: el conteo da 65).
7. **Transcripción local (Fase 1)** — avísale: "Descargo el modelo de transcripción en español (unos 640 MB, una sola vez)". `npx --yes hyperframes@0.9.102 models install parakeet` → instala Parakeet (`parakeet-tdt-0.6b-v3`, ONNX, gratis, sin internet al usarlo, tiempos por palabra; detecta el español solo). Es el motor con el que se hicieron los videos de referencia. Luego `npx --yes hyperframes@0.9.102 models list` debe decir `parakeet … installed`.
8. **Recorte de persona (Fases 5 y prueba)** — descarga una vez el modelo `u2net_human_seg` (~170 MB) y onnxruntime (~240 MB) quitando el fondo de una imagen de prueba: `ffmpeg -v error -y -f lavfi -i testsrc2=s=320x568 -frames:v 1 _tmp/prueba_fondo.png` y `npx --yes hyperframes@0.9.102 remove-background _tmp/prueba_fondo.png -o _tmp/prueba_recorte.png`.
9. El `doctor` marca con ✗ **whisper-cpp, TTS (Kokoro), BGM (MusicGen) y Docker**: son opcionales y el estilo no los usa (la transcripción va con Parakeet). No los instales; díselo al usuario en una línea.

Todo lo descargado por HyperFrames queda en `~/.cache/hyperframes/` (compartido entre carpetas de trabajo: no se repite si configuras otra carpeta).

## 4b. Sonido (gratis y local; pregúntale si lo quiere: baja unos 2,5 GB)
1. **earshot** en su propio entorno (no toca el Python del estilo):
   Windows `py -3.12 -m venv %USERPROFILE%\.venvs\earshot` · Mac `python3 -m venv ~/.venvs/earshot`; con ese Python:
   `python -m pip install torch --index-url https://download.pytorch.org/whl/cpu` y
   `python -m pip install "earshot[listen,mcp] @ git+https://github.com/Leonxlnx/earshot"` (desde GitHub, no desde PyPI).
   Modelos (~1,1 GB): `earshot doctor --fetch`. Servidor MCP: `claude mcp add earshot --scope user -e EARSHOT_THREADS=3 -- <ruta a earshot> mcp`.
   Skills: copia `skills/earshot` y `skills/real-sound` del repositorio a `~/.claude/skills/`. No instales el extra `llm` ni pongas claves: eso sube audio a la nube.
2. **real-sfx**: copia `skills/real-sfx` de https://github.com/Clipwing/skills a `~/.claude/skills/real-sfx` y corre ahí `python scripts/setup.py check`.
3. **Librería**: desde `Componentes/`, `python tools/openverse.py --destino ../Sonidos/Openverse` (solo CC0 / dominio público, créditos en `creditos.txt`). Luego en real-sfx:
   `python scripts/setup.py add-library openverse "<ruta>/Sonidos/Openverse" --tier main`, `python scripts/setup.py add-library propios "<ruta>/Recursos/sonidos" --tier extra` y `python scripts/build_index.py`.
4. Prueba: `earshot timeline` sobre un video corto debe listar la voz y los sonidos con su nivel.

## 5. Verifica (tabla corta para el usuario)
| Qué | Cómo | Debe dar |
|---|---|---|
| FFmpeg | `ffmpeg -version` | una versión |
| Node | `node -v` | ≥ 22 (el control de textos usa el WebSocket de Node) |
| Python + numpy + OpenCV + MediaPipe | `python -c "import numpy, cv2, mediapipe as mp; print(numpy.__version__, cv2.__version__, hasattr(cv2, 'saliency'), mp.__version__, hasattr(mp, 'solutions'))"` | numpy 1.26, OpenCV 4.11, `True`, 0.10.21, `True` |
| HyperFrames | `npx --yes hyperframes@0.9.102 --version` | 0.9.102 |
| gl-transitions | `node -p "require('./node_modules/gl-transitions/package.json').version"` | 3.4.0 |
| Fuentes | contar familias en `assets/fuentes.css` | 64 |
| Sonidos | `Componentes/assets/sonidos/*.wav` | 15 |
| FFmpeg HDR→SDR | `ffmpeg -hide_banner -filters` contiene `zscale` | sí |
| Transcripción | `ffmpeg -v error -y -f lavfi -i sine=frequency=440:duration=2 -ar 16000 -ac 1 _tmp/prueba_voz.wav` y `npx --yes hyperframes@0.9.102 transcribe _tmp/prueba_voz.wav --engine parakeet -l es -d _tmp --json` | `"ok":true`, `"engine":"parakeet"` (0 palabras: es un tono) |
| Recorte | `ffprobe -v error -show_entries stream=pix_fmt -of csv=p=0 _tmp/prueba_recorte.png` | `rgba` |
| Composición | `cp vitrinas/0-prueba.html index.html` y `npx --yes hyperframes@0.9.102 lint .` | sin errores, salvo `missing_local_asset` de `assets/clip_usuario/…` (se crean en la prueba final) |

Borra luego los archivos de prueba de `_tmp/` (`prueba_*`, `transcript.json`).

Si algo falla, arréglalo tú y vuelve a verificar antes de seguir.

## 6. Prueba final
Pregúntale al usuario: **"¿Tienes un clip tuyo de 5 a 10 s, vertical, hablando a cámara? Ponlo en la carpeta `Material grabado/` y dime cuando esté."**

**Si tiene clip:**
1. Desde `Componentes/`: `node tools/preparar_clip.mjs "../Material grabado/<su clip>"`. Normaliza el clip (HDR → SDR, 1080×1920, 30 p) y prepara en `assets/clip_usuario/` todo lo que leen las vitrinas, incluidos los recortes de la persona (quitar el fondo tarda unos minutos: avísale).
2. `cp vitrinas/0-prueba.html index.html` y `npx --yes hyperframes@0.9.102 render . -o ../Resultados/prueba_instalacion.mp4 --quality delivery`.
3. Revisa 3–4 fotogramas tú mismo (fuentes, transición, sonido) y ábrele el video.
3b. Prueba la transcripción con su voz: `npx --yes hyperframes@0.9.102 transcribe assets/clip_usuario/base.mp4 --engine parakeet -l es -d _tmp --json` y muéstrale las primeras 10 palabras con sus tiempos. Debe dar más de 0 palabras y reconocer lo que dice. Borra `_tmp/transcript.json`.
4. Ofrece renderizar la vitrina del rim flash (`vitrinas/13-rimflash.html`) o la de texto detrás de la cabeza (`vitrinas/7-titulos-b.html`) para ver los efectos con persona sobre su clip.

**Si no tiene clip:**
1. `node tools/clip_prueba.mjs` → genera `Material grabado/clip_prueba.mp4` (fondo liso de la paleta + textos, sin persona).
2. `node tools/preparar_clip.mjs "../Material grabado/clip_prueba.mp4" --solo-base` y renderiza `0-prueba.html` como arriba.
3. Avísale: **"La instalación funciona. Los efectos que necesitan una persona (rim flash, texto detrás de la cabeza, recortes) se prueban con tu primer video."**

Cierra con: "Listo. Pon tu video en `Material grabado/` y dime **editar** para empezar (skill `editar-mi-estilo`)."
