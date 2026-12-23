<img src="../../recursos/Python.svg" width="78" alt="Python">

# Python · Senior

[Índice de Python](Guia_Completa_Python.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Decisión de ingeniería para informe por ventanas de cinco minutos

En este nivel partes de [la solución de nivel Intermedio](03-Intermedio.md). Tu tarea es recomendar una opción con evidencia, especificar cómo cambiarla en producción y demostrar cómo volver atrás en un laboratorio.

## 1. Decide qué problema merece un cambio

Compara una función que consume listas con un agregador incremental que acepta reenvíos. Decide qué identificador permite reconocer duplicados y cuánto tiempo conservarlo.

### Análisis técnico

Los porcentajes se reconstruyen desde numerador y denominador. Para eventos tardíos conserva la ventana a la que pertenece cada marca de tiempo y separa la fecha del evento de la de recepción. Define cuándo dejar de corregir periodos ya publicados.

**Regla que debes conservar.** Una ventana tiene 1 error en 1 respuesta y otra 0 en 99. El porcentaje global es 1 %, aunque promediar ambas tasas produciría 50 %.

Escribe dos propuestas. Para cada una anota dónde se procesan los datos, quién responde ante un error y cuál es el coste principal. Si las dos funcionan, define antes de medir qué mejora justificaría el coste de migrar.

## 2. Diseña una comparación repetible

| Ensayo | Preparación | Qué decidir |
| --- | --- | --- |
| Referencia | Ejecuta ambos diseños con 200, 499, 500 y 599. | ¿Producen el mismo resultado para el contrato acordado? |
| Escala | Repite localmente el conjunto con 1, 10 y 100 copias dentro de un límite de recursos. | ¿Qué aumenta al crecer la entrada y qué debe mantenerse acotado? |
| Datos defectuosos | Introduce un único dato inválido entre dos muestras correctas. | ¿Rechazas el lote o conservas parte del trabajo? |
| Recuperación | Interrumpe una ejecución de práctica y reanuda desde el último punto conocido. | ¿Puedes detectar datos perdidos o procesados dos veces? |

Mide con la misma versión, entradas y equipo. Haz una ejecución de preparación y varias mediciones. Guarda el valor central, el peor observado y el tamaño de la muestra. Identifica cualquier resultado que cambie por cachés, compilación inicial o diferencias de configuración. No generalices una medición local a todos los entornos.

## 3. Lidera la revisión desde tu especialidad

### QA y automatización

**Evidencia de partida.** Con pytest genera dos particiones de la misma lista y verifica que combinar contadores preserve la tasa.

**Decisión a tu cargo.** Define qué pruebas bloquean la entrega y cuáles se ejecutan de forma periódica. Compara la versión anterior con la propuesta usando los mismos casos. Justifica qué diferencia constituye un defecto y cuándo detener el despliegue.

[Taller paso a paso](../../Herramientas.md#qa)

### Desarrollo backend

**Evidencia de partida.** Con FastAPI separa la validación del cuerpo del cálculo y devuelve cantidades además del porcentaje.

**Decisión a tu cargo.** Especifica la convivencia de versiones, el presupuesto de recursos y qué ocurre cuando se agota. Diseña una activación gradual y una vuelta a la versión anterior que mantenga los datos legibles.

[Taller paso a paso](../../Herramientas.md#backend)

### Ciberseguridad defensiva

**Evidencia de partida.** Con Bandit y pruebas de entrada verifica límites de tamaño y ausencia de cabeceras privadas en excepciones.

**Decisión a tu cargo.** Dibuja las fronteras de confianza. Asigna a cada control una persona responsable, una evidencia y una fecha de revisión. Demuestra que durante una recuperación se mantiene el control de seguridad. Una desconexión sin respuesta HTTP debe contarse aparte.

[Taller paso a paso](../../Herramientas.md#seguridad)

### Redes y diagnóstico

**Evidencia de partida.** Con httpx registra por separado tiempo agotado, conexión rechazada y respuesta 503.

**Decisión a tu cargo.** Distingue los tiempos de cliente, transporte y aplicación. Elige una señal que permita atribuir un cambio de rendimiento al componente correcto. Explica qué harás si faltan mediciones o si el reloj de dos equipos difiere.

[Taller paso a paso](../../Herramientas.md#redes)

## 4. Redacta un registro de decisión

Crea un documento con estas secciones y sustituye las preguntas por tus resultados.

1. **Contexto.** ¿Qué problema observado en errores HTTP justifica intervenir?
2. **Alternativas.** ¿Qué aporta cada una, cuánto cuesta operarla y qué evidencia podría cambiar tu recomendación?
3. **Umbral de aceptación.** ¿Qué métrica, unidad, ventana y límite usarás? Un resultado incorrecto en el caso de referencia impide continuar aunque una alternativa sea más rápida.
4. **Despliegue de prueba.** ¿Qué conjunto pequeño usarás primero, qué compararás y quién puede detener la activación?
5. **Recuperación.** ¿Qué versión y datos conservarás, cómo los restaurarás y qué prueba confirmará la recuperación?
6. **Transferencia.** Deja un procedimiento que pueda ejecutar una persona Junior. Pídele que explique cada paso y corrige las ambigüedades.

**Criterio de cierre.** Presenta una recomendación, una razón para descartarla si las condiciones cambian y evidencia de un ensayo de regreso a la versión anterior. No basta con que el código compile.

[Volver a la ruta de Python](Guia_Completa_Python.md)
