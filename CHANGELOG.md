# Historia de versiones

## 0.4.2 — 2026-12-08

Corrección de la verificación independiente, que rechazaba una cadena intacta, y de la promesa
«ausente no es cero» allí donde se enunciaba sin su excepción.

### Verificación independiente

- `herramientas/verificar_independiente.py` responde ahora con **dos indicadores y no con uno**:
  `integra` responde por la integridad de la cadena, y `recalculo_ahorro` por si el ahorro
  recalculado cuadra con `resumen.json`. Un solo indicador para las dos preguntas respondía en
  falso a la primera.
- **El fallo que esto corrige:** sobre una corrida sin tarifa —el servidor local registra los
  costos en cero— no hay denominador y el ahorro relativo no existe. La herramienta lo contaba
  como fallo de la cadena y devolvía `integra: false`, salida 1 y el mensaje «sin llamadas del
  brazo de referencia», que además era falso: las llamadas estaban. Quien siguiera el LEEME sobre
  la carpeta sellada que el repositorio publica en cada corrida concluía que la evidencia estaba
  rota. No lo estaba. Ese caso devuelve ahora `NO_APLICA`, que es un dato y no un fallo.
- Un `resumen.json` que no declara `ahorro_relativo` se informa como discrepancia. Antes era un
  `KeyError` y la herramienta se caía en vez de informar.
- **La comprobación no se ablanda:** un ahorro que no cuadra sigue dando salida 1, y ahora también
  la da un resumen que no declara la cifra.
- Los límites del informe declaran que una cadena íntegra **no acredita la cifra de ahorro** cuando
  el recálculo no se pudo cotejar.

### Integración continua

- El trabajo del piloto local verifica la carpeta sellada **con las dos herramientas**: la del
  paquete y la que el LEEME ofrece a un tercero, sin dependencias. Hasta aquí solo se corría la
  primera, de modo que un defecto de la segunda pasaba la comprobación en verde.

### Documentación pública

- La promesa «un dato que el proveedor no informa queda AUSENTE y la corrida se detiene» nombra su
  **excepción documentada** en los once sitios donde se enuncia como garantía: cuatro en el LEEME
  —incluida su frase de apertura—, tres en su edición en inglés, el resumen del archivo de
  citación, el docstring de `modec_ce/proveedores.py`, el de `modec_ce/piloto.py` y el texto que
  `modec_ce/informe.py` escribe en la página pública. La excepción ya estaba declarada en
  `SECURITY.md`, en la regla 2 de `CONTRIBUTING.md` y en el diseño del piloto del LEEME; faltaba
  justamente donde se afirma la garantía.
- **La excepción se declara ahora con exactitud, y era más amplia de lo escrito.** Decía «si la
  respuesta no trae `cache_write_tokens`, se toma como 0». MEDIDO sobre `_norm_openai`: también se
  toma como 0 cuando el campo **viene malformado** —nulo, negativo, texto o booleano—, porque
  `_entero` devuelve `None` en esos casos y el `or 0` lo convierte en cero. Queda dicho en
  `SECURITY.md`, en la regla 2 de `CONTRIBUTING.md` y en el docstring del módulo. **No se cambió el
  código:** endurecerlo sería cambiar la conducta del centinela, y eso no es corregir un dato falso.
- Tres sitios se dejaron como estaban, a propósito: la definición del patrón P2 en el LEEME
  —describe el patrón, no la conducta del programa—, el docstring de `modec_ce/evidencia.py`
  —exacto para lo que ese módulo hace— y la plantilla de propuesta, que remite a `CONTRIBUTING.md`
  en vez de afirmar la garantía.
- El LEEME explica los dos indicadores del verificador y el caso `NO_APLICA`.

### Metadatos de versión

- La constante `__version__`, el campo `version` del archivo de citación y su fecha quedan en 0.4.2.
- El identificador de archivo propio de esta versión se emite al archivarla y por eso no figura en
  su propio árbol. El de concepto, declarado en el archivo de citación, no cambia.

## 0.4.1 — 2026-12-07

Actualizacion de una dependencia de la integracion continua y alineacion de los metadatos de version.

### Integracion continua

- `actions/setup-python` pasa de la version 5 a la 7. La plataforma ya forzaba la ejecucion sobre el
  motor nuevo y las ocho tareas lo advertian en cada corrida.

### Metadatos de version

- La constante `__version__`, el campo `version` del archivo de citacion y su fecha quedan en 0.4.1.
- **Limite declarado:** la etiqueta `v0.4.0` y su copia archivada conservan `0.3.0` en esos campos,
  porque la alineacion se publico en el commit `b3b322e`, posterior a esa etiqueta. La edicion
  archivada de la 0.4.0 se identifica por su commit `9fa2922`.
- El identificador de archivo propio de una version no puede figurar en su propio arbol, porque se
  emite al archivar la publicacion. El de concepto, que resuelve siempre a la version mas reciente,
  si esta declarado en el archivo de citacion.

## 0.4.0 — 2026-11-29

Corrección de un fallo del servidor local en el caso de máximo aprovechamiento del caché,
diseño y anclaje temporal del piloto de Super-Tokens, y corrección del LEEME de un sello.

### El servidor local fallaba en el acierto total del caché de prefijos

- Con el caché cubriendo la entrada completa —el caso que este proyecto mide— `modec_ce/servidor_local.py`
  lanzaba `RuntimeError` en lugar de responder. El camino documentado en el Inicio rápido,
  `python -B -m modec_ce piloto-local`, ejercita ese fichero.
- Corregido, con prueba de regresión propia en `tests/test_acierto_total_cache.py`: 5 casos que cubren
  el acierto total, el acierto parcial, la ausencia de acierto y los límites del tope de tokens.
- Las pruebas anteriores no cubrían el caso: pasaban las 75 de la edición publicada.

### Diseño del piloto de Super-Tokens, escrito antes de ejecutarlo

- `docs/diseno-piloto-supertokens.md`: diseño factorial 2x2 declarado antes de la corrida, con
  hipótesis, topes y criterios de parada escritos de antemano.
- Ancla temporal RFC 3161 del documento de diseño en `sello/`, obtenida de FreeTSA, de modo que la
  fecha del diseño es verificable por un tercero.
- Simulación C.1 añadida a `modec_ce/simulacion.py`, con sus pruebas.

### El LEEME de un sello describía una bitácora ajena

- El LEEME del sello del documento de diseño describía los ficheros de otra corrida. Corregido.
- Retiradas las rutas absolutas de Windows de los ficheros de texto bajo `sello/`, con prueba que lo
  vigila.

### Corrección de metadatos posterior a la etiqueta

- La constante `__version__`, el campo `version` del archivo de citación, su fecha y el DOI de la
  versión quedaron alineados a 0.4.0 en un commit posterior sobre `main`. **Límite declarado:** el
  árbol de la etiqueta `v0.4.0` y la copia archivada en Zenodo conservan `0.3.0` en esos campos.

## 0.3.0 — 2026-11-23

Primer piloto real contra un segundo proveedor: replicación del efecto y corrección de un
defecto del verificador independiente.

### El efecto se replica en dos proveedores que cachean de forma distinta

- Piloto contra Anthropic `claude-haiku-5-5`, publicado en
  `evidencia/piloto_anthropic_20261122_220948_bb1b11/`. Misma carga sintética y mismo diseño
  que el de DeepSeek: 3 corridas de 16 llamadas, orden de brazos alternado, todas HTTP 200 y
  todos los campos de uso PRESENTE.

  | Acierto de caché | `ingenua_rol` | `modec` | Ahorro |
  |---|---|---|---|
  | DeepSeek `deepseek-flash` | 39,0 % | 82,5 % | 65,3 % |
  | Anthropic `claude-haiku-5-5` | 38,9 % | 84,0 % | 60,1 % |

- DeepSeek cachea el prefijo por su cuenta; Anthropic solo cachea lo que el cliente marca con
  `cache_control`. Que las tasas coincidan dentro de punto y medio con mecanismos que no se
  parecen sitúa el efecto en la estructura del prompt y no en el mecanismo de un proveedor
  concreto. El ahorro difiere (65,3 % frente a 60,1 %) porque Anthropic cobra la escritura en
  caché a 1,25 veces el precio de entrada y DeepSeek no.
- Alcance: dos proveedores, una sola carga sintética. **Replicado entre proveedores no es
  replicado entre cargas.**
- Tres corridas con ahorros de 0,6010, 0,6011 y 0,6010: dispersión de 0,0001.

### La bitácora de Anthropic es la primera reproducible de principio a fin

- Se ejecutó con el árbol limpio y sobre un commit publicado (`62b8c05`), de modo que el sello
  declara `arbol_limpio: true` y un `commit` que cualquiera puede obtener. Una ejecución
  anterior del mismo piloto, media hora antes, salió con el árbol sucio y dos commits de
  retraso; se descartó y no se publica por no ser reproducible: el código que la produjo no es
  recuperable.
- Ancla temporal RFC 3161 de FreeTSA sobre su digest final, en
  `sello/piloto_anthropic_20261122_220948_bb1b11/`. Instante acreditado: 23 de noviembre de
  2026, 03:22:02 GMT. `Verification: OK`, estado `Granted`, y el valor sellado es el digest
  final exacto de esa cadena. Verificada en dos equipos con sistemas operativos y versiones de
  OpenSSL distintas.

### El verificador independiente solo sabía leer tarifas de DeepSeek

- Leía el costo por nombre fijo, `costos_usd["peak"]`. La bitácora de Anthropic, que llama
  `standard` a la suya, quedaba **rechazada entera**: 48 registros marcados como «sin costo
  utilizable» e `integra: false` sobre una cadena cuyos digest estaban intactos.
- Esa herramienta es la que el repositorio le ofrece a un tercero para comprobar la evidencia
  sin instalar nada, de modo que el fallo consistía en declarar rota una bitácora válida.
- Ninguna prueba lo habría encontrado: todas las bitácoras existentes eran de DeepSeek.
- La regla que sustituye al nombre fijo es la del preflight: de las tarifas presentes en cada
  registro se toma siempre la más cara, porque la barata inflaría el ahorro publicado. En
  empate se toma la primera alfabéticamente, para que el resultado no dependa
  del orden del diccionario. La salida declara en `tarifa_usada` y en `limites` cuál se usó.
- Sin cambio para DeepSeek: sigue eligiendo `peak`, con los mismos ahorros recalculados.
- Cuatro pruebas nuevas, una de ellas sobre todas las bitácoras publicadas del repositorio.

### La latencia por totales está dominada por la llamada más lenta

Dos corridas del mismo piloto, con media hora de diferencia:

| Corrida | «Reducción de latencia» sobre totales | Medianas de las 16 llamadas |
|---|---|---|
| Anthropic 21:13, corrida 1 | **+83,1 %** a favor de `modec` | 1 754 ms frente a 1 609 ms |
| Anthropic 22:09, corrida 2 | **−99,2 %** en contra de `modec` | 1 584 ms frente a 1 629 ms |

- En la primera, una llamada del brazo base se colgó unos 63 segundos; en la segunda, una del
  brazo `modec`. Las medianas se mantuvieron entre 1 555 y 1 754 ms en los dos brazos de las
  seis corridas: de −2,8 % a +5,2 %.
- Ambos README publican las dos cifras extremas junto con las medianas, no la conclusión sola.

### Documentación

- Ambos README traen la tabla de replicación entre proveedores, el detalle de cada piloto, la
  tabla de qué garantiza cada una de las tres bitácoras (ancla, fecha y commit sellados, árbol
  limpio) y las dos anclas con su instante acreditado.
- `README.en.md` deja de decir «un solo proveedor»; ahora el pendiente declarado es OpenAI.

### Pruebas

- La tabla de replicación va entre marcadores `<!-- TABLA-REPLICACION -->` en ambos README y una
  prueba la compara **celda por celda** con los `resumen.json` de las bitácoras.
  Una versión anterior comparaba con `assertIn` sobre el documento entero y no detectaba una
  celda alterada, porque la misma cifra aparece en dos tablas; se comprobó alterando una celda y
  viendo que la prueba no fallaba. La versión que quedó compara el bloque delimitado y falla
  nombrando el documento y la bitácora.
- Otra prueba exige que, si un README cita el valor extremo favorable de latencia (+83,1 %),
  cite también el desfavorable (−99,2 %), y que la discusión de latencia nombre la mediana.
- Suite de 66 a 69 pruebas.

## 0.2.0 — etiquetada el 2026-11-22, sin Release publicada ni DOI

Cierra tres huecos de la 0.1.0 señalados en una auditoría del repositorio público.

- **Procedencia dentro del sello.** Cada corrida asienta `fecha_utc`, `version_modec_ce`,
  `commit` y `arbol_limpio` en el registro PLAN, un `instante_utc` por llamada y la fecha de
  cierre en el resumen (`modec_ce/procedencia.py`). Antes el sello ataba contenido y orden,
  pero no el momento ni la versión del código: la única fecha estaba en el nombre de la
  carpeta, fuera de la cadena. Si no hay repositorio git, `commit` queda en `null` y se
  declara AUSENTE, sin rellenarlo (P2).
- **Modo estricto de autenticidad.** Al verificar con clave, se exige que todo registro traiga
  el `key_id` esperado y un HMAC válido. Antes la firma solo se comprobaba en los registros
  que la traían: como `key_id` va dentro del cuerpo digestado, quien reescribiera la cadena
  podía quitar `key_id` y `hmac` de todos los registros, recalcular los digest y pasar la
  verificación limpia. Aplica a `modec_ce.nucleo.CadenaMinima` y a
  `herramientas/verificar_independiente.py`, que ahora acepta `--hmac-hex` y `--key-id`.
- **El verificador independiente reporta en vez de romperse.** Una LLAMADA malformada se
  informa como fallo; antes propagaba una excepción, y un tercero veía una traza en lugar de
  un informe.
- `verificar_independiente.py` declara en su salida la fecha, versión y commit del sello, y
  añade un límite explícito cuando la bitácora no los trae (es el caso de la bitácora 0.1.0
  publicada).
- `cargar_tarifa` acepta tarifas sin `cache_write`: antes lanzaba KeyError en vez de cobrar la
  escritura al precio de fallo, que es lo que `Tarifa.costo` ya sabía hacer.
- Límite declarado que esto NO resuelve: la fecha la pone el equipo que ejecuta. Convertirla en
  fecha verificable por un tercero requiere un ancla externa (sello de tiempo RFC 3161 sobre el
  digest del último registro).

### El informe publicado ya no se contradice con el repositorio

- `modec_ce informe` toma también las bitácoras versionadas en `evidencia/`, no solo las locales
  de `resultados/`. La página de GitHub Pages decía «Sin pilotos ejecutados» aunque el repositorio
  trae una bitácora verificable; ahora cita cada piloto con la ruta de su evidencia y la orden
  exacta para comprobarlo. Cuando no hay ninguna bitácora a la vista lo dice sin afirmar que no se
  ejecutaron pilotos, y enlaza a `evidencia/`.
- Cabecera del informe con autor, versión, licencia y enlaces al código, a las bitácoras y a los
  límites declarados: antes la página no permitía saber de quién era ni bajo qué licencia.

### Citación, lint y tipado

- `CITATION.cff`, con una prueba que falla si su versión se desfasa de `modec_ce.__version__` y
  otra que impide que se filtre un correo personal (el contacto va por el reporte privado de
  GitHub). Sin DOI hasta que exista el archivo en Zenodo; sin `date-released` hasta publicar 0.2.0.
- Trabajo `calidad` en el CI con ruff y mypy fijados a versión. Se eligieron reglas que encuentran
  defectos (`E`, `F`, `B`) y no las que reformatean; `line-length` recoge el ancho ya usado.
- Al habilitarlos salieron cuatro cosas de fondo, arregladas sin silenciar la regla:
  `uso_evaluable` no comprobaba `usage is None` antes de indexarlo; `nucleo.PESD` quedaba tipado
  como `None`, lo que hacía inalcanzable todo el camino con núcleo propietario disponible;
  `medir_compresion` importaba sobre el propio nombre `original`, de modo que el camino de réplica
  integrada parecía inalcanzable; y en `servidor_local` el `zip` de comparación de prefijos ahora
  declara `strict=False` (se detiene en el más corto, a propósito) mientras el de `simulacion`
  declara `strict=True`, para que falle antes que publicar una fila atribuida a otra petición.

Suite de 38 a 50 pruebas.

### Documentación puesta al día con el ancla

- `docs/caso-de-uso.md` enseñaba una salida del verificador con «SIN ANCLA EXTERNA» cuando esa
  bitácora ya tenía ancla: el documento mostraba algo que el programa no produce. Corregido, y con
  una prueba que compara el bloque de ejemplo, campo por campo, con lo que la herramienta imprime.
- `README.en.md` no mencionaba el ancla. Ahora la describe, da el comando de verificación y declara
  la diferencia entre las dos bitácoras, igual que el español.

### Ancla temporal RFC 3161 sobre la bitácora del 2026-11-22

- Publicada en `sello/piloto_deepseek_20261122_135846_5c1d7c/`: solicitud, respuesta firmada por
  FreeTSA, los dos certificados de la autoridad y el registro completo de la operación. Instante
  acreditado: 22 de noviembre de 2026, 22:17:24 GMT. Verificada en un equipo distinto del que la
  produjo y con otra versión de OpenSSL: `Verification: OK`, estado `Granted`, y el valor sellado
  es el digest final de esa cadena, exacto.
- Con ella, reescribir la bitácora entera deja de ser indetectable, que era el límite más grande
  que quedaba declarado.
- `verificar_independiente.py` detecta el ancla y distingue tres casos: ausente, presente y
  correspondiente a esa cadena, o presente y de otra cadena. La comprobación no necesita
  dependencias: el digest final en bruto tiene que estar dentro de la solicitud y de la respuesta.
  Lo que NO comprueba es la firma de la autoridad —exige ASN.1— y lo declara en su salida en vez
  de darlo por hecho. Tres pruebas lo cubren, incluida la de colocar el ancla de otra cadena.
- Los certificados de la autoridad se publican junto al sello: si FreeTSA dejara de estar
  disponible, harían falta para verificar.

### La ficha de latencia resumía con un solo extremo

- El informe titulaba la latencia con «reducción mínima por corrida», es decir, con el peor dato de
  las tres. Un extremo no es la medición, y además contradecía al README, que ya declara que no
  hay efecto medible.
- Ahora muestra el rango completo y cuántas corridas salieron mejor (`-7,7 % a 3,1 % · dispersión,
  no efecto · mejor en 2 de 3 corridas`). Dos pruebas lo sostienen: una comprueba `_rango_latencia`
  y otra que la página no vuelva a titular con un solo extremo.

### Caso de uso: cómo se ve una entrega hecha con esto

- `docs/caso-de-uso.md`: un ejemplo trabajado de una entrega a un cliente, construido con la
  bitácora real del piloto del 2026-11-22. Contrasta una afirmación de ahorro no auditable con la
  misma cifra respaldada por evidencia sellada, enumera qué comprueba el cliente en dos minutos y
  qué sigue sin estar probado, y explica por qué debe exigir que se mida su propia carga.
- Dos pruebas lo sostienen: una comprueba que cada cifra del documento sale de `resumen.json` de la
  bitácora publicada, y otra que el documento declara que el escenario es ilustrativo.
- Enlazado desde ambos README.

### Posicionamiento: qué resuelve esto que la documentación del proveedor no resuelve

El repositorio exponía qué mide, pero no contra qué protege.

- **Modelo de amenaza declarado** en SECURITY.md, con una tabla de qué manipulación detecta la
  cadena y cuál no. Incluye la fila negativa: elegir una carga o una tarifa favorables no lo
  detecta nada.
- **Para quién es**, en ambos README: quien debe sostener una cifra de costo ante otro —consultoría,
  compras, auditoría, publicación—, no quien solo quiere una factura menor. La técnica de disposición
  es práctica recomendada por los proveedores y no se propone como novedad; lo que se propone es que
  la medición quede sellada y la pueda comprobar un tercero.
- **`sensibilidad_salida()`** y tabla en los dos README: con el acierto de caché MEDIDO en el piloto
  y sin cambiar nada más, alargar la salida lleva el ahorro del 65 % al 12 %. La disposición abarata
  la entrada y no toca la salida. Una prueba comprueba que la tabla coincide con el código.
  Esa dependencia es el argumento, no una concesión: si el ahorro depende tanto de la forma de la
  carga, un porcentaje ajeno no sirve para decidir y hay que medir el propio.
- **Procedencia de los patrones**: se declara que el sellado encadenado (P1) y el centinela de
  presencia (P2) provienen del marco de patrones estructurales PESD del autor, señalando el archivo
  que implementa cada uno. Se mencionan porque son inspeccionables y están cubiertos por pruebas en
  este mismo repositorio, no como referencia a un componente que no se pueda examinar.
- Metadatos de descubrimiento: resumen y palabras clave de CITATION.cff reescritos hacia
  verificabilidad y auditoría; `description`, `author` y etiquetas Open Graph en el informe HTML, y
  un párrafo de tesis en su cabecera.

### Segundo piloto real con DeepSeek, ya con procedencia sellada

- Publicada `evidencia/piloto_deepseek_20261122_135846_5c1d7c/`, con el nombre de carpeta que
  produjo el programa, sin renombrar. 48 llamadas, todas HTTP 200, todos los campos de uso
  PRESENTE, cadena íntegra, ahorro 65,28 % / 65,39 % / 65,31 %.
- Es la primera bitácora que declara dentro del sello `fecha_utc` (2026-11-22T18:58:46Z),
  `version_modec_ce` 0.2.0, `commit` 32ad580 y `arbol_limpio`. Verificada en un equipo distinto
  del que la produjo: el verificador ya no añade los límites SIN FECHA ni SIN COMMIT, que sí
  sigue añadiendo sobre la bitácora del 2026-11-21.
- Reproducibilidad: con otro código y otros valores aleatorios, el acierto de caché (39,0 % y
  82,5 %) y el costo del brazo base (USD 0,0347) coinciden con los del 2026-11-21.
- **Corregida la afirmación sobre latencia.** El README decía «sin mejora: MODEC-CE tardó un 3 %
  más». Con las 6 corridas de los dos pilotos, MODEC-CE fue más rápido en 3 y más lento en 3
  (de −7,7 % a +3,1 %), así que lo que sostienen los datos es que **no hay efecto medible en
  latencia en ningún sentido**, no que la empeore. El beneficio sigue siendo de costo.
- Corregida la línea de cabecera del README, que describía la demo como «no incluye el piloto
  real» cuando desde este mismo ciclo sí lo incluye.

## 0.1.0 — 2026-11-21

Primera versión publicable.

- Cuatro variantes: tres disposiciones (`ingenua_volatil`, `ingenua_rol`, `modec`), con la misma huella de contenido entre ellas, y `modec_compresion` (`modec` con el historial en Super-Tokens).
- Modelo de caché de prefijos limitado a las reglas R1–R3 que publica DeepSeek.
- Costo en `Decimal` con tarifas declaradas (`datos/precios.json`, leídas el 2026-11-20).
- Adaptadores para DeepSeek, Anthropic, OpenAI, OpenRouter y un servidor local (transformador en CPU con caché KV real).
- Piloto A/B con 3 corridas, nonce por corrida, orden de los brazos alternado, topes y fallo cerrado.
- Evidencia sellada: núcleo PESD 2.0.0 si está disponible; si no, una cadena mínima integrada. Cada resultado declara qué motor la selló.
- Métrica C.1: instrumento original de MODEC si está disponible; si no, una réplica integrada, cuya equivalencia con el original se comprueba con una prueba que solo se ejecuta si el paquete MODEC original está instalado.
- Piloto real con DeepSeek (la segunda de dos ejecuciones ese día; la primera no se publica): 48 llamadas, 65,3 % de ahorro de costo (sin mejora de latencia) y la bitácora sellada con la cadena mínima publicada en `evidencia/`.
- Las redirecciones HTTP ya no se siguen, para no reenviar la cabecera de autorización a otro destino.
- El piloto se detiene, sin hacer llamadas, si el contenido no es idéntico entre brazos.
- Documentación: la simulación se declara estimación (no cota), se explican los términos y se corrigen las cifras de corpus.
- `herramientas/verificar_independiente.py`: verifica una bitácora publicada sin el núcleo PESD.

## Identificadores de archivo por version

El identificador de concepto `10.5281/zenodo.24458219` representa todas las versiones y resuelve
siempre a la mas reciente: es el declarado en `CITATION.cff` y el recomendado para citar el
software. Los de cada version concreta:

| Version | Identificador | Fecha de archivo |
|---|---|---|
| 0.4.1 | `10.5281/zenodo.24919126` | 2026-12-07 |
| 0.4.0 | `10.5281/zenodo.24659834` | 2026-11-29 |
| 0.3.0 | `10.5281/zenodo.24458220` | 2026-11-23 |

Las versiones 0.1.0 y 0.2.0 no tienen identificador de archivo: la 0.2.0 se etiqueto sin publicar.
