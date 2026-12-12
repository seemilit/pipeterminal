# Hosts

[Primeros pasos](README.md) · [Flujos de trabajo](workflows.md) · [Referencia de nodos](nodes.md) · [Ajustes](settings.md) · [Solución de problemas](troubleshooting.md)

## Conceptos de hosts

#### Guardar una conexión

Pulsa ＋ en Hosts. Crea una entrada por cuenta y añade varias ubicaciones si usas la misma cuenta.

![Guardar una conexión](images/pipeterminal-host-connection.svg)

#### Reutilizar un host

Haz doble clic para abrir una terminal. Selecciona el mismo host en comandos remotos, subidas o comprobaciones. Verifica cada destino antes de ejecutar.

![Reutilizar un host](images/host-use.svg)

## Configuración de conexión

### Añadir un host

Indica IP o nombre, puerto SSH y usuario. Confirma la huella inicial con el administrador. Si solo funciona la terminal, revisa el acceso SFTP.

![Añadir un host](images/host-form.svg)

### Contraseña o clave privada

Elige contraseña o clave privada local. Si procede, introduce la frase de paso. Al cambiar de equipo vuelve a elegir la clave. No la pegues en registros.

![Contraseña o clave privada](images/identity.svg)

### Ruta predeterminada y conexión directa

Añade una ubicación por directorio. Marca la habitual como predeterminada. Usa la conexión directa de otra fila para abrirla sin cambiar el valor predeterminado.

![Ruta predeterminada y conexión directa](images/places.svg)

### Ejecutar al conectar

Activa el comando en la fila correcta. Comprueba la carpeta con pwd y luego sigue el registro. Si no hay salida, quizá esté esperando nuevas líneas.

`/opt/demo/logs` → `tail -n 20 -f app.log`

![Ejecutar al conectar](images/auto-cmd.svg)

### Guardar y restaurar

Revisa la versión guardada antes de restaurar. Tras cambiar el nombre, comprueba las referencias de los nodos y vuelve a conectar.

![Guardar y restaurar](images/host-save.svg)

## Uso de la terminal

### Cambiar de sesión

Cada conexión tiene un número. Comprueba el árbol y la pestaña antes de enviar comandos. Tras reconectar verifica el directorio.

![Cambiar de sesión](images/tabs.svg)

#### Copiar o interrumpir

Con texto seleccionado, Ctrl+C copia y deselecciona. Suelta y pulsa de nuevo para detener tail incluso al leer líneas anteriores. Ctrl+Shift+C conserva la selección. Usa Interrumpir para parar directamente.

![Copiar o interrumpir](images/interrupt.svg)

### Buscar y consultar registros

Pulsa Ctrl+F y escribe un identificador. Enter avanza, Mayús+Enter retrocede, Aa distingue mayúsculas y Esc cierra. Abre Registros para consultar la sesión.

![Buscar y consultar registros](images/find.svg)

#### Distinguir las horas

La primera hora indica la recepción. La segunda puede venir de la aplicación. Oculta la primera para comparar eventos. Una marca permite consultar la salida posterior mientras siga en la sesión.

![Distinguir las horas](images/two-times.svg)

### Abrir rutas de la terminal

Despliega los archivos junto al campo de comandos. Pulsa Ctrl y haz clic en la ruta subrayada. Una carpeta se abre y un archivo queda seleccionado en su carpeta. Arrastra el separador para ajustar el tamaño.

![Abrir rutas de la terminal](images/jump.svg)

### Paginar directorios grandes

Activa la protección para la ruta exacta. Ejecuta ls o ll sin argumentos. Filtra por nombre, tipo o fecha. Añade cada subdirectorio por separado.

![Paginar directorios grandes](images/guard.svg)

## Estado del servidor

### Uso de recursos

Abre el estado y revisa hora, CPU, memoria, intercambio y disco. Compara el mismo punto de montaje al consultar los detalles.

`df -h`

![Uso de recursos](images/monitor.svg)

### Identificar un proceso

Pasa el puntero por el proceso para ver PID y comando. Para Java comprueba la ruta del JAR y el puerto antes de actuar.

![Identificar un proceso](images/process.svg)

## Archivos remotos

### Menús contextuales

Haz clic derecho en el espacio vacío para subir archivos. Sobre un archivo puedes cambiar nombre, permisos o descargar. Comprueba la ruta antes de borrar.

![Menús contextuales](images/context.svg)

### Editar texto remoto

Abre el editor. Si cambió el archivo remoto, guarda una copia local y compárala con la última versión antes de sobrescribir.

![Editar texto remoto](images/editor.svg)

### Ejecutar un script

Elige la acción del script e indica los argumentos. Si la terminal está ocupada, revisa el campo de entrada antes de repetir el envío.

![Ejecutar un script](images/script-menu.svg)

### Consultar un registro remoto

Haz clic derecho en un registro sin comprimir para ver las últimas líneas, seguir la salida o buscar texto literal. Filtra por identificador.

![Consultar un registro remoto](images/tail.svg)

## Transferencia de archivos

### Subir y descargar

Abre Transferencia de archivos. A la izquierda está el equipo local y a la derecha el remoto. Abre el destino y selecciona los archivos y la dirección en el otro panel.

![Subir y descargar](images/sftp.svg)

#### Navegar por carpetas

Atrás sigue el historial. Subir abre la carpeta superior. Pulsa un segmento de ruta para saltar. Cambia la posición del panel junto al selector de vista.

![Navegar por carpetas](images/paths.svg)

### Arrastrar, copiar y pegar

Suelta en una carpeta o espacio vacío. En la aplicación copia en remoto y pega en la lista local. Para el Explorador elige copiar al portapapeles de Windows. Copiar ruta solo copia texto.

![Arrastrar, copiar y pegar](images/clipboard.svg)

### Progreso, cancelación y reanudación

En la lista revisa el progreso, cancela o abre el destino. Para reanudar conserva origen, destino y temporales. Los cambios pueden obligar a reiniciar.

![Progreso, cancelación y reanudación](images/resume.svg)

#### Descargar un registro activo

La descarga cubre el tamaño inicial. Para líneas nuevas repite la descarga o sigue el registro. Si rota, revisa el nombre y el tamaño.

![Descargar un registro activo](images/growing.svg)

[Comprobar el estado](nodes.md#comprobar-el-estado)
