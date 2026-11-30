---
name: panel
description: Abre el panel local de edición del Estilo Jhotto Arve (servidor en 127.0.0.1, Windows y Mac) para que el usuario ajuste a mano un video ya renderizado - vista previa en vivo, línea de tiempo, cambiar texto, fuente aprobada, color de la paleta, tamaño, posición arrastrando, efecto aprobado y tiempos - con bloqueo de rostro, zona segura de Reels y texto vertical. Guarda en Trabajo/<video>/panel.json; después Claude aplica, pasa el control de calidad y renderiza una vez. Úsala con /panel <video>, o cuando el usuario pida "abrir el panel", "quiero mover yo los textos" o "ajustar a mano".
---

# /panel — ajustes a mano con vista previa en vivo

El usuario mueve y cambia; tú aplicas, controlas y renderizas. Todo local: el servidor escucha solo en `127.0.0.1` y no usa internet salvo GSAP (igual que el render).

## 1. Prepara (tú, sin pedirle comandos al usuario)
1. El video debe tener al menos una versión renderizada con su composición en `Componentes/videos/<video>_vN.html`. Si no hay, dile que primero se edita con `/editar-mi-estilo`.
2. Requisitos (los instala `/configurar`): Node ≥ 22, FFmpeg, Python con `opencv-python-headless<5`. Si falta algo, corre `/configurar`.
3. Arranca el servidor **en segundo plano**, desde `Componentes/`:
   `node panel/servidor.mjs --video <NOMBRE>` (usa la versión más alta de `videos/<nombre>_vN.html`; con `--html videos/<archivo>.html` eliges otra).
   - La primera vez prepara una copia liviana del video para la vista previa (`_tmp/panel/…_proxy.mp4`, 1 a 2 min) y mide la cara (`Trabajo/<video>/cara_fina.json`). El render final siempre usa el video original.
   - Puerto ocupado: agrega `--puerto 4318`.
4. Ábrelo en el navegador del usuario: Windows `start http://127.0.0.1:4317` · Mac `open http://127.0.0.1:4317`.

## 2. Explícale en 4 líneas
- Toca un texto en la vista o una barra de la línea de tiempo; arrástralo para moverlo (se mueve la pieza completa: línea, tira de papel o tarjeta).
- A la derecha: texto, fuente aprobada (las 64 de `catalogo.md`), color de la paleta medida, tamaño, efecto aprobado (74, 63, 64, 76 o el original) y cuándo entra y cuánto dura.
- Lo rojo es zona prohibida: la zona segura de Reels y la caja punteada del rostro. Si algo toca el rostro, sale de la zona segura o queda en vertical **en cualquier momento de su tramo**, el panel lo devuelve y dice por qué.
- Cuando termine, **Guardar** y te escribe «apliqué el panel» (o «listo»).

## 3. Cuando diga que guardó
1. Lee `Trabajo/<video>/panel.json` y resume los cambios en una línea cada uno.
2. Desde `Componentes/`: `node panel/aplicar.mjs --video <NOMBRE>` → crea `videos/<video>_v(N+1).html` con `panel/ajustes.js` y los cambios dentro (la vista previa y el render usan el mismo código).
3. Control antes del render: `node tools/textos.mjs --html videos/<nueva>.html --cara ../Trabajo/<video>/cara_fina.json` (rostro, legibilidad ≥ 20 px, vertical, zona segura). Si algo falla, corrígelo tú en la composición nueva y vuelve a medir.
4. Render **una vez**: copia la composición a `index.html` y `npx --yes hyperframes@0.9.102 render . -o ../Resultados/<video>_v(N+1).mp4`.
5. `python medir.py --video ../Resultados/<video>_v(N+1).mp4 --html videos/<nueva>.html --proyecto . --salida ../Trabajo/<video>/medicion_v(N+1).json` y mira TODAS las hojas de `revision/` con la rúbrica. Si algo no pasa, corrige y vuelve a renderizar. **Nunca entregues algo que falle.**
6. Entrega con la tabla de 7 puntos (pasa / no pasa) y avisa en una línea que lo revise antes de publicar.
7. Detén el servidor del panel cuando ya no se use.

## Reglas
- El panel solo ofrece fuentes, colores y efectos aprobados. Si el usuario pide algo fuera del catálogo, propónlo antes (CLAUDE.md §2).
- No cambies textos con datos que el usuario no dijo (cifras, precios, nombres).
- Si un cambio del panel choca con una regla de `aprendizajes.md`, dile cuál y propón la alternativa más cercana.
