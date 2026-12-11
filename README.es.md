# PipeTerminal

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

**Conéctate a servidores Linux desde Windows, transfiere archivos y convierte los despliegues repetitivos en flujos visuales.**

- **Hosts** · Guarda conexiones SSH y directorios habituales, ejecuta comandos en la terminal y transfiere archivos por SFTP.
- **Flujos de trabajo** · Encadena operaciones Git, compilación, subidas, scripts y comprobaciones de estado. Reutiliza el flujo en cada despliegue y consulta la salida de cada paso.

[Descargar desde GitHub](https://github.com/seemilit/pipeterminal/releases) · [Descargar desde Gitee](https://gitee.com/seemilit/pipeterminal/releases)

![Editor de PipeTerminal que muestra la compilación de una aplicación Java, la subida del JAR, el script de despliegue y la comprobación del servicio.](docs/images/pipeterminal-workflow-editor.png)

*Ejemplo de despliegue de Java en el editor de la versión v0.0.31. Las flechas indican el orden de ejecución.*

## Descarga e instalación

Elige un paquete para Windows x64 entre los archivos adjuntos de la versión.

| Cómo usarlo | Paquete |
| --- | --- |
| Instalar en el equipo | `PipeTerminal-Premium-Setup-x64-<version>.exe` |
| Ejecutar sin instalar | `PipeTerminal-Premium-x64-<version>.zip`. Descomprime el ZIP y ejecuta `PipeTerminal.exe`. |

Los archivos **Source code** de GitHub contienen el código fuente.

## Inicio rápido

**Conectar a un servidor** · Abre **Hosts**, pulsa **＋** e introduce la dirección, el puerto SSH, el usuario y las credenciales. Guarda el host y haz doble clic para abrir la terminal. En la primera conexión, verifica la huella SSH con el administrador. Desde **Transferencia de archivos** puedes subir o descargar archivos. [Guía de SFTP (en chino)](docs/sftp.md).

**Ejecutar tu primer flujo** · Este ejemplo se ejecuta en el equipo local y muestra una línea de texto.

1. Abre **Flujos de trabajo**, pulsa **＋** y crea un flujo llamado `Comprobación local`.
2. Añade un comando o script de Windows desde la categoría de comandos y scripts. El primer paso se conecta a **Inicio**.
3. Elige el modo **Script**, selecciona **PowerShell**, indica un directorio de trabajo local que ya exista y escribe lo siguiente:

   ```powershell
   Write-Output 'PipeTerminal OK'
   ```

4. Pulsa **Ejecutar** en el editor. Se abrirá la vista de ejecución y se iniciará el flujo. Si ves `PipeTerminal OK` en la salida, ha funcionado. Si el panel está plegado, abre la salida de ejecución.

## Guía visual de funciones

### Añadir y conectar pasos

Arrastra módulos al lienzo o usa **Añadir paso**. Arrastra desde el conector de un nodo hasta el siguiente para definir el orden. Hay pasos para actualizar código con Git, hacer commits y push, combinar ramas, empaquetar con Maven, subir JAR, archivos o carpetas, ejecutar comandos y scripts de Windows o Linux, abrir una terminal remota, esperar y comprobar el estado del servicio.

![Diagrama de la interfaz · Añadir y conectar pasos](docs/images/pipeterminal-add-step.svg)

### Configurar los parámetros

Selecciona un nodo y abre el panel de parámetros. Para Maven, indica la carpeta que contiene `pom.xml` y el nombre del artefacto. En la subida del JAR, elige el artefacto, el host y el destino. Puedes dar a cada nodo un nombre fácil de identificar.

![Diagrama de la interfaz · Configurar los parámetros](docs/images/pipeterminal-node-parameters.svg)

### Configurar comandos y scripts

Usa un paso de Windows para tareas locales y uno de Linux para tareas remotas. Elige el modo y el intérprete y, si hace falta, indica el directorio de trabajo, los argumentos y el tiempo de espera. Para Linux también debes seleccionar un host guardado. El ejemplo solo muestra un mensaje y el directorio actual.

![Diagrama de la interfaz · Configurar comandos y scripts](docs/images/pipeterminal-script.svg)

### Conectar un host y transferir archivos

Guarda la dirección, el puerto SSH, el usuario y el método de autenticación. Haz doble clic en el host para conectarte. La cabecera de la terminal muestra el estado. Puedes guardar directorios habituales y definir uno por defecto. Usa la vista de transferencia para subir o descargar archivos y ver el progreso.

![Diagrama de la interfaz · Conectar un host y transferir archivos](docs/images/pipeterminal-host-connection.svg)

### Consultar el estado de la ejecución

Pulsa **Ejecutar** en el editor para empezar. La vista de ejecución muestra el progreso y el estado de cada paso. Selecciona un nodo o usa el filtro de salida para consultar su registro. Puedes detener la ejecución y consultar ejecuciones anteriores en el historial.

![Diagrama de la interfaz · Consultar el estado de la ejecución](docs/images/pipeterminal-workflow-run.svg)

### Cambiar el tema

En los ajustes de tema de la barra lateral, elige por separado el aspecto de la interfaz y el de Shell. Revisa las vistas previas y guarda los cambios.

![Diagrama de la interfaz · Cambiar el tema](docs/images/pipeterminal-themes.svg)

## Ejemplo · Desplegar un servicio Java

Instala un JDK y Maven en el equipo local y añade un servidor Linux de pruebas en **Hosts**. Confirma que la cuenta SSH tiene permiso para subir el JAR y prueba el script de despliegue por separado.

Crea un flujo nuevo y conecta estos cuatro pasos en orden desde **Inicio**.

| Paso | Módulo | Configuración |
| --- | --- | --- |
| 1. Compilar la aplicación Java | **Compilación → Empaquetado Maven** | Selecciona el directorio que contiene `pom.xml` y pon un nombre al artefacto, por ejemplo `demo-app`. |
| 2. Subir el JAR | **Subida de archivos → Paquete JAR** | Selecciona el artefacto, el servidor de pruebas y el directorio de destino, como `/tmp/demo-app`. Activa la creación automática del directorio si hace falta. |
| 3. Ejecutar el script de despliegue | **Comandos y scripts → Comandos/scripts de Linux** | En el mismo servidor, indica el directorio de trabajo y el comando que inicia el script. El script usa el JAR subido en el paso 2. |
| 4. Comprobar que el servicio responde | **Control de flujo → Comprobación de salud** | Ejecuta la comprobación en el mismo servidor. Un código de salida de 0 indica éxito. Puedes ajustar el intervalo, la espera máxima y el número de éxitos consecutivos. |

Si Spring Boot Actuator está habilitado y el servidor de pruebas puede acceder al endpoint de estado, usa `curl -fsS http://127.0.0.1:8080/actuator/health` con el puerto y la ruta de tu servicio. Así confirmas que el servicio responde una vez que termina el script de despliegue.

Selecciona un paso en la vista de ejecución para ver su salida. Usa el historial de ejecuciones del editor para consultar ejecuciones anteriores. Para restaurar una configuración anterior, abre el [historial de versiones (en chino)](docs/history.md).
