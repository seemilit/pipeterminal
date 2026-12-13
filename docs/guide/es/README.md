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

## Asistente local de configuración

Los cuatro paneles usan reglas locales integradas y no requieren una clave de API. Copia los ejemplos en chino simplificado tal como aparecen. Las respuestas se muestran en el idioma de la interfaz.

- **Editor de flujos.** Selecciona un paso y pulsa **AI** para consultar sus campos. Escribe `为什么？` para obtener más detalles. Solo el paso de espera admite el relleno de campos. `生成 5 秒` muestra un valor propuesto. `帮我填成 5 秒` introduce 5 segundos en el paso seleccionado. El rango válido es de 1 a 86400 segundos enteros. `设置节点名称为部署等待` asigna uno de los nombres admitidos. El flujo se inicia manualmente.

- **Formulario del host.** Escribe `生成 /var/log pwd`, revisa la ruta y el comando y pulsa **Aplicar al formulario del host**. Puedes editar o quitar la fila **Pendiente de guardado manual**. El guardado automático de otros campos omite esa fila. Solo se incluye en la configuración al guardar manualmente. La ejecución del comando al conectar está desactivada por defecto. El asistente no puede leer ni rellenar nombres de usuario, contraseñas o claves privadas. Evita pegar credenciales en el cuadro de entrada.

- **Ajustes.** Abre **AI** en Apariencia y escribe `切换主题为北境` para previsualizar el tema integrado Nord. Guarda la selección en la página del tema para conservarla. Las demás secciones de ajustes generales ofrecen ayuda breve. Los datos de licencia y activación quedan fuera de los permisos de lectura y escritura del asistente.

- **Sesión de Shell.** En el terminal conectado, selecciona exactamente `Permission denied`, `No such file or directory` o `No space left on device` y pulsa **Adjuntar resumen de la selección**. Solo se reconocen esos tres errores. Una selección ausente, desconocida, de varias líneas o de más de 128 celdas no produce sugerencias. El panel conserva solo la categoría de error y muestra un comando sugerido. No transmite la salida original ni escribe, pega o ejecuta comandos en el terminal.
