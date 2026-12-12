# Referencia de nodos

[Primeros pasos](README.md) · [Flujos de trabajo](workflows.md) · [Hosts](hosts.md) · [Ajustes](settings.md) · [Solución de problemas](troubleshooting.md)

## Git

### Actualizar, fusionar y enviar

Confirma los cambios en la carpeta de origen. Deja la rama en blanco para usar la actual. Selecciona la carpeta y la rama de destino. Primero se actualiza el destino con pull, luego se integra el código confirmado y se envía el resultado.

![Actualizar, fusionar y enviar](images/merge.svg)

#### Conflictos y rechazos

Elige revertir o resolver cada archivo a mano. Revisa ambas versiones y el resultado. Si se rechaza el envío, compara el commit local con el historial remoto antes de reintentar.

![Conflictos y rechazos](images/conflicts.svg)

### Actualizar, confirmar y enviar

Prepara solo los cambios deseados. Comprueba la rama, escribe el mensaje del commit y elige cómo resolver conflictos. Los cambios sin preparar quedan en local. Revisa la selección con

`git diff --cached`

![Actualizar, confirmar y enviar](images/commit.svg)

### Descargar cambios

Selecciona la carpeta que se va a compilar. Verifica la rama y su seguimiento. Si falla la actualización, revisa el primer error de Git antes de ejecutar Maven.

`git status -sb`

![Descargar cambios](images/pull.svg)

## Compilación

### Empaquetar con Maven

Elige la carpeta de destino de la fusión que contiene pom.xml. Comprueba Java y Maven en el equipo. Nombra el grupo de artefactos y fija el tiempo límite en segundos.

`mvn clean package`

![Empaquetar con Maven](images/pipeterminal-node-parameters.svg)

#### Filtrar varios módulos

Usa un grupo por compilación. Deja el filtro vacío para incluir todos los paquetes o separa patrones con punto y coma. Si no hay resultados, verifica los nombres en target.

`demo-api-*.jar;demo-worker-*.jar`

![Filtrar varios módulos](images/maven-filter.svg)

## Comandos y scripts

### Comandos de Windows

Elige la carpeta local y el intérprete. En PowerShell comprueba la fecha del paquete antes de subirlo. CMD usa otra sintaxis.

`Get-ChildItem .\target\*.jar | Select-Object Name,LastWriteTime`

![Comandos de Windows](images/win.svg)

### Comandos de Linux

Selecciona un host guardado, el directorio remoto y el intérprete. Usa Bash si el script lo requiere. Si solo funciona en la terminal, compara estos valores en ambos entornos.

`pwd; whoami; echo "$PATH"`

![Comandos de Linux](images/pipeterminal-script.svg)

#### Argumentos con espacios

Usa un elemento de la lista JSON por argumento. Conserva los espacios con comillas en el script.

`["order service.jar","test"]` → `test -r "$1"`

![Argumentos con espacios](images/args.svg)

### Activar servidor

Abre una terminal interactiva en el directorio indicado. Para seguir un registro, selecciona su carpeta y usa este comando. Comprueba aparte si el servicio está listo.

`tail -f app.log` → `Ctrl+C`

![Activar servidor](images/wake.svg)

## Subidas

### Subir JAR

Selecciona el grupo, host y carpeta remota. El filtro limita los archivos del grupo. Al ejecutar solo este paso, revisa la fecha del JAR local. Vuelve a compilar si falta o está desactualizado.

![Subir JAR](images/jar.svg)

### Subir un archivo

Selecciona archivo y directorio remoto. Decide si se crean carpetas y si se detiene o sobrescribe en caso de conflicto. Ejecuta el script en otro paso de Linux.

![Subir un archivo](images/single-file.svg)

### Subir una carpeta

La subida incluye la carpeta de origen. Elige su directorio superior como destino. Verifica la ruta final de index.html y revisa el destino tras una interrupción antes de publicar.

![Subir una carpeta](images/folder.svg)

## Control de flujo

### Esperar

Introduce los segundos. Usa esperas breves para comprobar la unión de ramas. El tiempo transcurrido no garantiza que el servicio esté listo.

![Esperar](images/wait.svg)

### Comprobar el estado

Elige el host y un comando que devuelva cero al funcionar. Prueba un límite de 120 s, intervalos de 3 s y dos aciertos seguidos. Comprueba también la respuesta de la aplicación.

`curl -fsS --max-time 3 http://127.0.0.1:8080/health`

![Comprobar el estado](images/health.svg)

#### Aciertos consecutivos

Un fallo reinicia la cuenta. Con estos códigos se supera la comprobación al cuarto intento.

`0 → 1 → 0 → 0`

![Aciertos consecutivos](images/streak.svg)

[Ejecutar al conectar](hosts.md#ejecutar-al-conectar)
