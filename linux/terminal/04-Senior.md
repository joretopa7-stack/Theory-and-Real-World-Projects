# Linux · Senior · Mantener un servicio entre distribuciones

[Índice](README.md) · [Intermedio](03-Intermedio.md) · [Familias](Distribuciones.md)

## 1. Decide qué debe permanecer igual

Una empresa desarrolla sobre Ubuntu, usa Fedora para integración y quiere reducir el tamaño de su imagen de producción con Alpine. Debes demostrar qué componentes pueden compartirse. El [informe](resumen.sh) necesita sh y awk. La [API](../../laboratorio/servicio.py) necesita Python. Que el informe funcione en una imagen mínima no implica que la API pueda arrancar allí.

| Decisión | Comprobación | Riesgo si se omite |
| --- | --- | --- |
| Intérprete | Ejecuta con sh en Debian y Alpine. Identifica la implementación con `ls -l /bin/sh`. | Una extensión de Bash podría no existir en ash o dash. |
| Bibliotecas | Comprueba arquitectura y dependencia de glibc o musl de los paquetes nativos. | Un módulo Python con código compilado podría no cargar. |
| Inicio | Distingue unidad de systemd, servicio OpenRC y proceso principal de contenedor. | Dos supervisores podrían intentar reiniciar el mismo trabajo. |
| Mantenimiento | Registra versión, fecha de soporte, origen y responsable de cada imagen. | Una etiqueta flotante podría cambiar entre pruebas. |

## 2. Ensaya una migración sin tocar el servidor

Con Docker autorizado, desde la raíz, ejecuta primero una prueba en una imagen temporal. La descarga inicial requiere acceso al registro. Revisa las fuentes antes de ejecutar código en un contenedor.

```sh
# Obtén la imagen de referencia y registra el identificador exacto descargado.
docker pull debian:13-slim
docker image inspect --format '{{index .RepoDigests 0}}' debian:13-slim
# Solo se comparten los dos archivos de práctica y se montan en modo lectura.
docker run --rm --network none --read-only \
  -v "$PWD/linux/terminal/resumen.sh:/resumen.sh:ro" \
  -v "$PWD/laboratorio/eventos-terminal.txt:/datos.txt:ro" \
  debian:13-slim sh /resumen.sh /datos.txt
printf 'Estado del contenedor = %s\n' "$?"
```

pull obtiene la imagen. inspect consulta sus metadatos y la plantilla elige el primer identificador de repositorio con digest. Guarda ese identificador para poder repetir la prueba aunque cambie la etiqueta. La barra invertida continúa la orden en la siguiente línea. --rm retira el contenedor al terminar, --network none elimina la necesidad de red externa durante la ejecución y --read-only protege su sistema de archivos base. Cada -v conecta una ruta local con otra interna. El sufijo ro impide escribir en el montaje.

Repite las tres órdenes cambiando la referencia por alpine:3.22, fedora:43 y archlinux:base. Comprueba estado 0 y el texto `validos=5 fallos=2 lentos=2 descartes=1`. Si cambia el resultado, conserva el digest y reduce los datos a la primera fila que produce diferencias. Una imagen de contenedor no reproduce el arranque ni todos los controles de un sistema instalado.

## 3. Define una política de recuperación

El estado 2 indica una entrada inaccesible o una llamada incorrecta en los casos previstos. Reintentar en bucle consume recursos sin reparar los permisos. El estado 3 indica que no hubo ninguna fila válida. Mostrarlo como cero fallos ocultaría una pérdida de observabilidad. Conserva el último informe válido con su hora y marca el nuevo intervalo como incompleto.

Antes de migrar, prepara la imagen anterior por digest, una copia de la configuración y datos de referencia. Ejecuta en paralelo las dos versiones sobre una entrada inmutable. Si difieren los conteos, detén la promoción. Vuelve a ejecutar la versión anterior con esos mismos datos y verifica la salida. Si la aplicación persiste información, comprueba también que la versión previa pueda leer el nuevo formato. Volver a una imagen anterior no revierte una base de datos.

## 4. Proyecto por rol

- **QA.** Crea una matriz de distribución, arquitectura, versión de awk, entrada, estado y salida. Incluye CRLF, ruta con espacios, archivo vacío y filas de 250 y 251 ms. Bloquea la promoción ante diferencias de contrato.
- **Backend.** Decide entre proceso efímero y servicio persistente. Para un informe por lote documenta qué dispara la tarea, cómo impedir solapamientos y cuándo publicar resultados. Escribe en un archivo temporal y publica mediante renombrado dentro del mismo sistema de archivos solo tras validar el resultado.
- **Ciberseguridad defensiva.** Justifica cada permiso de ejecución, montaje y acceso de red. Ensaya con un usuario sin privilegios y ficheros legibles por esa cuenta. No montes el socket de Docker dentro del contenedor.
- **Redes.** Separa el trabajo por lote, que no requiere red, de la API. Define señales para error de DNS, conexión rechazada y respuesta 503. Documenta desde qué espacio de red observas cada una.

**Entrega Senior.** Redacta una decisión con alternativas, pruebas, coste de soporte, señal que detiene la migración, responsable y evidencia de recuperación. Usa la [documentación de Docker](https://docs.docker.com/reference/cli/docker/container/run/) para justificar los parámetros.
