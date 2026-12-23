<img src="../../recursos/C++.svg" width="78" alt="C++">

# C++ · Junior

[Índice de C++](Guia_Completa_Cpp.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Calcular la mediana de latencia

[Inicio](../../README.md) · [Código fuente](informe.cpp) · [Referencia técnica](https://en.cppreference.com/w/cpp/) · [Proyectos integradores](../../Proyectos.md)

Una respuesta muy lenta distorsiona la media. Al ordenar 8, 10, 12 y 900 ms, el centro queda entre 10 y 12.

## Antes de escribir código

Cuatro respuestas tardaron 900, 8, 12 y 10 milisegundos. Para localizar el centro primero hay que ordenarlas. Una medición extraordinariamente grande puede alterar la media sin cambiar apenas el centro del conjunto.

[Primeros pasos con la terminal](../../Desde-cero.md) · [Leer el programa por líneas](#recorrido) · [Seguridad](#seguridad) · [Prácticas profesionales](#perfiles)

## 1. Prepara la sesión

[Instalación y distribución oficial](https://gcc.gnu.org/)

En Ubuntu puedes instalar los paquetes con `sudo apt install build-essential cmake clang-tidy`. Comprueba `g++ --version`. g++ se encarga de enlazar la biblioteca de C++. CMake describe cómo construir un proyecto con varios archivos y clang-tidy examina decisiones de programación. Para el primer recorrido basta g++.

**Entorno de referencia** — G++ con C++20. Usa el controlador g++ para enlazar la biblioteca estándar de C++. Trabaja con un compilador que admita C++20.

En una copia del repositorio abre una terminal Bash nueva en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

```bash
# cd cambia el directorio de trabajo. Las comillas mantienen la ruta unida.
cd "Stack-Tecnologico/C++"
# Consulta la versión instalada antes de interpretar errores del código.
g++ --version
# Ejecuta el ejemplo de esta carpeta.
g++ -std=c++20 -Wall -Wextra informe.cpp -o informe && ./informe
```

El resultado esperado en la salida estándar es **11 ms**. Si el intérprete no encuentra el archivo, ejecuta `pwd` para mostrar el directorio actual y `ls` para comprobar el nombre exacto.

## 2. Lee la sintaxis antes de ejecutar

Abre [informe.cpp](informe.cpp) en otra pestaña. Los números del recorrido corresponden a ese archivo, incluidos comentarios y espacios en blanco. En el código, `//` inicia un comentario de una línea. Primero intenta predecir la salida. Después sigue cada paso en el orden indicado.

`std::` busca un nombre en la biblioteca estándar. Los ángulos fijan tipos de plantilla. `auto` deduce el tipo, `%` calcula el resto y `*valor` accede al dato contenido. -std=c++20 selecciona el estándar. -Wall y -Wextra habilitan advertencias. -o indica el archivo de salida y && condiciona la ejecución al éxito del compilador.

```cpp
#include <algorithm>  // sort ordena un intervalo.
#include <iostream>   // cout representa la salida estándar.
#include <optional>   // optional expresa que puede faltar el resultado.
#include <vector>     // vector administra su memoria.

// Se recibe una copia para preservar el orden de las muestras originales.
std::optional<double> mediana(std::vector<int> ms) {
    if (ms.empty()) return std::nullopt; // Evita índices inexistentes.
    std::sort(ms.begin(), ms.end());     // end apunta después del último.
    const auto i = ms.size() / 2;         // División entera.
    if (ms.size() % 2 != 0) return ms[i]; // Tamaño impar.
    // La conversión antes de sumar evita desbordar la suma de dos int.
    return (static_cast<double>(ms[i - 1]) + ms[i]) / 2;
}

int main() {
    const auto valor = mediana({900, 8, 12, 10});
    if (valor) std::cout << *valor << " ms\n"; // Lee solo si hay resultado.
}
```

<a id="recorrido"></a>
### Qué ocurre desde el inicio hasta la salida

**Paso 1 · [Líneas 1-4](informe.cpp#L1-L4)**

Cada encabezado hace visible una parte de la biblioteca estándar. algorithm aporta el algoritmo de ordenación, iostream la salida, optional un resultado que puede faltar y vector una secuencia que gestiona su propia memoria.

**Paso 2 · [Líneas 16-17](informe.cpp#L16-L17)**

El programa arranca en main. La lista entre llaves construye un vector de enteros para la llamada. auto pide deducir el tipo a partir del retorno y const impide modificar valor después de inicializarlo. El programa debe calcular la mediana antes de seguir.

**Paso 3 · [Línea 7](informe.cpp#L7)**

Lee desde el nombre hacia los lados. mediana recibe un vector de enteros llamado ms y devuelve un optional de double. Un double puede guardar fracciones. Recibir por valor permite ordenar el vector local sin alterar la secuencia de un llamador que pase su propio vector.

**Paso 4 · [Línea 8](informe.cpp#L8)**

Los paréntesis vacíos llaman al método empty. Si devuelve verdadero, se entrega nullopt para representar ausencia. Sin esta salida, al recibir cero elementos la expresión i menos uno intentaría construir un índice imposible.

**Paso 5 · [Línea 9](informe.cpp#L9)**

begin señala el primer elemento. end marca el límite justo después del último. sort incluye el primero y excluye el límite. Los datos quedan ordenados como 8, 10, 12 y 900. El índice empieza en cero.

**Paso 6 · [Líneas 10-11](informe.cpp#L10-L11)**

size devuelve 4. Dividir dos enteros descarta la fracción y da i igual a 2. El resto de dividir 4 por 2 es 0, así que no se toma la rama de tamaño impar. Para tres valores ordenados i sería 1 y se devolvería directamente el segundo.

**Paso 7 · [Líneas 13-14](informe.cpp#L13-L14)**

Las posiciones 1 y 2 contienen 10 y 12. static_cast convierte 10 a double antes de la suma. La operación se realiza con decimales y permite que una pareja como 1 y 2 produzca 1.5. Convertir después de sumar no protegería una suma de int demasiado grande.

**Paso 8 · [Líneas 18-19](informe.cpp#L18-L19)**

La condición consulta si el optional contiene un valor. El asterisco recupera ese contenido. Los operadores << encadenan envíos a la salida. Un resultado numérico cero sí imprime una línea porque sigue siendo un resultado presente.

### Cinco expresiones para practicar

Lee cada fragmento en su contexto. Algunas filas usan variables declaradas en las anteriores. Son piezas de sintaxis para integrar en el ejemplo.

| Sintaxis | Qué hace y cuándo usarla |
| --- | --- |
| `const int limite = 250;` | Fija un umbral en milisegundos que no admite reasignación. |
| `std::vector<int> tiempos{8, 12};` | Crea dos mediciones. Con paréntesis (8, 12) crearía ocho copias de 12. |
| `tiempos.push_back(900);` | Añade al final. Una reasignación interna puede invalidar referencias previas. |
| `tiempos.at(1)` | Accede al segundo valor con comprobación de rango. |
| `mediana(tiempos).value_or(0.0)` | Devuelve el resultado o el valor de respaldo. Úsalo solo si el contrato acepta confundir ausencia con cero. |

### Sigue los valores a mano

Orden ascendente [8,10,12,900]. Tamaño 4, índice central 2. Se promedian las posiciones 1 y 2. La media de las cuatro sería 232.5.

### Decisión de diseño

Una copia del vector permite ordenar sin alterar el origen, con espacio adicional proporcional al tamaño. Ordenar requiere O(n log n) comparaciones. Para un único estadístico investiga nth_element y conserva pruebas para tamaños pares.

## 3. Comprueba los límites

Prueba `{1,2}` → 1.5 ms, `{9}` → 9 ms y `{}` → ninguna línea. Decide cómo informar una muestra ausente en tu API.

En el archivo original ubica `{900, 8, 12, 10}`. Para cada fila comienza desde el original y cambia únicamente ese fragmento. El símbolo ↵ representa un salto de línea.

| Prueba | Sustitución | Salida esperada |
| --- | --- | --- |
| Control | `{900, 8, 12, 10}` | `11 ms` |
| A | `{1, 2}` | `1.5 ms` |
| B | `{}` | Sin líneas |

El [verificador](../../verificar.py) automatiza las tres ejecuciones a partir de [casos.json](../../casos.json). Usa Python 3.10+ como herramienta auxiliar. Ejecuta desde la carpeta de esta guía.

```bash
# ../.. sube dos niveles. El argumento final selecciona la clave del archivo de casos.
python3 ../../verificar.py C++
```

Espera tres líneas que comienzan por `OK`. Si editaste la entrada de forma manual, restaura el fragmento de control antes de ejecutar las pruebas. Un error de coincidencia indica que cambió el texto que el verificador busca.

<a id="seguridad"></a>
### Seguridad · Índices y duración de los objetos

**Qué podría salir mal.** Un vector vacío admite consultar size, pero no leer el elemento cero. Una ampliación del vector puede mover sus elementos e invalidar referencias guardadas. Calcula los índices después de construir y ordenar la colección.

**Cómo comprobarlo en una copia.** Prueba la lista vacía y después la lista con un único 0. En el primer caso no aparece una línea. En el segundo se imprime 0 ms. Añade una regla que rechace cualquier tiempo negativo antes de ordenar, con `if (std::any_of(ms.begin(), ms.end(), [](int x){ return x < 0; })) return std::nullopt;`.

**Qué queda por proteger.** La función anónima devuelve verdadero para un valor negativo. Si el usuario necesita distinguir «sin datos» de «entrada inválida», diseña estados de error separados. Limita también la cantidad de muestras antes de copiar el vector.

## 4. Practica con las herramientas

### Primera comprobación

```bash
g++ -std=c++20 -fsyntax-only informe.cpp
```

-fsyntax-only valida tipos y expresiones sin producir el ejecutable. Una referencia sin definición puede fallar después al enlazar.

### Siguiente paso

```bash
g++ -std=c++20 -g -D_GLIBCXX_ASSERTIONS informe.cpp -o revision
```

-g incluye símbolos y -D define una macro que activa verificaciones adicionales de libstdc++. Ejecuta ./revision y ensaya los casos vacíos.

<a id="perfiles"></a>
## 5. Aplica el ejercicio a tu perfil

Elige un perfil. Empieza por su taller común con herramientas básicas y pasa después a la práctica específica. Los ejemplos de integración presuponen el proyecto o paquete que se menciona. Las pruebas de la sección 3 son independientes de estas ampliaciones.

### QA y automatización

**Catch2** · compara valores con tolerancia y comprueba has_value para la colección vacía.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#qa)

**Práctica con Catch2.** Separa mediana de main. En un caso TEST_CASE crea `const auto m = mediana({1, 2});`. Comprueba `REQUIRE(m.has_value());` y luego `CHECK(*m == 1.5);`. REQUIRE evita continuar sin contenido. Añade otra prueba para ausencia.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**CMake** · separa la función en una biblioteca y enlaza dos destinos, el programa y sus pruebas.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#backend)

**Práctica con CMake.** En una carpeta separada crea CMakeLists.txt con `cmake_minimum_required(VERSION 3.16)`, `project(Medidas LANGUAGES CXX)`, `add_executable(medidas informe.cpp)` y `target_compile_features(medidas PRIVATE cxx_std_20)` en líneas distintas. Copia allí el fuente. `cmake -S . -B build` configura y `cmake --build build` compila. Ejecuta ./build/medidas.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**clang-tidy** · revisa conversiones implícitas y rechaza tiempos negativos antes de calcular estadísticas.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#seguridad)

**Práctica con clang-tidy.** Ejecuta `clang-tidy informe.cpp -- -std=c++20`. El separador -- indica que las opciones posteriores corresponden al compilador. Contrasta cada advertencia con la rama para el arreglo vacío y las conversiones antes de corregir.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**iperf3** · trabaja con un informe ya guardado y distingue rendimiento en bits por segundo de latencia en ms. Usa series separadas.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#redes)

**Práctica con iperf3.** En una terminal de laboratorio ejecuta `iperf3 -s -B 127.0.0.1 -1` para aceptar una prueba local. En otra usa `iperf3 -c 127.0.0.1 -t 3` durante tres segundos. Lee las unidades. No mezcles los bits por segundo del resultado con las latencias de este ejercicio.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con C++

Añade el percentil 95 con rango más cercano. Para n positivo usa el índice ceil(0.95 × n) − 1 sobre los datos ordenados. Con cuatro valores debe dar 900. Evita ordenar dos veces y documenta el coste de memoria.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — RAII, referencias constantes, iteradores, movimientos, contenedores, algoritmos y excepciones.

[Volver al índice de las 14 guías](../../README.md)

## Antes de pasar a Intermedio

- [ ] Expliqué cada paso y reproduje los tres casos sin cambiar el archivo de referencia.
- [ ] Completé la práctica de mi perfil y guardé el resultado junto con la versión de la herramienta.
- [ ] Puedo justificar la siguiente decisión. Conserva las unidades y distingue una serie vacía de una medición cero.

[Continuar con Resumen de latencia por servicio](03-Intermedio.md)
