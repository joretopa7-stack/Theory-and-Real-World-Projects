<img src="../../recursos/Sql.svg" width="78" alt="SQL con SQLite">

# SQL con SQLite · Ruta de aprendizaje

[Inicio](../../README.md) · [Antes de programar](../../Desde-cero.md) · [Herramientas profesionales](../../Herramientas.md)

SQL describe el resultado que necesitas obtener de una base de datos. Comienza calculando un valor sin tener que crear una tabla permanente. La consola sqlite3 envía las sentencias al motor SQLite.

## Elige el documento que corresponde a tu nivel

### [Trainee](01-Trainee.md)

Lee y modifica tu primer programa, [archivo de inicio](inicio.sql). Añade WHERE ms > 100 después de FROM tiempos y mueve el punto y coma al final. Predice el resultado de SUM y compara con el de COUNT.

### [Junior](02-Junior.md)

Detectar errores por servicio. Sigue el [código comentado](informe.sql) línea por línea, comprueba límites y ejecuta tres pruebas.

### [Intermedio](03-Intermedio.md)

Panel relacional con servicios sin eventos. Crea una tabla de servicios y relaciona sus identificadores con eventos. Usa LEFT JOIN y COUNT sobre el identificador del evento. Separa el filtro de intervalo del criterio para mostrar grupos.

### [Senior](04-Senior.md)

Compara calcular cada panel sobre filas originales con mantener resúmenes por periodo. Define retención, plan de migración, restauración de prueba y detección de agregados atrasados.

## Qué practicarás por especialidad

- **QA y automatización.** Con sqlite3 y transacciones comprueba integridad, restricciones, actualización y reversión de datos de prueba.
- **Desarrollo backend.** Con sqlite3 de Python usa consultas parametrizadas y verifica que una conexión nueva a memoria no herede tablas.
- **Ciberseguridad defensiva.** Con DB Browser revisa una copia local y registra qué usuarios del sistema pueden abrir el archivo de datos.
- **Redes y diagnóstico.** Con EXPLAIN QUERY PLAN estudia el coste de obtener los eventos de un servicio y separa tiempo de consulta de latencia de transporte.

Los niveles son orientativos. Para empezar desde cero sigue [Trainee](01-Trainee.md) y elige un solo perfil.
