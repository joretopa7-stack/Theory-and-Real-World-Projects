# Linux · Intermedio · Construye un diagnóstico repetible

[Índice](README.md) · [Junior](02-Junior.md) · [Senior](04-Senior.md)

Una API funciona en una terminal, pero el equipo informa que «a veces no arranca». Tu entrega debe separar un error del programa, un problema del entorno y un problema del cliente. Usa un equipo propio o una máquina de práctica con datos sintéticos.

## 1. Establece una referencia

Abre dos terminales en la misma máquina y entra en la raíz del proyecto. En A ejecuta `python3 -B laboratorio/servicio.py`. No hace falta registrar un servicio ni ejecutar con sudo. En B identifica el entorno.

```sh
# Consulta la fecha en UTC para comparar eventos de distintas máquinas.
date -u '+%Y-%m-%dT%H:%M:%SZ'
# Muestra el espacio del sistema de archivos que contiene la carpeta actual.
df -h .
# Consulta el número de inodos disponibles, donde la utilidad lo admita.
df -i .
# Identifica el ejecutable y la versión en esta sesión.
command -v python3
python3 --version
# Muestra el consumo de memoria del sistema si free está disponible.
free -h
```

-h solicita unidades legibles. El punto elige la ubicación actual. Un sistema puede tener bytes disponibles y carecer de inodos para crear archivos nuevos. En free compara la memoria disponible con la usada como caché. Un único valor de memoria libre baja no demuestra una fuga. En contenedores revisa también los límites impuestos por el entorno.

## 2. Captura evidencia sin mezclar canales

```sh
# Crea un directorio temporal y comprueba que la ruta sea correcta.
trabajo=$(mktemp -d)
printf '%s\n' "$trabajo"
# La salida normal y la de error irán a dos archivos independientes.
sh linux/terminal/resumen.sh laboratorio/eventos-terminal.txt > "$trabajo/informe.txt" 2> "$trabajo/diagnostico.txt"
codigo=$?
printf 'estado=%s\n' "$codigo"
cat "$trabajo/informe.txt"
# Cuenta los bytes del diagnóstico. En esta ejecución deberían ser cero.
wc -c < "$trabajo/diagnostico.txt"
```

El canal 0 es la entrada, 1 la salida ordinaria y 2 el error. `>` abre una salida para escritura y `2>` afecta al canal 2. Repite el ejercicio con una ruta que no existe en el laboratorio y nombres de salida distintos. Espera error de entrada 2 e informe vacío. No conectes inmediatamente el script con otra herramienta si necesitas leer su estado. Con sh, una tubería suele devolver el estado del último programa aunque el primero haya fallado.

### Tu primera validación automática

Desde la raíz usa este bloque completo sobre los datos controlados.

```sh
# Guarda sin ejecutar el texto que debería aparecer.
esperado='validos=5 fallos=2 lentos=2 descartes=1'
# Una asignación con sustitución conserva el estado del comando interno.
if real=$(sh linux/terminal/resumen.sh laboratorio/eventos-terminal.txt); then
    # Las comillas conservan cada resumen como un único argumento.
    if [ "$real" = "$esperado" ]; then
        printf '%s\n' 'OK'
    else
        printf 'Diferencia: %s\n' "$real" >&2
    fi
else
    # Guarda el fallo antes de imprimir para no perderlo.
    codigo=$?
    printf 'No se pudo generar el informe, estado %s\n' "$codigo" >&2
fi
```

Este bloque informa del resultado a una persona. Si lo conviertes en un archivo para integración continua, añade un exit distinto de cero en cada rama de fallo. Comprueba que un resultado incorrecto detiene la tarea. No escribas exit directamente en tu terminal si quieres mantener la sesión.

## 3. Compara red y aplicación

```sh
# Consulta la decisión de ruta local sin enviar una solicitud HTTP.
ip route get 127.0.0.1
# Mide desde el inicio hasta conectar, recibir el primer byte y terminar.
curl --noproxy 127.0.0.1 -sS --max-time 3 -o /dev/null -w 'http=%{http_code} tcp=%{time_connect} primero=%{time_starttransfer} total=%{time_total}\n' http://127.0.0.1:8765/otra
# El cliente del proyecto mide tres peticiones y separa los errores de conexión.
python3 -B laboratorio/cliente.py
```

-sS muestra errores y oculta progreso. -o envía el cuerpo a un destino que descarta datos. -w indica el formato final. Los valores de curl son segundos acumulados. La ruta /otra debe devolver 404 con conexión correcta. La IP literal evita depender del DNS. Una medición en loopback tampoco caracteriza una conexión de Internet.

## 4. Investiga servicios reales sin intervenirlos

En una máquina con systemd, escoge una unidad instalada cuya consulta esté autorizada. Este ejemplo examina el propio administrador de registros. El proceso de la terminal A no pertenece a esa unidad.

```sh
# Consulta estado y PID sin abrir un visor interactivo.
systemctl show systemd-journald.service -p ActiveState -p SubState -p MainPID
# Filtra por unidad, intervalo reciente y máximo de veinte entradas en UTC.
journalctl -u systemd-journald.service --since '15 minutes ago' -n 20 --utc --no-pager
```

ActiveState describe el estado general. SubState depende del tipo de unidad y MainPID identifica el proceso principal cuando existe. Un registro vacío puede deberse a falta de permisos, ausencia de eventos recientes o una fuente de registros diferente. Con OpenRC consulta rc-status y el registrador configurado. En un contenedor revisa la salida del proceso principal. [Referencia de sistemas de inicio](Distribuciones.md).

## 5. Proyecto por especialidad

- **QA.** Automatiza tres entradas distintas, válida, vacía e inexistente. Comprueba contenido y estado por separado. Ejecútalas con dash y ash si están disponibles. Si solo tienes una implementación, indícalo.
- **Backend.** Describe usuario, directorio de trabajo, ejecutable, argumentos, variables requeridas y salida del servicio. Identifica qué fallaría si el proceso arrancara en otra carpeta. Ensaya con una ruta absoluta de práctica.
- **Ciberseguridad defensiva.** Limita el informe a campos aprobados. Excluye argumentos privados de procesos y valores del entorno. Comprueba que los errores no copien la fila original ni incluyan credenciales.
- **Redes.** Construye una tabla con ruta, conexión TCP, tiempo al primer byte y resultado HTTP. Añade una medición tras detener la terminal A y documenta la diferencia entre rechazo y 404.

**Entrega mínima.** Un procedimiento reproducible, dos archivos de evidencia sanitizada, una prueba que detecte un error real y una explicación de qué sistema de inicio y herramientas requiere tu solución. [Sigue con Senior](04-Senior.md).
