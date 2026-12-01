# Texturas — Texture pack de Gio

Creado por el artista **@dzn_gio** (Instagram), incluido con su autorización. Gracias, Gio.

125 texturas optimizadas para video vertical (lado largo ≤ 2160 px, JPG calidad 85, sin metadatos; ninguna pasa de 5 MB). Carpeta `gio/<tipo>/`.

## Cómo se usan
- Elige el **tipo** por lo que pide el momento y el **uso** de la tabla (fondo completo, superposición, marco o recorte).
- **Rotan** igual que los papeles fotografiados: `py tools/textura.py --video <video> --tipo <tipo>` da la siguiente y **nunca repite la misma dos veces seguidas** en un video (lleva la cuenta en `Trabajo/<video>/texturas_usadas.json`). Los papeles fotografiados del usuario (`tx-foto-*`) van primero cuando el tipo es papel.
- Color: las de color fuerte (papel_color, pintura, óxido, metal de color) solo si su color está en la **paleta medida** del video; si no, las neutras (papel, pared, fotocopia, escáner).
- Superposiciones: modo multiply (fotocopia, manchas) o screen (escáner), 10–35 % de opacidad; nunca ensucian la cara.

## Grupos

| Tipo | Qué es | Para qué sirve | Cantidad |
|---|---|---|---|
| `papel` | Papel claro: hojas, papel envejecido, rayado, doblado, arrugado, cartón | **fondo completo** (páginas, tarjetas, página editorial 150, hoja-mesa) y **recorte** (tiras, etiquetas, letras recortadas) | 10 |
| `papel_negro` | Papel y cartulina negros o muy oscuros, arrugados o lisos | **fondo completo** oscuro para títulos claros, **marco** o bisel oscuro | 14 |
| `papel_color` | Papel teñido o cartulina de color (rojo, azul, rosa, verde, degradados) | **fondo** de tarjeta y **recorte** de color: solo si el color está en la paleta medida del video | 8 |
| `fotocopia` | Grano de fotocopia y tinta negra sobre blanco (trama, rayas de impresión) | **superposición** (multiply 15–35 %) para dar grano de impresión a collage y recortes | 8 |
| `escaner` | Luz de escáner, rayas de película y rayones sobre negro | **superposición** (screen / lighten 10–30 %) en transiciones y fondos oscuros | 7 |
| `manchas` | Manchas sueltas de tinta y spray sobre blanco | **superposición** puntual (multiply): sello, salpicadura, acento | 2 |
| `pared` | Paredes: concreto, estuco, pintura gastada, muros claros y grises | **fondo completo** de escena (modo tarjeta, escena-collage) y **recorte** de letras con textura | 21 |
| `suelo` | Suelos agrietados, tierra, asfalto pintado | **fondo** o base de escena (el suelo del collage) | 6 |
| `pintura_descascarada` | Pintura que se cae: rojo, azul, verde, negro, madera pintada | **recorte** de letras o formas con carácter y **fondo** de golpes de idea | 11 |
| `metal_oxidado` | Metal con óxido: naranja, amarillo, marrón, blanco manchado | **recorte** de letras industriales y **fondo** de cierres fuertes | 8 |
| `metal` | Chapas y puertas de metal pintado, rayadas o limpias | **fondo** de tarjeta y **marco** | 20 |
| `tapa_metal` | Tapas y láminas de metal con patrón (rombos, cuadrícula) | **fondo** o **recorte** con patrón, con moderación | 3 |
| `madera` | Madera gastada, pintada o con musgo | **mesa** (hoja-mesa) y **fondo** cálido | 3 |
| `tela` | Trama de tela y malla (gris, verde, beige, violeta) | **superposición** de trama suave y **fondo** discreto | 4 |

## Índice

| Archivo | Tipo | Color dominante | Colores (hex) | Orientación | Tamaño |
|---|---|---|---|---|---|
| `gio/papel/gio_papel_01.jpg` | papel | gris claro | #929294 #878789 #9e9ea0 | vertical | 1620×2160 |
| `gio/papel/gio_papel_02.jpg` | papel | naranja | #ead9be #dec6a9 #c7ab90 | vertical | 1620×2160 |
| `gio/papel/gio_papel_03.jpg` | papel | naranja | #cfb4a0 #c6ab97 #655243 | vertical | 1620×2160 |
| `gio/papel/gio_papel_04.jpg` | papel | blanco | #fbfbfb #f1f1f1 #545454 | vertical | 1620×2160 |
| `gio/papel/gio_papel_05.jpg` | papel | blanco | #eeeef8 #eaeaf4 #f7f7fb | vertical | 638×876 |
| `gio/papel/gio_papel_06.jpg` | papel | naranja | #b2a694 #a29987 #918670 | vertical | 1481×2160 |
| `gio/papel/gio_papel_07.jpg` | papel | marrón | #937846 #a98e5a #735d30 | horizontal | 2160×1442 |
| `gio/papel/gio_papel_08.jpg` | papel | naranja | #f2dbc9 #836b68 #efeceb | vertical | 1565×2160 |
| `gio/papel/gio_papel_09.jpg` | papel | blanco | #c2ccc9 #bec5c0 #bbbcb1 | vertical | 1659×2160 |
| `gio/papel/gio_papel_10.jpg` | papel | gris claro | #afb1ad #b3b5b2 #a9aba8 | horizontal | 2160×1443 |
| `gio/papel_negro/gio_papel_negro_01.jpg` | papel_negro | negro | #1b1b1b #222222 #2c2c2c | vertical | 1620×2160 |
| `gio/papel_negro/gio_papel_negro_02.jpg` | papel_negro | negro | #1a1a1a #161617 #1d1d1e | vertical | 1620×2160 |
| `gio/papel_negro/gio_papel_negro_03.jpg` | papel_negro | gris oscuro | #2b2a30 #242329 #333238 | vertical | 1620×2160 |
| `gio/papel_negro/gio_papel_negro_04.jpg` | papel_negro | gris oscuro | #474543 #3d3c3a #52504d | vertical | 1620×2160 |
| `gio/papel_negro/gio_papel_negro_05.jpg` | papel_negro | negro | #181a17 #1d1f1c #151613 | vertical | 1620×2160 |
| `gio/papel_negro/gio_papel_negro_06.jpg` | papel_negro | gris oscuro | #393836 #333230 #41403e | vertical | 1620×2160 |
| `gio/papel_negro/gio_papel_negro_07.jpg` | papel_negro | negro | #161616 #131313 #1a1a1a | vertical | 1620×2160 |
| `gio/papel_negro/gio_papel_negro_08.jpg` | papel_negro | negro | #151515 #202020 #2f2f2f | vertical | 1620×2160 |
| `gio/papel_negro/gio_papel_negro_09.jpg` | papel_negro | negro | #191919 #2d2d2d #464646 | horizontal | 2160×1440 |
| `gio/papel_negro/gio_papel_negro_10.jpg` | papel_negro | negro | #0d0d0f #29292b #4c4c4e | vertical | 1527×2160 |
| `gio/papel_negro/gio_papel_negro_11.jpg` | papel_negro | negro | #0c0c0e #2b2b2d #626264 | vertical | 1527×2160 |
| `gio/papel_negro/gio_papel_negro_12.jpg` | papel_negro | negro | #0a0a0a #202021 #4b4b4c | vertical | 1527×2160 |
| `gio/papel_negro/gio_papel_negro_13.jpg` | papel_negro | gris oscuro | #3e3d40 #5a595b #fefefe | horizontal | 2160×1411 |
| `gio/papel_negro/gio_papel_negro_14.jpg` | papel_negro | gris oscuro | #332e2d #2b2625 #3c3837 | horizontal | 2160×1441 |
| `gio/papel_color/gio_papel_color_01.jpg` | papel_color | ocre oscuro | #5c5541 #8e7257 #c39673 | vertical | 1620×2160 |
| `gio/papel_color/gio_papel_color_02.jpg` | papel_color | gris | #4f564e #444944 #373a39 | vertical | 1620×2160 |
| `gio/papel_color/gio_papel_color_03.jpg` | papel_color | rojo | #b02342 #aa1e3c #b52a49 | vertical | 1416×2160 |
| `gio/papel_color/gio_papel_color_04.jpg` | papel_color | azul oscuro | #3d3b47 #7a737b #b7aeaa | vertical | 1440×2160 |
| `gio/papel_color/gio_papel_color_05.jpg` | papel_color | gris claro | #c8c0b9 #424c4f #7a8081 | vertical | 1440×2160 |
| `gio/papel_color/gio_papel_color_06.jpg` | papel_color | azul oscuro | #030a4b #01033c #0a2360 | horizontal | 2160×1653 |
| `gio/papel_color/gio_papel_color_07.jpg` | papel_color | azul | #296c97 #39759e #dfe0db | horizontal | 2160×1585 |
| `gio/papel_color/gio_papel_color_08.jpg` | papel_color | rojo | #a94c5a #b85765 #984350 | horizontal | 2160×1471 |
| `gio/fotocopia/gio_fotocopia_01.jpg` | fotocopia | negro | #121212 #2c2c2c #717171 | vertical | 1312×2160 |
| `gio/fotocopia/gio_fotocopia_02.jpg` | fotocopia | negro | #121212 #303030 #797979 | vertical | 1354×2160 |
| `gio/fotocopia/gio_fotocopia_03.jpg` | fotocopia | negro | #232323 #6d6d6d #bebebe | vertical | 1356×2160 |
| `gio/fotocopia/gio_fotocopia_04.jpg` | fotocopia | negro | #191919 #575757 #9d9d9d | vertical | 1336×2160 |
| `gio/fotocopia/gio_fotocopia_05.jpg` | fotocopia | gris oscuro | #2e2e30 #6e6e70 #b0b0b2 | vertical | 1440×2160 |
| `gio/fotocopia/gio_fotocopia_06.jpg` | fotocopia | negro | #17181a #b9b9ba #68686a | vertical | 1440×2160 |
| `gio/fotocopia/gio_fotocopia_07.jpg` | fotocopia | blanco | #f4f4f4 #d7d7d7 #929292 | horizontal | 2160×1718 |
| `gio/fotocopia/gio_fotocopia_08.jpg` | fotocopia | negro | #101010 #3c3c3c #7c7c7c | horizontal | 2160×1411 |
| `gio/escaner/gio_escaner_01.jpg` | escaner | negro | #151515 #2e2e2e #989898 | vertical | 1620×2160 |
| `gio/escaner/gio_escaner_02.jpg` | escaner | negro | #050505 #292929 #a3a0a2 | vertical | 1620×2160 |
| `gio/escaner/gio_escaner_03.jpg` | escaner | blanco | #f2f2f2 #c5c5c5 #959595 | vertical | 1573×2160 |
| `gio/escaner/gio_escaner_04.jpg` | escaner | blanco | #d3d3d3 #c6c6c6 #b6b6b6 | vertical | 1573×2160 |
| `gio/escaner/gio_escaner_05.jpg` | escaner | negro | #090909 #212121 #4d4d4e | vertical | 1527×2160 |
| `gio/escaner/gio_escaner_06.jpg` | escaner | negro | #252423 #3d3c3b #727170 | horizontal | 2160×2160 |
| `gio/escaner/gio_escaner_07.jpg` | escaner | ocre oscuro | #585749 #c3c5c1 #868983 | vertical | 1441×2160 |
| `gio/manchas/gio_manchas_01.jpg` | manchas | blanco | #fefefe #161616 #828282 | horizontal | 2000×1271 |
| `gio/manchas/gio_manchas_02.jpg` | manchas | blanco | #fcfcfc #a6a6a6 #2e2e2e | horizontal | 2160×1696 |
| `gio/pared/gio_pared_01.jpg` | pared | gris | #7c7e80 #878b8f #5c5e5f | vertical | 1620×2160 |
| `gio/pared/gio_pared_02.jpg` | pared | gris | #6a686a #7e7c7e #504e4f | horizontal | 2160×1440 |
| `gio/pared/gio_pared_03.jpg` | pared | rojo | #a06e61 #b6887e #84594e | horizontal | 2160×1442 |
| `gio/pared/gio_pared_04.jpg` | pared | gris claro | #989f8d #889382 #a5aa98 | horizontal | 2160×1442 |
| `gio/pared/gio_pared_05.jpg` | pared | gris claro | #999f8a #7e836b #5c614b | horizontal | 2160×1442 |
| `gio/pared/gio_pared_06.jpg` | pared | gris | #595d5b #454948 #6d7170 | horizontal | 2160×1440 |
| `gio/pared/gio_pared_07.jpg` | pared | gris oscuro | #4a4e4d #5b6160 #7e8585 | horizontal | 2160×1440 |
| `gio/pared/gio_pared_08.jpg` | pared | gris | #707474 #505454 #979d9d | horizontal | 2160×1440 |
| `gio/pared/gio_pared_09.jpg` | pared | gris oscuro | #474546 #5a5959 #767474 | horizontal | 2160×1440 |
| `gio/pared/gio_pared_10.jpg` | pared | blanco | #cecebd #c0bfae #aca78e | horizontal | 2160×816 |
| `gio/pared/gio_pared_11.jpg` | pared | gris | #646260 #4c4948 #7c7a79 | horizontal | 2160×1440 |
| `gio/pared/gio_pared_12.jpg` | pared | gris | #6f6e70 #848486 #5a595b | vertical | 1156×2160 |
| `gio/pared/gio_pared_13.jpg` | pared | gris claro | #90a08e #a3b2a0 #758472 | horizontal | 2160×1442 |
| `gio/pared/gio_pared_14.jpg` | pared | ocre oscuro | #4d4d3e #6f7060 #989987 | horizontal | 2160×1233 |
| `gio/pared/gio_pared_15.jpg` | pared | azul | #9aa8b9 #a6b3c3 #8b9aac | horizontal | 2160×1442 |
| `gio/pared/gio_pared_16.jpg` | pared | blanco | #ebeae8 #e2e2e0 #665a47 | horizontal | 2160×1442 |
| `gio/pared/gio_pared_17.jpg` | pared | gris | #747568 #8b8c7e #5c5d51 | horizontal | 2160×1289 |
| `gio/pared/gio_pared_18.jpg` | pared | negro | #242322 #3f3f3d #656462 | horizontal | 2160×2160 |
| `gio/pared/gio_pared_19.jpg` | pared | gris | #7b7b7b #888888 #6b6b6b | horizontal | 2160×1441 |
| `gio/pared/gio_pared_20.jpg` | pared | gris | #817d7a #a3a3a4 #635d57 | horizontal | 2160×1443 |
| `gio/pared/gio_pared_21.jpg` | pared | verde | #7f8d74 #969f86 #5f775f | horizontal | 2160×1441 |
| `gio/suelo/gio_suelo_01.jpg` | suelo | verde | #719c7e #648b6f #526d56 | horizontal | 2160×1442 |
| `gio/suelo/gio_suelo_02.jpg` | suelo | verde | #5e8d74 #6b9b82 #4f7860 | horizontal | 2160×1442 |
| `gio/suelo/gio_suelo_03.jpg` | suelo | blanco | #c9c7bd #58534a #9f9c91 | horizontal | 2160×1308 |
| `gio/suelo/gio_suelo_04.jpg` | suelo | naranja | #ac8e60 #89714e #4b3f29 | vertical | 1906×2160 |
| `gio/suelo/gio_suelo_05.jpg` | suelo | marrón | #8e806c #7e6f5c #5f5140 | horizontal | 2160×1440 |
| `gio/suelo/gio_suelo_06.jpg` | suelo | marrón | #726a5d #564f43 #342e23 | horizontal | 2160×1440 |
| `gio/pintura_descascarada/gio_pintura_descascarada_01.jpg` | pintura_descascarada | verde | #48694f #6e836b #b1a792 | horizontal | 2160×1442 |
| `gio/pintura_descascarada/gio_pintura_descascarada_02.jpg` | pintura_descascarada | gris | #5e595a #697073 #829591 | horizontal | 2160×1440 |
| `gio/pintura_descascarada/gio_pintura_descascarada_03.jpg` | pintura_descascarada | verde oscuro | #425c45 #6a7461 #a0a196 | horizontal | 2160×1442 |
| `gio/pintura_descascarada/gio_pintura_descascarada_04.jpg` | pintura_descascarada | rojo | #942026 #a6a9a5 #a85258 | horizontal | 2160×1504 |
| `gio/pintura_descascarada/gio_pintura_descascarada_05.jpg` | pintura_descascarada | gris oscuro | #37383d #616267 #acacae | vertical | 1360×2160 |
| `gio/pintura_descascarada/gio_pintura_descascarada_06.jpg` | pintura_descascarada | azul | #2d4e6b #10476e #898685 | horizontal | 2160×1440 |
| `gio/pintura_descascarada/gio_pintura_descascarada_07.jpg` | pintura_descascarada | rojo | #ad544b #95433a #c7b6a9 | vertical | 1680×2160 |
| `gio/pintura_descascarada/gio_pintura_descascarada_08.jpg` | pintura_descascarada | turquesa | #57958c #a09f93 #3b6052 | horizontal | 2160×1423 |
| `gio/pintura_descascarada/gio_pintura_descascarada_09.jpg` | pintura_descascarada | azul | #596c83 #7085a0 #404f62 | vertical | 1442×2160 |
| `gio/pintura_descascarada/gio_pintura_descascarada_10.jpg` | pintura_descascarada | gris claro | #b1afaf #5f4b3a #8b827d | horizontal | 2160×1440 |
| `gio/pintura_descascarada/gio_pintura_descascarada_11.jpg` | pintura_descascarada | gris claro | #bfbfb0 #ced2d0 #979688 | horizontal | 2160×1443 |
| `gio/metal_oxidado/gio_metal_oxidado_01.jpg` | metal_oxidado | marrón | #83693f #5a482f #aa8a5a | vertical | 1442×2160 |
| `gio/metal_oxidado/gio_metal_oxidado_02.jpg` | metal_oxidado | naranja | #e6722f #cf5e10 #7b400a | horizontal | 2160×1440 |
| `gio/metal_oxidado/gio_metal_oxidado_03.jpg` | metal_oxidado | naranja | #c95a33 #41281b #81422c | vertical | 1442×2160 |
| `gio/metal_oxidado/gio_metal_oxidado_04.jpg` | metal_oxidado | marrón oscuro | #634130 #8c6245 #dfa338 | horizontal | 2160×1442 |
| `gio/metal_oxidado/gio_metal_oxidado_05.jpg` | metal_oxidado | gris | #5a5555 #6f6a67 #93938e | horizontal | 2160×1440 |
| `gio/metal_oxidado/gio_metal_oxidado_06.jpg` | metal_oxidado | amarillo | #b98c07 #bb9644 #634727 | horizontal | 2160×1442 |
| `gio/metal_oxidado/gio_metal_oxidado_07.jpg` | metal_oxidado | amarillo | #afa586 #a58d5d #875d2a | horizontal | 2160×1442 |
| `gio/metal_oxidado/gio_metal_oxidado_08.jpg` | metal_oxidado | rojo | #87554e #5f4340 #b09a97 | horizontal | 2160×1443 |
| `gio/metal/gio_metal_01.jpg` | metal | azul | #656f78 #56606b #79828a | vertical | 1442×2160 |
| `gio/metal/gio_metal_02.jpg` | metal | gris claro | #888e8c #747976 #9ba2a4 | vertical | 1442×2160 |
| `gio/metal/gio_metal_03.jpg` | metal | amarillo | #947c43 #856f2f #594a30 | vertical | 1440×2160 |
| `gio/metal/gio_metal_04.jpg` | metal | gris oscuro | #383a3f #524d4d #161313 | horizontal | 2160×1442 |
| `gio/metal/gio_metal_05.jpg` | metal | azul | #3264a1 #105ca3 #5f82ad | vertical | 1442×2160 |
| `gio/metal/gio_metal_06.jpg` | metal | amarillo | #d7ab01 #c19a01 #e1b926 | horizontal | 2160×1442 |
| `gio/metal/gio_metal_07.jpg` | metal | gris | #66635e #484743 #807d77 | vertical | 1442×2160 |
| `gio/metal/gio_metal_08.jpg` | metal | gris oscuro | #434343 #535353 #f2f2f2 | horizontal | 2160×1506 |
| `gio/metal/gio_metal_09.jpg` | metal | gris | #5e605a #535550 #b1b2b0 | horizontal | 2160×1442 |
| `gio/metal/gio_metal_10.jpg` | metal | gris | #777871 #666761 #c7c7c4 | horizontal | 2160×1555 |
| `gio/metal/gio_metal_11.jpg` | metal | verde | #6b876e #7b9179 #58765d | horizontal | 2160×1442 |
| `gio/metal/gio_metal_12.jpg` | metal | gris | #616161 #4c4a4b #727171 | vertical | 1440×2160 |
| `gio/metal/gio_metal_13.jpg` | metal | turquesa | #87a59f #799a94 #607a6d | horizontal | 2160×1286 |
| `gio/metal/gio_metal_14.jpg` | metal | azul | #4e8bac #2a7292 #aeb2af | vertical | 1399×2160 |
| `gio/metal/gio_metal_15.jpg` | metal | rojo | #b37879 #915955 #5c3835 | vertical | 1652×2160 |
| `gio/metal/gio_metal_16.jpg` | metal | gris oscuro | #3a3c3c #2c2c2b #4d4f4f | vertical | 1442×2160 |
| `gio/metal/gio_metal_17.jpg` | metal | gris oscuro | #3c3d40 #515156 #a19896 | horizontal | 2160×1498 |
| `gio/metal/gio_metal_18.jpg` | metal | azul | #5c6a78 #495259 #333b41 | vertical | 1394×2160 |
| `gio/metal/gio_metal_19.jpg` | metal | gris oscuro | #2f2f2e #3d3e3e #18171a | horizontal | 2160×1556 |
| `gio/metal/gio_metal_20.jpg` | metal | gris | #616161 #808080 #080808 | horizontal | 2160×1743 |
| `gio/tapa_metal/gio_tapa_metal_01.jpg` | tapa_metal | marrón | #8f8173 #756759 #a79c91 | horizontal | 2160×2135 |
| `gio/tapa_metal/gio_tapa_metal_02.jpg` | tapa_metal | gris claro | #8d9187 #b4af9d #5f5d52 | horizontal | 2160×1521 |
| `gio/tapa_metal/gio_tapa_metal_03.jpg` | tapa_metal | marrón | #93785b #b39479 #6b583e | horizontal | 2160×1282 |
| `gio/madera/gio_madera_01.jpg` | madera | blanco | #c6d1d6 #96a0a8 #4c4847 | vertical | 1620×2160 |
| `gio/madera/gio_madera_02.jpg` | madera | gris claro | #a2a2a5 #2b2725 #767373 | horizontal | 2160×1440 |
| `gio/madera/gio_madera_03.jpg` | madera | ocre | #8d895d #62624b #b1a988 | horizontal | 2160×1059 |
| `gio/tela/gio_tela_01.jpg` | tela | azul | #172e69 #832020 #6ec44b | horizontal | 2160×1441 |
| `gio/tela/gio_tela_02.jpg` | tela | gris | #757575 #a7a7a7 #313131 | horizontal | 2160×1440 |
| `gio/tela/gio_tela_03.jpg` | tela | negro | #182219 #303d30 #516651 | horizontal | 2160×1441 |
| `gio/tela/gio_tela_04.jpg` | tela | gris claro | #a2998f #867c72 #60564c | horizontal | 2160×1493 |
