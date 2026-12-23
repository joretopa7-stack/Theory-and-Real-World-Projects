<img src="../../recursos/Bash.svg" width="78" alt="Bash">

# Bash · Senior

[Índice de Bash](Guia_Completa_Bash.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Decisión de ingeniería para supervisor de tareas locales

En este nivel partes de [la solución de nivel Intermedio](03-Intermedio.md). Tu tarea es recomendar una opción con evidencia, especificar cómo cambiarla en producción y demostrar cómo volver atrás en un laboratorio.

## 1. Decide qué problema merece un cambio

Evalúa cuándo migrar de Bash a un ejecutor con cola persistente. Incluye bloqueo de trabajos simultáneos, repetición segura y recuperación de un proceso interrumpido.

### Análisis técnico

Una interrupción tras escribir el resultado y antes de confirmar el trabajo puede repetir efectos. Diseña identificadores de ejecución y una operación que tolere repetición. Compara el coste de bloquear en una sola máquina con el de coordinar varios ejecutores.

**Regla que debes conservar.** Una tarea que termina normalmente cuenta una vez. Una espera agotada no se vuelve a contar como fallo general. Sin argumentos el informe muestra ceros.

Escribe dos propuestas. Para cada una anota dónde se procesan los datos, quién responde ante un error y cuál es el coste principal. Si las dos funcionan, define antes de medir qué mejora justificaría el coste de migrar.

## 2. Diseña una comparación repetible

| Ensayo | Preparación | Qué decidir |
| --- | --- | --- |
| Referencia | Ejecuta ambos diseños con estados 0, 124 y 2. | ¿Producen el mismo resultado para el contrato acordado? |
| Escala | Repite localmente el conjunto con 1, 10 y 100 copias dentro de un límite de recursos. | ¿Qué aumenta al crecer la entrada y qué debe mantenerse acotado? |
| Datos defectuosos | Introduce un único dato inválido entre dos muestras correctas. | ¿Rechazas el lote o conservas parte del trabajo? |
| Recuperación | Interrumpe una ejecución de práctica y reanuda desde el último punto conocido. | ¿Puedes detectar datos perdidos o procesados dos veces? |

Mide con la misma versión, entradas y equipo. Haz una ejecución de preparación y varias mediciones. Guarda el valor central, el peor observado y el tamaño de la muestra. Identifica cualquier resultado que cambie por cachés, compilación inicial o diferencias de configuración. No generalices una medición local a todos los entornos.

## 3. Lidera la revisión desde tu especialidad

### QA y automatización

**Evidencia de partida.** Con Bats verifica la salida, el estado del proceso y el comportamiento sin parámetros.

**Decisión a tu cargo.** Define qué pruebas bloquean la entrega y cuáles se ejecutan de forma periódica. Compara la versión anterior con la propuesta usando los mismos casos. Justifica qué diferencia constituye un defecto y cuándo detener el despliegue.

[Taller paso a paso](../../Herramientas.md#qa)

### Desarrollo backend

**Evidencia de partida.** Con GNU timeout diferencia el proceso que excedió el límite del que finalizó deliberadamente con 124.

**Decisión a tu cargo.** Especifica la convivencia de versiones, el presupuesto de recursos y qué ocurre cuando se agota. Diseña una activación gradual y una vuelta a la versión anterior que mantenga los datos legibles.

[Taller paso a paso](../../Herramientas.md#backend)

### Ciberseguridad defensiva

**Evidencia de partida.** Con ShellCheck revisa las comillas. Usa una entrada con espacios y confirma que se mantiene un argumento.

**Decisión a tu cargo.** Dibuja las fronteras de confianza. Asigna a cada control una persona responsable, una evidencia y una fecha de revisión. Demuestra que durante una recuperación se mantiene el control de seguridad. Un mismo número puede tener significados distintos según el programa.

[Taller paso a paso](../../Herramientas.md#seguridad)

### Redes y diagnóstico

**Evidencia de partida.** Con curl conserva en columnas distintas el resultado del cliente y el código de respuesta HTTP.

**Decisión a tu cargo.** Distingue los tiempos de cliente, transporte y aplicación. Elige una señal que permita atribuir un cambio de rendimiento al componente correcto. Explica qué harás si faltan mediciones o si el reloj de dos equipos difiere.

[Taller paso a paso](../../Herramientas.md#redes)

## 4. Redacta un registro de decisión

Crea un documento con estas secciones y sustituye las preguntas por tus resultados.

1. **Contexto.** ¿Qué problema observado en resultados de trabajos justifica intervenir?
2. **Alternativas.** ¿Qué aporta cada una, cuánto cuesta operarla y qué evidencia podría cambiar tu recomendación?
3. **Umbral de aceptación.** ¿Qué métrica, unidad, ventana y límite usarás? Un resultado incorrecto en el caso de referencia impide continuar aunque una alternativa sea más rápida.
4. **Despliegue de prueba.** ¿Qué conjunto pequeño usarás primero, qué compararás y quién puede detener la activación?
5. **Recuperación.** ¿Qué versión y datos conservarás, cómo los restaurarás y qué prueba confirmará la recuperación?
6. **Transferencia.** Deja un procedimiento que pueda ejecutar una persona Junior. Pídele que explique cada paso y corrige las ambigüedades.

**Criterio de cierre.** Presenta una recomendación, una razón para descartarla si las condiciones cambian y evidencia de un ensayo de regreso a la versión anterior. No basta con que el código compile.

[Volver a la ruta de Bash](Guia_Completa_Bash.md)
