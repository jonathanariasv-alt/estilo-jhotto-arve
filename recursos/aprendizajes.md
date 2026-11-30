# Aprendizajes — reglas del Estilo Jhotto Arve

Estas reglas tienen prioridad sobre CLAUDE.md y estilo.md.
Claude: cada vez que el usuario diga que algo no le gusta, pregunta el porqué si no lo dijo, corrige y anota la regla al final, en **"Reglas de este usuario"**, con la fecha y en una línea, en positivo y concreta (qué hacer en vez de qué).

## Reglas base del estilo (v1.0.0)

### Color, rostro y datos
- Los colores de textos y gráficos salen siempre del outfit, producto o fondo del video que se edita; nunca de otros videos.
- Ningún texto ni gráfico toca la cara: nunca tapa la cara, la boca ni los ojos.
- La zona de exclusión (caja de la cara + 8 %) incluye el pelo y toda la cabeza: ninguna tarjeta, burbuja o texto baja a menos de 150 px del pelo, contando la respiración de cámara.
- Mostrar solo cifras y datos que el usuario dijo en el video; nunca agregar números propios (ej. "$0").
- Nunca copiar marcas de agua, logos o @ de videos ajenos.
- Interfaces genéricas: sin logos ni nombres de apps reales, sin @ ni marcas de agua, y solo textos que el usuario dice.
- Solo herramientas gratis y locales; el único pago es Claude.

### Cámara y ritmo
- La cámara nunca se queda quieta más de 3 s: push-in de base, punch-in en palabras clave y cambio de escala en cada frase.
- Ningún tramo de más de 3 s sin un recurso nuevo o un cambio de cámara.
- Cada efecto de cámara debe ser inconfundible a simple vista; si se confunde con un push-in, se rehace más marcado o no se usa.
- Las transiciones de pantalla completa (telón, cuadrícula, paneles, gl) duran máximo 0,4 s y solo van en cambios de idea, nunca a mitad de frase.
- Una transición que entre dos planos casi iguales parece un corte normal no sirve ahí: se usa con parámetros fuertes y solo donde la imagen cambia de verdad (por ejemplo, de la persona a modo tarjeta).

### Capas, tamaño y posición
- Trabajar en capas: formas y palabras gigantes DETRÁS de la persona recortada al menos 40 % del video.
- Los rótulos y palabras tienen presencia: palabra gigante 12–15 % del alto, rótulos 25–35 % del ancho, cerca de la persona; nunca diminutos en las esquinas.
- Todo elemento termina completo dentro del cuadro y sale antes de que empiece el efecto o tramo siguiente; nada queda cortado en el borde.
- Todo texto queda a mínimo 64 px de los bordes del cuadro.
- Lo único prohibido es tocar el rostro (cara, ojos, boca); el resto de la pantalla es libre para textos: arriba, a los lados de la cabeza, sobre la pared, la camiseta, el estampado o abajo. Cada texto debe leerse bien sobre lo que tenga detrás (sombra suave o velo local, nunca cajas).
- Variar posición y tamaño de los textos: pecho, junto a la cabeza, tercio superior, abajo, detrás de la persona. Nunca más de 2 textos seguidos en el mismo lugar.
- Fondo de color plano detrás de la persona: máximo un tramo corto (≤ 1,5 s) por video; lo demás sobre el fondo real del video (su luz y su pared), que es lo más cinematográfico. El modo tarjeta no cuenta.
- Más cinematográfico y dinámico sin abusar: efectos de cámara y transición (push-in y punch-in marcados, motion blur en los cambios, light leak, rim flash en un golpe, whip pan entre bloques) siempre con una razón en lo que se dice; un recurso nuevo cada 1,5–3 s, máximo 2 gráficos a la vez, transiciones a pantalla completa ≤ 0,4 s y solo en cambios de idea.
- Modo tarjeta 50/50: el gráfico llena la mitad de arriba y el video ocupa la mitad de abajo al menos al 70 % del ancho (hoy 80 %, y 990–1830), sin huecos grandes entre los dos.
- Un objeto que muestra contenido (teléfono, pantalla) mide mínimo 35 % del ancho, con lo que muestra legible, y va lejos de la cara o en modo tarjeta.
- Nunca mostrar a la persona duplicada (por ejemplo arriba y abajo en un collage dividido), salvo que esa sea la idea.

### Títulos y texto
- Subtítulos sin cajas de color y sin cajas vacías; la palabra concepto va en serif cursiva de acento.
- Los golpes (slam) entran con escala máxima de 1,12 y quedan siempre dentro del margen del 5 %; nunca cruzan la cara en su recorrido.
- Todo texto queda en pantalla todo su tramo, mínimo 1,2 s legible después de terminar su entrada.
- Sobre un fondo del mismo color que el texto o el efecto, engrosar, rellenar o mover el texto a un fondo que contraste.
- Un efecto con firma visual (prisma, separación de color) debe verse claro en la entrada (0,3–0,5 s) y terminar limpio.
- La palabra de fondo detrás de la persona es sólida, se lee completa, asoma por encima de la cabeza o al lado, y nunca toca el borde del cuadro.
- Una palabra gigante detrás de la persona va en un color que se lea sobre TODO lo que tiene detrás (pared clara y fondo oscuro a la vez); muchas veces es el acento del outfit.
- El peso fino no se usa como arranque de un efecto: mínimo peso medio (500).
- Revisar ortografía y tildes de todo texto en pantalla antes de renderizar, y comprobar en un fotograma a tamaño real que la tilde se vea (en sans a ≤ 52 px la tilde de la "í" casi desaparece: usar ≥ 64 px o peso 700).

### Papel y trazos
- Los elementos de papel, recortes y letras recortadas se mueven en stop motion; el movimiento suave es solo para tarjetas de interfaz, datos y subtítulos.
- Si un elemento es de papel lleva textura y sombra, pero no todo es de papel: la base es limpia y el papel es acento.
- Texturas de papel: rotarlas, priorizar las fotografiadas por el usuario y nunca usar la misma dos veces seguidas en un video (lista en `Componentes/biblioteca.md` → Texturas).
- Los trazos a mano tienen grosor mínimo de 6 px y los textos manuscritos mínimo 44 px.
- El marcador cubre solo la palabra marcada, nunca las vecinas, y el texto encima de un marcador debe tener contraste mínimo 4,5:1.

### Datos
- Un mapa que ilustra una idea general ("todos") se pinta parejo; nunca colorear por país sin datos del usuario.
- Para mostrar que "se ven iguales" se usan cuadros reales del video, nunca cuadros de relleno.
- En una barra de progreso con dato, el número entra en menos de 0,5 s después de la barra (nunca barra vacía ~1 s).

### Look, golpes y cierre
- Aplicar siempre el look cinematográfico (estilo.md §9) antes de los gráficos.
- El cierre es grande: CTA a ≥ 40 % del ancho con transición propia. Sin carteles de nombre: el cierre es con CTA (98 por defecto, 103, 104) y el sello "mi estilo" (105).
- La marca de cierre (104, 105) usa siempre los 4 colores de la paleta medida de CADA video, nunca colores fijos.
- En el cierre de comentarios (98), el texto escrito va en minúscula, alineado a la izquierda y dentro del margen del campo; el comentario enviado queda a la izquierda dentro del cuadro de la conversación, y el teléfono se ve completo (nunca cortado por la tarjeta).
- En el cierre 104 la cápsula nunca aparece vacía: el texto entra junto con la cápsula.
- Nunca improvisar gráficos dentro de un video: usar componentes de la biblioteca ya aprobados.
- Flashazo (106): nunca una placa blanca plana. Es subida de exposición + bloom en las luces, tinte cálido leve, pico en 1 cuadro y caída en 5–7 (< 0,25 s), con la piel (cara, cuello y manos) protegida, y punch-in suave 1,00 → 1,05. Si el outfit tiene estampados blancos, bloom bajado en esa zona.
- Rim flash (149): **siempre blanco**. Línea nítida pegada por fuera al borde de la silueta recortada + halo corto, y el fondo baja solo en una franja alrededor de la silueta; la cara y el interior no se tocan. Solo en golpes de idea, máximo una vez cada 6–8 s.

### Sonido
- Efectos limpios y modernos, nunca de videojuego: whoosh suave en transiciones, golpe seco con cuerpo en flashazos y títulos, pop corto en lo que aparece, click sutil en interfaz, rasgado en papel.
- Voz siempre arriba (−14 LUFS, efectos 8–12 dB abajo), nunca dos efectos a la vez y nunca la misma variante dos veces seguidas. Sin música mientras el usuario no la pida.

### Zona segura (Reels)
- Zona segura de Reels (1080×1920): ningún texto ni gráfico importante en y < 270 px (arriba: usuario y "Audio original"), ni en y > 1500 px (abajo: descripción), ni en x > 930 px cuando y > 900 px (columna de botones de la derecha); margen lateral mínimo 60 px. Fuera del rostro todo es libre, pero SIEMPRE dentro de esta zona: si un título no cabe arriba entre los 270 px y la cara, va al lado de la cabeza, en el pecho o se hace más pequeño; nunca se sube al borde. `medir.py` lo revisa (f) y, si algo queda fuera, se corrige y se vuelve a renderizar antes de entregar.

### Texto horizontal y legible
- Nunca texto en vertical; las palabras clave van en horizontal, grandes y legibles en menos de 1 s.
- Las líneas de un título van separadas mínimo 20 px; un efecto de corte o de entrada solo afecta su palabra y termina limpio; al final de cada efecto todas las palabras se leen completas, nunca letras partidas ni recortadas por un borde.

### Flujo
- Antes de entregar cualquier render se hace el control de calidad de 7 puntos (CLAUDE.md, Fase 6) y se corrige solo hasta que pase todo; se entrega con la tabla pasa / no pasa.
- Cuando el usuario pide correcciones sobre un video ya renderizado, se aplican y se renderiza directo, sin pedir fotos de control (se revisan internamente igual). El plan con "dale" es solo para videos nuevos.

## Reglas de este usuario
<!-- Claude: anota aquí las correcciones del usuario, una por línea: "- AAAA-MM-DD: regla en positivo y concreta." -->
