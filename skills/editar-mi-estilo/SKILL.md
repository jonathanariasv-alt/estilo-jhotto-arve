---
name: editar-mi-estilo
description: Edita un video vertical con el Estilo Jhotto Arve siguiendo las 7 fases obligatorias (análisis, look, ideas, hoja de edición, fotos de control, render con medición y aprendizajes). Úsala cuando el usuario pida editar, montar o rehacer un video que está en "Material grabado/". Nunca renderiza el final sin el "dale" del usuario.
---

# Editar con el Estilo Jhotto Arve

Este flujo es **cerrado**: no se inventan estilos, efectos ni gráficos fuera de la biblioteca aprobada. El usuario dirige y da el "dale"; tú haces todo el trabajo técnico y nunca le pides que corra comandos.

## Antes de empezar (siempre)
1. Lee completos, en este orden de prioridad: `aprendizajes.md` → `CLAUDE.md` → `estilo.md`. Si chocan, manda ese orden.
2. Ten a mano `catalogo.md` (lo permitido) y `Componentes/biblioteca.md` (lo aprobado, por defecto de cada familia y uso limitado).
3. Si falta alguna herramienta, el modelo de transcripción (`npx --yes hyperframes@0.9.102 models list` → `parakeet … installed`) o la carpeta `Componentes/`, corre primero la skill `configurar`.
4. HyperFrames SIEMPRE fijo: `npx --yes hyperframes@0.9.102 <comando>`, desde `Componentes/`.
5. Temporales y fotos sueltas solo en `Componentes/_tmp/`. Nunca en carpetas temporales del sistema.

Nombres: `<video>` = nombre del archivo sin extensión. Todo lo intermedio va en `Trabajo/<video>/`; la composición en `Componentes/videos/<video>.html`; sus medios en `Componentes/assets/<video>/` (HyperFrames solo lee archivos dentro de `Componentes/`).

## ¿Una toma o varias? (modo B-roll, se decide solo)
- **Un solo clip** → estilo normal, sin B-roll externo.
- **Varias tomas** (en el mensaje o en una carpeta dentro de `Material grabado/`) → modo B-roll (CLAUDE.md §4b). Si el usuario escribe **"sin broll"**, solo la toma principal; si escribe **"con broll"** y hay un solo clip, pídele más tomas.
- Desde `Componentes/`: `python tools/tomas.py "../Material grabado/<carpeta o tomas>" --salida ../Trabajo/<video>/tomas.json --hojas ../Trabajo/<video>/tomas` → PRINCIPAL, OTRO_ANGULO (con desfase de audio), BROLL o AMBIGUA, y para cada B-roll luz, colores y mejores segundos.
- Muéstrale la clasificación **en una línea por toma** antes de editar. Pregunta solo por las AMBIGUA.
- Mira la hoja de cada B-roll y etiquétala (qué se ve, acción, luz, colores, mejores segundos) en `analisis.md`. Iguala el color de cada toma a la principal con `python tools/igualar_color.py <principal con look> <toma> <toma>.cube` y `lut3d`.
- Toda toma que va en un marco (B-roll en página editorial, polaroid, tarjeta, carrusel) se prepara con `python tools/encuadre.py <toma> --aspecto <ancho:alto> --dur <s> --ancho <px> --salida assets/<video>/<nombre>.mp4` y lleva `data-marco`: persona con cabeza completa y aire arriba, ojos en el tercio superior y hombros; objeto completo y centrado. Si no cabe (código 3), otra variante u otra toma; nunca se corta el sujeto.
- En ideas abstractas o frases fuertes del modo B-roll se puede usar **150 pagina-editorial** (máx. 1–2 por video), con su toma encuadrada para el marco de la variante.
- En la hoja de edición: cada B-roll en la frase donde lo dicho coincide con lo que se ve (la voz de la principal sigue); alterna cara / B-roll cada 1,5–3 s en la explicación y vuelve a la cara en gancho, datos y cierre; no repitas tomas salvo que no haya más; con principal 4K, plano cerrado y abierto recortando con la cara completa.

## Fase 1 — Análisis → `Trabajo/<video>/analisis.md`
1. **Material:** si el clip es HDR (iPhone: `color_transfer` = `arib-std-b67` o `smpte2084`), pásalo a SDR Rec.709 antes de medir (`zscale … tonemap=mobius`, igual que `tools/preparar_clip.mjs`). Escala 1080×1920, 30 p → `Componentes/assets/<video>/base.mp4`.
2. **Transcripción** por palabra (Parakeet, local y gratis): `npx --yes hyperframes@0.9.102 transcribe assets/<video>/base.mp4 --engine parakeet -l es -d ../Trabajo/<video>` → `Trabajo/<video>/transcript.json`. Corrige nombres, marcas, tildes y puntuación, y guarda la versión corregida como `Trabajo/<video>/transcripcion.json`. Si dice que Parakeet no está instalado, corre la skill `configurar` (no uses whisper ni servicios de pago).
3. **Cortes:** arranques en falso, repeticiones y silencios > 0,4 s (deja 0,1 s de aire).
4. **Paleta de 5** (base oscura, base clara, neutro claro, acento 1, acento 2) medida del outfit, producto y fondo, con contraste comprobado (≥ 4,5:1 en textos). Anota qué pares NO pasan.
5. **Cara y zona prohibida por segundo:** extrae un cuadro por segundo a 270×480 en `rgb24` como `c_<t>.rgb` (`ffmpeg -ss <t> -i base.mp4 -frames:v 1 -vf scale=270:480 -f rawvideo -pix_fmt rgb24 c_<t>.rgb`) y corre `python tools/cara.py <carpeta> <n_segundos> Trabajo/<video>/cara.json`. Zona prohibida = cabeza (con pelo) + 8 % a los lados y abajo + 150 px sobre el pelo.
6. **Zonas a evitar** (estampados, logos, lámparas) y **zonas libres**.
7. **Palabras clave** (mínimo 1 cada 3 s) y **partes**: gancho (0–3 s), desarrollo, solución, cierre/CTA.

## Fase 2 — Look
Aplica la receta de `estilo.md` §9 y §14 a todo el material antes de cualquier gráfico → `Componentes/assets/<video>/base_look.mp4`. Punto de partida probado:
`gblur=sigma=0.45,curves=all='0/0 0.25/0.215 0.75/0.745 1/0.92',eq=contrast=1.08:saturation=1.05,vignette=angle=PI/5,noise=alls=5:allf=t+u`
Muestra 2 fotogramas antes/después en una sola imagen.

## Fase 3 — Ideas
- Propón el registro (Limpio / Mixto / Editorial) con su % de papel (`estilo.md` §1). Una receta de la skill `recetas` como punto de partida.
- Para cada parte, 3 ideas distintas: combinación concreta de componentes **aprobados** (número + nombre) + movimiento de cámara, en una línea, con su por qué. Usa el componente **por defecto** de cada familia salvo que haya motivo.
- El usuario escoge.

## Fase 4 — Hoja de edición → `Trabajo/<video>/hoja.md`
Una fila por tramo de **máximo 2 s**, sin huecos de principio a fin:

| Desde–hasta | Lo que dice | Cámara (escala, posición, movimiento) | Recurso (componente + texto) | Capa (detrás / delante) | Entrada → salida | Sonido |

Al final, la tabla de **mínimos de calidad** (CLAUDE.md §6) estimada sobre la hoja. Muéstrala completa.
Sonido: voz −14 LUFS; efectos 8–12 dB abajo; nunca dos a la vez; nunca la misma variante dos veces seguidas (`Componentes/assets/sonidos/`, 3 variantes por tipo).

## Fase 5 — Fotos de control
1. Arma `Componentes/videos/<video>.html`. Para probar: cópialo a `Componentes/index.html` (solo puede haber una composición raíz) y `npx --yes hyperframes@0.9.102 lint .`
2. Recortes de la persona (para lo que va DETRÁS): `npx --yes hyperframes@0.9.102 remove-background <tramo>.mp4 -o <recorte>.webm --quality best`, hechos sobre `base_look.mp4` para que el color empate.
3. Un fotograma por recurso en su punto más lleno: `npx --yes hyperframes@0.9.102 snapshot . --at t1,t2,… --no-end --keep`.
4. Imagen comparativa: tu fotograma al lado del fotograma de la **vitrina aprobada** de ese componente (`Componentes/vitrinas/`).
5. Califica con la rúbrica (CLAUDE.md §7). Lo que saque < 4 se rehace ANTES de mostrarlo. Muestra fotos + rúbrica.
6. **Espera el "dale".** Sin "dale" no hay render final.

## Correcciones sobre un video ya renderizado
Si el usuario pide cambios a un video que ya se renderizó, NO repitas el plan ni pidas el "dale": aplica las correcciones en `Componentes/videos/<video>_vN+1.html`, revisa tú los fotogramas (cara libre, legibilidad, nada cortado), renderiza `<video>_vN+1.mp4`, mide y entrega la tabla corta. Anota cada corrección como regla en `aprendizajes.md`.

## Fase 6 — Render y control final
1. `npx --yes hyperframes@0.9.102 render . -o ../Resultados/<video>_vN.mp4 --quality delivery`
2. Marca con `data-papel` los elementos de papel y usa los ids `sombra`, `fondo`, `gl`, `rasgo`, `fotos` para las capas que no son de delante. Las transiciones a pantalla completa llevan id `fuga`, `ht` o `gl`, y los fondos de color plano `class="fondo-plano"` (no cuentan en la zona segura). Luego:
   `python medir.py --video ../Resultados/<video>_vN.mp4 --html videos/<video>.html --proyecto . --salida ../Trabajo/<video>/medicion_vN.json`
3. Reporta una tabla corta: tramo más largo sin cambio, % de cámara quieta, choques con la cara, % de papel, LUFS y textos fuera de la zona segura de Reels (`f_fuera_de_zona_segura`; debe estar vacío: si no, corrige y vuelve a renderizar). **Revisa a ojo cada choque marcado**: la detección de piel da falsos positivos (subtítulos en el pecho, papel beige). Si algo falla de verdad, corrige y vuelve a renderizar antes de entregar.
4. **Control de calidad automático antes de entregar CUALQUIER render (la primera versión debe salir lista).** Corre `medir.py` y corrige tú mismo, re-renderizando, hasta que pasen los 7 puntos. Nunca se entrega nada que falle:
   1. Zona segura Reels: ningún texto en y < 270, y > 1500, ni en x > 930 cuando y > 900 (`f`).
   2. Rostro: ningún texto ni gráfico sobre la cabeza (pelo → mentón + 24 px) (`c`). La cara se detecta con OpenCV sobre el video final (`tools/cara_fina.py`), así cuenta el punch-in y el modo tarjeta. Una foto congelada del propio video lleva `data-es-video` y no cuenta.
   3. Texto horizontal siempre; prohibido el texto en vertical (`g`).
   4. Legibilidad: cada texto se lee completo en su cuadro final; nada de palabras partidas, letras a medio aparecer ni textos que se pisen (separación mínima 20 px entre líneas). Se mide en el DOM real con la caja de tinta de cada letra (`tools/textos.mjs`, `k`).
   5. Ritmo: ningún tramo de más de 3 s sin cambio (`a`); fondo de color plano máximo 1,5 s en total (`h`).
   6. Volumen −14 LUFS (`e`).
   8. Sujeto dentro del marco (`m`): toda toma con `data-marco` muestra completa a la persona o al objeto.
   7. Revisión visual: mira TODAS las hojas de `revision/` (1 cuadro cada 0,5 s, `i`) y califica cada recurso con la rúbrica; lo que saque menos de 4 se corrige y se vuelve a renderizar.
   Entrega el video solo cuando pase los 7, con una tabla de una línea por punto (pasa / no pasa).
5. Una línea: "Revísalo antes de publicar."

## Fase 6b — Sonido (después del render)
Si están instalados real-sfx, earshot y la librería de Openverse (`/configurar`, paso 4b): desde `Componentes/`,
primero el **diseño sonoro propio de este video** (cada video es distinto: escúchalo con `earshot timeline`, míralo y escribe `../Trabajo/<video>/sonido/diseno.json` con lo que pide, cada sonido con su porqué y sin repetir la combinación de videos anteriores), luego
`python tools/sonido.py --html videos/<video>_vN.html --render ../Resultados/<video>_vN.mp4 --diseno ../Trabajo/<video>/sonido/diseno.json --trabajo ../Trabajo/<video>/sonido --salida ../Resultados/<video>_vN_sonido.mp4`.
Base = solo la voz (no se duplican los efectos del render), sonidos reales CC0 en el cuadro exacto del diseño, voz protegida, −14 LUFS, golpes con pasa-altos 140 Hz, nunca dos efectos a la vez. Revisa `reporte_sonido.md`, la autocrítica (`critique.py` de real-sfx) y la escucha de earshot; entrega con el reporte y di qué momentos escuchar.

## Fase 7 — Aprendizajes
Si algo no le gusta: pregunta el porqué si no lo dijo, corrige y anota la regla en `aprendizajes.md` (fecha + regla en positivo y concreta), en la sección del usuario.

## Reglas que no se rompen (resumen; el detalle está en CLAUDE.md)
- Lo único prohibido es tocar el rostro (cara, ojos, boca); el resto de la pantalla es libre para textos y se varía la posición (nunca más de 2 seguidos en el mismo lugar), cuidando que se lean.
- Fondo de color plano detrás de la persona: máximo un tramo ≤ 1,5 s por video; lo demás sobre el fondo real.
- Cine con razón: push-in y punch-in marcados, motion blur, light leak, rim flash (149) en un golpe, whip pan entre bloques, cada uno con una razón en el guion; un recurso nuevo cada 1,5–3 s, máximo 2 gráficos a la vez, transiciones a pantalla completa ≤ 0,4 s solo en cambios de idea.
- Texturas de papel: rotarlas, priorizar las fotografiadas, nunca la misma dos veces seguidas.
- Colores solo de la paleta medida del propio video.
- No inventar cifras, nombres, marcas ni datos.
- Nunca duplicar a la persona (salvo que esa sea la idea).
- 1080×1920. Zona segura de Reels (1080×1920): ningún texto ni gráfico importante en y < 270 px (arriba: usuario y "Audio original"), ni en y > 1500 px (abajo: descripción), ni en x > 930 px cuando y > 900 px (columna de botones de la derecha); margen lateral mínimo 60 px. Fuera del rostro todo es libre, pero SIEMPRE dentro de esta zona: si un título no cabe arriba entre los 270 px y la cara, va al lado de la cabeza, en el pecho o se hace más pequeño; nunca se sube al borde.
- Nunca texto en vertical; las palabras clave van en horizontal, grandes y legibles en menos de 1 s.
- Sin carteles de nombre; el cierre es con CTA (por defecto 98) y sello (105).
- Cero pagos: nada de servicios con créditos, bancos de pago ni herramientas de pago.
