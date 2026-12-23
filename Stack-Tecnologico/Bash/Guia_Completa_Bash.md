<img src="../../recursos/Bash.svg" width="78" alt="Bash">

# Bash · Ruta de aprendizaje

[Inicio](../../README.md) · [Antes de programar](../../Desde-cero.md) · [Herramientas profesionales](../../Herramientas.md)

Bash es un intérprete de órdenes. Una variable suele contener texto. Para calcular con números se usa un contexto aritmético. Para trabajar con archivos es especialmente importante distinguir un argumento de varios.

## Elige el documento que corresponde a tu nivel

### [Trainee](01-Trainee.md)

Lee y modifica tu primer programa, [archivo de inicio](inicio.sh). Repite printf para una lista con for. Compara una variable vacía con otra sin definir y examina el estado de la última orden.

### [Junior](02-Junior.md)

Clasificar la salida de un proceso. Sigue el [código comentado](informe.sh) línea por línea, comprueba límites y ejecuta tres pruebas.

### [Intermedio](03-Intermedio.md)

Supervisor de tareas locales. Recibe cada argumento por separado con "$@". Ejecuta una tarea local con timeout y registra su estado antes de cualquier printf. Reserva la salida estándar para el resumen y la de error para diagnósticos.

### [Senior](04-Senior.md)

Evalúa cuándo migrar de Bash a un ejecutor con cola persistente. Incluye bloqueo de trabajos simultáneos, repetición segura y recuperación de un proceso interrumpido.

## Qué practicarás por especialidad

- **QA y automatización.** Con Bats verifica la salida, el estado del proceso y el comportamiento sin parámetros.
- **Desarrollo backend.** Con GNU timeout diferencia el proceso que excedió el límite del que finalizó deliberadamente con 124.
- **Ciberseguridad defensiva.** Con ShellCheck revisa las comillas. Usa una entrada con espacios y confirma que se mantiene un argumento.
- **Redes y diagnóstico.** Con curl conserva en columnas distintas el resultado del cliente y el código de respuesta HTTP.

Los niveles son orientativos. Para empezar desde cero sigue [Trainee](01-Trainee.md) y elige un solo perfil.
