<img src="../../recursos/Rust.svg" width="78" alt="Rust">

# Rust · Intermedio

[Índice de Rust](Guia_Completa_Rust.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Configuración tipada de destinos

**Punto de partida.** Ejecuta primero [el ejercicio Junior](02-Junior.md) y conserva la salida. A partir de este nivel construirás una ampliación propia. Este documento contiene el enunciado, las decisiones que debes tomar y ejemplos para evaluar tu implementación.

## 1. Define el contrato

Usa un enum para distinguir ausencia, formato, rango y permiso. Convierte a NonZeroU16 solo después del análisis y conserva el error original para diagnóstico interno.

Escribe en una tabla cada dato de entrada, su tipo, la unidad si corresponde, el intervalo permitido y qué se devuelve si falta. Empieza con 0, 443 y 65536. Antes de programar, ten en cuenta lo siguiente. Un número representable puede estar prohibido por la política de conexión.

## 2. Construye una prueba que pueda fallar

443 se admite en la lista de práctica. 0 es reservado, 65536 excede el rango y texto vacío tiene su propia categoría. No se abre ninguna conexión.

1. Resuelve el ejemplo a mano. Guarda sus resultados como valores esperados independientes del programa.
2. Escribe primero el caso más pequeño en tu herramienta de pruebas. Comprueba que detecta el comportamiento que aún no implementaste.
3. Separa la entrada y la salida de la regla de cálculo. Así podrás probar la regla sin preparar toda la infraestructura.
4. Añade una entrada vacía, una en el límite y otra de tipo o formato inesperado. Registra el comportamiento que elegiste y la razón.
5. Ejecuta de nuevo los casos Junior. Si cambió una salida anterior, documenta si fue una decisión de contrato o una regresión.

## 3. Responsabilidades por perfil

### QA y automatización

Con cargo test prueba cada variante de error y confirma que ninguna entrada inesperada termina en pánico. Entrega un caso mínimo de fallo, el requisito afectado, los pasos para reproducirlo y la prueba que evita que vuelva a ocurrir.

[Taller paso a paso](../../Herramientas.md#qa)

### Desarrollo backend

Con Serde separa la estructura de entrada de la configuración validada que usa el servicio. Entrega una interfaz documentada, un ejemplo de éxito y otro de rechazo. Explica dónde se valida la entrada y qué componente controla los recursos.

[Taller paso a paso](../../Herramientas.md#backend)

### Ciberseguridad defensiva

Con Clippy revisa llamadas que puedan provocar pánico y documenta por qué cada destino requiere una regla explícita. Entrega una tabla con dato externo, riesgo, control, prueba del control y riesgo pendiente. Utiliza datos sintéticos y privilegios mínimos.

[Taller paso a paso](../../Herramientas.md#seguridad)

### Redes y diagnóstico

Con SocketAddr muestra IPv4 e IPv6 y distingue la creación del objeto de la disponibilidad del servicio. Entrega una traza con tiempos, origen de la medición y unidad. Separa lo que observaste de lo que supones sobre la causa.

[Taller paso a paso](../../Herramientas.md#redes)

## 4. Revisión de la entrega

Usa una carpeta de práctica independiente. Incluye instrucciones de ejecución, archivos de muestra y resultados. Desde la raíz de una copia Git puedes revisar tu trabajo con estas órdenes.

```bash
# Muestra archivos modificados y nuevos. Revisa si se coló algún registro local.
git status --short
# Muestra cambios en archivos ya conocidos por Git de esta tecnología.
git diff -- "Stack-Tecnologico/Rust/"
# Busca problemas de espacios en los cambios aún sin preparar.
git diff --check
```

Los archivos nuevos sin seguimiento aparecen en status y requieren una revisión aparte. La comprobación de espacios no ejecuta tus pruebas.

**Criterio de avance.** Otra persona debe poder repetir la prueba de la sección 2 y explicar cómo reaccionará el programa si la entrada es incorrecta. Documenta una limitación real y una alternativa para resolverla.

[Siguiente nivel · Senior](04-Senior.md)
