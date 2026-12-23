<img src="../../recursos/Dart.svg" width="78" alt="Dart">

# Dart · Trainee

[Índice de Dart](Guia_Completa_Dart.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Empieza aquí

Dart usa tipos y permite marcar explícitamente cuándo falta un dato. Empezaremos con mediciones que siempre son enteros. Más adelante permitirás datos nulos y decidirás qué descartar.

Si es tu primera vez, aprende [cómo abrir el editor, guardar un archivo y usar una terminal](../../Desde-cero.md). No necesitas conocer las otras tecnologías del repositorio. En esta sesión usa datos inventados y trabaja en una copia.

## 1. Prepara una sola herramienta

[Instalación y distribución oficial](https://dart.dev/get-dart)

Instala el SDK de Dart 3 siguiendo las instrucciones de tu plataforma. Comprueba `dart --version` en otra terminal. El SDK incluye el ejecutor, el formateador y el analizador. Si ya usas Flutter comprueba primero la versión de Dart que trae para evitar dos instalaciones que compitan en la ruta.

## 2. Escribe tu primer programa

Abre la carpeta **Stack-Tecnologico/Dart/** en el editor. Encontrarás [inicio.dart](inicio.dart) con el ejemplo resuelto. Para aprender a escribirlo, abre otra pestaña en blanco y reproduce cada línea sin copiar los números. Conserva el original para comparar.

```dart
void main() {
  final tiempos = <int>[80, 120];
  var suma = 0;
  for (final ms in tiempos) {
    suma += ms;
  }
  print(suma);
}
```

## 3. Lee los símbolos y sigue los datos

**Línea 1** · `void main() {`

void indica que la función no devuelve un dato. main es el nombre reservado para el inicio. Las llaves delimitan instrucciones.

**Línea 2** · `final tiempos = <int>[80, 120];`

final impide reasignar tiempos. Los ángulos indican que la lista almacena enteros. Los valores entre corchetes aparecen en orden.

**Línea 3** · `var suma = 0;`

var pide deducir el tipo. El primer valor es un entero y la variable puede cambiar.

**Línea 4** · `for (final ms in tiempos) {`

En cada vuelta final ms recibe una lectura. La palabra in indica la colección recorrida.

**Línea 5** · `suma += ms;`

La suma acumulada toma los valores 80 y 200.

**Línea 6** · `}`

Termina la repetición.

**Línea 7** · `print(suma);`

La función print recibe el entero y lo muestra. El punto y coma cierra la orden.

**Línea 8** · `}`

La llave final cierra main.

## 4. Ejecútalo y comprueba tu predicción

Abre Bash en la raíz del repositorio. La primera orden cambia a la carpeta de esta tecnología. La segunda ejecuta el archivo de referencia.

```bash
cd "Stack-Tecnologico/Dart"
dart run inicio.dart
```

El ejecutor de Dart localiza main en el archivo. No necesitas una aplicación Flutter para ejecutar este ejemplo.

**Resultado esperado**

```text
200
```

**Tu turno.** Cambia la segunda lectura por 0. El programa imprime 80. Comprueba que la longitud sigue siendo dos con print(tiempos.length). Para practicar sin cambiar el original, guarda una copia en otra carpeta con el mismo nombre. Abre una terminal en esa carpeta y repite la segunda orden.

## 5. Fundamentos para seguir practicando

Los fragmentos de esta sección se leen en el contexto del programa anterior o en una copia de práctica. Cuando un ejemplo utiliza un nombre nuevo, comprueba que lo hayas declarado antes de ejecutarlo.

### Valores y tipos

`int` es entero, `double` decimal, `String` texto y `bool` lógico. `int?` añade la posibilidad de null. Con final eliges asignar una sola vez.

### Cómo tomar una decisión

`if (suma > 100) { print("alto"); }` requiere una expresión booleana. Para valores opcionales pregunta primero si el dato es distinto de null.

### Cómo trabajar con varios datos

`tiempos.length` cuenta lecturas. `tiempos.first` obtiene la primera si existe. `tiempos.isEmpty` te permite decidir si es seguro leerla.

### Cómo reutilizar una operación

`int doble(int n) => n * 2;` usa una flecha para devolver una expresión única. La forma con llaves y return admite varias instrucciones.

### Prueba de comprensión

`int.tryParse("error")` devuelve null. Compara ese caso con la conversión de "0". Después estudia Future para una respuesta futura y Stream para varias lecturas sucesivas.

## 6. Del primer programa al trabajo real

El próximo ejercicio trata sobre **lecturas opcionales**. Antes de programar analiza estos datos de práctica, texto 30, cero y ausencia. Elige uno de los cuatro perfiles. En este nivel basta con hacer las comprobaciones sobre papel.

### QA y automatización

Escribe una tabla con entrada, resultado esperado y observado. Empieza por el programa de arriba y después describe un caso límite para lecturas opcionales. Explica qué requisito determina tu respuesta.

[Taller paso a paso](../../Herramientas.md#qa)

### Desarrollo backend

Dibuja tres columnas. Anota los datos que llegan, la regla que aplicarías y el resultado que entregarías. Usa como entrada texto 30, cero y ausencia. Distingue un resultado válido de una entrada que deberías rechazar.

[Taller paso a paso](../../Herramientas.md#backend)

### Ciberseguridad defensiva

Marca qué datos de lecturas opcionales podrían proceder de una persona o de un archivo externo. Pregúntate qué conservarías en un registro de diagnóstico. Ten presente esta precaución. Nunca conviertas una medición ausente en una medición de cero por comodidad.

[Taller paso a paso](../../Herramientas.md#seguridad)

### Redes y diagnóstico

Distingue un dato ya guardado de una comunicación en vivo. En el ejercicio de lecturas opcionales identifica qué se puede demostrar con la muestra y qué requeriría observar una conexión real.

[Taller paso a paso](../../Herramientas.md#redes)

## 7. Seguridad y criterio para avanzar

No uses cero para sustituir todas las mediciones ausentes. int? permite modelar una ausencia real y obliga a decidir cómo tratarla.

- [ ] Puedo explicar el resultado `200` sin ejecutar el programa.
- [ ] Cambié una entrada, predije el efecto y comprobé el resultado.
- [ ] Puedo explicar por qué importa esta precaución. Nunca conviertas una medición ausente en una medición de cero por comodidad.
- [ ] Resolví el reto de transición. Crea una función que acepte String? y convierta texto mediante int.tryParse. Explica qué pasa con una cadena vacía.

[Siguiente nivel · Junior](02-Junior.md)
