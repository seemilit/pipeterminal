# Ajustes

[Primeros pasos](README.md) · [Flujos de trabajo](workflows.md) · [Referencia de nodos](nodes.md) · [Hosts](hosts.md) · [Solución de problemas](troubleshooting.md)

## Abrir ajustes

#### Localizar una opción

Pulsa el engranaje superior derecho y elige una categoría a la izquierda. Algunas opciones dependen de la edición y la licencia.

![Localizar una opción](images/settings-map.svg)

## General

### Cambiar el idioma

Elige el idioma y vuelve a abrir la guía. Los comandos y la salida remota conservan su idioma. Si aparecen caracteres extraños, revisa la codificación del programa.

![Cambiar el idioma](images/language.svg)

## Apariencia

### Tema de la aplicación

Previsualiza el tema. Revisa filas seleccionadas, botones desactivados y conexiones antes de guardar. Cancela para descartar la vista previa.

![Tema de la aplicación](images/pipeterminal-themes.svg)

#### Cómo distinguir las filas alternas, resaltadas y seleccionadas

El fondo alterna entre dos tonos muy parecidos para facilitar la lectura horizontal. Al pasar el puntero por una fila, aparece un tono suave del color de acento. Al hacer clic, el tono se intensifica y se mantiene al retirar el puntero.

Para comparar ambos estados, selecciona una fila del historial de despliegues y pasa el puntero por la siguiente. Los temas personalizados calculan estos tonos a partir del fondo del panel, el color del texto y el color de acento.

### Tema de terminal

Elige por separado la paleta de la terminal. Comprueba el contraste del texto, los errores y la selección antes de guardar.

![Tema de terminal](images/shell-theme.svg)

### Colores personalizados

Parte del tema más parecido, elige Personalizado y dale un nombre. Usa el selector o introduce un valor hexadecimal o RGB. Cada componente va de 0 a 255.

`#172033` = `rgb(23, 32, 51)`

![Colores personalizados](images/custom.svg)

#### Paleta ANSI

Los colores base controlan texto y fondo. ANSI define los colores que los programas solicitan por índice. Compara tonos normales e intensos.

![Paleta ANSI](images/ansi.svg)

### Imágenes y patrones

Elige una imagen local o un patrón y color. Quita la imagen y desactiva los adornos para dejar el fondo liso. Si mueves el archivo, vuelve a elegirlo.

![Imágenes y patrones](images/background.svg)

## Privacidad

### Ocultar usuarios

Oculta el usuario por separado. La contraseña tiene su propio control. Vuelve a ocultarla antes de compartir la pantalla.

![Ocultar usuarios](images/username.svg)

### Ocultar IP y puerto

Solo cambia la presentación. SSH usa la dirección real. Revisa también la salida de la terminal, los scripts y los registros antes de compartirlos.

![Ocultar IP y puerto](images/privacy.svg)

## Exportar e importar configuraciones

La opción aparece en la edición gratuita. Para usarla se necesita Plus.

#### Seleccionar flujos y hosts en el equipo de origen

Abre **Exportar** en la barra lateral. Al principio no hay nada seleccionado. Despliega Flujos y Hosts para marcar elementos sueltos, marca un grupo entero o usa **Seleccionar todo**. Los hosts no se seleccionan automáticamente. Si Pedidos sube archivos y reinicia un servicio en Pruebas, marca ambos.

![Ejemplo visual · Seleccionar flujos y hosts en el equipo de origen](images/transfer-select.svg)

#### Elegir una contraseña de transferencia

Crea una **Contraseña de transferencia** para el archivo y repítela en **Confirmar contraseña**. Pulsa **Exportar** para guardar el archivo `.pthosts`. Guarda la contraseña por separado. La necesitarás para importar. Si la olvidas, vuelve a exportar desde el equipo de origen.

Las contraseñas de acceso y de claves privadas solo se incluyen si marcas la opción. De las claves privadas solo se guarda la ruta. Transfiere los archivos de claves por separado de forma segura. Revisa los scripts y comandos antes de compartirlos, ya que se copian tal cual.

#### Importar en el nuevo equipo y resolver duplicados

Abre **Exportar** y cambia a **Importar** en la parte superior. Elige cómo resolver los conflictos, introduce la contraseña de transferencia y pulsa **Importar** para seleccionar un archivo de confianza. Despliega los detalles y revisa los nombres antes de confirmar. El equipo de destino vuelve a cifrar la configuración localmente.

**Renombrar automáticamente** añade el siguiente número disponible, por ejemplo Pruebas (1), y actualiza las referencias al host en los flujos importados juntos. **Omitir duplicados** conserva los elementos locales. **Sobrescribir duplicados** pide una segunda confirmación y borra las contraseñas que no se exportaron.

![Ejemplo visual · Importar en el nuevo equipo y resolver duplicados](images/transfer-rename.svg)

Antes de ejecutar, revisa los hosts, los scripts, los directorios de proyecto, las rutas de las claves y los comandos iniciales. Si el flujo tiene una cola asignada, únete a la misma cola en el equipo nuevo.

## Licencia

### Gestionar la activación

Consulta el estado y pega el código completo para activar. Tras activar o quitar la licencia, guarda el trabajo, termina las transferencias y reinicia cuando se indique.

![Gestionar la activación](images/license.svg)

## Ayuda y diagnóstico

### Versión de la aplicación

Abre Acerca de. Al comunicar un problema indica versión, pasos, resultado esperado y resultado observado.

![Versión de la aplicación](images/about.svg)

### Registros de diagnóstico

Para errores de la aplicación busca la hora del incidente en el registro de la carpeta del programa. Elimina las credenciales antes de compartirlo.

`logs/error.log`

![Registros de diagnóstico](images/diag.svg)

[Falla la conexión SSH](troubleshooting.md#falla-la-conexión-ssh)

### [Solución de problemas](troubleshooting.md)
