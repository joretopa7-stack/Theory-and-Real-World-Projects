<img src="../../recursos/MongoDB.svg" width="78" alt="MongoDB">

# MongoDB · Resumir incidencias sin guardar datos

[Inicio](../../README.md) · [Código fuente](informe.js) · [Referencia técnica](https://www.mongodb.com/docs/manual/) · [Proyectos integradores](../../Proyectos.md)

El flujo usa documentos literales en memoria. Interesan solo incidentes abiertos por servicio. Cada etapa transforma la salida de la anterior.

## 1. Prepara la sesión

**Entorno de referencia** — MongoDB 7+ local con mongosh 2. Inicia MongoDB Community en una máquina de práctica con acceso restringido a loopback. Instala mongosh por separado si el paquete no lo incluye.

En una copia del repositorio abre Bash en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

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

## 5. Aplica el ejercicio a tu perfil

### QA y automatización

**Compass** · prueba el flujo con documentos sintéticos y verifica cómo se agrupan los campos ausentes. Usa el shell para la etapa $documents.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**Driver oficial de Node.js** · reutiliza MongoClient y construye el filtro con campos permitidos. Limita el número de grupos devueltos.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**mongosh** · diseña un validador JSON Schema con servicio string y abierto bool. Prueba los tipos incorrectos en una base independiente.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**MongoDB Compass** · documenta host, puerto, TLS y tiempo de selección del servidor. Distingue un error de conexión de una consulta vacía.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con MongoDB

Añade prioridad a cada documento y agrupa por un _id compuesto de servicio y prioridad. Actualiza la impresión para acceder a fila._id.servicio y fila._id.prioridad. Dos prioridades distintas deben producir dos grupos.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — BSON, documentos embebidos, referencias, cursores, proyecciones, índices compuestos, agregación y validación de esquema.

[Volver al índice de las 14 guías](../../README.md)
