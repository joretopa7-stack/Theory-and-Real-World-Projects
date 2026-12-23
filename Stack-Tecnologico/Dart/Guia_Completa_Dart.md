<img src="../../recursos/Dart.svg" width="78" alt="Dart">

# Dart · Distinguir datos ausentes de tiempos reales

[Inicio](../../README.md) · [Código fuente](informe.dart) · [Referencia técnica](https://dart.dev/language) · [Proyectos integradores](../../Proyectos.md)

Un dispositivo entrega tiempos en texto. El valor cero es válido y una lectura ausente no debe reducir artificialmente la media.

## 1. Prepara la sesión

**Entorno de referencia** — Dart SDK 3. Instala Dart SDK. El ejemplo usa únicamente dart:core, que se importa automáticamente.

En una copia del repositorio abre Bash en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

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

## 5. Aplica el ejercicio a tu perfil

### QA y automatización

**package:test** · verifica con expect que leer devuelva null para ausencias y conserve 0 como entero.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**shelf** · convierte el cálculo en un manejador JSON y responde con el número de muestras aceptadas y rechazadas.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**dart analyze** · evita forzar valores nulos con ! y establece un límite de tamaño antes de convertir la lista.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**dart:io** · recibe lecturas de un servidor local con HttpClient y trata el timeout de Future como ausencia, nunca como cero.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con Dart

Devuelve un record con promedio nullable y cantidad de descartes. Con las cinco entradas iniciales espera (15.0, 3). Cuando todas sean inválidas espera promedio null y conserva los descartes.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Null safety, colecciones tipadas, funciones de orden superior, Future, Stream y cierre de clientes.

[Volver al índice de las 14 guías](../../README.md)
