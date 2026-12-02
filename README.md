# Estilo Jhotto Arve — plugin de Claude Code

Editor de video vertical (1080×1920) con Claude: tú grabas, Claude edita con el **Estilo Jhotto Arve** y tú das el **"dale"** antes de cada render. Todo local y gratis: no hay que pagar nada aparte de Claude.

## Qué trae
- **4 skills**
  - `configurar` — instala y verifica todo (FFmpeg, Node, Python con numpy y OpenCV, HyperFrames 0.9.102, transcripción local en español con Parakeet, recorte de persona, gl-transitions, fuentes), arma tu carpeta de trabajo y hace un render de prueba. Tú no abres ninguna terminal.
  - `editar-mi-estilo` — detecta solo si es un clip (estilo normal) o varias tomas (modo B-roll: principal, otro ángulo sincronizado por audio y B-roll con color igualado), y sigue el flujo de 7 fases: análisis → look → ideas → hoja de edición → fotos de control → **tu "dale"** → render con medición → aprendizajes.
  - `recetas` — persona dinámica, explicador con datos, collage editorial y cierre con CTA.
  - `panel` — panel local de edición (127.0.0.1) con vista previa en vivo y línea de tiempo: cambias texto, fuente aprobada, color de la paleta, tamaño, posición arrastrando, efecto aprobado y tiempos; bloquea rostro, zona segura y texto vertical. Guardas y Claude aplica, controla y renderiza una vez.
- **147 efectos aprobados** en 9 grupos (cámara, transiciones de corte, papel, trazos a mano, títulos, datos, interfaz, cierre y golpes, 40 transiciones gl), cada uno con su vitrina.
- **Control de calidad de 7 puntos** (`medir.py`): zona segura de Reels, rostro (detector OpenCV sobre el video final), texto horizontal, legibilidad medida en el DOM real (`tools/textos.mjs`), ritmo y fondo plano, −14 LUFS y hojas de revisión. Nada se entrega si algo falla.
- **15 sonidos propios** (whoosh, golpe, pop, click, rasgado), 64 fuentes libres, texturas de papel y el Texture pack de Gio (125 texturas).

## Instalar
En Claude Code:
```
/plugin marketplace add jonathanariasv-alt/estilo-jhotto-arve
/plugin install estilo-jhotto-arve@estilo-jhotto-arve
```
Después abre Claude Code en la carpeta donde quieres trabajar y escribe: **configurar**.

## Usar
1. Pon tu video en `Material grabado/`.
2. Escribe: **edita mi video** (o el nombre del archivo).
3. Claude te muestra el plan, la hoja de edición y las fotos de control. Revisa y responde **"dale"** para el render.
4. El video sale en `Resultados/<nombre>_v1.mp4` con su tabla de medición.
5. Para ajustar a mano un video ya renderizado, escribe **/panel**: se abre en tu navegador, mueves y cambias, guardas y Claude renderiza.
6. Si algo no te gusta, dilo y di por qué: Claude lo corrige y lo anota en `aprendizajes.md` para que no vuelva a pasar.

## Carpeta de trabajo (la crea `configurar`)
```
tu-carpeta/
├── CLAUDE.md, estilo.md, aprendizajes.md, catalogo.md   reglas
├── Material grabado/    tus videos (nunca se modifican)
├── Trabajo/<video>/     análisis, hoja de edición, fotos de control
├── Resultados/          videos terminados
├── Recursos/            sonidos, texturas, recortes
└── Componentes/         efectos, vitrinas, herramientas (proyecto de HyperFrames)
```

## Requisitos
- Windows 10/11 (con winget) o macOS (con Homebrew). Linux funciona con su gestor de paquetes.
- Internet solo para instalar y para cargar GSAP al renderizar.
- Unos 1,5 GB libres para los modelos locales (transcripción ~640 MB, recorte de persona ~170 MB, onnxruntime ~240 MB), descargados una sola vez.

## Versión
1.6.4 · HyperFrames fijo en **0.9.102** · Parakeet tdt-0.6b-v3 · gl-transitions 3.4.0 · Fontsource 5.3.0.

### Cambios
- **1.6.4** — Control de calidad más fino para B-roll: la cara se detecta con MediaPipe (OpenCV de respaldo) y se descartan luces (bombillos, velas, sol) que parecían caras; una cara estimada solo cuenta si hay una real a menos de 0,5 s; el fondo de papel de una escena (`class="fondo-escena"`) no cuenta como algo sobre el rostro; `sonido.py` acepta un `diseno.json` con su propio `mapa` y mide bien los tramos `[inicio, duración]`; `openverse.py` suma tipos de sonido de lugares y acciones (avión, burbujas, agua, parrilla, marcador, pasos, carretera, velas).
- **1.6.3** — `tools/textura.py`: filtros `--color` (color dominante, para seguir la paleta del video) y `--solo-gio` (pruebas del pack sin los papeles fotografiados).
- **1.6.2** — Texture pack de Gio (@dzn_gio, incluido con su autorización): 125 texturas optimizadas para video vertical (≤ 2160 px, JPG 85, sin metadatos, ninguna > 5 MB) en 14 tipos con índice `recursos/texturas/texturas.md`; `tools/textura.py` las rota sin repetir la misma seguida, después de los papeles fotografiados. Gracias, Gio.
- **1.6.1** — Diseño sonoro propio de cada video: Claude escucha y mira el video y escribe `diseno.json` (lugares, ritmo, golpes de idea, silencios, risers, ambientes, cada sonido con su porqué); `tools/sonido.py --diseno` lo mezcla. Nunca una plantilla fija.
- **1.6.0** — Fase de sonido (6b) con herramientas gratis y locales: `tools/sonido.py` pone sonidos reales en el cuadro exacto con la skill real-sfx (Clipwing, MIT) sobre la voz limpia (sin duplicar los efectos del render), voz protegida y −14 LUFS, y deja un reporte de dónde quedó cada sonido; earshot (MIT) escucha el resultado; `tools/openverse.py` arma una librería solo CC0 / dominio público con sus créditos. El plugin trae las instrucciones y las licencias, no los sonidos.
- **1.5.0** — Efecto nuevo aprobado **150 pagina-editorial** (solo modo B-roll): papel fotografiado que rota, toma de B-roll del usuario en B/N dentro de un marco (encuadrada con `tools/encuadre.py`), titular de 2 líneas con la palabra clave en la paleta y párrafo con lo que dice. Variantes portada, columna y polaroid; vitrina en `vitrinas/150-pagina-editorial.html`.
- **1.4.0** — Encuadre por sujeto para toda toma que va en un marco (B-roll, polaroid, tarjeta, carrusel): `tools/encuadre.py` escoge el tramo nítido y con ojos abiertos (MediaPipe), recorta según la proporción de cada marco centrado en la persona (cabeza completa con aire, ojos en el tercio superior, hombros) o en el objeto principal (saliencia de OpenCV), lo sigue si se mueve y avisa si no cabe. Punto 8 del control de calidad: sujeto dentro del marco, también en modo tarjeta (`data-marco-tarjeta`). Dependencias: numpy<2, opencv-contrib-python 4.11, mediapipe 0.10.21.
- **1.3.1** — Modo B-roll: toda cara en un B-roll, foto o marco se ve completa (cabeza entera y aire arriba); nunca partida por un borde.
- **1.3.0** — Modo B-roll automático: con un solo clip se edita igual que siempre; con varias tomas `tools/tomas.py` clasifica cada una por audio y fotogramas (principal, otro ángulo con desfase de audio, B-roll o ambigua) y da luz, colores y mejores segundos de cada B-roll; `tools/igualar_color.py` iguala el color de cada toma a la principal con una LUT 3D. "sin broll" y "con broll" para forzarlo. Mismas reglas y control de 8 puntos.
- **1.1.0** — Nuevo `/panel` (Windows y Mac, sin dependencias nuevas): servidor local en 127.0.0.1, vista previa idéntica al render (`panel/ajustes.js`), línea de tiempo, edición de texto, fuente, color, tamaño, posición, efecto y tiempos, con bloqueo de rostro, zona segura y texto vertical revisado en todo el tramo de cada texto. Guarda `Trabajo/<video>/panel.json`; `panel/aplicar.mjs` crea la versión siguiente y se renderiza una vez después del control de calidad.
- **1.0.5** — El control de calidad ya no deja puntos "a ojo": (2) rostro con detector de caras OpenCV sobre el video final (`tools/cara_fina.py`; la mano en la barbilla ya no infla la cara y cuenta el punch-in y el modo tarjeta); (4) legibilidad medida en el DOM real con la caja de tinta de cada letra (`tools/textos.mjs`: textos cortados, pisados o a menos de 20 px, texto vertical y zona segura, entendiendo máscaras `clip-path`); (7) Claude revisa todas las hojas con la rúbrica. Regla de trabajo: Claude revisa sus propios cuadros antes de entregar y nunca entrega algo que falle.
- **1.0.4** — Control de calidad de 7 puntos antes de entregar cualquier render (zona segura, rostro, texto horizontal, legibilidad sin textos pisados, ritmo y fondo plano ≤ 1,5 s, −14 LUFS y revisión visual de 1 cuadro cada 0,5 s con la rúbrica); se corrige y se vuelve a renderizar hasta que pase todo. Prohibido el texto en vertical. `medir.py` suma (g) texto vertical, (h) segundos de fondo plano, (i) hojas de revisión y la tabla pasa / no pasa.
- **1.0.3** — Zona segura de Reels: ningún texto ni gráfico en y < 270 px, y > 1500 px, x > 930 px con y > 900 px (botones) ni a menos de 60 px de los lados. `medir.py` la revisa (f) en textos de delante y de detrás y avisa si algo queda fuera; también cuenta bien el papel cuando dos elementos se cruzan.
- **1.0.2** — 3 texturas de papel fotografiado (`tx-foto-1/2/3`). Reglas nuevas: lo único prohibido es tocar el rostro (el resto de la pantalla es libre y se varía la posición); fondo de color plano máximo un tramo ≤ 1,5 s; efectos de cámara y transición siempre con una razón en el guion; texturas de papel que rotan (priorizando las fotografiadas); cierre 98 con el texto en minúscula y a la izquierda, teléfono completo; cápsula del 104 nunca vacía; las correcciones sobre un video ya renderizado se aplican y se renderizan directo.
- **1.0.1** — `configurar` instala y prueba la transcripción local (Parakeet) y el modelo de recorte de persona, y comprueba que FFmpeg traiga `zscale` (HDR→SDR). `editar-mi-estilo` transcribe siempre con `--engine parakeet -l es`.
- **1.0.0** — primera versión.

## Licencia
Uso personal, prohibido revender (`LICENSE`). Los videos que hagas son tuyos. Componentes de terceros con su propia licencia: `LICENCIAS.md`.
