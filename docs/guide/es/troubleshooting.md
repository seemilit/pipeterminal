# Solución de problemas

[Primeros pasos](README.md) · [Flujos de trabajo](workflows.md) · [Referencia de nodos](nodes.md) · [Hosts](hosts.md) · [Ajustes](settings.md)

## Elegir el registro

Consulta el historial de ejecución para los pasos, el registro de sesión para SSH y los errores de aplicación si falla una ventana. El historial de versiones permite restaurar ajustes.

![Elegir el registro](images/which-log.svg)

## Falla la conexión SSH

Si se agota el tiempo revisa red, host y puerto. Si falla la autenticación revisa la cuenta y la clave. Si cambia la huella, confírmala con el administrador antes de continuar.

![Falla la conexión SSH](images/connect-error.svg)

## Un paso no se ejecuta

Selecciona el nodo marcado. Revisa campos obligatorios, host y herramientas locales. Tras corregirlos, prueba ese paso con los archivos necesarios.

![Un paso no se ejecuta](images/validation.svg)

## La transferencia no empieza

Comprueba el tipo de copia, el foco del destino y los permisos de escritura. Copia desde una sesión activa y consulta la lista antes de repetir.

![La transferencia no empieza](images/paste-error.svg)

## El servicio no responde tras el script

El proceso puede terminar después de un arranque correcto. Revisa registro, directorio, configuración, proceso y puerto de escucha. Añade una comprobación de estado tras el arranque.

![El servicio no responde tras el script](images/startup.svg)

[Progreso, cancelación y reanudación](hosts.md#progreso-cancelación-y-reanudación)
