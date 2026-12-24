# MU — identidad visual

Fuente de verdad del estilo de **todo lo que sea de Mu**: el panel (`research/grafo/mu.html`), guías, one-pagers,
láminas, decks o cualquier pieza que se pida "de Mu". Se fijó el 2026-10-03 a pedido del usuario, tomando como
base el panel brutalista generado por `research/grafo/mu.py`. El 2026-12-24 el usuario aprobó bajarle lo industrial
("ligeramente menos agresivo", con algo de modernismo): letra moderna para leer, líneas finas y más aire. Si una
pieza de Mu no sigue esto, está mal.

**Idea de marca:** un instrumento de medición, no un folleto. Mu muestra cifras crudas, dice lo que falla sin
suavizarlo y deja ver la estructura. La estética es **brutalista con un poco de modernismo**: tinta, rejilla a la
vista y un solo color de alerta, pero con lectura tranquila (sans moderna, reglas finas, sin barras negras rellenas).

## 1. Color

Tres tintas y un acento. Nada de degradados, sombras ni transparencias decorativas.

| Token | Claro | Oscuro | Uso |
|---|---|---|---|
| `--bg` | `#fafaf7` | `#101010` | fondo: blanco apenas cálido / casi negro |
| `--fg` | `#141414` | `#efeee9` | tinta carbón: texto, cajas, controles, reglas de sección |
| `--hair` | `#d6d6cf` | `#30302d` | líneas de 1px que dividen por dentro (celdas, filas, separadores) |
| `--acc` | `#ff3b00` | `#ff5a26` | **solo** alerta, falla, lo que requiere acción, o el dato que hay que mirar primero |
| `--g2` | `#5c5c57` | `#a3a29c` | texto secundario, notas |
| `--g3` | `#d4d4ce` | `#3a3a37` | rellenos neutros, estados inactivos, fondos de `code` |

- El naranja es escaso: si todo es naranja, nada lo es. Sobre naranja siempre va texto **negro** (`#000`), en
  ambos modos.
- Modo oscuro con `@media (prefers-color-scheme: dark)`, invirtiendo tinta y fondo.
- El naranja nunca es efecto de pasar o enfocar: al pasar, botones y secciones se invierten en tinta.
- Excepción decorativa: el banco de señales de Pregúntale a Mu lleva amarillo `#ffe500` (regla bajo el título y
  relleno del tema elegido; nunca como color de texto). Solo ahí.

## 2. Tipografía

| Rol | Fuente | Forma |
|---|---|---|
| Logo `MU` | `Impact, 'MuTitulos', 'Arial Black', sans-serif`, peso 900 (iOS no trae Impact: `MuTitulos` es Anton, OFL, incrustado con `research/grafo/fuente_titulos.py`; toda pieza nueva lo incluye) | `MU` gigante (`clamp(56px,13vw,124px)`), interlineado .85, tracking −.04em. **Es lo único que queda en Impact** |
| Títulos y secciones (`h2`, pregunta) | grotesca del sistema (`--display`: `-apple-system, SF Pro Display, Segoe UI, Inter, Helvetica Neue, Arial`), 700-800 | texto en tinta sobre el fondo con una línea fina debajo; tracking levemente cerrado (−.01 a −.025em). Nada de barras rellenas |
| Cifra héroe | grotesca 700-800, 40px (tarjeta) a 104px (nivel), tracking −.03 a −.05em | el número manda; la unidad va chica y gris (`N5<span>/7</span>`) |
| Cuerpo | sans del sistema (`--sans`: `-apple-system, SF Pro Text, Segoe UI, Inter, Helvetica Neue, Arial`), 15-16px/1.5 | todo lo que se lee como frase |
| Datos y rótulos | mono (`--code`: `ui-monospace, SF Mono, Menlo, Consolas`), 11-12px, MAYÚSCULAS con tracking .04-.1em | etiquetas, códigos `F-n`, fechas, conteos, `h3`, cabeceras de tabla. La mono es la capa de datos, no la de lectura |
| Notas | sans o mono 11-12px, gris `--g2` | límites, fuentes, advertencias de método |

Sin fuentes web: solo fuentes del sistema (la pieza debe funcionar sin red). Se verá SF Pro en Apple y Segoe en Windows.

## 3. Forma y retícula

- **Esquinas rectas siempre** (`border-radius: 0`).
- **Reglas finas con jerarquía:** 3px de tinta separan secciones y cierran la cabecera; 1px de tinta enmarca
  cajas, el bloque héroe, botones y campos (deben verse con sol); 1px gris (`--hair`) divide por dentro: celdas,
  filas, separadores. Acentos laterales de estado: 3px.
- Las tarjetas se **tocan**: bordes de 1px solapados (`margin:-1px 0 0 -1px`) forman una rejilla continua.
- Más aire que antes: 12-20px de margen interno en cajas y respuestas.
- Rejilla fluida: `repeat(auto-fit, minmax(200px,1fr))` para tarjetas, `minmax(300px,1fr)` para bloques de texto.
  En pantallas de celular todo cae a una columna; nunca hay scroll horizontal.
- Márgenes laterales de 16-20px.

## 4. Señalética

| Señal | Forma | Significado |
|---|---|---|
| Numeración de sección | `00`, `01`, `02`… delante del título | orden de lectura; el título lleva la pregunta: `00 INTELIGENCIA — ¿qué nivel tiene?` |
| `✓` / `✗` | en tablas y listas de criterios | cumple / no cumple |
| Lista de estado | barra izquierda de 3px: tinta = ok, naranja = falla, gris = neutro | estado de cada ítem sin depender del color solo (hay `✓`/`✗`) |
| Tarjeta en alerta | fondo naranja completo, texto negro | métrica que requiere atención |
| Bloque de nivel | `N5/7` + rótulo naranja invertido (`AUTOCORRECCIÓN`) + definición en una línea | dónde está Mu en su escalera |
| Barras SVG | rectángulos planos tinta / gris / naranja, sin ejes decorativos | magnitud, nunca ilustración |
| `code` | fondo gris `--g3` | comandos y rutas |
| Botón | bloque de tinta, sans 600 15px, flecha `↗`; al pasar o enfocar se invierte (fondo y contorno de 1px), nunca naranja | abre algo más (p. ej. `VER ARQUITECTURA ↗`) |
| Desplegable | `<details class="dd">` nativo (sin JS), marco de 1px, rótulo en mayúsculas con `▸`/`▾` y resumen en gris; al pasar se invierte; cerrado por defecto | listas largas de registro (p. ej. barridos semánticos del panel) |
| Ventana emergente | `popover` nativo (sin JS), marco de 1px, título con línea fina debajo, botón `CERRAR ✗` | detalle que no cabe en la página; ver `research/grafo/mu_guia.html` |
| Diagrama de capas | bloques apilados con número en columna de tinta, flechas de tinta con rótulo gris entre capas, la capa de auditoría con número en naranja | arquitectura o flujo; HTML, no imagen, para que se lea en el celular |

## 5. Voz

- Cifras crudas primero, interpretación después. Sin índices compuestos inventados.
- Las fallas se dicen sin suavizar; los límites del método van en nota gris al pie (*"citar ≠ validar; el uso
  externo no se mide"*).
- Rótulos en MAYÚSCULAS, frases cortas, español claro (regla del usuario del 2026-10-03: nada de jerga sin explicar).

## 6. Cómo aplicarlo

- HTML **autocontenido**: un solo archivo con el `<style>` dentro, sin JS salvo que la pieza lo necesite, sin
  recursos externos.
- Copiar la hoja base de `.claude/skills/mu/mu-base.css` (los mismos tokens y clases del panel) al `<style>` de la
  pieza nueva y construir encima.
- Estructura mínima: `header` con `MU` gigante + línea de contexto en mayúsculas (mono) → secciones numeradas con
  título y línea fina → `footer` con fecha, fuente de los datos y límites.
- Si el pedido es otro formato (PDF, deck, lámina), se trasladan los mismos tokens: fondo blanco o negro, tinta,
  un acento naranja, logo en Impact, títulos y lectura en sans moderna, mono para datos, esquinas rectas, reglas finas.
