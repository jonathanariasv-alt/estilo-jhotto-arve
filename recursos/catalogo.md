# Catálogo de efectos y fuentes gratis — Estilo Jhotto Arve (v1.0.0)

Todo verificado el 27 nov 2026 contra las fuentes oficiales: los efectos existen en el catálogo de HyperFrames 0.9.102 y en el paquete `gl-transitions` 3.4.0 (licencias MIT/BSD por shader); las fuentes existen en Fontsource con licencia OFL-1.1 o Apache-2.0 (gratis, también para uso comercial).

**Totales: 149 números = 146 efectos aprobados + 3 retirados (25, 107, 108), y 64 fuentes.** El estado de cada uno, los por defecto y el uso limitado están en `Componentes/biblioteca.md`.

Claude: estos son los efectos y fuentes permitidos. Cada efecto debe pasar por la vitrina y la rúbrica de CLAUDE.md antes de usarse en un video, y adaptarse a estilo.md (paleta medida, textura de papel, stop motion en papel, nunca sobre la cara).

## 1. Cómo se instalan (todo local y gratis; lo hace la skill `configurar`)
- Los 146 efectos ya vienen adaptados al estilo en `Componentes/vitrinas/` y `Componentes/compositions/`. Para traer otro del registro: `npx --yes hyperframes@0.9.102 add <nombre>` dentro de `Componentes` (se propone al usuario y pasa por vitrina antes de usarse).
- Transiciones gl-transitions: `npm install` dentro de `Componentes` instala `gl-transitions@3.4.0`; las 40 del estilo ya están en `assets/gl_40.js`.
- Fuentes: ya vienen como .woff2 en `Componentes/assets/fonts/` con `assets/fuentes.css` (funcionan sin internet); `npm install` trae también los paquetes `@fontsource/*@5.3.0` con sus licencias. Para usarlas en otros programas: descargarlas de fonts.google.com (o fontsource.org para Bagnard Sans) e instalarlas en el sistema.

## 2. Efectos (149 números, 146 activos)

### Cámara y movimiento
| # | Nombre (para `npx hyperframes add`) | Qué hace |
|---|---|---|
| 1 | `push-in` | Empuje lento de cámara continuo (respiración de base). |
| 2 | `pull-back-reveal` | Arranca cerrado en un detalle y abre el plano para revelar. |
| 3 | `yt-camera-move` | Zoom, desplazamiento e inclinación 3D sobre cualquier toma, con curvas suaves. |
| 4 | `camera-shake` | Temblor de cámara: 9 perfiles (en mano, teleobjetivo, golpe). |
| 5 | `camera-dolly-zoom` | Efecto vértigo: la persona igual, el fondo se estira. |
| 6 | `rack-focus` | Cambio de foco con bokeh real de un plano cercano a uno lejano. |
| 7 | `focus-blur-resolve` | Del desenfoque fuerte a nítido, y salida suave. |
| 8 | `motion-blur` | Desenfoque de movimiento real tipo After Effects en zooms y entradas. |
| 9 | `echo-smear` | Estela que sigue la trayectoria real del elemento. |
| 10 | `stop-motion-cadence` | Fuerza movimiento por saltos (stop motion) a los fps que elijas. |
| 11 | `extended-keyframe` | Llegada que casi aterriza rápido y se asienta lento: movimiento editorial. |
| 12 | `camera-rig-depth-stack` | Pila de tarjetas en 3D con profundidad, parallax y cambio de foco. |

### Transiciones de corte
| # | Nombre (para `npx hyperframes add`) | Qué hace |
|---|---|---|
| 13 | `whip-pan-cut` | Barrido rápido de cámara con desenfoque direccional. |
| 14 | `cut-the-curve` | Corte duro que conserva la velocidad del movimiento entre planos. |
| 15 | `match-cut` | Corte por forma: un círculo de una escena empata con el de la siguiente. |
| 16 | `type-match-cut` | El titular se abre y de su hueco crece la siguiente escena. |
| 17 | `zoom-through-transition` | Zoom que atraviesa una tarjeta hacia la siguiente escena. |
| 18 | `iris-reveal` | Círculo que se abre revelando la escena nueva. |
| 19 | `directional-wipe` | Empuje direccional de una escena sobre otra. |
| 20 | `chromatic-aberration-wipe` | Barrido rápido con separación de color RGB en los cuadros pico. |
| 21 | `fade-through` | Fundido calmado a través de un color. |
| 22 | `curtain-reveal` | Telón con pliegues que se abre desde el centro. |
| 23 | `grid-pixelate-wipe` | La imagen se deshace en una cuadrícula de bloques. |
| 24 | `light-leak` | Fuga de luz de cine entre escenas. |
| 25 | ~~`organic-light-leak-overlay`~~ | **Retirado: se parece al 24 y casi no se ve.** |
| 26 | `editorial-flash-overlay` | Flash de cámara cálido para corte o revelado. |
| 27 | `flash-through-white` | Fundido por destello blanco. |
| 28 | `cinematic-zoom` | Transición de zoom con desenfoque dramático. |

### Papel, collage y textura
| # | Nombre (para `npx hyperframes add`) | Qué hace |
|---|---|---|
| 29 | `torn-paper-rip` | Rasgado de papel con fibras y núcleo blanco que cruza el cuadro. |
| 30 | `paper-collage-reveal` | Retazos de papel rasgado con texturas distintas que vuelan y revelan. |
| 31 | `freeze-frame-dressing` | Papel, cinta y flash para vestir un congelado o un recorte de la persona. |
| 32 | `ink-bleed-reveal` | Tinta que florece sobre papel y revela. |
| 33 | `halftone-dissolve` | Disolución con puntos de trama (halftone) en color de acento. |
| 34 | `halftone-field` | Fondo de trama de puntos que fluye (estilo impreso). |
| 35 | `ordered-dither-pass` | Pasa una escena a trama de impresión retro. |
| 36 | `yt-lcd-background` | Tablero de papel con textura, grano y retícula opcional. |
| 37 | `grain-overlay` | Grano de película animado sobre todo. |
| 38 | `vignette` | Viñeta cinematográfica. |
| 39 | `light-sweep-pass` | Barrido de luz que recorre la escena. |
| 40 | `grade-split-reveal` | Antes/después de corrección de color con borde que barre. |
| 41 | `filmed-screen` | La escena como si se filmara de una pantalla, con profundidad de campo. |
| 42 | `cinemagraph` | Foto quieta con una sola zona viva. |
| 43 | `camcorder-hud` | Interfaz de cámara (REC, batería, fecha) para estética de filmación. |

### Trazos a mano (Vox / scrapbook)
| # | Nombre (para `npx hyperframes add`) | Qué hace |
|---|---|---|
| 44 | `vox-annotate` | Gesto Vox: marcador dibujado sobre la palabra clave de una frase. |
| 45 | `hw-callout-circle` | Círculo a mano que se dibuja alrededor de un detalle. |
| 46 | `hw-underline` | Subrayado, tachado doble y corchetes dibujados a mano. |
| 47 | `hw-arrow` | Flecha a mano que se dibuja (recta, curva o en S). |
| 48 | `hw-box-label` | Recuadro a mano con etiqueta. |
| 49 | `hw-boil` | Temblor de línea 'hirviendo' (redibujo cada N cuadros). |
| 50 | `hw-frame` | Marco dibujado a mano con garabatos y texto manuscrito. |
| 51 | `hw-text-cloud` | Globo de diálogo a mano. |
| 52 | `hw-title` | Título manuscrito con barrido de resaltado palabra por palabra. |
| 53 | `hw-write-title` | Letras que se escriben trazo a trazo (escritura real). |
| 54 | `hw-path-text` | Texto manuscrito que fluye sobre una curva. |
| 55 | `hw-scribble-transition` | Transición: garabatos que cubren el cuadro y revelan la escena. |
| 56 | `marker-highlight` | Un trazo de marcador (resaltado, círculo, subrayado o garabato) sobre el texto. |
| 57 | `marker-checklist-card` | Tarjeta de papel con título a marcador y checklist. |
| 58 | `cursor-annotate` | Un marcador entra y dibuja un lazo, subrayado o flecha. |
| 59 | `whiteboard-ink` | Dibujo de pizarra trazo a trazo con la punta del marcador visible. |
| 60 | `inline-highlight` | Resaltador que pasa detrás de una palabra. |

### Títulos y tipografía animada
| # | Nombre (para `npx hyperframes add`) | Qué hace |
|---|---|---|
| 61 | `caption-editorial-emphasis` | Subtítulo de dos fuentes con gran contraste de tamaño en la palabra clave. |
| 62 | `caption-parallax-layers` | Texto detrás de la persona en capas 3D. |
| 63 | `caption-kinetic-slam` | Una palabra a pantalla completa que entra golpeando desde lados alternos. |
| 64 | `caption-clip-wipe` | Cada palabra se revela con un barrido de izquierda a derecha. |
| 65 | `caption-texture` | Texto grande con textura que fluye dentro de las letras. |
| 66 | `caption-camera-follow` | Una frase escrita en un mundo enorme; la cámara viaja de palabra en palabra. |
| 67 | `caption-blend-difference` | Texto que se invierte solo (blanco/negro) según el fondo. |
| 68 | `headline-slam` | Titular pesado que cae con sacudida de 3 cuadros. |
| 69 | `char-slam-explode` | Letras dispersas que se reensamblan de golpe. |
| 70 | `shutter-slam` | Una palabra lanzada con desenfoque de obturador. |
| 71 | `kinetic-center-build` | Las palabras entran y empujan la frase hasta quedar centrada. |
| 72 | `kinetic-type-swap` | Frase fija con una palabra que rueda y cambia. |
| 73 | `line-swap` | Cambio de línea completa con máscara. |
| 74 | `per-word-rise` | Palabras que suben de desenfocado a nítido. |
| 75 | `blur-in` | Palabra que aparece desde el desenfoque. |
| 76 | `typewriter` | Máquina de escribir con cursor. |
| 77 | `strikethrough-replace` | Tacha el texto viejo y revela el nuevo. |
| 78 | `variable-font-flex` | La palabra pasa de fina y estrecha a negra y ancha. |
| 79 | `weight-wave` | Ola de grosor que recorre el titular letra por letra. |
| 80 | `texture-mask-text` | Letras recortadas con 66 texturas (papel, mármol, tela…). |
| 81 | `mk-emphasis-type` | Palabra gigante tenue que se desliza detrás de la persona. |
| 82 | `stitched-text-draw` | Texto que se dibuja como puntada de hilo. |
| 83 | `bottom-up-letters` | Letras que suben una a una. |
| 84 | `top-down-letters` | Letras que bajan en escalera. |
| 85 | `tracking-in` | Titular que se revela cerrando el espaciado entre letras. |
| 86 | `yt-prism-title` | Título con enfoque desde desenfoque y franja de color rojo/azul. |

### Datos y explicación
| # | Nombre (para `npx hyperframes add`) | Qué hace |
|---|---|---|
| 87 | `count-up` | Contador que sube o baja y aterriza en el valor. |
| 88 | `number-wheel` | Dígitos que ruedan (precios, cifras, marcadores). |
| 89 | `chart-story` | Gráfica que se construye en orden de lectura con valores exactos. |
| 90 | `data-chart` | Barras + línea con tipografía estilo NYT. |
| 91 | `mk-progress-stat` | Número grande con barra de progreso. |
| 92 | `mk-line-graph` | Línea que se dibuja con puntos y etiquetas. |
| 93 | `before-after-wipe` | Antes y después con divisor que barre. |
| 94 | `split-flap-board` | Tablero de aeropuerto que gira letra por letra. |
| 95 | `flowchart-vertical` | Diagrama de decisiones vertical con notas adhesivas. |
| 96 | `world-map` | Mapa del mundo animado país por país (viajes). |

### Interfaz y redes (solo si el tema lo pide)
| # | Nombre (para `npx hyperframes add`) | Qué hace |
|---|---|---|
| 97 | `claude-exchange` | Conversación genérica con la IA que se escribe y responde (sin marca). |
| 98 | `message-thread-reveal` | Conversación de chat en un teléfono. |
| 99 | `notes-reveal` | Nota que se escribe en una app de notas. |
| 100 | `typed-prompt` | Línea de prompt que se escribe con ritmo humano. |
| 101 | `device-frame-stage` | Teléfono o tablet como objeto en escena con pantalla. |
| 102 | `notification-cascade` | Notificaciones que caen y se apilan. |

### Cierre y CTA
(107 `lt-accent-underline` y 108 `lt-kicker-name` retirados: el estilo no usa carteles de nombre.)
| # | Nombre (para `npx hyperframes add`) | Qué hace |
|---|---|---|
| 103 | `cta-close` | Frase de acción grande palabra por palabra con cápsula de CTA. |
| 104 | `cta-lockup` | Cierre con frase, cápsula de acento y logo. |
| 105 | `logo-sting` | Logo que golpea con anillo de acento. |
| 106 | `beat-accent` | Flash de pantalla: subida de exposición + bloom en las luces, tinte cálido leve, piel protegida, punch-in suave. |
| 107 | ~~`lt-accent-underline`~~ | **Retirado: carteles de nombre.** |
| 108 | ~~`lt-kicker-name`~~ | **Retirado: carteles de nombre.** |
| 149 | `rim-flash` (propio) | Golpe. Flash de contorno: línea blanca nítida de 5 px pegada por fuera al borde de la silueta recortada + halo corto, con franja oscura −28 % de ~50 px alrededor. Siempre blanco. Usa los recortes locales. |

### Transiciones gl-transitions recomendadas (shader, licencia MIT/BSD)
| # | Nombre | Qué es |
|---|---|---|
| 109 | `PaperTear` | Rasgado de papel |
| 110 | `PaperLayers` | Capas de papel |
| 111 | `PaperFold` | Papel que se dobla |
| 112 | `Crumple` | Papel arrugado |
| 113 | `PosterPaste` | Póster que se pega |
| 114 | `InkBleed` | Tinta que se corre |
| 115 | `WatercolorDissolve` | Disolución en acuarela |
| 116 | `SketchDissolve` | Disolución en boceto |
| 117 | `Halftone` | Trama halftone |
| 118 | `ScreenPrintWipe` | Barrido serigrafía |
| 119 | `ColorPanelWipe` | Panel de color |
| 120 | `BrushWipe` | Pincelada |
| 121 | `FilmBurn` | Película quemada |
| 122 | `FilmDissolve` | Disolución de película |
| 123 | `FilmLeader` | Cola de película |
| 124 | `FilmStrip` | Tira de película |
| 125 | `PhotoDevelop` | Foto que se revela |
| 126 | `Snapshot` | Disparo de foto |
| 127 | `SlideProjector` | Proyector de diapositivas |
| 128 | `ProjectorThrow` | Proyector |
| 129 | `StopMotion` | Stop motion |
| 130 | `VhsTracking` | Tracking VHS |
| 131 | `TvTurnOff` | TV que se apaga |
| 132 | `LightWipe` | Barrido de luz |
| 133 | `LensFlare` | Destello de lente |
| 134 | `Overexposure` | Sobreexposición |
| 135 | `DefocusBlur` | Desenfoque |
| 136 | `WhipPan` | Barrido horizontal |
| 137 | `WhipTilt` | Barrido vertical |
| 138 | `WhipSpin` | Barrido con giro |
| 139 | `SpeedLines` | Líneas de velocidad |
| 140 | `CrossZoom` | Zoom cruzado |
| 141 | `ZoomInCircles` | Zoom en círculos |
| 142 | `GlitchBands` | Glitch en bandas |
| 143 | `ComicPanels` | Viñetas de cómic |
| 144 | `GeometricCollage` | Collage geométrico |
| 145 | `BookFlip` | Página de libro |
| 146 | `InvertedPageCurl` | Esquina que se pasa |
| 147 | `CircleIris` | Iris circular |
| 148 | `Shred` | Triturado |

## 3. Fuentes (64)
Sistema recomendado: **Inter Tight** (voz 1) + **Instrument Serif Italic** (voz 2) + **Anton** (rótulos) + **Special Elite** (máquina) + **Caveat** (manuscrita). Las demás son alternativas para variar por tema; máximo 3 familias por video.

### Sans para subtítulos y textos (voz 1)
| # | Fuente | Paquete | Licencia | Uso |
|---|---|---|---|---|
| 1 | Inter Tight | `@fontsource/inter-tight` | OFL-1.1 | Principal recomendada: limpia y apretada |
| 2 | Manrope | `@fontsource/manrope` | OFL-1.1 | Redondeada y moderna |
| 3 | DM Sans | `@fontsource/dm-sans` | OFL-1.1 | Neutra, muy legible |
| 4 | Space Grotesk | `@fontsource/space-grotesk` | OFL-1.1 | Con carácter técnico |
| 5 | Archivo | `@fontsource/archivo` | OFL-1.1 | Versátil, varios anchos |
| 6 | Work Sans | `@fontsource/work-sans` | OFL-1.1 | Amable y clara |
| 7 | Outfit | `@fontsource/outfit` | OFL-1.1 | Geométrica |
| 8 | Syne | `@fontsource/syne` | OFL-1.1 | Experimental, editorial |
| 9 | Instrument Sans | `@fontsource/instrument-sans` | OFL-1.1 | Pareja de Instrument Serif |
| 10 | Bricolage Grotesque | `@fontsource/bricolage-grotesque` | OFL-1.1 | Grotesca con personalidad |
| 11 | Familjen Grotesk | `@fontsource/familjen-grotesk` | OFL-1.1 | Editorial compacta |
| 12 | Schibsted Grotesk | `@fontsource/schibsted-grotesk` | OFL-1.1 | Estilo periódico moderno |

### Serif cursiva y editorial (voz 2, palabra concepto)
| # | Fuente | Paquete | Licencia | Uso |
|---|---|---|---|---|
| 13 | Instrument Serif | `@fontsource/instrument-serif` | OFL-1.1 | Principal recomendada, cursiva elegante |
| 14 | Playfair Display | `@fontsource/playfair-display` | OFL-1.1 | Alto contraste, cursiva fuerte |
| 15 | Cormorant Garamond | `@fontsource/cormorant-garamond` | OFL-1.1 | Clásica y fina |
| 16 | DM Serif Display | `@fontsource/dm-serif-display` | OFL-1.1 | Títulos de collage |
| 17 | Fraunces | `@fontsource/fraunces` | OFL-1.1 | Serif con carácter y cursiva suave |
| 18 | Libre Caslon Text | `@fontsource/libre-caslon-text` | OFL-1.1 | Libro clásico |
| 19 | EB Garamond | `@fontsource/eb-garamond` | OFL-1.1 | Títulos de sección tipo museo |
| 20 | Bodoni Moda | `@fontsource/bodoni-moda` | OFL-1.1 | Moda y revista |
| 21 | Gloock | `@fontsource/gloock` | OFL-1.1 | Display serif contundente |
| 22 | Young Serif | `@fontsource/young-serif` | OFL-1.1 | Serif cálida |
| 23 | Abril Fatface | `@fontsource/abril-fatface` | OFL-1.1 | Display muy grueso (portada) |
| 24 | Yeseva One | `@fontsource/yeseva-one` | OFL-1.1 | Display femenina elegante |
| 25 | Rozha One | `@fontsource/rozha-one` | OFL-1.1 | Display de alto contraste |

### Condensadas y de impacto (rótulos, titulares, muro tipográfico)
| # | Fuente | Paquete | Licencia | Uso |
|---|---|---|---|---|
| 26 | Anton | `@fontsource/anton` | OFL-1.1 | Principal para rótulos |
| 27 | Bebas Neue | `@fontsource/bebas-neue` | OFL-1.1 | Mayúsculas condensadas |
| 28 | Oswald | `@fontsource/oswald` | OFL-1.1 | Condensada versátil |
| 29 | League Gothic | `@fontsource/league-gothic` | OFL-1.1 | Titular clásico estrecho |
| 30 | Big Shoulders Display | `@fontsource/big-shoulders-display` | OFL-1.1 | Industrial |
| 31 | Archivo Black | `@fontsource/archivo-black` | OFL-1.1 | Negra y ancha |
| 32 | Staatliches | `@fontsource/staatliches` | OFL-1.1 | Cartel |
| 33 | Dela Gothic One | `@fontsource/dela-gothic-one` | OFL-1.1 | Muy pesada, golpe |
| 34 | Bowlby One | `@fontsource/bowlby-one` | OFL-1.1 | Redonda pesada |
| 35 | Titan One | `@fontsource/titan-one` | OFL-1.1 | Pesada amigable |
| 36 | Bagnard Sans | `@fontsource/bagnard-sans` | OFL-1.1 | Display sans clásica |

### Máquina de escribir y mono (rótulos de papel, etiquetas)
| # | Fuente | Paquete | Licencia | Uso |
|---|---|---|---|---|
| 37 | Special Elite | `@fontsource/special-elite` | Apache-2.0 | Máquina de escribir gastada (principal) |
| 38 | Courier Prime | `@fontsource/courier-prime` | OFL-1.1 | Máquina limpia |
| 39 | IBM Plex Mono | `@fontsource/ibm-plex-mono` | OFL-1.1 | Mono editorial |
| 40 | Space Mono | `@fontsource/space-mono` | OFL-1.1 | Mono con carácter |
| 41 | JetBrains Mono | `@fontsource/jetbrains-mono` | OFL-1.1 | Mono técnica |
| 42 | Chivo Mono | `@fontsource/chivo-mono` | OFL-1.1 | Mono para versalitas pequeñas |

### Manuscritas (notas al margen, flechas, comentarios)
| # | Fuente | Paquete | Licencia | Uso |
|---|---|---|---|---|
| 43 | Caveat | `@fontsource/caveat` | OFL-1.1 | Principal recomendada, natural |
| 44 | Permanent Marker | `@fontsource/permanent-marker` | Apache-2.0 | Marcador grueso |
| 45 | Rock Salt | `@fontsource/rock-salt` | Apache-2.0 | Marcador rústico |
| 46 | Reenie Beanie | `@fontsource/reenie-beanie` | OFL-1.1 | Lápiz rápido |
| 47 | Nanum Pen Script | `@fontsource/nanum-pen-script` | OFL-1.1 | Bolígrafo fino |
| 48 | Homemade Apple | `@fontsource/homemade-apple` | Apache-2.0 | Caligrafía personal |
| 49 | Gochi Hand | `@fontsource/gochi-hand` | OFL-1.1 | Mano casual |
| 50 | Kalam | `@fontsource/kalam` | OFL-1.1 | Manuscrita legible |
| 51 | Shadows Into Light | `@fontsource/shadows-into-light` | OFL-1.1 | Lápiz suave |
| 52 | Covered By Your Grace | `@fontsource/covered-by-your-grace` | OFL-1.1 | Manuscrita expresiva |

### Display con personalidad (letras recortadas, temas especiales)
| # | Fuente | Paquete | Licencia | Uso |
|---|---|---|---|---|
| 53 | Alfa Slab One | `@fontsource/alfa-slab-one` | OFL-1.1 | Slab pesada (letras recortadas) |
| 54 | Ultra | `@fontsource/ultra` | Apache-2.0 | Slab de cartel antiguo |
| 55 | Rye | `@fontsource/rye` | OFL-1.1 | Western / vintage |
| 56 | Bungee | `@fontsource/bungee` | OFL-1.1 | Señalética |
| 57 | Monoton | `@fontsource/monoton` | OFL-1.1 | Neón de líneas |
| 58 | Rubik Mono One | `@fontsource/rubik-mono-one` | OFL-1.1 | Bloque redondo |
| 59 | Righteous | `@fontsource/righteous` | OFL-1.1 | Retro |
| 60 | Lobster | `@fontsource/lobster` | OFL-1.1 | Rótulo retro |
| 61 | Pacifico | `@fontsource/pacifico` | OFL-1.1 | Surf / verano |
| 62 | Fredoka | `@fontsource/fredoka` | OFL-1.1 | Redonda amable |
| 63 | VT323 | `@fontsource/vt323` | OFL-1.1 | Terminal / VHS |
| 64 | Press Start 2P | `@fontsource/press-start-2p` | OFL-1.1 | Pixel / videojuego |

## 4. Texturas
- Papeles fotografiados (`tx-foto-*`) y texturas por código: `biblioteca.md` → Texturas.
- **Texture pack de Gio** (@dzn_gio, incluido con su autorización): 125 texturas en 14 tipos, `Componentes/assets/papel/gio/` con su índice `texturas.md`. Se rotan con `tools/textura.py`.
