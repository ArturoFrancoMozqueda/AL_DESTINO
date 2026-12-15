# Revisión de proyectos en CapCut · BORRADOR

Para un proyecto nuevo, crear un borrador por pieza, comprobar la importación de los originales y montar la historia seleccionada. Para proyectos existentes, partir de la copia del montaje. Cuando el encargo pida Standard o excluir elementos Pro, comprobar la compatibilidad con el plan.

## Continuar entre Mac y celular

Si se quiere editar en ambos dispositivos, comprobar la cuenta, el espacio disponible y la versión del proyecto antes de cambiar de equipo. Para sincronizar archivos privados usar sólo el espacio y la transferencia autorizados. Esperar a que termine la sincronización y abrir la misma revisión en destino. Probar una escena con fuente, subtítulos, efecto y audio editables antes de seguir. Registrar cualquier sustitución necesaria. Si sólo se está dirigiendo Codex a distancia, los medios pueden seguir en el equipo conectado.

Fuentes consultadas el 14 de diciembre de 2026. [Vincular cuentas](https://www.capcut.com/help/link-capcut-mobile-and-pc-account) y [trasladar proyectos entre dispositivos](https://www.capcut.com/resource/sync-video-projects-from-phone-to-desktop-handoff-guide).

## Diagnóstico opcional en computadora

Si el encargo permite herramientas locales y está disponible `capcut-cli`, usar `capcut diagnose "RUTA_DEL_BORRADOR"` en la copia de escritorio para identificar el documento activo y posibles divergencias. En proyectos con varias líneas de tiempo, consultar `--active-timeline` si la versión lo admite. Para un borrador legible, contrastar `capcut lint "RUTA_DEL_BORRADOR"` con el montaje abierto. Si el formato es incompatible o ilegible, seguir desde el editor. La comprobación de recursos Pro se realiza en CapCut.

Referencia independiente consultada el 14 de diciembre de 2026. [capcut-cli](https://github.com/renezander030/capcut-cli) y [compatibilidad por versión](https://github.com/renezander030/capcut-cli/blob/master/docs/version-support.md).

## Revisar el proyecto y proteger el montaje

- Localizar el borrador y consultar las capacidades actuales del MCP de CapCut. Para retocar uno existente, duplicarlo con un nombre identificable y trabajar sobre esa copia. Si el MCP devuelve un borrador binario, cifrado o ilegible, usar CapCut Desktop si la interfaz está disponible y autorizada. Mantener las comprobaciones pendientes si falta acceso al editor.
- Confirmar medios vinculados, duración, formato y capas que llevan imagen, diálogos, música, SFX y subtítulos. Reconectar el archivo original cuando esté disponible y comprobar que sea el mismo medio antes de seguir. Ordenar pistas por función si el editor lo permite y retirar capas vacías o duplicados comprobados de la copia. Conservar solapamientos intencionales y respaldos editables que se usen en la revisión.
- Antes de sustituir recursos, tomar una referencia de los cortes, la voz y los subtítulos existentes. Si el encargo pide Standard, revisar el panel de exportación de la copia al inicio y anotar los recursos o funciones Pro que aparezcan, con su pista y tramo cuando sea posible.

## Probar sustituciones en un fragmento

Elegir un tramo que incluya voz, subtítulo y un cambio de escena o gráfico. Si una sola muestra no los reúne, revisar los tramos afectados por separado. Comparar el antes y el después a velocidad normal y ajustar la muestra antes de extender el cambio.

- **Recursos Pro.** Sustituir cada recurso por una opción que cumpla la misma función visual o sonora sin requerir Pro. Confirmarlo en el editor antes de usarla en otros tramos. Probar cortes en movimiento, disoluciones, opacidad y fotogramas clave según las opciones disponibles. Cuando se cambie una rampa de velocidad, comprobar la acción, los puntos de montaje y la sincronía del sonido ligado a imagen antes de extender el cambio.
- **Subtítulos.** Si se reemplaza una plantilla o una capa automática, recuperar texto, orden y tiempos de la existente y mantener el texto editable cuando sea posible. Replicar fuente, peso, posición, contraste y entrada o salida con los controles disponibles. Al reagrupar, usar tiempos de palabra si existen o ajustar por escucha. Respetar cantidades como 3–4 palabras por bloque cuando se soliciten, con excepciones en pausas naturales. Después de importar o reconstruir, comprobar que se vean y coincidan con la voz, sin líneas omitidas, dobles o solapadas.
- **Voz y efectos.** Seguir la [revisión de sonido](montaje.md#sonido) para igualar voz a cámara y locución, comprobar la sincronía y revisar el efecto de compuestos sobre la mezcla. Si hace falta limpiar o nivelar fuera de CapCut, hacerlo sobre una copia con herramientas disponibles, alinear la pista tratada y guardar la original silenciada como respaldo si permite revertir la intervención.

## Comprobar guardado, mezcla y exportación

Guardar y reabrir la copia para revisar vínculos, duración, cambios y pistas activas. Si se pidió Standard, repetir la comprobación en el panel de exportación con la configuración prevista. Registrar si la aplicación confirma que se puede exportar con ese plan o si quedan elementos Pro, con nombre y tramo cuando se conozcan. Si la cuenta o la interfaz no permiten comprobarlo, dejar la compatibilidad con Standard pendiente.

Cuando sea posible, exportar y ver en movimiento la muestra editada a la configuración prevista. Aplicar las comprobaciones de [calidad de fuente a entrega](montaje.md#calidad-de-fuente-a-entrega). Escuchar la mezcla conjunta en los cambios, los SFX y el cierre, y medir picos de la salida cuando haya herramientas. Si hay exportación completa, comprobar el archivo exacto entregado.

En la entrega, indicar qué sustituciones quedaron aplicadas, qué se comprobó en el panel, qué se revisó en una muestra y si se llegó a revisar la exportación completa. Registrar pendientes por tiempo o pista. Guardar muestras y exports según el flujo del episodio.
