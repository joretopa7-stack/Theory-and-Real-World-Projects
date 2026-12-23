<img src="../../recursos/C++.svg" width="78" alt="C++">

# C++ · Trainee

[Índice de C++](Guia_Completa_Cpp.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Empieza aquí

C++ combina tipos, funciones y objetos. Objetos como vector gestionan su almacenamiento y ofrecen operaciones a través del punto. El compilador comprueba tipos antes de que puedas ejecutar el programa.

Si es tu primera vez, aprende [cómo abrir el editor, guardar un archivo y usar una terminal](../../Desde-cero.md). No necesitas conocer las otras tecnologías del repositorio. En esta sesión usa datos inventados y trabaja en una copia.

## 1. Prepara una sola herramienta

[Instalación y distribución oficial](https://gcc.gnu.org/)

En Ubuntu puedes instalar los paquetes con `sudo apt install build-essential cmake clang-tidy`. Comprueba `g++ --version`. g++ se encarga de enlazar la biblioteca de C++. CMake describe cómo construir un proyecto con varios archivos y clang-tidy examina decisiones de programación. Para el primer recorrido basta g++.

## 2. Escribe tu primer programa

Abre la carpeta **Stack-Tecnologico/C++/** en el editor. Encontrarás [inicio.cpp](inicio.cpp) con el ejemplo resuelto. Para aprender a escribirlo, abre otra pestaña en blanco y reproduce cada línea sin copiar los números. Conserva el original para comparar.

```cpp
#include <iostream>
#include <vector>
int main() {
    const std::vector<int> tiempos{80, 120};
    int suma = 0;
    for (int ms : tiempos) {
        suma += ms;
    }
    std::cout << suma << '\n';
}
```

## 3. Lee los símbolos y sigue los datos

**Línea 1** · `#include <iostream>`

Incluye la declaración de la salida estándar.

**Línea 2** · `#include <vector>`

Incluye la plantilla vector, que permite guardar una serie de elementos de un tipo concreto.

**Línea 3** · `int main() {`

La función main inicia la aplicación. Los paréntesis vacíos indican que esta versión no recibe argumentos.

**Línea 4** · `const std::vector<int> tiempos{80, 120};`

const impide modificar tiempos. std indica el espacio de nombres estándar. Entre ángulos se indica el tipo de cada elemento. Las llaves inicializan dos enteros.

**Línea 5** · `int suma = 0;`

La suma empieza en cero y cambia durante el recorrido.

**Línea 6** · `for (int ms : tiempos) {`

El signo de dos puntos separa el elemento actual de la colección. La variable local ms recibe una copia de cada entero.

**Línea 7** · `suma += ms;`

El operador += agrega la lectura a la suma. Después de la primera vuelta vale 80 y después de la segunda 200.

**Línea 8** · `}`

Aquí termina la repetición.

**Línea 9** · `std::cout << suma << '\n';`

cout recibe el valor y después el carácter de nueva línea mediante los dos operadores de salida.

**Línea 10** · `}`

Al terminar main sin un return explícito, C++ devuelve cero al sistema.

## 4. Ejecútalo y comprueba tu predicción

Abre Bash en la raíz del repositorio. La primera orden cambia a la carpeta de esta tecnología. La segunda ejecuta el archivo de referencia.

```bash
cd "Stack-Tecnologico/C++"
g++ -std=c++20 -Wall -Wextra inicio.cpp -o inicio && ./inicio
```

g++ crea el ejecutable con la biblioteca de C++. -std fija la versión del lenguaje. -Wall y -Wextra muestran advertencias. -o elige el destino. && inicia el archivo local solo tras compilar bien.

**Resultado esperado**

```text
200
```

**Tu turno.** Cambia las llaves de inicialización a {80, 80, 80}. Espera 240. Para practicar sin cambiar el original, guarda una copia en otra carpeta con el mismo nombre. Abre una terminal en esa carpeta y repite la segunda orden.

## 5. Fundamentos para seguir practicando

Los fragmentos de esta sección se leen en el contexto del programa anterior o en una copia de práctica. Cuando un ejemplo utiliza un nombre nuevo, comprueba que lo hayas declarado antes de ejecutarlo.

### Valores y tipos

`int` representa enteros, `double` fracciones y `bool` verdadero o falso. Para texto incluye el encabezado string y declara `std::string nombre = "api";`.

### Cómo tomar una decisión

`if (suma > 100) { std::cout << "alto"; }` selecciona un bloque. Si añades else puedes tratar la condición complementaria.

### Cómo trabajar con varios datos

`tiempos.size()` da la cantidad. `tiempos.at(0)` solicita el primer elemento con comprobación de límites. El bucle de rango evita administrar índices manualmente.

### Cómo reutilizar una operación

`int doble(int n) { return n * 2; }` devuelve un entero. Una referencia como `const std::vector<int>& datos` permite leer un vector existente sin copiarlo.

### Prueba de comprensión

Compara un vector vacío con uno que contenga cero. Consulta empty antes de acceder al primer elemento. Los objetos locales liberan sus recursos al salir del ámbito conforme a sus destructores.

## 6. Del primer programa al trabajo real

El próximo ejercicio trata sobre **latencias**. Antes de programar analiza estos datos de práctica, 8, 10, 12 y 900 milisegundos. Elige uno de los cuatro perfiles. En este nivel basta con hacer las comprobaciones sobre papel.

### QA y automatización

Escribe una tabla con entrada, resultado esperado y observado. Empieza por el programa de arriba y después describe un caso límite para latencias. Explica qué requisito determina tu respuesta.

[Taller paso a paso](../../Herramientas.md#qa)

### Desarrollo backend

Dibuja tres columnas. Anota los datos que llegan, la regla que aplicarías y el resultado que entregarías. Usa como entrada 8, 10, 12 y 900 milisegundos. Distingue un resultado válido de una entrada que deberías rechazar.

[Taller paso a paso](../../Herramientas.md#backend)

### Ciberseguridad defensiva

Marca qué datos de latencias podrían proceder de una persona o de un archivo externo. Pregúntate qué conservarías en un registro de diagnóstico. Ten presente esta precaución. Conserva las unidades y distingue una serie vacía de una medición cero.

[Taller paso a paso](../../Herramientas.md#seguridad)

### Redes y diagnóstico

Distingue un dato ya guardado de una comunicación en vivo. En el ejercicio de latencias identifica qué se puede demostrar con la muestra y qué requeriría observar una conexión real.

[Taller paso a paso](../../Herramientas.md#redes)

## 7. Seguridad y criterio para avanzar

Si no conoces el número de elementos, el recorrido por rango evita inventar índices. Limita la suma y valida el rango de los enteros.

- [ ] Puedo explicar el resultado `200` sin ejecutar el programa.
- [ ] Cambié una entrada, predije el efecto y comprobé el resultado.
- [ ] Puedo explicar por qué importa esta precaución. Conserva las unidades y distingue una serie vacía de una medición cero.
- [ ] Resolví el reto de transición. Pasa el vector a una función por referencia constante y compara con una versión que necesite copiarlo para ordenar.

[Siguiente nivel · Junior](02-Junior.md)
