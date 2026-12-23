<img src="../../recursos/Sql.svg" width="78" alt="SQL con SQLite">

# SQL con SQLite · Trainee

[Índice de SQL con SQLite](Guia_Completa_SQL.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Empieza aquí

SQL describe el resultado que necesitas obtener de una base de datos. Comienza calculando un valor sin tener que crear una tabla permanente. La consola sqlite3 envía las sentencias al motor SQLite.

Si es tu primera vez, aprende [cómo abrir el editor, guardar un archivo y usar una terminal](../../Desde-cero.md). No necesitas conocer las otras tecnologías del repositorio. En esta sesión usa datos inventados y trabaja en una copia.

## 1. Prepara una sola herramienta

[Instalación y distribución oficial](https://www.sqlite.org/download.html)

En Ubuntu puedes instalar los paquetes con `sudo apt install sqlite3`. Comprueba `sqlite3 --version`. Puedes iniciar la consola interactiva con `sqlite3 :memory:`. El indicador sqlite> espera instrucciones SQL. Escribe `SELECT 2 + 3;` y espera 5. La orden `.quit` cierra la conexión y pierde los datos temporales. La redirección de la guía se escribe en Bash después de salir.

## 2. Escribe tu primer programa

Abre la carpeta **Stack-Tecnologico/Sql/** en el editor. Encontrarás [inicio.sql](inicio.sql) con el ejemplo resuelto. Para aprender a escribirlo, abre otra pestaña en blanco y reproduce cada línea sin copiar los números. Conserva el original para comparar.

```sql
WITH tiempos(ms) AS (
    VALUES (80), (120)
)
SELECT SUM(ms)
FROM tiempos;
```

## 3. Lee los símbolos y sigue los datos

**Línea 1** · `WITH tiempos(ms) AS (`

WITH da nombre a un conjunto que solo existe durante la sentencia. tiempos será su nombre y ms el de la única columna. AS abre la definición.

**Línea 2** · `VALUES (80), (120)`

Cada pareja de paréntesis representa una fila. La coma separa las dos filas. Los números se escriben sin comillas.

**Línea 3** · `)`

Cierra el conjunto temporal. Falta todavía la consulta que lo utiliza.

**Línea 4** · `SELECT SUM(ms)`

SELECT elige qué mostrar. SUM es una función de agregación que combina los valores de una columna en un único total.

**Línea 5** · `FROM tiempos;`

FROM indica dónde buscar la columna. El punto y coma termina la sentencia completa. Aunque SELECT se escribe primero, necesita las filas de tiempos para calcular la suma.

## 4. Ejecútalo y comprueba tu predicción

Abre Bash en la raíz del repositorio. La primera orden cambia a la carpeta de esta tecnología. La segunda ejecuta el archivo de referencia.

```bash
cd "Stack-Tecnologico/Sql"
sqlite3 :memory: < inicio.sql
```

:memory: crea una base temporal dentro del proceso. El signo menor que hace que Bash entregue el contenido del archivo a la entrada de sqlite3. El motor imprime las filas que devuelve SELECT.

**Resultado esperado**

```text
200
```

**Tu turno.** Sustituye SUM(ms) por COUNT(*) para ver el número de filas. Debe dar 2. Con AVG(ms) obtienes 100.0. Para practicar sin cambiar el original, guarda una copia en otra carpeta con el mismo nombre. Abre una terminal en esa carpeta y repite la segunda orden.

## 5. Fundamentos para seguir practicando

Los fragmentos de esta sección se leen en el contexto del programa anterior o en una copia de práctica. Cuando un ejemplo utiliza un nombre nuevo, comprueba que lo hayas declarado antes de ejecutarlo.

### Valores y tipos

En SQLite INTEGER almacena enteros y TEXT cadenas. `SELECT 2 + 3;` devuelve 5. NULL representa ausencia. Para comprobarla escribe IS NULL.

### Cómo tomar una decisión

`SELECT CASE WHEN 120 > 100 THEN 'lento' ELSE 'normal' END;` elige un texto según la comparación. El signo igual compara valores en una condición SQL.

### Cómo trabajar con varios datos

Una tabla tiene filas y columnas. `SELECT 80 UNION ALL SELECT 80;` devuelve dos filas iguales. UNION sin ALL eliminaría el duplicado. GROUP BY permite combinar filas por categoría.

### Cómo reutilizar una operación

`SELECT ABS(-3);` aplica una función a un valor. SUM combina muchas filas. `COUNT(*)` cuenta filas y COUNT(ms) excluye los valores NULL de ms.

### Prueba de comprensión

`SELECT 5 / 2;` devuelve 2 en SQLite cuando ambos valores son enteros. `SELECT 5.0 / 2;` devuelve 2.5. Verifica el tipo antes de calcular porcentajes.

## 6. Del primer programa al trabajo real

El próximo ejercicio trata sobre **filas de eventos**. Antes de programar analiza estos datos de práctica, tres respuestas de api y una de web. Elige uno de los cuatro perfiles. En este nivel basta con hacer las comprobaciones sobre papel.

### QA y automatización

Escribe una tabla con entrada, resultado esperado y observado. Empieza por el programa de arriba y después describe un caso límite para filas de eventos. Explica qué requisito determina tu respuesta.

[Taller paso a paso](../../Herramientas.md#qa)

### Desarrollo backend

Dibuja tres columnas. Anota los datos que llegan, la regla que aplicarías y el resultado que entregarías. Usa como entrada tres respuestas de api y una de web. Distingue un resultado válido de una entrada que deberías rechazar.

[Taller paso a paso](../../Herramientas.md#backend)

### Ciberseguridad defensiva

Marca qué datos de filas de eventos podrían proceder de una persona o de un archivo externo. Pregúntate qué conservarías en un registro de diagnóstico. Ten presente esta precaución. Un identificador repetido no debe contar dos veces la misma observación.

[Taller paso a paso](../../Herramientas.md#seguridad)

### Redes y diagnóstico

Distingue un dato ya guardado de una comunicación en vivo. En el ejercicio de filas de eventos identifica qué se puede demostrar con la muestra y qué requeriría observar una conexión real.

[Taller paso a paso](../../Herramientas.md#redes)

## 7. Seguridad y criterio para avanzar

Trabaja con una base en memoria mientras aprendes. Cuando los valores procedan de una aplicación usa parámetros en lugar de insertarlos en el texto de la consulta.

- [ ] Puedo explicar el resultado `200` sin ejecutar el programa.
- [ ] Cambié una entrada, predije el efecto y comprobé el resultado.
- [ ] Puedo explicar por qué importa esta precaución. Un identificador repetido no debe contar dos veces la misma observación.
- [ ] Resolví el reto de transición. Añade WHERE ms > 100 después de FROM tiempos y mueve el punto y coma al final de la condición. Predice el resultado de SUM y compara con el de COUNT.

[Siguiente nivel · Junior](02-Junior.md)
