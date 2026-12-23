<img src="../../recursos/Sql.svg" width="78" alt="SQL con SQLite">

# SQL con SQLite · Detectar errores por servicio

[Inicio](../../README.md) · [Código fuente](informe.sql) · [Referencia técnica](https://sqlite.org/lang.html) · [Proyectos integradores](../../Proyectos.md)

Queremos ver servicios con al menos dos errores de servidor. Un filtro aplicado demasiado pronto eliminaría las respuestas correctas y falsearía el total.

## 1. Prepara la sesión

**Entorno de referencia** — SQLite 3.37+. Instala la consola SQLite y verifica la versión. Los comandos con punto son propios de esa consola. Ejecuta la redirección desde Bash.

En una copia del repositorio abre Bash en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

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

## 5. Aplica el ejercicio a tu perfil

### QA y automatización

**sqlite3** · envuelve datos de prueba en una transacción y revierte al terminar. Compara el conjunto y el orden de las filas.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**Python sqlite3** · usa parámetros ? para los valores y prueba la consulta con un servicio sin eventos.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**DB Browser for SQLite** · abre una copia de pruebas y revisa restricciones. Define quién tiene permisos de lectura sobre el archivo en el sistema operativo.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**EXPLAIN QUERY PLAN** · estudia la consulta de un panel de disponibilidad. Separa errores HTTP de fallos DNS sin código de respuesta.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con SQL con SQLite

Añade una tabla servicios con api, web y pagos. Usa LEFT JOIN desde servicios hacia eventos y COUNT(eventos.id) para que pagos aparezca con cero. Retira HAVING para conservar grupos sin fallos.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Claves, restricciones, JOIN, NULL, agregaciones, CTE, funciones de ventana, transacciones, índices y planes.

[Volver al índice de las 14 guías](../../README.md)
