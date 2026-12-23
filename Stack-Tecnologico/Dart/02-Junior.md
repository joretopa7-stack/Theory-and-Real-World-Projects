<img src="../../recursos/Dart.svg" width="78" alt="Dart">

# Dart · Junior

[Índice de Dart](Guia_Completa_Dart.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Distinguir datos ausentes de tiempos reales

[Inicio](../../README.md) · [Código fuente](informe.dart) · [Referencia técnica](https://dart.dev/language) · [Proyectos integradores](../../Proyectos.md)

Un dispositivo entrega tiempos en texto. El valor cero es válido y una lectura ausente no debe reducir artificialmente la media.

## Antes de escribir código

Una aplicación recibe mediciones opcionales. El número cero es una lectura válida mientras que un texto ilegible representa ausencia de una medición útil. El promedio debe dividirse entre la cantidad de lecturas aceptadas.

[Primeros pasos con la terminal](../../Desde-cero.md) · [Leer el programa por líneas](#recorrido) · [Seguridad](#seguridad) · [Prácticas profesionales](#perfiles)

## 1. Prepara la sesión

[Instalación y distribución oficial](https://dart.dev/get-dart)

Instala el SDK de Dart 3 siguiendo las instrucciones de tu plataforma. Comprueba `dart --version` en otra terminal. El SDK incluye el ejecutor, el formateador y el analizador. Si ya usas Flutter comprueba primero la versión de Dart que trae para evitar dos instalaciones que compitan en la ruta.

**Entorno de referencia** — Dart SDK 3. Instala Dart SDK. El ejemplo usa únicamente dart:core, que se importa automáticamente.

En una copia del repositorio abre una terminal Bash nueva en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

```bash
# cd cambia el directorio de trabajo. Las comillas mantienen la ruta unida.
cd "Stack-Tecnologico/Dart"
# Consulta la versión instalada antes de interpretar errores del código.
dart --version
# Ejecuta el ejemplo de esta carpeta.
dart run informe.dart
```

El resultado esperado en la salida estándar es **15.0 ms**. Si el intérprete no encuentra el archivo, ejecuta `pwd` para mostrar el directorio actual y `ls` para comprobar el nombre exacto.

## 2. Lee la sintaxis antes de ejecutar

Abre [informe.dart](informe.dart) en otra pestaña. Los números del recorrido corresponden a ese archivo, incluidos comentarios y espacios en blanco. En el código, `//` inicia un comentario de una línea. Primero intenta predecir la salida. Después sigue cada paso en el orden indicado.

`tipo función(tipo argumento)` coloca el retorno antes del nombre. `final` fija la referencia después de asignarla. `=>` devuelve la expresión de una función breve. El argumento nombrado radix fija la base. dart run ejecuta el punto de entrada main.

```dart
// int? permite devolver un entero o null.
int? leer(String? texto) {
  if (texto == null) return null; // A partir de aquí texto es String.
  final ms = int.tryParse(texto.trim(), radix: 10); // Base decimal.
  if (ms == null || ms < 0) return null; // Filtra conversiones fallidas.
  return ms;
}

void main() {
  // El tipo de los elementos admite datos ausentes.
  final datos = <String?>[' 30 ', null, '0', '-1', 'error'];
  // map aplica leer. whereType conserva enteros. toList evalúa una vez.
  final tiempos = datos.map(leer).whereType<int>().toList();
  if (tiempos.isEmpty) {
    print('sin datos');
    return; // Evita dividir entre cero.
  }
  // fold empieza en cero y acumula cada lectura.
  final suma = tiempos.fold<int>(0, (total, ms) => total + ms);
  print('${suma / tiempos.length} ms'); // Interpola el resultado decimal.
}
```

<a id="recorrido"></a>
### Qué ocurre desde el inicio hasta la salida

**Paso 1 · [Líneas 9-11](informe.dart#L9-L11)**

main inicia el programa. void indica que no entrega un resultado al llamador. `final` permite asignar datos una sola vez. Dentro de los ángulos String? significa que cada elemento puede ser texto o null. Las comillas de '0' indican que aún no tenemos el entero cero.

**Paso 2 · [Línea 13](informe.dart#L13)**

Empieza por datos.map(leer). Se pasa la función sin paréntesis para que map la llame después con cada elemento. whereType solicita solo valores de tipo int y toList recorre la secuencia para guardarlos. Ve a la línea 2 para entender qué sucede en cada llamada.

**Paso 3 · [Líneas 2-3](informe.dart#L2-L3)**

El primer int? señala que la función puede devolver un entero o ausencia. El parámetro texto también admite ausencia. Si ya vale null, el retorno termina de inmediato. A partir de esa comprobación el analizador sabe que texto permite operaciones de cadena.

**Paso 4 · [Línea 4](informe.dart#L4)**

trim quita espacios de ambos extremos. tryParse intenta interpretar los caracteres como un entero. El argumento nombrado radix especifica la base diez. La primera cadena produce 30, el texto '0' produce 0 y 'error' produce null.

**Paso 5 · [Líneas 5-7](informe.dart#L5-L7)**

La primera condición comprueba si la conversión falló. Si fue así, no se intenta comparar null con cero. Si hubo número, la segunda condición rechaza los negativos. Cuando ambas son falsas se entrega el número. El resultado intermedio es 30, null, 0, null, null.

**Paso 6 · [Líneas 14-17](informe.dart#L14-L17)**

Después de filtrar quedan 30 y 0. isEmpty es una propiedad, por eso se consulta sin paréntesis. Con una colección vacía se imprime un mensaje y return termina main antes de intentar una media sin muestras.

**Paso 7 · [Línea 19](informe.dart#L19)**

fold combina todos los valores. El entero 0 inicial es el acumulador antes de leer la lista. La flecha devuelve la suma de sus dos argumentos. Primero 0 + 30 da 30. Después 30 + 0 sigue dando 30. El tipo entre ángulos exige un acumulador entero.

**Paso 8 · [Líneas 20-21](informe.dart#L20-L21)**

El signo dólar seguido de llaves permite insertar el resultado de una expresión en el texto. La barra divide 30 entre 2 y produce 15.0. La etiqueta ms es texto fijo que identifica la unidad.

### Cinco expresiones para practicar

Lee cada fragmento en su contexto. Algunas filas usan variables declaradas en las anteriores. Son piezas de sintaxis para integrar en el ejemplo.

| Sintaxis | Qué hace y cuándo usarla |
| --- | --- |
| `final estado = 503;` | Dart deduce int. La referencia se asigna una sola vez. |
| `final grupo = estado ~/ 100;` | La división truncada produce 5, mientras / produce un double. |
| `final lista = <int?>[10, null, 20];` | Los elementos pueden faltar aunque la lista sí exista. |
| `lista.whereType<int>().length` | Cuenta dos enteros y omite el dato ausente. |
| `lista[1] ?? 0` | Produce un valor de respaldo. Una media quedaría sesgada si el dato ausente se tratara como cero. |

### Sigue los valores a mano

30, null, 0, null, null → [30,0] → suma 30 y tamaño 2 → 15.0.

### Decisión de diseño

map y whereType son perezosos. Cada recorrido puede repetir las conversiones. toList materializa el resultado, útil si se necesita consultar longitud y sumar. Para una secuencia grande, acumula suma y cantidad en un único bucle.

## 3. Comprueba los límites

Deja solo null → sin datos. Prueba '0' → 0.0 ms. Prueba '0x10' → sin datos en base diez. Comprueba qué pasa si sustituyes tryParse por parse.

En el archivo original ubica `' 30 ', null, '0', '-1', 'error'`. Para cada fila comienza desde el original y cambia únicamente ese fragmento. El símbolo ↵ representa un salto de línea.

| Prueba | Sustitución | Salida esperada |
| --- | --- | --- |
| Control | `' 30 ', null, '0', '-1', 'error'` | `15.0 ms` |
| A | `null` | `sin datos` |
| B | `'0'` | `0.0 ms` |

El [verificador](../../verificar.py) automatiza las tres ejecuciones a partir de [casos.json](../../casos.json). Usa Python 3.10+ como herramienta auxiliar. Ejecuta desde la carpeta de esta guía.

```bash
# ../.. sube dos niveles. El argumento final selecciona la clave del archivo de casos.
python3 ../../verificar.py Dart
```

Espera tres líneas que comienzan por `OK`. Si editaste la entrada de forma manual, restaura el fragmento de control antes de ejecutar las pruebas. Un error de coincidencia indica que cambió el texto que el verificador busca.

<a id="seguridad"></a>
### Seguridad · Validación de mediciones y valores nulos

**Qué podría salir mal.** Un número puede tener sintaxis válida y estar fuera de lo admisible para un sensor. La seguridad frente a null previene ciertos errores de tipos, pero no conoce las unidades ni el rango del negocio.

**Cómo comprobarlo en una copia.** Si el sensor admite hasta 60000 ms añade a la condición de rechazo otra alternativa con dos barras y `ms > 60000`. Prueba '60000', '60001' y null. La lista filtrada debe contener solo 60000. No fuerces la conversión de null con el operador de aserción !.

**Qué queda por proteger.** Si las lecturas llegan en un flujo continuo, limita el tamaño del mensaje y la cantidad de muestras antes de llamar a toList. Define qué hacer si una fuente deja de responder. Sustituir datos ausentes por cero sesga el resultado.

## 4. Practica con las herramientas

### Primera comprobación

```bash
dart analyze informe.dart
```

analyze inspecciona tipos y advertencias sin iniciar main. Prueba a quitar la comprobación de null para observar el diagnóstico.

### Siguiente paso

```bash
dart format --output=show informe.dart
```

Muestra la versión formateada en la consola. --output=show conserva el archivo. Revisa cómo el formateador distribuye las cadenas de métodos.

<a id="perfiles"></a>
## 5. Aplica el ejercicio a tu perfil

Elige un perfil. Empieza por su taller común con herramientas básicas y pasa después a la práctica específica. Los ejemplos de integración presuponen el proyecto o paquete que se menciona. Las pruebas de la sección 3 son independientes de estas ampliaciones.

### QA y automatización

**package:test** · verifica con expect que leer devuelva null para ausencias y conserve 0 como entero.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#qa)

**Práctica con package:test.** En un paquete Dart con pubspec.yaml ejecuta `dart pub add --dev test`. Coloca leer en lib/lecturas.dart e impórtala desde test/lecturas_test.dart junto a package:test/test.dart. Dentro de main escribe `test('conserva cero', () => expect(leer('0'), 0));`. Ejecuta `dart test` y añade otra expectativa con isNull para 'error'.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**shelf** · convierte el cálculo en un manejador JSON y responde con el número de muestras aceptadas y rechazadas.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#backend)

**Práctica con shelf.** En un paquete de práctica usa `dart pub add shelf`. Crea un manejador que consulte request.url.queryParameters para el campo ms, invoque leer y devuelva Response.badRequest si falta una lectura válida. Prueba por separado ?ms=0 y ?ms=error. Un cero debe conservarse en el cuerpo.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**dart analyze** · evita forzar valores nulos con ! y establece un límite de tamaño antes de convertir la lista.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#seguridad)

**Práctica con dart analyze.** En una copia elimina temporalmente el primer retorno para null y ejecuta `dart analyze informe.dart`. El analizador señalará que trim podría invocarse sobre una referencia nula. Restaura la comprobación y repite antes de modificar otras reglas.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**dart:io** · recibe lecturas de un servidor local con HttpClient y trata el timeout de Future como ausencia, nunca como cero.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#redes)

**Práctica con dart:io.** Con HttpClient abre la URL local con getUrl y espera la respuesta de close sobre la solicitud. Inspecciona statusCode, consume el cuerpo y cierra el cliente en finally. Para medir, inicia Stopwatch antes de la llamada y detenlo tras leer el cuerpo. Distingue el tiempo hasta las cabeceras del tiempo de descarga.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con Dart

Devuelve un record con promedio nullable y cantidad de descartes. Con las cinco entradas iniciales espera (15.0, 3). Cuando todas sean inválidas espera promedio null y conserva los descartes.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Null safety, colecciones tipadas, funciones de orden superior, Future, Stream y cierre de clientes.

[Volver al índice de las 14 guías](../../README.md)

## Antes de pasar a Intermedio

- [ ] Expliqué cada paso y reproduje los tres casos sin cambiar el archivo de referencia.
- [ ] Completé la práctica de mi perfil y guardé el resultado junto con la versión de la herramienta.
- [ ] Puedo justificar la siguiente decisión. Nunca conviertas una medición ausente en una medición de cero por comodidad.

[Continuar con Procesador de lecturas continuas](03-Intermedio.md)
