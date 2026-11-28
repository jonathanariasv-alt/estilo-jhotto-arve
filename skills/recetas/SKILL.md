---
name: recetas
description: Recetas aprobadas del Estilo Jhotto Arve para armar un video o una parte de él (persona dinámica, explicador con datos, collage editorial, cierre con CTA), con sus componentes, tiempos, registro y vitrina de referencia. Úsala en la Fase 3 (ideas) y la Fase 4 (hoja de edición) de editar-mi-estilo, o cuando el usuario pida "una receta".
---

# Recetas del Estilo Jhotto Arve

Cada receta es una combinación de componentes **aprobados** (`Componentes/biblioteca.md`). Los números son los de `catalogo.md`. Colores: siempre la paleta medida del video. Tiempos a 30 cuadros/s.
Reglas comunes: un recurso nuevo o un cambio de cámara cada 1,5–3 s; cámara nunca quieta más de 3 s; nada sobre la cara; máximo 2 gráficos + subtítulo a la vez; transiciones de pantalla completa de máximo 0,4 s y solo en cambios de idea.

## 1. Persona dinámica — registro Limpio o Mixto (la base de casi todo)
**Para qué:** videos hablados a cámara; la persona en pantalla ≥ 80–90 % del tiempo.
**Cámara:** push-in de base (01) 100 → 106 % por frase; tres escalas que se alternan (A 100 %, B 130–140 %, C 120 % desplazado); punch-in +15–25 % en palabras clave (4–5 cuadros); camera-shake (04) solo en golpes.
**Componentes:**
- Subtítulo dos voces: 61 caption-editorial-emphasis o 74 per-word-rise (por defecto de entrada suave), 64–80 px en el pecho; la palabra concepto en serif cursiva.
- Gancho (antes de 1,5 s): familia palabra detrás de la cabeza — **62** frase pequeña + palabra gigante, o **81** una sola palabra; persona recortada delante.
- Palabra fuerte: familia golpe, por defecto **68** headline-slam (escala máx. 1,12, dentro del margen del 5 %).
- Ilustrar literal al lado de la cabeza: 08 tarjeta "Mis colores", 47 hw-arrow + nota, 57 ficha con chulitos, 102 notificaciones, 99 nota.
- Golpes de idea: **106** flashazo (una vez) y **149** rim flash blanco (máx. una vez cada 6–8 s).
- Detrás de la persona ≥ 40 % del video: 81/62, 34 campo de puntos, formas planas de la paleta.
- Variante scrapbook (Mixto): más objetos del tema que entran desde abajo, rótulos con cinta y checks a mano; máximo 2 elementos a la vez.
**Papel:** 1–2 acentos (Limpio ≤ 5 %, Mixto 10–25 %).

## 2. Explicador con datos — registro Limpio
**Vitrina de nivel:** `Componentes/vitrinas/4-explicador-datos.html` (renderízala con el clip del usuario para compararte). Todo video Limpio se compara contra ella en las fotos de control.
**Estructura:** alterna layout A (persona a pantalla completa) y **modo tarjeta 50/50** cada 4–8 s. Modo tarjeta: video abajo al 80 % del ancho (y 990–1830) sobre fondo plano del neutro claro; el gráfico llena la mitad de arriba, sin huecos.
**Componentes:** 87 count-up o 88 number-wheel para cifras; 91 mk-progress-stat (número gigante con %); 89 chart-story / 90 data-chart (barras en dos tonos de la paleta); 93 before-after-wipe (con cuadros reales del video); 95 flowchart-vertical; 98 message-thread-reveal para el gancho con chat; recibo = 57 ficha de papel con borde dentado, texto a máquina y resaltador.
**Tiempos:** entrar y salir del modo tarjeta en 6 cuadros; capítulo 1–1,5 s con ícono en pop y serif cursiva 70–80 px; la cifra aparece en la palabra exacta en que se dice; el número entra < 0,5 s después de la barra.
**Datos:** solo cifras que el usuario dijo o mostró; si son medidas del video, con sello "MEDIDO EN ESTE VIDEO"; si son ilustrativas, marcadas "EJEMPLO".
**Papel:** un solo acento (por ejemplo el recibo).

## 3. Collage editorial — escena de 3–4 s, solo Mixto (1–2) o Editorial
**Secuencia:** fondo de papel (36 yt-lcd-background o textura de `assets/papel/`) → forma plana de acento que crece (0 → 100 % en 12 cuadros) → recorte principal sube (15 cuadros) → recortes secundarios escalonados (cada 6) → título display gigante tapado en parte (12 camera-rig-depth-stack o letras recortadas) → push-in con parallax (fondo 1× / medio 1,5× / frente 2×) → trazo a mano (45, 46 o 47, en 0,3–0,5 s) → salida con panel rasgado (29 torn-paper-rip o 109 PaperTear).
**Persona:** como recorte con borde blanco de 10–14 px y sombra de papel; nunca duplicada.
**Movimiento:** todo el papel en stop motion (8–12 posiciones/s, ±2°); 05 camera-dolly-zoom o 31 freeze-frame-dressing como variantes.
**Componentes de apoyo:** 30 paper-collage-reveal, 32 ink-bleed-reveal, 65 caption-texture, 80 texture-mask-text.

## 4. Cierre con CTA — los últimos 4–6 s de todo video
**Regla:** el CTA es grande (≥ 40 % del ancho) y tiene transición propia. Nunca carteles de nombre.
**Opción por defecto — 98 message-thread-reveal:** modo tarjeta con un hilo de comentarios en un teléfono genérico; la palabra del CTA se escribe y se envía.
**Opción tarjeta — 103 + 104:** entra el modo tarjeta desde abajo (6 cuadros) → **103** cta-close: la frase palabra por palabra (sans 128 px, 4 cuadros por palabra) y la cápsula con la acción en serif cursiva en la palabra exacta (pop 0,5 → 1 en 7 cuadros) → **104** cta-lockup: "comenta" + cápsula que se abre (6 cuadros) con la palabra del CTA a ~75 % del ancho (escala 1,12 → 1 en 4 cuadros) + marca de 4 colores de la paleta del video.
**Sello:** **105** logo-sting "mi estilo" con la marca de 4 colores y anillo de acento, en el tercio superior, cuando se dice la idea propia.
**Color de la cápsula:** el acento si el texto claro sobre él da ≥ 4,5:1; si no, el acento oscurecido (como el acento sobre papel).
**Sonido:** whoosh al entrar la tarjeta, pop en la cápsula, golpe en la palabra del CTA (variantes distintas, nunca dos a la vez).
