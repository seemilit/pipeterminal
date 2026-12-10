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

Los archivos **Source code** de GitHub contienen el código fuente. Ambos paquetes se inician en modo gratuito. Un código de activación válido desbloquea las funciones de Plus.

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

## Edición gratuita y Plus

La edición gratuita incluye SSH, SFTP y flujos de una sola ruta. Cada flujo admite hasta **5 pasos**, sin contar **Inicio**. El ejemplo de Java tiene cuatro y funciona en modo gratuito. Para añadir más pasos o ramas paralelas se requiere Plus.
