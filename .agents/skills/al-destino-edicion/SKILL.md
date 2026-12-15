---
name: al-destino-edicion
description: "Analizar una carpeta de clips de AL DESTINO y encontrar una o varias historias. Usar para videos en varios formatos, formato por decidir, dirección común, recursos o continuidad entre Clipo y CapCut."
---

# Edición de AL DESTINO · Base común v0.7 · BORRADOR

Preparar la edición de AL DESTINO con conversación natural, momentos reales y acabado profesional y elegante. Los montajes y recursos conservan su estado de revisión; esta guía no los aprueba.

## Empezar por el encargo

- **Carpeta o varios videos.** Leer [cobertura](references/cobertura.md) y [selección de historias](references/narrativa.md#varios-videos-de-una-carpeta). Explorar el material una vez y elegir historias antes de fijar duración y encuadre. Si pide editar, ejecutar las piezas que sostenga el material dentro del alcance pedido. Si pide ideas o diagnóstico, entregar los hallazgos con tiempos.
- **Proyecto existente.** Retomar la última versión identificada y probar el cambio en una copia. Conservar intención, orden, duración, voces y estilo salvo donde el encargo requiera intervenir. Para un retoque puntual ir directamente a la sección pertinente.
- **Formato.** Aplicar [horizontal](../al-destino-edicion-horizontal/SKILL.md) o [vertical](../al-destino-edicion-vertical/SKILL.md) a cada pieza. Si ya se entró por una de ellas, continuar allí tras leer esta base una vez. Inferir el formato por el encargo y el material. Si queda abierto, proponer el que mejor muestre la acción y resolver sólo las dudas que condicionen el montaje.
- **Editor.** Respetar el editor solicitado o el del proyecto existente. Para una pieza nueva que deba seguir editándose en Mac y celular, preferir CapCut con sincronización comprobada. Para el equipo con Clipo, usar sus capacidades disponibles. Consultar [Clipo](references/clipo.md) o [CapCut y Standard](references/capcut-standard.md) al aplicar el montaje. Si el editor solicitado está desconectado, avanzar con la selección y el plan accesibles y concretar el punto de reanudación.

## Contexto y fuentes

Resolver la raíz de AL_DESTINO desde el encargo o la ubicación de la fuente; una copia instalada indica su repositorio de origen. Leer `AGENTS.md`, `contexto/vision-y-preferencias.md` y `contexto/perfil.json`; consultar `contexto/decisiones.md` ante contradicciones. Las rutas entre comillas invertidas se resuelven desde esa raíz. Marca vigente en `marca/manual.md` y `marca/tokens/brand_tokens.json`.

## Referencias según la tarea

- Para armar la historia, usar [narrativa](references/narrativa.md). Consultar la [evidencia de referentes](references/referencia-video.md) al contrastar una decisión de estilo.
- Para continuidad, sonido, subtítulos y color, usar [montaje](references/montaje.md). Conservar quién habla, la causa de cada reacción y los matices de Arturo y Liz. Señalar lagunas de cobertura. Proteger datos personales y ubicaciones privadas.
- Para un acabado cuidado, después del armado narrativo [diseñar los enlaces entre escenas](references/visual.md#transiciones-entre-tomas). Insertar los recursos elegidos en el montaje solicitado, revisar su movimiento completo y escuchar los acentos sobre el diálogo. Registrar tiempos, motivo y adaptación en `timeline`, `graphics` y `audio`.
- Para gráficos, consultar [lenguaje visual](references/visual.md) e [índice de marca](../../../marca/recursos.json). Verificar estado, texto real, transparencia y compatibilidad sobre la toma. Reutilizar los renders adecuados y recurrir a HyperFrames sólo al crear o renderizar composiciones. Para lugares y cuentas aplicar [rótulos y capturas reales](references/rotulos-mapas.md).
- Para propuestas de dirección o recursos, presentar opciones concretas y su estado. Entregar fuente y exportación cuando corresponda.

## Retomar el trabajo en otro equipo

Reutilizar el episodio y sus documentos según el [flujo de producción](../../../produccion/flujo.md). Conservar un proyecto editable de referencia por pieza. Para pasar de equipo, ubicar el mismo material por ID y ruta relativa, verificar duración y encuadre y resolver las rutas privadas en `*.local.json`. Verificar que el equipo que ejecuta la tarea pueda abrir la carpeta, incluso si la instrucción llega desde el teléfono.

Usar el [plan de montaje](../../../produccion/automatizacion/plantilla-plan-montaje.json) como registro portable de las decisiones. Al cambiar de editor, recuperar de `selections` los tiempos de origen y de `timeline` el orden, velocidad y enlaces. Conservar textos, audio, gráficos y referencias al original. Comprobar el intercambio con una escena antes de dar por transferidas las capas. Si se requiere reconstrucción, trabajar en una copia y cotejarla con la versión anterior. Una muestra en MP4 sirve para comparar.

## Entregar cada pieza

- Guardar y reabrir el proyecto correcto. Verificar medios y tiempos de todas las pistas al cambiar el orden o la duración. Comprobar voz, lectura, datos, continuidad y privacidad con reproducción y escucha. Dejar el editable abierto cuando se solicite.
- Para una exportación, usar la [ubicación externa](../../../produccion/flujo.md#ubicación-de-exportaciones-finales). Contrastar [calidad con las fuentes](references/montaje.md#calidad-de-fuente-a-entrega) y [avance de imagen](references/clipo.md#comprobar-avance-de-imagen-en-la-exportación) en el archivo entregado. Si sólo se pide el proyecto, dejar la exportación final pendiente.
- Indicar por pieza qué se planificó, aplicó, revisó por muestras o reprodujo de principio a fin con audio. Registrar el alcance en `review`, las dudas con tiempo para Liz y los pendientes de reanudación. Cuando se midan, distinguir tiempo editorial, desarrollo y esperas.

## Mantener el paquete

Mantener las tres fuentes en `.agents/skills/`. En cada equipo ejecutar `python3 scripts/sincronizar-skills-edicion.py --write`, verificar con `--check` y validar con `python3 scripts/validar.py`. En Windows usar `py -3 -X utf8` en lugar de `python3`. Ejecutar también el validador de skill-creator cuando estén disponibles sus dependencias. Registrar los hallazgos de pruebas en el episodio y actualizar decisiones sólo con instrucciones expresas.
