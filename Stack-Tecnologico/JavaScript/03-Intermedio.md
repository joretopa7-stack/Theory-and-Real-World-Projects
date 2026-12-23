<img src="../../recursos/JavaScript.svg" width="78" alt="JavaScript">

# JavaScript · Intermedio

[Índice de JavaScript](Guia_Completa_JavaScript.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Contador por ruta normalizada

**Punto de partida.** Ejecuta primero [el ejercicio Junior](02-Junior.md) y conserva la salida. A partir de este nivel construirás una ampliación propia. Este documento contiene el enunciado, las decisiones que debes tomar y ejemplos para evaluar tu implementación.

## 1. Define el contrato

Convierte cada URL en una plantilla pública antes de sumar. Separa rutas externas, inválidas y desconocidas. Usa un Map con claves tomadas de una lista finita.

Escribe en una tabla cada dato de entrada, su tipo, la unidad si corresponde, el intervalo permitido y qué se devuelve si falta. Empieza con /pedidos, /pedidos?id=2 y /salud. Antes de programar, ten en cuenta lo siguiente. Eliminar consultas no oculta un identificador incrustado en la ruta.

## 2. Construye una prueba que pueda fallar

/pedidos/7 y /pedidos/8 suman dos bajo la misma plantilla. /pedidos/nuevo permanece aparte. Un origen externo nunca aparece entre las rutas locales.

1. Resuelve el ejemplo a mano. Guarda sus resultados como valores esperados independientes del programa.
2. Escribe primero el caso más pequeño en tu herramienta de pruebas. Comprueba que detecta el comportamiento que aún no implementaste.
3. Separa la entrada y la salida de la regla de cálculo. Así podrás probar la regla sin preparar toda la infraestructura.
4. Añade una entrada vacía, una en el límite y otra de tipo o formato inesperado. Registra el comportamiento que elegiste y la razón.
5. Ejecuta de nuevo los casos Junior. Si cambió una salida anterior, documenta si fue una decisión de contrato o una regresión.

## 3. Responsabilidades por perfil

### QA y automatización

Con node:test cubre consulta, fragmento, base relativa y URL mal formada sin depender de la red. Entrega un caso mínimo de fallo, el requisito afectado, los pasos para reproducirlo y la prueba que evita que vuelva a ocurrir.

[Taller paso a paso](../../Herramientas.md#qa)

### Desarrollo backend

Con Express registra la plantilla tras completar la respuesta y cuenta una sola vez las solicitudes canceladas. Entrega una interfaz documentada, un ejemplo de éxito y otro de rechazo. Explica dónde se valida la entrada y qué componente controla los recursos.

[Taller paso a paso](../../Herramientas.md#backend)

### Ciberseguridad defensiva

Con ESLint y una prueba de salida confirma que los datos de consulta no se copian a errores ni a métricas. Entrega una tabla con dato externo, riesgo, control, prueba del control y riesgo pendiente. Utiliza datos sintéticos y privilegios mínimos.

[Taller paso a paso](../../Herramientas.md#seguridad)

### Redes y diagnóstico

Con DevTools compara el puerto implícito con uno explícito diferente y explica la separación por origen. Entrega una traza con tiempos, origen de la medición y unidad. Separa lo que observaste de lo que supones sobre la causa.

[Taller paso a paso](../../Herramientas.md#redes)

## 4. Revisión de la entrega

Usa una carpeta de práctica independiente. Incluye instrucciones de ejecución, archivos de muestra y resultados. Desde la raíz de una copia Git puedes revisar tu trabajo con estas órdenes.

```bash
# Muestra archivos modificados y nuevos. Revisa si se coló algún registro local.
git status --short
# Muestra cambios en archivos ya conocidos por Git de esta tecnología.
git diff -- "Stack-Tecnologico/JavaScript/"
# Busca problemas de espacios en los cambios aún sin preparar.
git diff --check
```

Los archivos nuevos sin seguimiento aparecen en status y requieren una revisión aparte. La comprobación de espacios no ejecuta tus pruebas.

**Criterio de avance.** Otra persona debe poder repetir la prueba de la sección 2 y explicar cómo reaccionará el programa si la entrada es incorrecta. Documenta una limitación real y una alternativa para resolverla.

[Siguiente nivel · Senior](04-Senior.md)
