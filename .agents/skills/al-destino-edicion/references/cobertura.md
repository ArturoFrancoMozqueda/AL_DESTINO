# Cobertura del material y selección por historia · BORRADOR

Arturo pide que los archivos grandes también entren en la exploración y que el montaje mantenga cohesión narrativa. Esto exige trazabilidad de la revisión, no insertar todos los archivos ni prometer que un muestreo detecta cada momento.

## Inventario y alcance de la revisión

Si llega una ruta, comprobar acceso desde el equipo activo. Incluir las subcarpetas del encargo. Identificar originales, tomas de apoyo y audio aparte. Revisar duplicados, proxies y exports antes de contar tomas por separado. Si la ruta pertenece a otro equipo, buscar el índice local del episodio y pedir sólo la ubicación accesible que falte.

Para una exploración local permitida, desde la raíz de AL_DESTINO ejecutar `python3 scripts/explorar-clips.py "RUTA"` o `py -3 scripts/explorar-clips.py "RUTA"` en Windows. El script devuelve la ruta de un índice privado temporal y, si están disponibles FFmpeg y ffprobe, prepara fotogramas distribuidos por clip. Revisar el índice, abrir las imágenes y escuchar los fragmentos candidatos en los originales. Comprobar archivos omitidos o con errores. En modo exclusivo MCP usar sus herramientas de lectura.

Usar las rutas relativas y tamaños del índice para localizar cada fuente y cotejarla con el inventario previo. Reutilizar los IDs del episodio. Ante versiones diferentes de una toma, comprobar contenido y tiempos antes de heredar selecciones. Reservar las rutas y muestras para uso local. Registrar en el plan sólo la evidencia que realmente se revisó.

Registrar cada archivo solicitado: identificador editorial, nombre/ruta local, duración y metadata que se pudo verificar, disponibilidad y momentos requeridos por el usuario. Separar archivo ausente, importación fallida, material pendiente de explorar y descarte editorial. Un archivo rechazado por tamaño sigue pendiente; no desaparece de la selección sin explicación.

Reutilizar la cobertura del episodio cuando corresponda. Si el encargo es recortar una escena ya localizada, trabajar sobre ese tramo y sus límites; no analizar otra vez todo el viaje. Al incorporar material nuevo o buscar momentos aún no localizados, ampliar la exploración a los archivos pertinentes.

## Explorar antes de elegir

Para material pesado, preferir una representación ligera de toda su duración cuando sea posible. Conservar original y correspondencia temporal. Si el clip contiene varias escenas o conversaciones, ampliar la exploración por intervalos. Las cinco imágenes iniciales del script sólo orientan la búsqueda. Registrar como pendientes los tramos que sigan sin explorar.

Hacer una pasada orientativa distribuida por el archivo: imagen, cambios de escena, acciones/personas y audio o transcripción con tiempos de origen. Una hoja de fotogramas o ASR puede acelerar la búsqueda, pero no sustituye observar una acción ni escuchar una palabra dudosa. Examinar con más detalle los candidatos, cambios, intervalos ambiguos y momentos pedidos. No concentrarse sólo en inicio o centro.

Si las muestras no acreditan un momento pedido, ampliar la observación de los tramos posibles antes de concluir que no se grabó. La cobertura preliminar sirve para buscar; la acción elegida se comprueba en su contexto. Agrupar las tomas de una misma acción desde distintos ángulos antes de descartar comienzos o repeticiones: sus primeros segundos pueden contener el enlace deliberado. Registrar el grupo en `action_sequences` y elegir el corte con la guía de continuidad de `montaje.md`.

Si hay límites por intervalo, recorrer tramos hasta cubrir el rango pertinente, manteniendo contexto en sus bordes para no perder una frase o acción partida. En la primera pasada puede bastar una transcripción orientativa; reservar el reconocimiento más costoso para fragmentos elegidos o dudas concretas. Ausencia de texto reconocido no demuestra ausencia de conversación.

Usar únicamente capacidades comprobadas; no inventar herramientas para hojas de fotogramas, proxies o detección de escenas. Si falta una capacidad, registrar los intervalos no explorados y continuar con el método disponible dentro del alcance autorizado. Un fallo técnico no demuestra que esa parte sea prescindible.

## Registrar lo que realmente se vio

Usar `source_coverage` en el plan del episodio. Por medio, registrar intervalos, método, tiempos de muestra si aplica, hallazgos, huecos y limitaciones. Distinguir reproducción continua, muestreo visual, ASR y escucha. Una proxy disponible no prueba revisión; un intervalo completo en muestreo no equivale a haber visto todos sus fotogramas.

Antes de cerrar la selección, cada archivo debe tener un destino explicable: aporta candidatos, se exploró y no se incluyó por una razón editorial, o conserva un pendiente concreto. No afirmar revisión completa si hay huecos o sólo muestras. Si una garantía requiere más observación de la disponible, decir exactamente qué falta.

## Selección con cohesión

Definir la pregunta/promesa y los cambios que seguirá el espectador. Registrar en `story_beats` qué aporta cada bloque y con qué selecciones lo demuestra: contexto, objetivo, acción, reacción, matiz o cierre según la historia real. La secuencia debe entenderse sin depender de rótulos que expliquen material desconectado.

Verificar las peticiones concretas en los candidatos: por ejemplo, tener el pan en la mano no acredita un bocado, ni una vitrina sustituye a la pareja probándolo. Conservar quién hace/dice qué, a qué producto se refiere, y la relación entre acción y reacción. Detectar saltos temporales, repeticiones y opiniones atribuidas a otra persona antes de añadir gráficos.

Preparar primero el montaje de la historia. Ajustar duración por lo que cada bloque aporta, con pausas naturales y sin cuota por archivo, tamaño o persona. Después de explorar el material, preparar las copias de calidad necesarias para las selecciones usadas, conservando sus tiempos de origen y márgenes de entrada/salida cuando permitan refinarlas. Registrar por separado el intervalo convertido y el corte elegido dentro de él. El método de acceso no elige la historia.
