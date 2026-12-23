<img src="../../recursos/Sql.svg" width="78" alt="SQL con SQLite">

# SQL con SQLite · Junior

[Índice de SQL con SQLite](Guia_Completa_SQL.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Detectar errores por servicio

[Inicio](../../README.md) · [Código fuente](informe.sql) · [Referencia técnica](https://sqlite.org/lang.html) · [Proyectos integradores](../../Proyectos.md)

Queremos ver servicios con al menos dos errores de servidor. Un filtro aplicado demasiado pronto eliminaría las respuestas correctas y falsearía el total.

## Antes de escribir código

Una tabla organiza datos en filas y columnas. Aquí una fila representa una respuesta HTTP y una columna indica el servicio. Necesitamos saber cuántas solicitudes recibió cada servicio y cuántas terminaron en error 5xx. Después queremos mostrar solo grupos con dos o más errores.

[Primeros pasos con la terminal](../../Desde-cero.md) · [Leer el programa por líneas](#recorrido) · [Seguridad](#seguridad) · [Prácticas profesionales](#perfiles)

## 1. Prepara la sesión

[Instalación y distribución oficial](https://www.sqlite.org/download.html)

En Ubuntu puedes instalar los paquetes con `sudo apt install sqlite3`. Comprueba `sqlite3 --version`. Puedes iniciar la consola interactiva con `sqlite3 :memory:`. El indicador sqlite> espera instrucciones SQL. Escribe `SELECT 2 + 3;` y espera 5. La orden `.quit` cierra la conexión y pierde los datos temporales. La redirección de la guía se escribe en Bash después de salir.

**Entorno de referencia** — SQLite 3.37+. Instala la consola SQLite y verifica la versión. Los comandos con punto son propios de esa consola. Ejecuta la redirección desde Bash.

En una copia del repositorio abre una terminal Bash nueva en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

```bash
# cd cambia el directorio de trabajo. Las comillas mantienen la ruta unida.
cd "Stack-Tecnologico/Sql"
# Consulta la versión instalada antes de interpretar errores del código.
sqlite3 --version
# Ejecuta el ejemplo de esta carpeta.
sqlite3 :memory: < informe.sql
```

El resultado esperado en la salida estándar es **api,3,2**. Si el intérprete no encuentra el archivo, ejecuta `pwd` para mostrar el directorio actual y `ls` para comprobar el nombre exacto.

## 2. Lee la sintaxis antes de ejecutar

Abre [informe.sql](informe.sql) en otra pestaña. Los números del recorrido corresponden a ese archivo, incluidos comentarios y espacios en blanco. El prefijo `--` inicia un comentario de una línea. Primero intenta predecir la salida. Después sigue cada paso en el orden indicado.

Escribe SELECT, FROM, WHERE, GROUP BY, HAVING y ORDER BY en ese orden cuando los necesites. Conceptualmente FROM construye las filas, WHERE las filtra, GROUP BY agrupa y HAVING selecciona grupos. La consola abre :memory: en RAM y la redirección < alimenta su entrada. .bail on detiene el lote ante errores y .mode csv separa columnas por comas.

```sql
-- Estas órdenes pertenecen a la consola sqlite3 y van sin punto y coma.
.bail on
.mode csv
-- STRICT comprueba la afinidad de tipos y CHECK restringe los estados.
CREATE TABLE eventos (
    id INTEGER PRIMARY KEY,
    servicio TEXT NOT NULL,
    estado INTEGER NOT NULL CHECK (estado BETWEEN 100 AND 599)
) STRICT;

-- Cada tupla respeta el orden de las columnas declaradas.
INSERT INTO eventos (id, servicio, estado) VALUES
    (1, 'api', 200), (2, 'api', 500), (3, 'api', 503), (4, 'web', 404);

-- COUNT cuenta todas las filas y SUM añade uno solo por error.
SELECT servicio, COUNT(*) AS total,
       SUM(CASE WHEN estado >= 500 THEN 1 ELSE 0 END) AS fallos
FROM eventos
GROUP BY servicio  -- Forma un grupo por nombre de servicio.
HAVING SUM(CASE WHEN estado >= 500 THEN 1 ELSE 0 END) >= 2
ORDER BY servicio; -- Orden determinista, incluso con varios grupos.
```

<a id="recorrido"></a>
### Qué ocurre desde el inicio hasta la salida

**Paso 1 · [Líneas 1-3](informe.sql#L1-L3)**

Dos guiones introducen un comentario. Las líneas que empiezan por punto pertenecen a la consola sqlite3. bail on detiene el lote ante un error y mode csv imprime columnas separadas por comas. Si usas otra interfaz SQL, ejecuta las sentencias que vienen después sin enviar estas órdenes al motor.

**Paso 2 · [Líneas 5-6](informe.sql#L5-L6)**

CREATE TABLE crea una estructura con nombre eventos. Los paréntesis contienen las columnas. id es un identificador entero. PRIMARY KEY impide repetir un identificador existente. En SQLite un INTEGER PRIMARY KEY puede asignarse automáticamente cuando se omite.

**Paso 3 · [Líneas 7-9](informe.sql#L7-L9)**

servicio guarda texto y estado un entero. NOT NULL impide ausencia. CHECK exige un rango con los extremos incluidos. STRICT restringe los tipos almacenados aunque admite ciertas conversiones sin pérdida. La coma separa definiciones y el punto y coma termina la sentencia.

**Paso 4 · [Líneas 12-13](informe.sql#L12-L13)**

INSERT INTO indica la tabla y enumera las columnas destino. Cada conjunto de tres valores se asigna en ese mismo orden. Las comillas simples delimitan texto. Ahora hay cuatro filas. Los identificadores 1, 2 y 3 corresponden a api y el 4 a web.

**Paso 5 · [Líneas 18-19](informe.sql#L18-L19)**

Aunque el texto de la consulta comienza por SELECT, resulta más fácil evaluar el origen primero. FROM selecciona la tabla y GROUP BY reúne filas con igual servicio. Imagina dos listas de estados, api con 200, 500, 503 y web con 404.

**Paso 6 · [Líneas 16-17](informe.sql#L16-L17)**

COUNT(*) cuenta todas las filas del grupo. CASE comprueba cada estado y entrega 1 o 0. SUM acumula los indicadores. La restricción de tabla ya excluyó estados superiores a 599. AS asigna nombres a las columnas de salida. Antes del filtro tendrías api con 3 y 2, y web con 1 y 0.

**Paso 7 · [Líneas 20-21](informe.sql#L20-L21)**

HAVING examina resultados de grupos completos. Solo api alcanza el mínimo. ORDER BY hace previsible el orden cuando hay varios grupos. Si usaras WHERE estado >= 500 antes de agrupar, perderías el 200 y el total de api pasaría de tres a dos.

### Cinco expresiones para practicar

Lee cada fragmento en su contexto. Algunas filas usan variables declaradas en las anteriores. Son piezas de sintaxis para integrar en el ejemplo después de insertar los datos.

| Sintaxis | Qué hace y cuándo usarla |
| --- | --- |
| `SELECT 503 / 100 AS familia;` | En SQLite la división de esos dos enteros devuelve 5. |
| `SELECT DISTINCT servicio FROM eventos;` | Elimina duplicados de la proyección. No garantiza orden. |
| `SELECT id FROM eventos WHERE estado >= 500 ORDER BY id;` | Filtra filas antes de ordenar. Resultado 2 y 3. |
| `SELECT COUNT(*) FROM eventos WHERE estado IS NULL;` | Comprueba ausencia con IS NULL. La restricción de la tabla garantiza cero. |
| `SELECT servicio, MAX(estado) FROM eventos GROUP BY servicio;` | Calcula un máximo por grupo. El mayor código no necesariamente indica el incidente más grave. |

### Sigue los valores a mano

api reúne 3 filas y suma 0 + 1 + 1. web reúne una fila y suma 0. HAVING elimina web. El orden final es servicio, total y fallos.

### Decisión de diseño

COUNT(*) incluye la fila extendida con NULL que crea un LEFT JOIN sin coincidencias. COUNT(columna) ignora los NULL. Un filtro sobre la tabla derecha en WHERE puede eliminar los servicios que buscabas conservar.

## 3. Comprueba los límites

Cambia 503 por 499 → ninguna fila. Inserta un id repetido → error de clave primaria. Usa 600 → falla CHECK. Si ves api,2,2 probablemente filtraste antes de agrupar.

En el archivo original ubica `503`. Para cada fila comienza desde el original y cambia únicamente ese fragmento. El símbolo ↵ representa un salto de línea.

| Prueba | Sustitución | Salida esperada |
| --- | --- | --- |
| Control | `503` | `api,3,2` |
| A | `499` | Sin líneas |
| B | `500` | `api,3,2` |

El [verificador](../../verificar.py) automatiza las tres ejecuciones a partir de [casos.json](../../casos.json). Usa Python 3.10+ como herramienta auxiliar con SQLite 3.37+ y omite las dos órdenes exclusivas de la consola. Ejecuta desde la carpeta de esta guía.

```bash
# ../.. sube dos niveles. El argumento final selecciona la clave del archivo de casos.
python3 ../../verificar.py Sql
```

Espera tres líneas que comienzan por `OK`. Si editaste la entrada de forma manual, restaura el fragmento de control antes de ejecutar las pruebas. Un error de coincidencia indica que cambió el texto que el verificador busca.

<a id="seguridad"></a>
### Seguridad · Separar datos de instrucciones

**Qué podría salir mal.** El texto SQL indica qué operación realizar. Un valor que escribe un cliente debe llegar como dato independiente de la instrucción. Un parámetro sirve para un valor. Las columnas de ordenación se eligen entre nombres fijos aprobados por la aplicación.

**Cómo comprobarlo en una copia.** En una conexión Python que ya tenga la tabla usa `conexion.execute("SELECT COUNT(*) FROM eventos WHERE servicio = ?", ("api",)).fetchone()`. El interrogante representa el valor enlazado. La coma después de api crea una tupla de un elemento. Espera (3,). Prueba después un nombre ficticio con apóstrofo y espera (0,).

**Qué queda por proteger.** Proteger la consulta no sustituye la autorización. SQLite depende de los permisos del archivo y del proceso. Las restricciones de tabla siguen siendo necesarias cuando otro programa inserta filas. No guardes datos personales en el laboratorio.

## 4. Practica con las herramientas

### Primera comprobación

```bash
sqlite3 :memory: "SELECT sqlite_version();"
```

El argumento entre comillas llega como una única sentencia. sqlite_version() informa del motor. La conexión recién abierta no conserva tablas de la ejecución anterior.

### Siguiente paso

```bash
sqlite3 -header -column :memory: "SELECT 1 AS disponible;"
```

-header imprime encabezados y -column alinea valores. La consulta crea una columna calculada de nombre disponible sin abrir una tabla persistente.

<a id="perfiles"></a>
## 5. Aplica el ejercicio a tu perfil

Elige un perfil. Empieza por su taller común con herramientas básicas y pasa después a la práctica específica. Los ejemplos de integración presuponen el proyecto o paquete que se menciona. Las pruebas de la sección 3 son independientes de estas ampliaciones.

### QA y automatización

**sqlite3** · envuelve datos de prueba en una transacción y revierte al terminar. Compara el conjunto y el orden de las filas.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#qa)

**Práctica con Consola sqlite3.** Abre `sqlite3 :memory:` y ejecuta `.read informe.sql`. Escribe `BEGIN;`, después `INSERT INTO eventos VALUES (5,'web',500);` y `SELECT COUNT(*) FROM eventos;`. Debes obtener 5. Con `ROLLBACK;` y la misma consulta vuelve a 4. Sal con .quit. Usa una misma conexión para conservar las tablas.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**Python sqlite3** · usa parámetros ? para los valores y prueba la consulta con un servicio sin eventos.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#backend)

**Práctica con Python sqlite3.** Abre verificar.py y localiza ejecutar. Identifica la línea que abre memoria, la que prepara el esquema y la que lee filas. Dentro del bloque try, tras executescript, puedes probar la consulta parametrizada en una copia. Usa parámetros para datos externos y reserva executescript para el esquema fijo de confianza.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**DB Browser for SQLite** · abre una copia de pruebas y revisa restricciones. Define quién tiene permisos de lectura sobre el archivo en el sistema operativo.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#seguridad)

**Práctica con DB Browser for SQLite.** En la consola de práctica con la tabla cargada usa `.backup practica.db` con un nombre nuevo. Abre esa copia desde DB Browser, entra en Estructura y revisa la definición de eventos. Comprueba que aparezcan CHECK y NOT NULL. Cierra sin guardar alteraciones.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**EXPLAIN QUERY PLAN** · estudia la consulta de un panel de disponibilidad. Separa errores HTTP de fallos DNS sin código de respuesta.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#redes)

**Práctica con EXPLAIN QUERY PLAN.** En la misma sesión ejecuta `EXPLAIN QUERY PLAN SELECT * FROM eventos WHERE servicio='api';`. Busca SCAN. Crea `CREATE INDEX idx_servicio ON eventos(servicio);` y repite. El motor podría elegir SEARCH o seguir recorriendo la tabla. El plan explica el acceso a los registros del panel, no mide latencia de red.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual de SQL con SQLite

Añade una tabla servicios con api, web y pagos. Usa LEFT JOIN desde servicios hacia eventos y COUNT(eventos.id) para que pagos aparezca con cero. Retira HAVING para conservar grupos sin fallos.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Claves, restricciones, JOIN, NULL, agregaciones, CTE, funciones de ventana, transacciones, índices y planes.

[Volver al índice de las 14 guías](../../README.md)

## Antes de pasar a Intermedio

- [ ] Expliqué cada paso y reproduje los tres casos sin cambiar el archivo de referencia.
- [ ] Completé la práctica de mi perfil y guardé el resultado junto con la versión de la herramienta.
- [ ] Puedo justificar la siguiente decisión. Un identificador repetido no debe contar dos veces la misma observación.

[Continuar con Panel relacional con servicios sin eventos](03-Intermedio.md)
