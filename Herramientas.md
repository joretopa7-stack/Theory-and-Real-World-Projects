# Taller de herramientas por especialidad

[Inicio](README.md) · [Cómo usar una terminal](Desde-cero.md) · [Proyectos integradores](Proyectos.md)

Todos los perfiles estudian el mismo incidente. Un usuario dice que «la página no funciona». Tu tarea consiste en recoger información suficiente para distinguir una ruta incorrecta, una conexión fallida y una respuesta cuyo contenido incumple el contrato.

## Preparación compartida

Necesitas Python 3.10 o posterior y curl. El laboratorio utiliza únicamente la biblioteca estándar de Python. Los clientes deben ejecutarse en la misma máquina que el servidor. Los ejercicios opcionales con Postman o Wireshark requieren instalarlos por separado.

1. Abre **dos terminales** en la raíz del repositorio. Las llamaremos A y B.
2. En ambas ejecuta `cd laboratorio`. Esto sitúa cada terminal en la carpeta que contiene servicio.py, cliente.py y los archivos de pruebas.
3. En A ejecuta `python3 -B servicio.py`. La opción -B evita escribir archivos de caché de Python. Debe aparecer http://127.0.0.1:8765/salud. Mientras el programa espera solicitudes, esa terminal permanece ocupada.
4. En B ejecuta `python3 -B cliente.py`. El cliente hace tres peticiones y termina. Observa también las tres líneas nuevas en A.
5. Para detener el servicio vuelve a A y pulsa Ctrl+C. Si vas a seguir con los talleres, déjalo activo hasta la última prueba de redes.

| Petición | Resultado del cliente | Qué demuestra |
| --- | --- | --- |
| /salud?nota=DEMO | HTTP 200 y 12 bytes | El servidor reconoce la ruta y responde aunque haya parámetros. |
| /otra | HTTP 404 y 29 bytes | El servidor respondió. La ruta solicitada no existe. |
| /resumen | HTTP 200 y 68 bytes | El servicio entrega los datos del ejercicio. |

Los tamaños corresponden a la serialización del [servicio incluido](laboratorio/servicio.py). Un cambio de espacios en JSON puede alterar los bytes sin cambiar el dato. Los tiempos dependen del equipo.

<a id="qa"></a>
## QA · De un requisito a una prueba repetible

**Herramienta inicial.** [unittest](https://docs.python.org/es/3/library/unittest.html) descubre pruebas, compara resultados y muestra la línea donde falla una condición. Sirve para evitar repetir manualmente las mismas comprobaciones después de cada cambio.

### Trainee · Escribe el caso antes de ejecutarlo

En B escribe cada orden por separado.

```bash
# -i incluye el estado y las cabeceras. --noproxy evita usar un intermediario para esta IP.
curl --noproxy 127.0.0.1 -i http://127.0.0.1:8765/salud
# Cambia un único carácter. La barra final forma parte de la ruta.
curl --noproxy 127.0.0.1 -i http://127.0.0.1:8765/salud/
```

Anota entrada, expectativa, observación y veredicto. La primera ruta debe devolver 200 y la segunda 404 según este contrato. Si esperabas que ambas funcionaran, primero consulta el requisito. Una diferencia respecto de tu suposición no demuestra por sí sola un defecto.

### Junior · Automatiza y localiza el fallo

```bash
# -m ejecuta el módulo de pruebas. -v pide un renglón por método de prueba.
python3 -B -m unittest -v
# Ejecuta un solo método mediante módulo, clase y nombre del método.
python3 -B -m unittest -v test_contrato.PruebasDelServicio.test_estados
```

1. Abre [test_contrato.py](laboratorio/test_contrato.py). El prefijo test_ permite descubrir pruebas automáticamente. La clase hereda de TestCase para disponer de métodos de comparación.
2. Cada par de casos contiene la ruta y el estado acordado. El bucle asigna ambos nombres en cada vuelta. subTest identifica la ruta si falla una fila.
3. resolver devuelve dos valores. assertEqual compara el resultado con la expectativa y assertNotIn comprueba que el marcador no se haya reflejado en el cuerpo.
4. La ejecución completa debe mostrar cinco métodos aprobados. Las cuatro filas del primer método aparecen como una prueba con varias comprobaciones.
5. En una copia de laboratorio cambia la expectativa de /otra a 200. Ejecuta solo el método y busca el 404 observado frente al 200 esperado. Corrige la expectativa y confirma que vuelva a pasar. Esto enseña a distinguir un defecto de la prueba de un defecto del servicio.

### Intermedio · Decide qué automatizar en cada capa

Compara las llamadas a resolver con [la prueba de conexión real](laboratorio/test_servicio.py). La función aislada comprueba reglas sin iniciar un servidor. La segunda prueba usa un puerto temporal para observar cabeceras y bytes. Coloca las combinaciones de datos en la capa barata y conserva pruebas de transporte para lo que solo ocurre al enviar una respuesta.

### Senior · Diseña la política de calidad

Propón qué detiene una entrega. Un cambio que expone el marcador privado debe bloquearla. Un tiempo local algo mayor requiere muestras comparables. Define qué mediciones conservar, quién investiga una prueba inestable y cómo detectar que se dejaron de ejecutar casos.

**Entrega.** Un informe breve con título, versión, pasos mínimos, resultado esperado, resultado observado y archivo de prueba. Incluye una explicación de por qué el caso protege al usuario.

<a id="backend"></a>
## Backend · Sigue una solicitud desde la entrada hasta la respuesta

**Herramientas iniciales.** curl permite repetir solicitudes y [Postman](https://learning.postman.com/docs/getting-started/overview/) permite conservarlas en una colección con comprobaciones. Un contrato documenta el método, la ruta, las entradas y las posibles respuestas.

### Trainee · Lee la respuesta completa

```bash
# -s oculta el progreso. -S conserva errores. -i incluye cabeceras. --max-time limita el total en segundos.
curl --noproxy 127.0.0.1 -sS -i --max-time 3 http://127.0.0.1:8765/resumen
```

La primera línea contiene la versión de HTTP y el estado. Content-Type indica cómo interpretar el contenido. Content-Length se expresa en bytes. Una línea vacía separa las cabeceras del cuerpo. Busca api, luego total y fallos. Un 200 en la consulta de resumen es compatible con dos errores históricos dentro del informe.

### Junior · Reproduce el contrato en Postman

1. En la aplicación de escritorio crea una solicitud HTTP nueva. Selecciona GET, pega la dirección local de /resumen y pulsa Send. Utiliza el servicio local del ejercicio.
2. En Body comprueba que el cuerpo tiene api y web. En Headers identifica Content-Type. Guarda la petición en una colección local de práctica.
3. En Scripts → Post-response escribe lo siguiente y vuelve a enviarla. Abre Test Results para leer el resultado.

```javascript
// pm identifica la interfaz que Postman pone a disposición del script.
pm.test("Resumen disponible", function () {
  // Comprueba el estado de la consulta antes de interpretar el contenido.
  pm.response.to.have.status(200);
  // json convierte el cuerpo de texto en un objeto que se consulta por campos.
  const datos = pm.response.json();
  // Una igualdad estricta detectaría también el texto "2" en lugar del número 2.
  pm.expect(datos.api.fallos).to.equal(2);
});
```

La primera cadena da nombre a la prueba. La función entre llaves agrupa las operaciones que ejecutará Postman tras cada respuesta. Cambia temporalmente la URL a /salud y observa qué suposición deja de cumplirse. Ambos recursos responden 200 pero sus cuerpos tienen estructuras diferentes.

### Intermedio · Separa responsabilidades

Localiza resolver, do_GET y EVENTOS en [servicio.py](laboratorio/servicio.py). Mueve el cálculo de cantidades a una función que reciba datos como argumento. Define una prueba para lista vacía y otra para la frontera entre 499 y 500. Comprueba el contrato con la colección guardada después de refactorizar.

### Senior · Prepara una evolución compatible

Si quieres renombrar fallos a errores_servidor, identifica los consumidores actuales antes de retirar el campo. Diseña un periodo de coexistencia, una señal de uso de la versión anterior y una forma de volver atrás. Ensaya con dos pruebas de contrato que representen clientes de versiones diferentes.

**Entrega.** Una ficha de la operación GET /resumen, un ejemplo real de respuesta, los campos obligatorios con sus tipos y un caso que la interfaz rechaza o no reconoce.

<a id="seguridad"></a>
## Ciberseguridad defensiva · Verifica qué información se registra

**Herramientas iniciales.** Los registros permiten investigar una incidencia. Git permite revisar qué se incorporaría al proyecto. Una prueba automatizada puede comprobar que determinados datos de una solicitud no aparezcan en la respuesta o en el registro.

### Trainee · Identifica el dato que viaja

```bash
# Usa un marcador inventado. Las comillas conservan la URL como un argumento.
curl --noproxy 127.0.0.1 -i 'http://127.0.0.1:8765/salud?nota=DEMO'
```

En A debes ver únicamente el método y el estado de esta petición. En B comprueba que el cuerpo contiene ok. El marcador sí figura en la orden que escribiste y puede quedar en el historial de tu terminal. Por eso no debes sustituirlo por una credencial real.

### Junior · Repite el control con una prueba

```bash
# Selecciona el método que captura las dos salidas del servidor de prueba.
python3 -B -m unittest -v test_servicio.Contrato.test_red_y_privacidad
# Muestra cambios locales en archivos seguidos dentro del directorio actual.
git diff -- .
# Incluye archivos nuevos que aún no tienen seguimiento.
git status --short
```

La prueba usa un identificador inventado, captura tanto mensajes normales como errores, comprueba la longitud enviada y exige que el identificador no aparezca en los registros. La línea GET estado=200 asegura que el registro sigue funcionando. Una salida completamente vacía también ocultaría el identificador, pero sería menos útil.

### Intermedio · Amplía la cobertura

Añade en una copia una prueba de ruta desconocida con un marcador distinto. Comprueba cuerpo, cabeceras y ambos canales de registro. Documenta los límites. La prueba no observa el historial del navegador ni registros de un proxy externo. Revisa por separado el acceso a los archivos y su tiempo de conservación.

### Senior · Asigna responsables y riesgos pendientes

Para cada campo decide finalidad, acceso permitido, retención y procedimiento de eliminación. Comprueba que una ruta de error siga aplicando la misma minimización de datos que la ruta correcta. Asigna a una persona la revisión de cambios del formato de registro.

**Entrega.** Una matriz de dato, ubicación, riesgo, comprobación y medida. Usa únicamente evidencias sintéticas. Identifica al menos una ubicación que no cubran tus pruebas.

<a id="redes"></a>
## Redes · Distingue una respuesta de una conexión fallida

**Herramientas iniciales.** curl observa una conversación HTTP. El [cliente incluido](laboratorio/cliente.py) permite leer los pasos de la conexión y medir duración. [Wireshark](https://www.wireshark.org/docs/) permite inspeccionar una captura propia del laboratorio cuando necesites ver paquetes.

### Trainee · Identifica el origen de cada mensaje

Ejecuta `python3 -B cliente.py` en B con A activo. Conserva las tres filas. Detén A con Ctrl+C y repite en B. Si el puerto queda libre, el cliente informa rechazo de conexión. En ese caso no existe un estado HTTP que puedas sumar al total de respuestas 5xx.

### Junior · Lee el cliente línea a línea

1. HTTPConnection recibe una dirección, un puerto y un límite de espera. Crear el objeto prepara la conexión. request la abre y envía la petición cuando hace falta.
2. perf_counter proporciona un reloj para medir una diferencia. Se toma una lectura antes de enviar la petición y otra al terminar. La resta da segundos y multiplicar por mil da milisegundos.
3. getresponse obtiene estado y cabeceras. read consume el cuerpo. len aplicado a bytes permite comparar la cantidad recibida con Content-Length.
4. Los dos bloques except separan rechazo inmediato de espera agotada. El límite de socket se aplica a operaciones de espera y no garantiza un límite global de tres segundos para toda la función.
5. finally cierra el cliente incluso si ocurre un error. El ejemplo abre una conexión por petición y lee el cuerpo completo porque las respuestas locales son pequeñas.

### Intermedio · Contrasta tiempos con el transporte

Reinicia A. En B ejecuta la siguiente medición tres veces.

```bash
# -o envía el cuerpo a un destino que lo descarta. -w elige los indicadores impresos al final.
curl --noproxy 127.0.0.1 -sS -o /dev/null --max-time 3 -w 'estado=%{http_code} conexion=%{time_connect} primer_byte=%{time_starttransfer} total=%{time_total}\n' http://127.0.0.1:8765/resumen
```

curl muestra segundos acumulados desde el inicio. Para estimar el tramo posterior a la conexión y anterior al primer byte, resta time_connect de time_starttransfer. Esa diferencia incluye más trabajo que la ejecución del servidor. No es una medición aislada de su CPU.

Si dispones de Wireshark y autorización para observar tu propio equipo, elige la interfaz local de loopback, usa el filtro de captura `tcp port 8765`, inicia la captura, ejecuta una sola consulta sintética y detén la captura. Aplica el filtro de visualización `tcp.port == 8765`. Identifica puerto del cliente, puerto del servicio y sentido de la respuesta. Descarta la captura al terminar si ya no la necesitas.

### Senior · Define una señal útil

Diseña indicadores separados para conexiones fallidas, respuestas 5xx y tiempo de respuesta. Explica el denominador de cada indicador. Si se intentan diez conexiones, dos fallan antes de recibir respuesta y una de las ocho respuestas es 503, la proporción de fallos de conexión es 2/10 y la de 5xx entre respuestas es 1/8. Mezclarlas ocultaría el origen de la incidencia.

**Entrega.** Tres observaciones con el servicio activo, una tras detenerlo y una hipótesis que puedas comprobar. Finaliza el servidor local con Ctrl+C si sigue activo.
