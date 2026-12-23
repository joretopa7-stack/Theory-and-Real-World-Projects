<img src="../../recursos/PowerShell.svg" width="78" alt="PowerShell">

# PowerShell · Senior

[Índice de PowerShell](Guia_Completa_PowerShell.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Decisión de ingeniería para comparador de inventarios

En este nivel partes de [la solución de nivel Intermedio](03-Intermedio.md). Tu tarea es recomendar una opción con evidencia, especificar cómo cambiarla en producción y demostrar cómo volver atrás en un laboratorio.

## 1. Decide qué problema merece un cambio

Diseña una auditoría distribuida de solo lectura. Distingue una máquina sin datos de una máquina sin cambios y decide cómo retener informes sin exponer información de red.

### Análisis técnico

Un equipo que no responde no equivale a un inventario sin reglas. Conserva una marca temporal, versión del esquema y estado de recolección por máquina. Decide qué antigüedad máxima admite una comparación y cuándo marcar una fila como desactualizada.

**Regla que debes conservar.** Una fila con False no cuenta como activa. Si solo cambia el protocolo de TCP a UDP debe aparecer el cambio. Una fila duplicada no crea dos avisos.

Escribe dos propuestas. Para cada una anota dónde se procesan los datos, quién responde ante un error y cuál es el coste principal. Si las dos funcionan, define antes de medir qué mejora justificaría el coste de migrar.

## 2. Diseña una comparación repetible

| Ensayo | Preparación | Qué decidir |
| --- | --- | --- |
| Referencia | Ejecuta ambos diseños con web activa y old inactiva. | ¿Producen el mismo resultado para el contrato acordado? |
| Escala | Repite localmente el conjunto con 1, 10 y 100 copias dentro de un límite de recursos. | ¿Qué aumenta al crecer la entrada y qué debe mantenerse acotado? |
| Datos defectuosos | Introduce un único dato inválido entre dos muestras correctas. | ¿Rechazas el lote o conservas parte del trabajo? |
| Recuperación | Interrumpe una ejecución de práctica y reanuda desde el último punto conocido. | ¿Puedes detectar datos perdidos o procesados dos veces? |

Mide con la misma versión, entradas y equipo. Haz una ejecución de preparación y varias mediciones. Guarda el valor central, el peor observado y el tamaño de la muestra. Identifica cualquier resultado que cambie por cachés, compilación inicial o diferencias de configuración. No generalices una medición local a todos los entornos.

## 3. Lidera la revisión desde tu especialidad

### QA y automatización

**Evidencia de partida.** Con Pester comprueba inventarios vacíos, duplicados y cambios de una sola propiedad.

**Decisión a tu cargo.** Define qué pruebas bloquean la entrega y cuáles se ejecutan de forma periódica. Compara la versión anterior con la propuesta usando los mismos casos. Justifica qué diferencia constituye un defecto y cuándo detener el despliegue.

[Taller paso a paso](../../Herramientas.md#qa)

### Desarrollo backend

**Evidencia de partida.** Con ConvertTo-Json preserva los booleanos y publica el resultado como contrato de datos para otro proceso.

**Decisión a tu cargo.** Especifica la convivencia de versiones, el presupuesto de recursos y qué ocurre cuando se agota. Diseña una activación gradual y una vuelta a la versión anterior que mantenga los datos legibles.

[Taller paso a paso](../../Herramientas.md#backend)

### Ciberseguridad defensiva

**Evidencia de partida.** Con PSScriptAnalyzer revisa el script y demuestra que no contiene instrucciones para modificar el firewall.

**Decisión a tu cargo.** Dibuja las fronteras de confianza. Asigna a cada control una persona responsable, una evidencia y una fecha de revisión. Demuestra que durante una recuperación se mantiene el control de seguridad. La cadena False y el booleano falso representan valores distintos al convertir de forma implícita.

[Taller paso a paso](../../Herramientas.md#seguridad)

### Redes y diagnóstico

**Evidencia de partida.** Con Get-Member verifica tipos y con Compare-Object contrasta protocolo y dirección antes de concluir que dos reglas son equivalentes.

**Decisión a tu cargo.** Distingue los tiempos de cliente, transporte y aplicación. Elige una señal que permita atribuir un cambio de rendimiento al componente correcto. Explica qué harás si faltan mediciones o si el reloj de dos equipos difiere.

[Taller paso a paso](../../Herramientas.md#redes)

## 4. Redacta un registro de decisión

Crea un documento con estas secciones y sustituye las preguntas por tus resultados.

1. **Contexto.** ¿Qué problema observado en inventarios de reglas justifica intervenir?
2. **Alternativas.** ¿Qué aporta cada una, cuánto cuesta operarla y qué evidencia podría cambiar tu recomendación?
3. **Umbral de aceptación.** ¿Qué métrica, unidad, ventana y límite usarás? Un resultado incorrecto en el caso de referencia impide continuar aunque una alternativa sea más rápida.
4. **Despliegue de prueba.** ¿Qué conjunto pequeño usarás primero, qué compararás y quién puede detener la activación?
5. **Recuperación.** ¿Qué versión y datos conservarás, cómo los restaurarás y qué prueba confirmará la recuperación?
6. **Transferencia.** Deja un procedimiento que pueda ejecutar una persona Junior. Pídele que explique cada paso y corrige las ambigüedades.

**Criterio de cierre.** Presenta una recomendación, una razón para descartarla si las condiciones cambian y evidencia de un ensayo de regreso a la versión anterior. No basta con que el código compile.

[Volver a la ruta de PowerShell](Guia_Completa_PowerShell.md)
