---
name: configurar
description: Instala y verifica todo lo que necesita el Estilo Jhotto Arve (FFmpeg, Node, Python con numpy, HyperFrames 0.9.102, gl-transitions y fuentes), copia las reglas y la biblioteca de componentes a la carpeta de trabajo del usuario y termina con un render de prueba. Úsala la primera vez, cuando el usuario diga "configurar", "instalar el estilo", o cuando falte alguna herramienta.
---

# Configurar el Estilo Jhotto Arve

Haz TÚ todo el trabajo: el usuario nunca abre una terminal ni corre comandos. Háblale en español, con frases cortas, y avísale en una línea antes de cada paso largo. Si un comando pide permiso, explica en una frase para qué es.

**Versión fija de HyperFrames: `0.9.102`** (la de las vitrinas aprobadas). Llámala SIEMPRE así: `npx --yes hyperframes@0.9.102 <comando>`. Nunca `hyperframes@latest` ni el lanzador genérico.

`PLUGIN` = `${CLAUDE_PLUGIN_ROOT}` (la carpeta de este plugin). `TRABAJO` = la carpeta de trabajo actual del usuario (donde abrió Claude Code). Confírmala con él en una línea si no está claro.

## 1. Detecta el sistema
- Windows: usa `winget`. Mac: usa Homebrew (`brew`). Linux: el gestor de paquetes del sistema (apt, dnf).
- Revisa primero qué ya existe: `ffmpeg -version`, `ffprobe -version`, `node -v` (necesita ≥ 18), `npm -v`, `python --version` o `python3 --version`. Instala solo lo que falte.

## 2. Instala lo que falte (todo gratis)
| Herramienta | Windows (winget) | Mac (Homebrew) |
|---|---|---|
| FFmpeg (con ffprobe) | `winget install -e --id Gyan.FFmpeg --accept-source-agreements --accept-package-agreements` | `brew install ffmpeg` |
| Node.js LTS (trae npm y npx) | `winget install -e --id OpenJS.NodeJS.LTS --accept-source-agreements --accept-package-agreements` | `brew install node` |
| Python 3.12 | `winget install -e --id Python.Python.3.12 --accept-source-agreements --accept-package-agreements` | `brew install python@3.12` |

- En Windows, después de instalar con winget la terminal actual no ve los programas nuevos: recarga el PATH en el mismo comando (`$env:Path = [Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [Environment]::GetEnvironmentVariable("Path","User")`) o usa la ruta completa.
- En Mac, si no hay Homebrew: pídele al usuario que escriba en Claude (no en una terminal) la línea `! /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"`, porque pide su contraseña. Espera a que diga que terminó.
- Python: `python -m pip install --user "numpy>=2"` (en Mac `python3 -m pip …`). **No hace falta opencv**: `medir.py` y `tools/cara.py` usan solo numpy.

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
6. Las fuentes ya vienen como `.woff2` en `assets/fonts/` con `assets/fuentes.css` (funcionan sin internet). Verifica que `fuentes.css` tenga 64 familias distintas.

## 5. Verifica (tabla corta para el usuario)
| Qué | Cómo | Debe dar |
|---|---|---|
| FFmpeg | `ffmpeg -version` | una versión |
| Node | `node -v` | ≥ 18 |
| Python + numpy | `python -c "import numpy; print(numpy.__version__)"` | ≥ 2 |
| HyperFrames | `npx --yes hyperframes@0.9.102 --version` | 0.9.102 |
| gl-transitions | `node -p "require('./node_modules/gl-transitions/package.json').version"` | 3.4.0 |
| Fuentes | contar familias en `assets/fuentes.css` | 64 |
| Sonidos | `Componentes/assets/sonidos/*.wav` | 15 |
| Composición | `cp vitrinas/0-prueba.html index.html` y `npx --yes hyperframes@0.9.102 lint .` | 0 errores |

Si algo falla, arréglalo tú y vuelve a verificar antes de seguir.

## 6. Prueba final
Pregúntale al usuario: **"¿Tienes un clip tuyo de 5 a 10 s, vertical, hablando a cámara? Ponlo en la carpeta `Material grabado/` y dime cuando esté."**

**Si tiene clip:**
1. Desde `Componentes/`: `node tools/preparar_clip.mjs "../Material grabado/<su clip>"`. Normaliza el clip (HDR → SDR, 1080×1920, 30 p) y prepara en `assets/clip_usuario/` todo lo que leen las vitrinas, incluidos los recortes de la persona (quitar el fondo tarda unos minutos: avísale).
2. `cp vitrinas/0-prueba.html index.html` y `npx --yes hyperframes@0.9.102 render . -o ../Resultados/prueba_instalacion.mp4 --quality delivery`.
3. Revisa 3–4 fotogramas tú mismo (fuentes, transición, sonido) y ábrele el video.
4. Ofrece renderizar la vitrina del rim flash (`vitrinas/13-rimflash.html`) o la de texto detrás de la cabeza (`vitrinas/7-titulos-b.html`) para ver los efectos con persona sobre su clip.

**Si no tiene clip:**
1. `node tools/clip_prueba.mjs` → genera `Material grabado/clip_prueba.mp4` (fondo liso de la paleta + textos, sin persona).
2. `node tools/preparar_clip.mjs "../Material grabado/clip_prueba.mp4" --solo-base` y renderiza `0-prueba.html` como arriba.
3. Avísale: **"La instalación funciona. Los efectos que necesitan una persona (rim flash, texto detrás de la cabeza, recortes) se prueban con tu primer video."**

Cierra con: "Listo. Pon tu video en `Material grabado/` y dime **editar** para empezar (skill `editar-mi-estilo`)."
