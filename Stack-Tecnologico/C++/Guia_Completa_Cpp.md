<img src="../../recursos/C++.svg" width="78" alt="C++">

# C++ · Calcular la mediana de latencia

[Inicio](../../README.md) · [Código fuente](informe.cpp) · [Referencia técnica](https://en.cppreference.com/w/cpp/) · [Proyectos integradores](../../Proyectos.md)

Una respuesta muy lenta distorsiona la media. Al ordenar 8, 10, 12 y 900 ms, el centro queda entre 10 y 12.

## 1. Prepara la sesión

**Entorno de referencia** — G++ con C++20. Usa el controlador g++ para enlazar la biblioteca estándar de C++. Trabaja con un compilador que admita C++20.

En una copia del repositorio abre Bash en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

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

## 5. Aplica el ejercicio a tu perfil

### QA y automatización

**Catch2** · compara valores con tolerancia y comprueba has_value para la colección vacía.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**CMake** · separa la función en una biblioteca y enlaza dos destinos, el programa y sus pruebas.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**clang-tidy** · revisa conversiones implícitas y rechaza tiempos negativos antes de calcular estadísticas.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**iperf3** · trabaja con un informe ya guardado y distingue rendimiento en bits por segundo de latencia en ms. Usa series separadas.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con C++

Añade el percentil 95 con rango más cercano. Para n positivo usa el índice ceil(0.95 × n) − 1 sobre los datos ordenados. Con cuatro valores debe dar 900. Evita ordenar dos veces y documenta el coste de memoria.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — RAII, referencias constantes, iteradores, movimientos, contenedores, algoritmos y excepciones.

[Volver al índice de las 14 guías](../../README.md)
