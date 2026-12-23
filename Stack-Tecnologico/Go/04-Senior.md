<img src="../../recursos/Go.svg" width="78" alt="Go">

# Go · Senior

[Índice de Go](Guia_Completa_Go.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Decisión de ingeniería para clasificador por prefijos

En este nivel partes de [la solución de nivel Intermedio](03-Intermedio.md). Tu tarea es recomendar una opción con evidencia, especificar cómo cambiarla en producción y demostrar cómo volver atrás en un laboratorio.

## 1. Decide qué problema merece un cambio

Compara una lista lineal de prefijos con una estructura de búsqueda por bits. Planifica una actualización concurrente del inventario que permita volver a una versión conocida.

### Análisis técnico

Dos prefijos pueden contener una IP a la vez. La longitud del prefijo permite desempatar mediante la regla más específica. Prepara una nueva tabla completa antes de reemplazar la anterior y conserva una versión para diagnosticar decisiones concurrentes.

**Regla que debes conservar.** 10.0.0.7 y ::ffff:10.0.0.7 reciben igual clasificación. Una dirección válida fuera del inventario nunca se confunde con texto inválido.

Escribe dos propuestas. Para cada una anota dónde se procesan los datos, quién responde ante un error y cuál es el coste principal. Si las dos funcionan, define antes de medir qué mejora justificaría el coste de migrar.

## 2. Diseña una comparación repetible

| Ensayo | Preparación | Qué decidir |
| --- | --- | --- |
| Referencia | Ejecuta ambos diseños con 10.0.0.7, ::1 y mal. | ¿Producen el mismo resultado para el contrato acordado? |
| Escala | Repite localmente el conjunto con 1, 10 y 100 copias dentro de un límite de recursos. | ¿Qué aumenta al crecer la entrada y qué debe mantenerse acotado? |
| Datos defectuosos | Introduce un único dato inválido entre dos muestras correctas. | ¿Rechazas el lote o conservas parte del trabajo? |
| Recuperación | Interrumpe una ejecución de práctica y reanuda desde el último punto conocido. | ¿Puedes detectar datos perdidos o procesados dos veces? |

Mide con la misma versión, entradas y equipo. Haz una ejecución de preparación y varias mediciones. Guarda el valor central, el peor observado y el tamaño de la muestra. Identifica cualquier resultado que cambie por cachés, compilación inicial o diferencias de configuración. No generalices una medición local a todos los entornos.

## 3. Lidera la revisión desde tu especialidad

### QA y automatización

**Evidencia de partida.** Con testing y subpruebas compara prefijos superpuestos, bordes de red y direcciones IPv6.

**Decisión a tu cargo.** Define qué pruebas bloquean la entrega y cuáles se ejecutan de forma periódica. Compara la versión anterior con la propuesta usando los mismos casos. Justifica qué diferencia constituye un defecto y cuándo detener el despliegue.

[Taller paso a paso](../../Herramientas.md#qa)

### Desarrollo backend

**Evidencia de partida.** Con httptest simula peticiones válidas e inválidas y devuelve un 400 para formato y un resultado distinto para red desconocida.

**Decisión a tu cargo.** Especifica la convivencia de versiones, el presupuesto de recursos y qué ocurre cuando se agota. Diseña una activación gradual y una vuelta a la versión anterior que mantenga los datos legibles.

[Taller paso a paso](../../Herramientas.md#backend)

### Ciberseguridad defensiva

**Evidencia de partida.** Con govulncheck revisa dependencias y demuestra que una cabecera no confiable no cambia la identidad usada en decisiones de acceso.

**Decisión a tu cargo.** Dibuja las fronteras de confianza. Asigna a cada control una persona responsable, una evidencia y una fecha de revisión. Demuestra que durante una recuperación se mantiene el control de seguridad. Una dirección privada no demuestra identidad ni permiso de acceso.

[Taller paso a paso](../../Herramientas.md#seguridad)

### Redes y diagnóstico

**Evidencia de partida.** Con netip compara Contains antes y después de Unmap y anota las diferencias en IPv4 mapeada.

**Decisión a tu cargo.** Distingue los tiempos de cliente, transporte y aplicación. Elige una señal que permita atribuir un cambio de rendimiento al componente correcto. Explica qué harás si faltan mediciones o si el reloj de dos equipos difiere.

[Taller paso a paso](../../Herramientas.md#redes)

## 4. Redacta un registro de decisión

Crea un documento con estas secciones y sustituye las preguntas por tus resultados.

1. **Contexto.** ¿Qué problema observado en direcciones IP justifica intervenir?
2. **Alternativas.** ¿Qué aporta cada una, cuánto cuesta operarla y qué evidencia podría cambiar tu recomendación?
3. **Umbral de aceptación.** ¿Qué métrica, unidad, ventana y límite usarás? Un resultado incorrecto en el caso de referencia impide continuar aunque una alternativa sea más rápida.
4. **Despliegue de prueba.** ¿Qué conjunto pequeño usarás primero, qué compararás y quién puede detener la activación?
5. **Recuperación.** ¿Qué versión y datos conservarás, cómo los restaurarás y qué prueba confirmará la recuperación?
6. **Transferencia.** Deja un procedimiento que pueda ejecutar una persona Junior. Pídele que explique cada paso y corrige las ambigüedades.

**Criterio de cierre.** Presenta una recomendación, una razón para descartarla si las condiciones cambian y evidencia de un ensayo de regreso a la versión anterior. No basta con que el código compile.

[Volver a la ruta de Go](Guia_Completa_Go.md)
