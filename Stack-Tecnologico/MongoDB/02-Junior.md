<img src="../../recursos/MongoDB.svg" width="78" alt="MongoDB">

# MongoDB · Junior

[Índice de MongoDB](Guia_Completa_MongoDB.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Resumir incidencias sin guardar datos

[Inicio](../../README.md) · [Código fuente](informe.js) · [Referencia técnica](https://www.mongodb.com/docs/manual/) · [Proyectos integradores](../../Proyectos.md)

El flujo usa documentos literales en memoria. Interesan solo incidentes abiertos por servicio. Cada etapa transforma la salida de la anterior.

## Antes de escribir código

MongoDB guarda documentos, conjuntos de campos con nombre y valor. Una colección suele contener muchos documentos. En este ejercicio la primera etapa crea tres documentos temporales dentro de una consulta. No es necesario poblar ninguna colección.

[Primeros pasos con la terminal](../../Desde-cero.md) · [Leer el programa por líneas](#recorrido) · [Seguridad](#seguridad) · [Prácticas profesionales](#perfiles)

## 1. Prepara la sesión

[Instalación y distribución oficial](https://www.mongodb.com/docs/manual/installation/)

Instala MongoDB Community y mongosh desde el sitio oficial para tu sistema. mongod es el servidor que procesa las consultas y mongosh el cliente que las envía. Con la instalación oficial de paquetes sobre Linux con systemd consulta `systemctl status mongod`. Si es tu laboratorio local y el servicio está instalado pero detenido, `sudo systemctl start mongod` lo inicia. Comprueba el ping de la sección 4 antes de ejecutar el archivo. No abras el puerto a otras máquinas.

**Entorno de referencia** — MongoDB 7+ local con mongosh 2. Inicia MongoDB Community en una máquina de práctica con acceso restringido a loopback. Instala mongosh por separado si el paquete no lo incluye.

En una copia del repositorio abre una terminal Bash nueva en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

```bash
# cd cambia el directorio de trabajo. Las comillas mantienen la ruta unida.
cd "Stack-Tecnologico/MongoDB"
# Consulta la versión instalada antes de interpretar errores del código.
mongosh --version
# Ejecuta el ejemplo de esta carpeta.
mongosh "mongodb://127.0.0.1:27017/laboratorio" --quiet --file informe.js
```

El resultado esperado en la salida estándar es **api 2**. Si el intérprete no encuentra el archivo, ejecuta `pwd` para mostrar el directorio actual y `ls` para comprobar el nombre exacto.

## 2. Lee la sintaxis antes de ejecutar

Abre [informe.js](informe.js) en otra pestaña. Los números del recorrido corresponden a ese archivo, incluidos comentarios y espacios en blanco. En el código, `//` inicia un comentario de una línea. Primero intenta predecir la salida. Después sigue cada paso en el orden indicado.

El arreglo externo ordena las etapas. Cada objeto contiene un operador de etapa y su configuración. `"$servicio"` refiere al campo, mientras que `"servicio"` sería una constante. La URI elige servidor local, puerto y base. --quiet reduce los mensajes y --file carga el script. Necesitas un servidor local iniciado. $documents evita crear o borrar colecciones.

```js
// db.aggregate ejecuta una agregación a nivel de base de datos.
const filas = db.aggregate([
  // $documents genera la entrada sin crear una colección persistente.
  { $documents: [
    { servicio: "api", abierto: true },
    { servicio: "web", abierto: false },
    { servicio: "api", abierto: true }
  ] },
  // $match conserva únicamente documentos con el booleano verdadero.
  { $match: { abierto: true } },
  // $servicio lee el campo. $sum añade una unidad por documento.
  { $group: { _id: "$servicio", total: { $sum: 1 } } },
  // -1 ordena de mayor a menor y 1 resuelve empates por nombre.
  { $sort: { total: -1, _id: 1 } }
]);
// Recorre el cursor e imprime solo los dos campos del informe.
filas.forEach(fila => print(fila._id + " " + fila.total));
```

<a id="recorrido"></a>
### Qué ocurre desde el inicio hasta la salida

**Paso 1 · [Línea 2](informe.js#L2)**

El archivo lo interpreta mongosh. La variable db representa la base elegida al conectar. El punto selecciona aggregate. El paréntesis abre la llamada y el corchete inicia una lista de etapas. Cada etapa recibe los documentos que deja la anterior.

**Paso 2 · [Líneas 4-8](informe.js#L4-L8)**

Las llaves crean un objeto. La clave $documents indica la operación y los dos puntos introducen su valor, un arreglo de tres documentos. Cada documento tiene un texto servicio y un booleano abierto. true y false sin comillas son valores lógicos. La coma separa elementos vecinos.

**Paso 3 · [Línea 10](informe.js#L10)**

$match deja pasar documentos que cumplen el filtro. El objeto interior solicita abierto igual al booleano true. Quedan los dos documentos de api. La entrada web desaparece antes del recuento, por lo que no se genera un grupo de cero para ella.

**Paso 4 · [Línea 12](informe.js#L12)**

$group reúne documentos con el mismo identificador de grupo. La cadena "$servicio" lee el valor de ese campo. Sin el dólar, la palabra servicio sería una etiqueta constante. El acumulador $sum recibe el número 1 por cada coincidencia. El resultado tiene _id igual a api y total igual a 2.

**Paso 5 · [Líneas 14-15](informe.js#L14-L15)**

$sort ordena primero por total descendente, indicado por -1. Si dos valores empatan usa _id ascendente, indicado por 1. El corchete cierra el arreglo de etapas, el paréntesis cierra la llamada y el punto y coma termina la instrucción.

**Paso 6 · [Línea 17](informe.js#L17)**

filas permite recorrer resultados mediante un cursor. forEach recibe una función de flecha. Para cada fila, el punto consulta los campos. El espacio entre comillas fuerza una concatenación textual y separa la clave del total. print produce una línea por grupo.

### Cinco expresiones para practicar

Lee cada fragmento en su contexto. Algunas filas usan variables declaradas en las anteriores. Son piezas de sintaxis para integrar en el ejemplo como etapas consecutivas de un nuevo arreglo de agregación.

| Sintaxis | Qué hace y cuándo usarla |
| --- | --- |
| `{ $documents: [{ ms: 30 }, { ms: 10 }] }` | Genera dos documentos al principio de db.aggregate. |
| `{ $match: { ms: { $gte: 10 } } }` | Acepta tiempos mayores o iguales a diez. |
| `{ $project: { ms: 1, _id: 0 } }` | Conserva ms y omite el identificador. |
| `{ $group: { _id: null, media: { $avg: "$ms" } } }` | Usa una sola clave para calcular la media del conjunto, 20. |
| `{ $limit: 1 }` | Entrega como máximo un documento. Si necesitas el primero según una prioridad, ordena antes. |

### Sigue los valores a mano

Entran tres documentos. $match descarta el de web. Los dos documentos restantes tienen la misma clave api y aportan una unidad cada uno.

### Decisión de diseño

En colecciones persistentes, filtrar pronto reduce el trabajo de las etapas posteriores. Un índice puede ayudar al primer filtro sobre la colección. En este ejercicio la fuente literal no consulta ningún índice.

## 3. Comprueba los límites

Abre el incidente web → una segunda línea web 1. Usa "true" como texto → no coincide con el booleano. Quita servicio a un documento abierto y observa el grupo null.

En el archivo original ubica `abierto: false`. Para cada fila comienza desde el original y cambia únicamente ese fragmento. El símbolo ↵ representa un salto de línea.

| Prueba | Sustitución | Salida esperada |
| --- | --- | --- |
| Control | `abierto: false` | `api 2` |
| A | `abierto: true` | `api 2 ↵ web 1` |
| B | `abierto: "true"` | `api 2` |

El [verificador](../../verificar.py) automatiza las tres ejecuciones a partir de [casos.json](../../casos.json). Usa Python 3.10+ como herramienta auxiliar. Ejecuta desde la carpeta de esta guía.

```bash
# ../.. sube dos niveles. El argumento final selecciona la clave del archivo de casos.
python3 ../../verificar.py MongoDB
```

Espera tres líneas que comienzan por `OK`. Si editaste la entrada de forma manual, restaura el fragmento de control antes de ejecutar las pruebas. Un error de coincidencia indica que cambió el texto que el verificador busca.

<a id="seguridad"></a>
### Seguridad · Filtros construidos por el servidor

**Qué podría salir mal.** Un filtro es un objeto con instrucciones para la base de datos. Si aceptas una estructura arbitraria del cliente pierdes el control de campos y operadores. Define en el servidor qué etapas existen y valida cada valor según el contrato.

**Cómo comprobarlo en una copia.** En una copia cambia un true de api por el texto "true". El total baja a uno. En el límite de entrada de una API exige `typeof abierto === "boolean"` y comunica un error explícito para el texto. Que el filtro descarte un valor incorrecto no significa que se haya corregido el documento.

**Qué queda por proteger.** Utiliza credenciales con permisos mínimos para el servicio. Conserva la conexión local para practicar y no pongas contraseñas en el historial. En una colección persistente añade validación de esquema y controla cuánto trabajo puede realizar cada consulta.

## 4. Practica con las herramientas

### Primera comprobación

```bash
mongosh "mongodb://127.0.0.1:27017/laboratorio" --quiet --eval "db.runCommand({ping:1})"
```

--eval ejecuta una expresión en el shell. ping solicita una respuesta del servidor. ok igual a 1 confirma la comunicación, sin demostrar permisos de escritura.

### Siguiente paso

```bash
mongosh "mongodb://127.0.0.1:27017/laboratorio" --quiet --eval "db.version()"
```

Solicita al servidor su versión. Compárala con mongosh --version, que identifica el cliente. Si se exige autenticación usa el mecanismo seguro configurado por tu administrador.

<a id="perfiles"></a>
## 5. Aplica el ejercicio a tu perfil

Elige un perfil. Empieza por su taller común con herramientas básicas y pasa después a la práctica específica. Los ejemplos de integración presuponen el proyecto o paquete que se menciona. Las pruebas de la sección 3 son independientes de estas ampliaciones.

### QA y automatización

**Compass** · prueba el flujo con documentos sintéticos y verifica cómo se agrupan los campos ausentes. Usa el shell para la etapa $documents.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#qa)

**Práctica con mongosh.** Comenta temporalmente la etapa $group y la etapa $sort en una copia. Sustituye la línea final por `filas.forEach(fila => printjson(fila));`. Ejecuta la copia y cuenta dos documentos abiertos. Restaura el agrupamiento para observar cómo cambia la forma de los campos.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**Driver oficial de Node.js** · reutiliza MongoClient y construye el filtro con campos permitidos. Limita el número de grupos devueltos.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#backend)

**Práctica con Driver de Node.js.** En un proyecto con el paquete mongodb crea un MongoClient al arrancar el servicio. Sobre la base seleccionada llama a db.aggregate con las etapas del ejemplo. En este conjunto pequeño usa await con toArray para devolver la lista y cierra el cliente al terminar el proceso. Para resultados grandes limita o recorre el cursor.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**mongosh** · diseña un validador JSON Schema con servicio string y abierto bool. Prueba los tipos incorrectos en una base independiente.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#seguridad)

**Práctica con Compass.** En una base local de práctica selecciona una colección desechable y abre Validation. En el esquema exige servicio de tipo string y abierto de tipo bool. Prueba dos documentos que solo difieran en usar true o "true". Comprueba el rechazo y recuerda que el flujo literal de esta guía no escribe en esa colección.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**MongoDB Compass** · documenta host, puerto, TLS y tiempo de selección del servidor. Distingue un error de conexión de una consulta vacía.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#redes)

**Práctica con mongosh y diagnóstico.** Ejecuta la comprobación ping de la sección 4 y después la verificación de versión. Un tiempo agotado antes de seleccionar servidor apunta a la conexión o a la disponibilidad. Una respuesta correcta con cero documentos apunta a los filtros o a los datos. Registra ambos resultados por separado.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con MongoDB

Añade prioridad a cada documento y agrupa por un _id compuesto de servicio y prioridad. Actualiza la impresión para acceder a fila._id.servicio y fila._id.prioridad. Dos prioridades distintas deben producir dos grupos.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — BSON, documentos embebidos, referencias, cursores, proyecciones, índices compuestos, agregación y validación de esquema.

[Volver al índice de las 14 guías](../../README.md)

## Antes de pasar a Intermedio

- [ ] Expliqué cada paso y reproduje los tres casos sin cambiar el archivo de referencia.
- [ ] Completé la práctica de mi perfil y guardé el resultado junto con la versión de la herramienta.
- [ ] Puedo justificar la siguiente decisión. Texto y booleanos requieren validación distinta.

[Continuar con Tablero por servicio y prioridad](03-Intermedio.md)
