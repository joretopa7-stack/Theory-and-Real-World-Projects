<img src="../../recursos/Bash.svg" width="78" alt="Bash">

# Bash · Intermedio

[Índice de Bash](Guia_Completa_Bash.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Supervisor de tareas locales

**Punto de partida.** Ejecuta primero [el ejercicio Junior](02-Junior.md) y conserva la salida. A partir de este nivel construirás una ampliación propia. Este documento contiene el enunciado, las decisiones que debes tomar y ejemplos para evaluar tu implementación.

## 1. Define el contrato

Recibe cada argumento por separado con "$@". Ejecuta una tarea local con timeout y registra su estado antes de cualquier printf. Reserva la salida estándar para el resumen y la de error para diagnósticos.

Escribe en una tabla cada dato de entrada, su tipo, la unidad si corresponde, el intervalo permitido y qué se devuelve si falta. Empieza con estados 0, 124 y 2. Antes de programar, ten en cuenta lo siguiente. Un mismo número puede tener significados distintos según el programa.

## 2. Construye una prueba que pueda fallar

Una tarea que termina normalmente cuenta una vez. Una espera agotada no se vuelve a contar como fallo general. Sin argumentos el informe muestra ceros.

1. Resuelve el ejemplo a mano. Guarda sus resultados como valores esperados independientes del programa.
2. Escribe primero el caso más pequeño en tu herramienta de pruebas. Comprueba que detecta el comportamiento que aún no implementaste.
3. Separa la entrada y la salida de la regla de cálculo. Así podrás probar la regla sin preparar toda la infraestructura.
4. Añade una entrada vacía, una en el límite y otra de tipo o formato inesperado. Registra el comportamiento que elegiste y la razón.
5. Ejecuta de nuevo los casos Junior. Si cambió una salida anterior, documenta si fue una decisión de contrato o una regresión.

## 3. Responsabilidades por perfil

### QA y automatización

Con Bats verifica la salida, el estado del proceso y el comportamiento sin parámetros. Entrega un caso mínimo de fallo, el requisito afectado, los pasos para reproducirlo y la prueba que evita que vuelva a ocurrir.

[Taller paso a paso](../../Herramientas.md#qa)

### Desarrollo backend

Con GNU timeout diferencia el proceso que excedió el límite del que finalizó deliberadamente con 124. Entrega una interfaz documentada, un ejemplo de éxito y otro de rechazo. Explica dónde se valida la entrada y qué componente controla los recursos.

[Taller paso a paso](../../Herramientas.md#backend)

### Ciberseguridad defensiva

Con ShellCheck revisa las comillas. Usa una entrada con espacios y confirma que se mantiene un argumento. Entrega una tabla con dato externo, riesgo, control, prueba del control y riesgo pendiente. Utiliza datos sintéticos y privilegios mínimos.

[Taller paso a paso](../../Herramientas.md#seguridad)

### Redes y diagnóstico

Con curl conserva en columnas distintas el resultado del cliente y el código de respuesta HTTP. Entrega una traza con tiempos, origen de la medición y unidad. Separa lo que observaste de lo que supones sobre la causa.

[Taller paso a paso](../../Herramientas.md#redes)

## 4. Revisión de la entrega

Usa una carpeta de práctica independiente. Incluye instrucciones de ejecución, archivos de muestra y resultados. Desde la raíz de una copia Git puedes revisar tu trabajo con estas órdenes.

```bash
# Muestra archivos modificados y nuevos. Revisa si se coló algún registro local.
git status --short
# Muestra cambios en archivos ya conocidos por Git de esta tecnología.
git diff -- "Stack-Tecnologico/Bash/"
# Busca problemas de espacios en los cambios aún sin preparar.
git diff --check
```

Los archivos nuevos sin seguimiento aparecen en status y requieren una revisión aparte. La comprobación de espacios no ejecuta tus pruebas.

**Criterio de avance.** Otra persona debe poder repetir la prueba de la sección 2 y explicar cómo reaccionará el programa si la entrada es incorrecta. Documenta una limitación real y una alternativa para resolverla.

[Siguiente nivel · Senior](04-Senior.md)
