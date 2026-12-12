# PipeTerminal · Primeros pasos

[Flujos de trabajo](workflows.md) · [Referencia de nodos](nodes.md) · [Hosts](hosts.md) · [Ajustes](settings.md) · [Solución de problemas](troubleshooting.md)

## Conoce PipeTerminal

**Plus** · [Colas de despliegue en LAN](workflows.md#colas-de-despliegue-en-lan) · [Exportar e importar configuraciones](settings.md#exportar-e-importar-configuraciones)

#### Elige dónde trabajar

Guarda un host para abrir una terminal SSH o transferir archivos por SFTP. Para despliegues frecuentes, conecta la compilación, la subida y la comprobación en un flujo.

![Elige dónde trabajar](images/start-map.svg)

#### Local y remoto

Los comandos locales se ejecutan en Windows y los de Linux en el host elegido. Una prueba ejecuta comandos reales. Comprueba el destino antes de continuar.

## Descarga e instalación

#### Windows x64

Busca la versión en [GitHub](https://github.com/seemilit/pipeterminal/releases) o [Gitee](https://gitee.com/seemilit/pipeterminal/releases) y elige un paquete.

Haz doble clic en Setup para instalar. Para la versión portátil, extrae el ZIP completo en una carpeta con permiso de escritura y abre allí `PipeTerminal.exe`. Conserva los archivos que lo acompañan.

![Windows x64](images/download.svg)

#### Requisitos y actualizaciones

No necesitas instalar Python. Prepara Git para trabajar con repositorios y un JDK compatible con Maven para compilar. Antes de actualizar, cierra la versión anterior y guarda una copia de la configuración y los registros.

## Inicio rápido

#### Primera ejecución local

En Flujos, pulsa **＋** sobre la lista y ponle nombre. Arrastra **Espera** desde Control de flujo. Conecta Inicio con Espera y configura 3 segundos. Pulsa **Ejecutar** para abrir la pestaña de ejecución e iniciar la cuenta atrás.

![Primera ejecución local](images/first-run.svg)

#### Comprueba el resultado

Selecciona el nodo para leer la salida. Añade otra espera y usa el menú contextual para ejecutar solo ese paso. Compara ambas ejecuciones en el historial.

## Inicio y pestañas de sesión

#### Los dos botones ＋

El botón de la lista crea un host o flujo. El de la barra de pestañas abre uno guardado. Los elementos numerados del árbol son sesiones. Cerrarlas conserva la configuración.

Arrastra los elementos para ordenarlos. Pasa el cursor sobre los iconos para ver su nombre. En listas estrechas, abre el menú de más opciones. La guía junto a Ajustes permite buscar en títulos y texto.

![Los dos botones ＋](images/two-add.svg)

#### Vista en paralelo

Arrastra una pestaña de terminal fuera de la barra y suéltala en la zona de división junto al flujo. Pliega el árbol o activa el modo de concentración junto a Ajustes para ganar espacio.

![Vista en paralelo](images/panes.svg)

[Añadir un host](hosts.md#añadir-un-host)

[Verificar cada paso](workflows.md#verificar-cada-paso)
