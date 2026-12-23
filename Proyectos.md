# Laboratorio de disponibilidad de una API

[Índice](README.md) · [Servicio comentado](laboratorio/servicio.py) · [Pruebas comentadas](laboratorio/test_servicio.py)

Una guardia recibe dos avisos sobre la API de pedidos. Un cliente ve errores 503 y otro informa que no consigue conectar. ¿Qué se puede concluir de cada observación? Usa el mismo servicio desde cuatro perfiles. Python 3.10+ permite hacer el laboratorio sin dependencias externas. Para repetirlo con otro lenguaje conserva las rutas, los datos y los resultados esperados.

## Preparación

Desde la raíz de la copia abre dos terminales. Usa solo datos sintéticos. El servidor de la biblioteca estándar es para aprendizaje local y no está preparado para producción.

```bash
# Terminal A. Entra en la carpeta que contiene el módulo servicio.
cd laboratorio
# -B evita escribir cachés de bytecode. El servidor espera hasta pulsar Ctrl+C.
python3 -B servicio.py
```

```bash
# Terminal B. --noproxy evita intermediarios para loopback.
# -i incluye cabeceras y --max-time limita toda la operación a tres segundos.
curl --noproxy 127.0.0.1 -i --max-time 3 http://127.0.0.1:8765/salud
```

Espera estado 200, tipo application/json y cuerpo `{"ok": true}`. La dirección 127.0.0.1 apunta a tu propia máquina. El puerto 8765 identifica el servicio TCP. Si está ocupado elige otro puerto libre en la copia y ajusta todas las URL. Evita detener procesos ajenos.

<a id="p1"></a>
## 1. QA · Diseña una regresión

El contrato exige coincidencia exacta de ruta y permite parámetros de consulta. Crea una matriz antes de ejecutar el código.

| Petición GET | Estado | Evidencia |
| --- | --- | --- |
| /salud | 200 | ok es booleano verdadero |
| /salud?nota=PRUEBA_LOCAL | 200 | El parámetro no aparece en el cuerpo ni en los registros |
| /salud/ | 404 | La barra final cambia la ruta |
| /resumen | 200 | api tiene tres eventos y dos fallos |
| /otra | 404 | Mensaje genérico sin copiar la ruta |

```bash
# Terminal B, desde la raíz. El directorio permite importar servicio por nombre.
cd laboratorio
# -m carga unittest. -v muestra los nombres y el estado de las pruebas.
python3 -B -m unittest -v test_servicio
```

Las dos primeras pruebas llaman a resolver directamente. La tercera abre un puerto efímero, procesa una petición y cierra el cliente en finally incluso si falla una aserción. El servidor de la terminal A puede seguir activo.

**Entrega.** Añade una prueba para /otra. En una copia cambia temporalmente el límite inferior de 500 a 501. Explica por qué falla el recuento de api, restaura el límite y guarda la ejecución correcta. Incluye versión, entrada, salida esperada y observada en el informe de defecto.

<a id="p2"></a>
## 2. Backend · Explica y amplía el contrato

```bash
# -s silencia la barra de progreso y -S conserva mensajes de error.
curl --noproxy 127.0.0.1 -sS --max-time 3 http://127.0.0.1:8765/resumen
```

```json
{"api": {"fallos": 2, "total": 3}, "web": {"fallos": 0, "total": 1}}
```

Sigue el recorrido. do_GET recibe la petición, resolver separa la ruta de la consulta y genera datos, json.dumps produce texto y encode crea los bytes enviados. Content-Length cuenta bytes. Si el servidor anuncia más de los que envía, el cliente puede esperar datos que nunca llegarán.

**Entrega.** Implementa /resumen/api, /resumen/web y una respuesta 404 para un servicio inexistente. Consulta únicamente claves del inventario. Separa el cálculo del transporte. Compara con la guía SQL quitando HAVING para incluir web y con MongoDB agrupando incidentes. Prueba que añadir un evento 204 incremente total sin incrementar fallos.

<a id="p3"></a>
## 3. Ciberseguridad defensiva · Comprueba la privacidad del registro

```bash
# Las comillas mantienen la URL en un solo argumento. Emplea un marcador ficticio.
curl --noproxy 127.0.0.1 -i --max-time 3 'http://127.0.0.1:8765/salud?nota=PRUEBA_LOCAL'
```

En la terminal A debe aparecer `GET estado=200`. La prueba automatizada captura salida estándar y de error porque el registro predeterminado del manejador puede usar el segundo canal. El servicio sustituye ese registro y genera una línea con valores controlados. Cache-Control con no-store pide evitar el almacenamiento de la respuesta. Esa cabecera no impide que otros componentes registren la URL.

**Entrega.** Añade una prueba con una ruta desconocida y el mismo marcador. Comprueba ausencia en cuerpo, cabeceras y registros. Diseña una tabla con campo, finalidad, acceso y retención. Incluye solo estado, duración y un identificador sintético. Explica qué perderías al suprimir todos los registros de error y cómo mantener información útil sin copiar entradas del cliente.

<a id="p4"></a>
## 4. Redes · Distingue transporte de aplicación

```bash
# -o descarta el cuerpo en Linux. -w imprime las métricas solicitadas.
# time_connect y time_total están en segundos desde el inicio de la operación.
curl --noproxy 127.0.0.1 -sS --max-time 3 -o /dev/null -w 'HTTP=%{http_code} TCP=%{time_connect} total=%{time_total}\n' http://127.0.0.1:8765/otra
# $? contiene el estado del comando inmediatamente anterior.
printf 'Estado de curl = %d\n' "$?"
```

Con el servicio activo espera HTTP 404 y estado de curl 0. curl completó el intercambio HTTP. Pulsa Ctrl+C en A y repite las dos órdenes. Si no hay otro proceso escuchando, normalmente observarás HTTP 000 y estado 7. 000 es un marcador del cliente, no una respuesta del servidor. Un tiempo agotado puede producir estado 28. La prueba usa una IP literal y no mide la resolución DNS.

**Entrega.** Haz cinco mediciones con el servicio activo. Convierte segundos a milisegundos multiplicando por 1000, calcula la mediana con el método de C++ y aparta los intentos sin respuesta. Anota qué evidencia diferencia un servidor que rechaza una ruta de un puerto sin servicio. Si usas Wireshark en tu propio laboratorio, limita la vista a loopback con el filtro de visualización `tcp.port == 8765`. No compartas capturas con información personal.

## Revisión del proyecto

- [ ] Otra persona puede ejecutar las pruebas con las versiones indicadas.
- [ ] Cada cambio de contrato tiene al menos una prueba positiva y una negativa.
- [ ] El informe distingue hechos observados, interpretación y límites.
- [ ] Las muestras son sintéticas y el servicio queda detenido al terminar.
