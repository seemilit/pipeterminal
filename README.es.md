# PipeTerminal

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

**Conéctate a servidores Linux desde Windows, transfiere archivos y convierte los despliegues repetitivos en flujos visuales.**

- **Hosts** · Guarda conexiones SSH y directorios habituales, ejecuta comandos en la terminal y transfiere archivos por SFTP.
- **Flujos de trabajo** · Encadena operaciones Git, compilación, subidas, scripts y comprobaciones de estado. Reutiliza el flujo en cada despliegue y consulta la salida de cada paso.

[Descargar desde GitHub](https://github.com/seemilit/pipeterminal/releases) · [Descargar desde Gitee](https://gitee.com/seemilit/pipeterminal/releases)

![Editor de PipeTerminal que muestra la compilación de una aplicación Java, la subida del JAR, el script de despliegue y la comprobación del servicio.](docs/guide/es/images/pipeterminal-workflow-editor.svg)

*Ejemplo de despliegue de Java en el editor de la versión v0.0.31. Las flechas indican el orden de ejecución.*

## [Guía ilustrada](docs/guide/es/README.md) · [Flujos](docs/guide/es/workflows.md) · [Pasos](docs/guide/es/nodes.md) · [Hosts](docs/guide/es/hosts.md) · [Ajustes](docs/guide/es/settings.md) · [Solución de problemas](docs/guide/es/troubleshooting.md)

Pulsa **AI** en el editor de flujos, el formulario de un host, los ajustes o una sesión de Shell para ver ayuda sobre la pantalla actual. [Asistente local de configuración](docs/guide/es/README.md#asistente-local-de-configuración)

## Descarga e instalación

Elige un paquete para Windows x64 entre los archivos adjuntos de la versión.

| Cómo usarlo | Paquete |
| --- | --- |
| Instalar en el equipo | `PipeTerminal-Premium-Setup-x64-<version>.exe` |
| Ejecutar sin instalar | `PipeTerminal-Premium-x64-<version>.zip`. Descomprime el ZIP y ejecuta `PipeTerminal.exe`. |

Los archivos **Source code** de GitHub contienen el código fuente.

## Inicio rápido

**Prueba un flujo local** · Crea un flujo, arrastra **Espera** al lienzo y conecta **Inicio → Espera**. Elige 3 segundos y pulsa **Ejecutar**. Se abrirá la pestaña de ejecución. No necesitas servidor, Git ni Maven.

![Prueba un flujo local](docs/guide/es/images/first-run.svg)

**Conectar a un servidor** · Abre **Hosts**, pulsa **＋** e introduce la dirección, el puerto SSH, el usuario y las credenciales. Guarda el host y haz doble clic para abrir la terminal. En la primera conexión, verifica la huella SSH con el administrador. Desde **Transferencia de archivos** puedes subir o descargar archivos. [Guía de SFTP](docs/guide/es/hosts.md#subir-y-descargar).

Abre primero la carpeta de destino. Para subir archivos, elige la carpeta remota de la derecha. Para descargarlos, elige la carpeta local de la izquierda.

![Transferencia de archivos con el equipo local a la izquierda y el remoto a la derecha](docs/guide/es/images/sftp.svg)

## Colas de despliegue en LAN

Si compartes un entorno de pruebas, activa **Ajustes → Colaboración LAN**, usa **Colas** en la parte superior del editor de cada flujo para crear o elegir la misma cola y vincularla. Solo las ejecuciones completas esperan turno. Los pasos seleccionados y las ejecuciones desde un paso concreto empiezan de inmediato.

![Ejemplo visual · Vincular un flujo y solicitar turno](docs/guide/es/images/lan-queue.svg)

[Ver instrucciones · Colas de despliegue en LAN](docs/guide/es/workflows.md#colas-de-despliegue-en-lan)

## Exportar e importar configuraciones

Para cambiar de equipo, abre **Exportar** y selecciona el flujo y sus hosts. En el nuevo equipo abre **Exportar**, cambia a **Importar** e introduce la contraseña de transferencia. Los nombres duplicados reciben un número de forma predeterminada.

![Ejemplo visual · Seleccionar flujos y hosts en el equipo de origen](docs/guide/es/images/transfer-select.svg)

[Ver instrucciones · Exportar e importar configuraciones](docs/guide/es/settings.md#exportar-e-importar-configuraciones)

Ambas opciones aparecen en la edición gratuita. Para usarlas se necesita Plus.

## Guía visual de funciones

<details>
<summary>Añadir y conectar pasos</summary>

Arrastra módulos al lienzo o usa **Añadir paso**. Arrastra desde el conector de un nodo hasta el siguiente para definir el orden. Hay pasos para actualizar código con Git, hacer commits y push, combinar ramas, empaquetar con Maven, subir JAR, archivos o carpetas, ejecutar comandos y scripts de Windows o Linux, abrir una terminal remota, esperar y comprobar el estado del servicio.

![Diagrama de la interfaz · Añadir y conectar pasos](docs/guide/es/images/pipeterminal-add-step.svg)

Pulsa **＋** en una conexión para insertar un paso. Para desplegar en dos hosts, crea dos ramas tras la compilación y únelas donde deban terminar ambas antes de continuar.

![Añadir y conectar pasos](docs/guide/es/images/join.svg)

</details>

<details>
<summary>Configurar los parámetros</summary>

Selecciona un nodo y abre el panel de parámetros. Para Maven, indica la carpeta que contiene `pom.xml` y el nombre del artefacto. En la subida del JAR, elige el artefacto, el host y el destino. Puedes dar a cada nodo un nombre fácil de identificar.

![Diagrama de la interfaz · Configurar los parámetros](docs/guide/es/images/pipeterminal-node-parameters.svg)

</details>

<details>
<summary>Configurar comandos y scripts</summary>

Usa un paso de Windows para tareas locales y uno de Linux para tareas remotas. Elige el modo y el intérprete y, si hace falta, indica el directorio de trabajo, los argumentos y el tiempo de espera. Para Linux también debes seleccionar un host guardado. El ejemplo solo muestra un mensaje y el directorio actual.

![Diagrama de la interfaz · Configurar comandos y scripts](docs/guide/es/images/pipeterminal-script.svg)

</details>

<details>
<summary>Conectar un host y transferir archivos</summary>

Guarda la dirección, el puerto SSH, el usuario y el método de autenticación. Haz doble clic en el host para conectarte. La cabecera de la terminal muestra el estado. Puedes guardar directorios habituales y definir uno por defecto. Usa la vista de transferencia para subir o descargar archivos y ver el progreso.

![Diagrama de la interfaz · Conectar un host y transferir archivos](docs/guide/es/images/pipeterminal-host-connection.svg)

</details>

<details>
<summary>Consultar el estado de la ejecución</summary>

Pulsa **Ejecutar** en el editor para empezar. La vista de ejecución muestra el progreso y el estado de cada paso. Selecciona un nodo o usa el filtro de salida para consultar su registro. Puedes detener la ejecución y consultar ejecuciones anteriores en el historial.

![Diagrama de la interfaz · Consultar el estado de la ejecución](docs/guide/es/images/pipeterminal-workflow-run.svg)

Haz clic en una zona vacía del lienzo para volver a ver toda la salida. Arrastra la pestaña de la terminal al borde derecho de la vista de ejecución para ver el progreso junto al registro del servicio.

![Consultar el estado de la ejecución](docs/guide/es/images/panes.svg)

</details>

<details>
<summary>Cambiar el tema</summary>

Pulsa el engranaje y abre **Ajustes → Apariencia**. Elige los temas de la interfaz y de Shell por separado, revisa la vista previa y guarda los cambios.

Las tablas de colas y las listas de archivos y transferencias usan el tema de la aplicación. La fila seleccionada tiene un tono más intenso que la fila bajo el puntero.

![Cambiar el tema](docs/guide/es/images/shell-theme.svg)

</details>

## Ejemplo · Desplegar un servicio Java

Instala un JDK y Maven en el equipo local y añade un servidor Linux de pruebas en **Hosts**. Confirma que la cuenta SSH tiene permiso para subir el JAR y prueba el script de despliegue por separado.

Crea un flujo nuevo y conecta estos cuatro pasos en orden desde **Inicio**.

| Paso | Módulo | Configuración |
| --- | --- | --- |
| 1. Compilar la aplicación Java | **Compilación → Empaquetado Maven** | Selecciona el directorio que contiene `pom.xml` y pon un nombre al artefacto, por ejemplo `demo-app`. |
| 2. Subir el JAR | **Subida de archivos → Paquete JAR** | Selecciona el artefacto, el servidor de pruebas y el directorio de destino, como `/opt/demo/incoming`. Activa la creación automática del directorio si hace falta. |
| 3. Ejecutar el script de despliegue | **Comandos y scripts → Comandos/scripts de Linux** | En el mismo servidor, indica el directorio de trabajo y el comando que inicia el script. El script usa el JAR subido en el paso 2. |
| 4. Comprobar que el servicio responde | **Control de flujo → Comprobación de salud** | Ejecuta la comprobación en el mismo servidor. Un código de salida de 0 indica éxito. Puedes ajustar el intervalo, la espera máxima y el número de éxitos consecutivos. |

Si Spring Boot Actuator está habilitado y el servidor de pruebas puede acceder al endpoint de estado, usa `curl -fsS http://127.0.0.1:8080/actuator/health` con el puerto y la ruta de tu servicio. Así confirmas que el servicio responde una vez que termina el script de despliegue.

Selecciona un paso en la vista de ejecución para ver su salida. Usa el historial de ejecuciones del editor para consultar ejecuciones anteriores. Para restaurar una configuración anterior, abre el [historial de versiones](docs/guide/es/workflows.md#historial-de-versiones).
