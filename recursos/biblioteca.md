# Biblioteca de componentes — Estilo Jhotto Arve (v1.0.0)

Superficie (estilo.md §7): **limpio** = plano o sobre el video, sin textura · **papel** = cuenta para el % de papel del registro · **interfaz** = tarjetas de app, chat, notas.
El número es el de `catalogo.md`. **★ = por defecto de su familia.** **⚠ = uso limitado.**
Código: cada vitrina está en `Componentes/vitrinas/` y lee el clip del usuario desde `assets/clip_usuario/` (se prepara con `node tools/preparar_clip.mjs`). La fuente original de cada efecto del registro de HyperFrames está en `compositions/` o `compositions/components/<nombre>.html`; las utilidades comunes en `estilo/estilo.js` y `estilo/estilo.css`.

**Estado: 146 aprobados · 3 retirados (25, 107, 108).**

## Familias y por defecto
| Familia | Efectos | Por defecto | Cuándo |
|---|---|---|---|
| Golpe | 63, 68, 69, 70 | **★ 68 headline-slam** | Una palabra fuerte, una vez por idea |
| Entrada suave | 64, 71, 74 | **★ 74 per-word-rise** | Frases que acompañan la voz |
| Letras en escalera | 83, 84 | **★ 84 top-down-letters** | Una palabra corta en mayúsculas |
| Palabra detrás de la cabeza | 81, 62 | **★ 81** (una sola palabra) · **★ 62** (frase pequeña + palabra gigante) | Gancho, conceptos clave, CTA |
| Cierre con CTA | 98, 103, 104 | **★ 98 message-thread-reveal** | Últimos 4–6 s |
| Transición gl — movimiento | grupo 9 | **★ 136 WhipPan** | Cambio de idea con energía |
| Transición gl — luz | grupo 9 | **★ 132 LightWipe** | Cambio de idea suave |
| Transición gl — cine | grupo 9 | **★ 123 FilmLeader** (cuenta regresiva al mínimo: count 1) | Cambio de bloque |
| Transición gl — gráfica | grupo 9 | **★ 144 GeometricCollage** | Cambio de idea gráfico |
| Transición gl — papel | grupo 9 | **★ 109 PaperTear** | Cambio de idea con papel |
| Revelar estilo / antes-después | grupo 9 | **★ 125 PhotoDevelop** | Revelar "con mi estilo" o un antes/después |

**Uso limitado (⚠):** 138 WhipSpin y 148 Shred marean: máximo una por video. 117 Halftone y 118 ScreenPrintWipe: que el amarillo no domine (ajustar a la paleta).

Reglas de posición: nunca sobre el estampado del outfit (medirlo en la Fase 1); variar pecho / junto a la cabeza / tercio superior / detrás; nunca más de 2 títulos seguidos en el mismo lugar.
Reglas de tiempo y tamaño: todo título queda en pantalla mínimo 1,2 s legible; el golpe nunca pasa de escala 1,12 ni sale del margen del 5 % ni cruza la cara; la palabra de fondo se lee completa y nunca toca el borde del cuadro.

## Grupo 1 — Cámara y movimiento · `vitrinas/1-camara.html` (+ `estilo/lib/` shake, echo, keyframe, motion-blur) · 12
| # | Componente | Superficie | Nota |
|---|---|---|---|
| 01 | push-in | limpio | Respiración de base |
| 02 | pull-back-reveal | limpio | El rótulo de la vitrina es papel y es opcional |
| 03 | yt-camera-move | limpio | Zoom 30 % + giro 3D visible |
| 04 | camera-shake | limpio | Golpe de 6 cuadros en la palabra fuerte |
| 05 | camera-dolly-zoom | papel | Collage de papel detrás del recorte en video |
| 06 | rack-focus | limpio | La ficha de la vitrina es papel; puede ser una tarjeta limpia |
| 07 | focus-blur-resolve | limpio | |
| 08 | motion-blur | interfaz | Tarjeta "Mis colores" |
| 09 | echo-smear | limpio | Eco de 5 copias, dentro del cuadro |
| 10 | stop-motion-cadence | papel | Palabras desde abajo |
| 11 | extended-keyframe | limpio | |
| 12 | camera-rig-depth-stack | papel | Letras recortadas, siempre dentro del margen del 5 % |

## Grupo 2 — Transiciones de corte · `vitrinas/2-transiciones.html` · 15 (el 25 sale en la vitrina junto al 24, pero está retirado)
| # | Componente | Superficie | Nota |
|---|---|---|---|
| 13 | whip-pan-cut | limpio | |
| 14 | cut-the-curve | limpio | El hueco usa un fondo plano |
| 15 | match-cut | papel | Círculo de 520 px que se sostiene 4 cuadros antes del corte |
| 16 | type-match-cut | papel | Se puede hacer limpia |
| 17 | zoom-through-transition | limpio | |
| 18 | iris-reveal | papel | Filo de papel rasgado, nunca sobre la cara |
| 19 | directional-wipe | papel | Filo de papel |
| 20 | chromatic-aberration-wipe | limpio | Separación rojo/azul de 44 px que se vuelve a juntar |
| 21 | fade-through | papel | Lavado de papel, 0,36 s; con fondo plano es limpio |
| 22 | curtain-reveal | papel | 0,33 s, solo en cambios de idea |
| 23 | grid-pixelate-wipe | papel | 0,33 s, solo en cambios de idea |
| 24 | light-leak | limpio | Colores de la paleta |
| 26 | editorial-flash-overlay | papel | Tiras de papel en el destello |
| 27 | flash-through-white | limpio | 0,37 s |
| 28 | cinematic-zoom | limpio | |

## Grupo 3 — Papel, collage y textura · `vitrinas/3-papel-textura.html` · 15
| # | Componente | Superficie | Nota |
|---|---|---|---|
| 29 | torn-paper-rip | papel | Dos hojas con filo blanco grueso, fibras y sombra; 0,33 s, solo en cambios de idea |
| 30 | paper-collage-reveal | papel | Retazos, 0,4 s, solo en cambios de idea |
| 31 | freeze-frame-dressing | papel | Congelado como foto de papel con cinta |
| 32 | ink-bleed-reveal | papel | Tinta en una ficha de papel |
| 33 | halftone-dissolve | limpio | Puntos de tinta de la paleta, 0,4 s |
| 34 | halftone-field | limpio | Campo de puntos detrás del recorte, se apaga alrededor de la cabeza |
| 35 | ordered-dither-pass | limpio | Trama de impresión con la paleta |
| 36 | yt-lcd-background | papel | Tablero de papel con retícula detrás del recorte |
| 37 | grain-overlay | limpio | Grano suave |
| 38 | vignette | limpio | |
| 39 | light-sweep-pass | limpio | |
| 40 | grade-split-reveal | limpio | Antes/después del look |
| 41 | filmed-screen | limpio | Monitor; el bisel puede ser plano |
| 42 | cinemagraph | limpio | Sin cambiar el color del material |
| 43 | camcorder-hud | papel | REC, batería y esquinas; sin cifras inventadas |

## Grupo 4 — Trazos a mano · `vitrinas/5-trazos.html` (+ `estilo/lib/hw-*.js`) · trazos ≥ 6 px, manuscrita ≥ 44 px · 17
| # | Componente | Superficie | Nota |
|---|---|---|---|
| 44 | vox-annotate | limpio | Marcador + conector + etiqueta a máquina |
| 45 | hw-callout-circle | limpio | Círculo y rayado a mano con etiqueta |
| 46 | hw-underline | limpio | Subrayado doble grande (15 y 11 px) |
| 47 | hw-arrow | limpio | Nota a 150 px y flecha de 16–18 px |
| 48 | hw-box-label | limpio | Recuadro a mano con etiqueta |
| 49 | hw-boil | limpio | Trazos que tiemblan (redibujo cada 3 cuadros) |
| 50 | hw-frame | limpio | Marco a mano en dos pasadas, texto a 104 px |
| 51 | hw-text-cloud | limpio | Globo a mano con fondo claro liso |
| 52 | hw-title | limpio | Título a mano ~60 % del ancho, resaltador semitransparente |
| 53 | hw-write-title | limpio | Letras Caveat escritas trazo a trazo |
| 54 | hw-path-text | limpio | Texto a mano sobre curva |
| 55 | hw-scribble-transition | limpio | 0,34 s, solo en cambios de idea |
| 56 | marker-highlight | limpio | Marcador solo sobre la palabra (8–12 px de margen) |
| 57 | marker-checklist-card | papel | Ficha de papel con chulitos |
| 58 | cursor-annotate | limpio | Marcador que entra y dibuja un lazo |
| 59 | whiteboard-ink | limpio | Dibujo trazo a trazo con punta visible |
| 60 | inline-highlight | limpio | Marcador claro casi opaco, texto oscuro (≥ 4,5:1) |

## Grupo 5 — Títulos · `vitrinas/6-titulos-a.html` (61–74) y `vitrinas/7-titulos-b.html` (62, 75–86) · 26
| # | Componente | Superficie | Nota |
|---|---|---|---|
| 61 | caption-editorial-emphasis | limpio | Subtítulo dos voces |
| 62 | caption-parallax-layers | limpio | **★** Palabra detrás de la cabeza: frase pequeña + palabra gigante |
| 63 | caption-kinetic-slam | limpio | Familia golpe |
| 64 | caption-clip-wipe | limpio | Familia entrada suave; nunca deja palabras cortadas |
| 65 | caption-texture | papel | |
| 66 | caption-camera-follow | limpio | |
| 67 | caption-blend-difference | limpio | Sin barras ni cajas detrás |
| 68 | headline-slam | limpio | **★** Familia golpe. Escala máx. 1,12, dentro del margen del 5 %, nunca cruza la cara |
| 69 | char-slam-explode | limpio | Familia golpe |
| 70 | shutter-slam | limpio | Familia golpe |
| 71 | kinetic-center-build | limpio | Familia entrada suave |
| 72 | kinetic-type-swap | limpio | |
| 73 | line-swap | limpio | Franja alta del pecho, fuera del estampado |
| 74 | per-word-rise | limpio | **★** Familia entrada suave |
| 75 | blur-in | limpio | |
| 76 | typewriter | limpio | Solo para frases secundarias |
| 77 | strikethrough-replace | limpio | |
| 78 | variable-font-flex | limpio | Arranca en peso medio (500), nunca en fino |
| 79 | weight-wave | limpio | Base 400, ola a 900; en pantalla todo el tramo (≥ 1,2 s) |
| 80 | texture-mask-text | papel | Letras con textura (máscaras en `assets/texture-mask-text/`); revisar legibilidad con cada textura nueva |
| 81 | mk-emphasis-type | limpio | **★** Palabra detrás de la cabeza: una sola palabra, sólida, completa |
| 82 | stitched-text-draw | limpio | Relleno claro + puntada oscura de 7 px |
| 83 | bottom-up-letters | limpio | Familia letras en escalera |
| 84 | top-down-letters | limpio | **★** Familia letras en escalera |
| 85 | tracking-in | limpio | |
| 86 | yt-prism-title | limpio | Separación roja/azul de ~46 px que se junta en 0,4 s; margen con lámparas y objetos del fondo |

## Grupo 6 — Datos y explicación · `vitrinas/8-datos.html` · solo cifras dichas por el usuario o medidas del video (con sello), o marcadas EJEMPLO · 10
| # | Componente | Superficie | Nota |
|---|---|---|---|
| 87 | count-up | limpio | Cuenta objetos que se ven y aterriza en la palabra exacta |
| 88 | number-wheel | limpio | Rodillo de índice (1 de 5 → 5 de 5) junto a la cabeza |
| 89 | chart-story | limpio | Barras sin cifras cuando no hay datos dichos |
| 90 | data-chart | limpio | Barras con fuente; texto a ≥ 64 px del borde |
| 91 | mk-progress-stat | limpio | El número entra < 0,5 s después de la barra |
| 92 | mk-line-graph | limpio | Pantalla completa, lejos de lámparas |
| 93 | before-after-wipe | limpio | Lado "antes" con cuadros reales del video |
| 94 | split-flap-board | limpio | Tablero de 7 columnas en el tercio superior |
| 95 | flowchart-vertical | limpio | Un nodo por cada palabra dicha |
| 96 | world-map | limpio | Se enciende parejo; nunca colores por país sin datos. Geometría local `assets/mundo_110m.js` |

**Modo tarjeta 50/50** (con 95 y en el explicador): video abajo al 80 % del ancho (y 990–1830), gráfico llenando la mitad de arriba.
Receta de nivel del registro Limpio: `vitrinas/4-explicador-datos.html`.

## Grupo 7 — Interfaz y redes · `vitrinas/9-interfaz.html` · genérica: sin logos, apps reales, @ ni marcas de agua; solo textos que dice el usuario · 6
| # | Componente | Superficie | Nota |
|---|---|---|---|
| 97 | claude-exchange | interfaz | Chat genérico con la IA (sin marca): pedido y respuesta que se escribe; tarjeta en el tercio superior, a ≥ 150 px del pelo |
| 98 | message-thread-reveal | interfaz | **★ CTA de cierre por defecto**: hilo de comentarios en el teléfono (modo tarjeta), la palabra del CTA se escribe y se envía. El texto escrito va en **minúscula, alineado a la izquierda** dentro del margen del campo; el comentario enviado queda a la izquierda dentro del cuadro de la conversación; el teléfono se ve **completo** (esquinas redondeadas abajo, sin cortarse con la tarjeta) |
| 99 | notes-reveal | interfaz | Nota que se escribe mientras habla (modo tarjeta) |
| 100 | typed-prompt | interfaz | "edítame…" con ritmo humano; 64 px, peso 700 para que la tilde se vea |
| 101 | device-frame-stage | interfaz | Teléfono grande (≥ 35 % del ancho, 39 % en la vitrina) en modo tarjeta, lejos de la cara |
| 102 | notification-cascade | interfaz | Ícono genérico "IA" (nunca parecido a un logo real) |

## Grupo 8 — Cierre, CTA y golpes · 5
| # | Componente | Superficie | Vitrina | Nota |
|---|---|---|---|---|
| 103 | cta-close | limpio | `10-cierre.html` | Modo tarjeta: frase palabra por palabra + cápsula en la palabra exacta |
| 104 | cta-lockup | limpio | `10-cierre.html` | "comenta" + cápsula (~75 % del ancho) que se abre **con el texto ya dentro** (nunca vacía) + marca de 4 colores **de la paleta de cada video**; cápsula en el acento oscuro si el claro no da 4,5:1 |
| 105 | logo-sting | limpio | `10-cierre.html` | Sello "mi estilo" con la marca de 4 colores y anillo de acento; tercio superior |
| 106 | beat-accent → flashazo | limpio | `11-flashazo.html` | Exposición + bloom en las luces, tinte cálido, piel protegida, punch-in 1,00 → 1,05; pico 1 cuadro, caída 6. Una vez por video |
| 149 | rim-flash (propio) | limpio | `13-rimflash.html` | **SIEMPRE BLANCO.** Línea nítida de 5 px pegada al borde + halo corto; el fondo baja 28 % en una franja de ~50 px. Pico 2 cuadros, se apaga en 7. Máx. una vez cada 6–8 s. Necesita los recortes de la persona |

## Grupo 9 — Transiciones gl-transitions · `vitrinas/12-gl-a.html` (109–128), `12-gl-b.html` (129–148), `12-gl-fix.html` (120, 122, 125, 126 con parámetros fuertes) · shaders en `assets/gl_40.js` · pantalla completa máx. 0,4 s y solo en cambios de idea · 40
Todas aprobadas: 109 PaperTear ★ · 110 PaperLayers · 111 PaperFold · 112 Crumple · 113 PosterPaste · 114 InkBleed · 115 WatercolorDissolve · 116 SketchDissolve · 117 Halftone ⚠ · 118 ScreenPrintWipe ⚠ · 119 ColorPanelWipe · 120 BrushWipe · 121 FilmBurn · 122 FilmDissolve · 123 FilmLeader ★ · 124 FilmStrip · 125 PhotoDevelop ★ · 126 Snapshot · 127 SlideProjector · 128 ProjectorThrow · 129 StopMotion · 130 VhsTracking · 131 TvTurnOff · 132 LightWipe ★ · 133 LensFlare · 134 Overexposure · 135 DefocusBlur · 136 WhipPan ★ · 137 WhipTilt · 138 WhipSpin ⚠ · 139 SpeedLines · 140 CrossZoom · 141 ZoomInCircles · 142 GlitchBands · 143 ComicPanels · 144 GeometricCollage ★ · 145 BookFlip · 146 InvertedPageCurl · 147 CircleIris · 148 Shred ⚠.
- 120, 122, 125, 126: con parámetros fuertes (`12-gl-fix.html`) y solo donde la imagen cambia de verdad (de la persona a modo tarjeta).
- Siempre se fijan TODOS los parámetros de cada shader (por defecto o con la paleta del video).
- Los cuadros "desde" y "hacia" son fotogramas reales del video en el punto de corte, recortados igual que la cámara.

## Grupo 10 — Modo B-roll · `vitrinas/150-pagina-editorial.html` · 1
| # | Componente | Superficie | Vitrina | Nota |
|---|---|---|---|---|
| 150 | pagina-editorial | editorial | `150-pagina-editorial.html` | Solo en modo B-roll, en una idea abstracta o frase fuerte (máx. 1–2 por video, 2,5–3,5 s; la página sube en ≤ 0,4 s). Papel fotografiado que rota (`tx-foto-1/2/3`), una toma de B-roll del usuario en B/N dentro de un marco de papel en stop motion, titular en 2 líneas con la palabra clave en la paleta del video y párrafo pequeño con lo que dice (sin cifras inventadas). Variantes A portada (824:574), B columna (464:724), C polaroid (1:1). **Las tomas siempre con `tools/encuadre.py`** para la proporción del marco y con `data-marco`. La vitrina lee `assets/clip_usuario/marco_a|b|c.mp4` |

## Retirados
| # | Componente | Motivo |
|---|---|---|
| 25 | organic-light-leak-overlay | Se parece al 24 y casi no se ve |
| 107 | lt-accent-underline | Carteles de nombre: no van en el estilo |
| 108 | lt-kicker-name | Igual que el 107 |

## Texturas de papel (rotar; nunca la misma dos veces seguidas en un video; primero las fotografiadas)
Clases en `estilo/estilo.css`: se ponen junto a `.papel` (ej. `class="papel tx-arrugado papel-sombra"`). Archivos en `Recursos/texturas/` y copias de trabajo en `Componentes/assets/papel/`.
| Clase | Archivo | Origen | Para qué sirve |
|---|---|---|---|
| `tx-foto-1` | `papel_foto_1_cuadricula_arrugada.jpg` | Foto (papel real) | Cuadrícula fina en papel blanco arrugado. Fichas y listas con chulitos (57), notas: se siente papel real |
| `tx-foto-2` | `papel_foto_2_cuadricula_crema.jpg` | Foto (papel real) | Cuadrícula azul muy fina sobre crema, liso. Rótulos cortos con frase, etiquetas, tiras |
| `tx-foto-3` | `papel_foto_3_cuadricula_amarilla.jpg` | Foto (papel real) | Amarillo con cuadrícula rosa, tipo libreta. Nota adhesiva o apunte; solo si el amarillo no choca con la paleta del video |
| `tx-neutro` (por defecto de `.papel`) | `papel_neutro_codigo.png` | Generada por código | Papel liso con manchas suaves. Rótulos limpios, etiquetas |
| `tx-arrugado` | `papel_arrugado_codigo.png` | Generada por código | Papel neutro con arrugas marcadas. Collage, fichas, transiciones rasgadas |
| `papel-oscuro` | `papel_oscuro_codigo.png` | Generada por código | Papel oscuro. Biseles, cartones oscuros, contraste con texto claro |
| `tx-foto-N` | `papel_foto_N_<descripcion>.jpg` | **Fotos del usuario** | Cuando el usuario fotografía sus papeles: cópialos a `Componentes/assets/papel/` con nombre descriptivo, crea su clase `tx-foto-N` (igual que las de arriba, con `background-size: cover`) y anótalos aquí con su uso. Tienen prioridad sobre las de código |

Si un archivo de textura llega con nombre raro (por ejemplo un hash), renómbralo según lo que es y anota su origen; si el origen es desconocido, úsalo solo en local.

### Texture pack de Gio (@dzn_gio, incluido con su autorización) · `assets/papel/gio/` · 125
Índice con tipo, colores dominantes y uso: `assets/papel/gio/texturas.md`. Se piden con `py tools/textura.py --video <video> --tipo <tipo> [--orient vertical] [--tono claro|oscuro]` (rota, primero los papeles fotografiados cuando el tipo es papel, nunca repite la misma seguida).
| Tipo | Cant. | Uso principal |
|---|---|---|
| papel | 10 | fondo completo (páginas, tarjetas, 150, hoja-mesa) y recorte |
| papel_negro | 14 | fondo oscuro y marco |
| papel_color | 8 | fondo/recorte de color, solo si está en la paleta |
| fotocopia | 8 | superposición multiply 15–35 % |
| escaner | 7 | superposición screen 10–30 % (transiciones, fondos oscuros) |
| manchas | 2 | superposición puntual |
| pared | 21 | fondo de escena y recorte de letras |
| suelo | 6 | base de escena |
| pintura_descascarada | 11 | recorte de letras con carácter, fondo de golpes |
| metal_oxidado | 8 | recorte industrial, fondo de cierres |
| metal | 20 | fondo de tarjeta, marco |
| tapa_metal | 3 | patrón con moderación |
| madera | 3 | mesa, fondo cálido |
| tela | 4 | trama suave |
