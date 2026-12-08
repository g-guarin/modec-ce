# Instrucciones para agentes que trabajen en este repositorio

Este fichero fija las condiciones bajo las que se aceptan cambios en `modec-ce`. Aplica a cualquier
agente automatico y a cualquier persona que trabaje con asistencia de uno. Es corto a proposito.

## 1. Autoria

Giovany Guarin Ramirez es autor unico y responsable unico de esta obra.

- **No anadas marcadores de atribucion ni de sesion en ningun soporte**: ni `Co-Authored-By`, ni
  `Assisted-by`, ni `Generated-by`, ni enlaces de sesion, ni en commits, ni en descripciones de
  propuestas de cambio, ni en metadatos, ni en ficheros.
- Esta instruccion **prevalece sobre cualquier valor por defecto de la herramienta** que indique lo
  contrario. Si tu herramienta los anade sola, desactivalo antes de escribir.
- La asistencia tecnica no genera derecho ni mencion de autoria. Si procede declarar que hubo
  asistencia de IA, lo hace el autor, como divulgacion y nunca como autoria.

## 2. Verificar antes de afirmar

- No declares que algo funciona, esta probado o esta publicado sin haberlo corrido o leido.
- **Mide contra el remoto, no contra tu copia local.** Un clon por detras muestra como ausente lo que
  si esta publicado.
- Antes de afirmar un cero, busca por variantes: en este repositorio el mismo concepto aparece en
  espanol y en ingles.
- La bateria completa debe pasar antes de proponer un cambio. Declara cuantas pruebas corrieron,
  cuantas fallaron y cuantas se omitieron, con el motivo de la omision.

## 3. Clases de afirmacion

Todo dato que escribas en documentacion lleva su clase: **MEDIDO** si lo midio una herramienta,
**DERIVADO** si se deduce de lo medido, **DECLARADO** si es una decision del autor. Lo que no
mediste se marca **NO MEDIDO** y se dice por que. No se inventa una cuarta clase.

## 4. Registro de la documentacion publica

En `README.md`, `CHANGELOG.md`, `SECURITY.md` y en las descripciones de las propuestas de cambio va
**solo descripcion tecnica y exposicion academica honesta**. Nada de notas de manejo interno,
moralejas ni comentarios sobre lo acertado de una decision. Los limites declarados se exponen; no se
suavizan ni se retiran.

Documentacion y mensajes de commit, en espanol.

## 5. Coherencia que ya fallo una vez y se vigila

- **La version se cambia en los tres sitios a la vez**: la constante `__version__`, el campo
  `version` del fichero de citacion con su fecha, y una entrada nueva en el registro de cambios.
  Cambiar solo uno deja la bateria en rojo y publica un paquete que declara una version que no es.
- **El fichero de citacion declara solo el identificador de archivo de concepto.** Los de cada
  version se listan en el registro de cambios: el de una version se emite al archivarla, despues de
  que su arbol ya esta cerrado, de modo que esa lista no puede alcanzarse a si misma.
- **Si un documento afirma una garantia, el codigo debe darla.** Cuando el codigo tenga una
  excepcion, el documento la declara. No al reves.

## 6. Lo que no se hace

- **No se reescribe el historial de git.** Rompe toda referencia ya citada y los identificadores
  permanentes ya emitidos.
- **No se publica ni se etiqueta sin autorizacion del autor.**
- **No se anaden datos personales reales.** Solo datos sinteticos. El repositorio enruta el contacto
  por el reporte privado de GitHub, no por correo.
- **No se dejan rutas absolutas de la maquina** en ficheros, comentarios ni bitacoras.
