# Flujos de trabajo

[Primeros pasos](README.md) · [Referencia de nodos](nodes.md) · [Hosts](hosts.md) · [Ajustes](settings.md) · [Solución de problemas](troubleshooting.md)

## Conceptos de los flujos

#### Cómo leer el lienzo

Sigue las flechas desde Inicio. Cada tarjeta representa un paso. Selecciónala para editar sus parámetros o pulsa un espacio vacío para revisar el flujo completo.

![Cómo leer el lienzo](images/pipeterminal-workflow-editor.svg)

## Edición

### Crear y guardar

#### Guardado automático

Pulsa ＋ o suelta un módulo en el lienzo vacío. Dale un nombre. Se guarda tras un segundo sin editar o al cambiar de elemento. Comprueba el estado antes de cerrar.

Antes de ejecutar una copia, revisa cada host, ruta, rama y script.

![Guardado automático](images/create.svg)

### Añadir pasos

#### Arrastrar o usar el menú

Busca el módulo y arrástralo al lienzo o usa Añadir paso. Pasa el cursor sobre un nodo y pulsa una flecha lateral para añadir un paso conectado.

![Arrastrar o usar el menú](images/pipeterminal-add-step.svg)

#### Insertar entre pasos

Pulsa ＋ en la línea entre subida y reinicio para insertar una comprobación. Ctrl+C sobre un nodo crea una copia inmediata. Revisa sus conexiones.

![Insertar entre pasos](images/insert.svg)

### Conexiones y diseño

#### Moverse por el lienzo

Arrastra entre puertos circulares. Esc cancela y Supr elimina la línea seleccionada. Arrastra el fondo para desplazarte y usa Ctrl + rueda para el zoom. La organización automática conserva las conexiones.

![Moverse por el lienzo](images/canvas.svg)

#### Ramas y unión

Conecta la compilación con las subidas A y B y ambas con la comprobación para que espere a las dos. Evita escrituras simultáneas en la misma carpeta. Para reintentar usa una comprobación de estado.

![Ramas y unión](images/join.svg)

### Parámetros del nodo

#### Tres nombres distintos

El nombre opcional identifica la tarjeta. El nombre del artefacto vincula compilación y subida. El archivo tiene su propio nombre en disco. Verifica el directorio con `pwd` antes de probar el script remoto.

![Tres nombres distintos](images/names.svg)

## [Referencia de nodos](nodes.md)

## Ejecuciones e historial

### Ejecutar un flujo

#### Validar y ejecutar

Pulsa Ejecutar. Corrige en el editor los campos señalados. La pestaña de ejecución muestra el progreso y los parámetros de solo lectura. Al cambiar de pestaña, el flujo sigue activo. Verifica el número antes de detenerlo.

![Validar y ejecutar](images/pipeterminal-workflow-run.svg)

### Ejecución parcial

#### Elegir el alcance

Usa el menú contextual para ejecutar solo un paso o empezar ahí y continuar. Con Ctrl+clic puedes elegir varios pasos. Si omites la compilación, los JAR existentes no se actualizan.

![Elegir el alcance](images/scope.svg)

### Salida e historial

#### Localizar un fallo

Selecciona un nodo para filtrar la salida. Pulsa el fondo para ver todos los pasos. Consulta ejecuciones anteriores en el historial. Tras detener una ejecución, revisa las subidas y los procesos antes de reintentar.

![Localizar un fallo](images/output.svg)

### Historial de versiones

#### Restaurar la configuración

Deshaz el último cambio o compara fechas y contenido en el historial de versiones para recuperar una configuración. Restaurar la configuración no revierte un envío a Git ni los archivos remotos.

![Restaurar la configuración](images/restore.svg)

### Desplegar en pruebas

#### Verificar cada paso

Compila con Maven, sube el JAR, ejecuta el script de Linux, verifica el servicio y abre una terminal si hace falta. Si sigue la versión anterior, coteja el commit, la fecha del JAR, el destino y la ruta del proceso.

![Verificar cada paso](images/release.svg)

[Empaquetar con Maven](nodes.md#empaquetar-con-maven)
