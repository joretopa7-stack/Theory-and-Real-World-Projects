<img src="../../recursos/Dart.svg" width="78" alt="Dart">

# Dart · Ruta de aprendizaje

[Inicio](../../README.md) · [Antes de programar](../../Desde-cero.md) · [Herramientas profesionales](../../Herramientas.md)

Dart usa tipos y permite marcar explícitamente cuándo falta un dato. Empezaremos con mediciones que siempre son enteros. Más adelante permitirás datos nulos y decidirás qué descartar.

## Elige el documento que corresponde a tu nivel

### [Trainee](01-Trainee.md)

Lee y modifica tu primer programa, [archivo de inicio](inicio.dart). Crea una función que acepte String? y convierta texto mediante int.tryParse. Explica qué pasa con una cadena vacía.

### [Junior](02-Junior.md)

Distinguir datos ausentes de tiempos reales. Sigue el [código comentado](informe.dart) línea por línea, comprueba límites y ejecuta tres pruebas.

### [Intermedio](03-Intermedio.md)

Procesador de lecturas continuas. Consume un Stream de textos opcionales. Acumula suma, aceptados y descartados. Devuelve una media opcional sin retener el historial completo.

### [Senior](04-Senior.md)

Compara guardar toda la serie con una agregación incremental. Diseña una política para cancelar la suscripción, limitar colas y recuperar la conexión sin duplicar lecturas.

## Qué practicarás por especialidad

- **QA y automatización.** Con package:test verifica el cierre del flujo, la ausencia de muestras y los valores en el límite.
- **Desarrollo backend.** Con shelf devuelve promedio y descartes por separado. Conserva null en JSON cuando falten mediciones.
- **Ciberseguridad defensiva.** Con dart analyze elimina aserciones innecesarias de nulidad y valida tamaños antes de convertir.
- **Redes y diagnóstico.** Con HttpClient y Stopwatch separa el tiempo hasta cabeceras de la lectura completa y registra cancelaciones.

Los niveles son orientativos. Para empezar desde cero sigue [Trainee](01-Trainee.md) y elige un solo perfil.
