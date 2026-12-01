# Licencias del Estilo Jhotto Arve

| Parte | Dónde está | Licencia | Texto |
|---|---|---|---|
| **Estilo Jhotto Arve**: reglas, skills, vitrinas, utilidades `estilo/`, scripts propios (`medir.py`, `tools/*`), texturas por código | `recursos/*.md`, `skills/`, `componentes/vitrinas/`, `componentes/estilo/`, `componentes/tools/`, `componentes/medir.py`, `recursos/texturas/` | Uso personal, **prohibido revender** | `LICENSE` |
| **Sonidos** (15: whoosh, golpe, pop, click, rasgado × 3) | `recursos/sonidos/` | Propios, generados con FFmpeg (fuentes sintéticas lavfi, sin muestras de terceros). Uso libre dentro de tus videos, sin atribución (equivale a CC0). Redistribuirlos sueltos o como pack sigue la `LICENSE`. | `recursos/sonidos/LICENCIAS.txt` (con la receta de cada uno) |
| **Texture pack** (125 texturas, `recursos/texturas/gio/`, índice `recursos/texturas/texturas.md`) | `recursos/texturas/gio/` → `Componentes/assets/papel/gio/` | Texture pack — creado por el artista @dzn_gio (Instagram), incluido con su autorización. Gracias, Gio. Uso dentro de tus videos; no se redistribuyen sueltas ni como pack aparte. | `recursos/texturas/texturas.md` |
| **HyperFrames** 0.9.102 (CLI, runtime y efectos del registro adaptados) | se instala con `npx`; fuentes del registro en `componentes/compositions/`, máscaras en `recursos/mascaras/`, `componentes/assets/card-image.jpg`, `desk-backdrop.jpg`, logos SVG, `assets/baked/` | Apache License 2.0 | `recursos/licencias/hyperframes-LICENSE.txt` |
| **gl-transitions** 3.4.0 (40 shaders en `componentes/assets/gl_40.js`) | `componentes/assets/gl_40.js`; paquete npm | MIT o BSD-3-Clause **según cada shader** (39 MIT, 1 BSD-3-Clause: InvertedPageCurl). Autor y licencia también en la cabecera de cada shader | `recursos/licencias/gl-transitions.md`, `recursos/licencias/gl-transitions-LICENSE.txt` |
| **Fuentes** (64 familias, Fontsource 5.3.0) | `componentes/assets/fonts/` (.woff2) y `assets/fuentes.css` | SIL Open Font License 1.1 (59) o Apache 2.0 (5: Special Elite, Permanent Marker, Rock Salt, Homemade Apple, Ultra) | `recursos/licencias/fuentes/` (un archivo por familia) |
| **Mapa del mundo** (96 world-map) | `recursos/mapa/mundo_110m.js` | Natural Earth 110m (dominio público) vía world-atlas 2.0.2 | cabecera del archivo |
| **earshot** 1.0 (escucha de sonido; se instala, no viene en el plugin) | `pip install "earshot[listen,mcp] @ git+https://github.com/Leonxlnx/earshot"` en su propio entorno | MIT (código). Modelos que baja `earshot doctor --fetch`: CLAP `laion/larger_clap_general` Apache-2.0; AST `MIT/ast-finetuned-audioset-10-10-0.4593` (licencia de sus autores) | https://github.com/Leonxlnx/earshot |
| **real-sfx** (skill de Clipwing; se instala, no viene en el plugin) | `~/.claude/skills/real-sfx` | MIT (scripts); uisfx: código MIT, sonidos CC0 | https://github.com/Clipwing/skills |
| **Sonidos de Openverse** (los baja `tools/openverse.py` en la carpeta del usuario; **no vienen en el plugin**) | `Sonidos/Openverse/` del usuario | Solo CC0 1.0 o dominio público (Public Domain Mark): uso libre, sin atribución obligatoria. Fuente, autor y licencia de cada uno en `Sonidos/Openverse/creditos.txt` | https://api.openverse.org |
| **GSAP** 3.14.2 | se carga desde jsDelivr al renderizar | Licencia estándar de GSAP (sin costo) | https://gsap.com/standard-license |

Notas:
- El plugin **no incluye** videos, fotos ni recortes de ninguna persona. Las vitrinas usan el clip que el propio usuario pone en `Material grabado/`.
- Los nombres de los efectos del registro (por ejemplo `claude-exchange`) son nombres técnicos del registro de HyperFrames; en pantalla las interfaces son genéricas, sin marcas.
- Al instalar, `npm install` trae los paquetes originales de las fuentes y de gl-transitions con sus propios archivos de licencia.
