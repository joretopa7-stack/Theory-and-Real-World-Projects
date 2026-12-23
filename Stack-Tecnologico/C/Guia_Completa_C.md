<img src="../../recursos/C.svg" width="78" alt="C">

# C · Leer un campo binario de longitud

[Inicio](../../README.md) · [Código fuente](informe.c) · [Referencia técnica](https://gcc.gnu.org/onlinedocs/) · [Proyectos integradores](../../Proyectos.md)

El primer byte de una trama indica cuántos bytes de datos siguen. Aceptamos exactamente una trama y rechazamos los datos incompletos.

## 1. Prepara la sesión

**Entorno de referencia** — GCC con C17. Instala GCC con los encabezados de desarrollo de la biblioteca estándar. Guarda el fuente como .c.

En una copia del repositorio abre Bash en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

```bash
# cd cambia el directorio de trabajo. Las comillas mantienen la ruta unida.
cd "Stack-Tecnologico/C"
# Consulta la versión instalada antes de interpretar errores del código.
gcc --version
# Ejecuta el ejemplo de esta carpeta.
gcc -std=c17 -Wall -Wextra -Werror informe.c -o informe && ./informe
```

El resultado esperado en la salida estándar es **1 0**. Si el intérprete no encuentra el archivo, ejecuta `pwd` para mostrar el directorio actual y `ls` para comprobar el nombre exacto.

## 2. Lee la sintaxis antes de ejecutar

`tipo nombre(parámetros)` declara la función. El asterisco en `*p` declara un puntero. `p[0]` lee el primer elemento y `n` indica la memoria disponible según el llamador. Dentro de la función, sizeof p mide el puntero. -std=c17 elige el estándar, -Wall y -Wextra activan avisos y -Werror los convierte en errores. -o nombra el ejecutable. && lo ejecuta solo tras compilar con éxito.

```c
#include <stddef.h>  // size_t representa tamaños de objetos.
#include <stdio.h>   // printf escribe la salida con formato.

// static limita el nombre a este archivo. const impide escribir vía p.
static int valida(const unsigned char *p, size_t n) {
    // || evalúa de izquierda a derecha. No se lee p[0] sin cabecera.
    if (p == NULL || n == 0) {
        return 0;
    }
    // Restamos un byte ya comprobado. == devuelve 1 o 0.
    return p[0] == n - 1;
}

int main(void) {
    const unsigned char a[] = {2, 65, 66}; // Dos bytes disponibles.
    const unsigned char b[] = {2, 65};     // Falta un byte.
    // Aquí sizeof mide el arreglo entero, antes de pasarlo como puntero.
    printf("%d %d\n", valida(a, sizeof a), valida(b, sizeof b));
    return 0; // El proceso terminó con éxito.
}
```

### Cinco expresiones para practicar

Lee cada fragmento en su contexto. Algunas filas usan variables declaradas en las anteriores. Son piezas de sintaxis para integrar en el ejemplo.

| Sintaxis | Qué hace y cuándo usarla |
| --- | --- |
| `unsigned char n = 2;` | Declara un entero pequeño sin signo. |
| `size_t total = (size_t)n + 1;` | Añade la cabecera al tamaño tras convertir a size_t. |
| `unsigned char bytes[] = {2, 65, 66};` | Inicializa tres posiciones contiguas sin terminador de cadena implícito. |
| `bytes[1]` | Lee el segundo byte, decimal 65. El índice debe ser menor que la longitud. |
| `const unsigned char *carga = bytes + 1;` | Avanza una posición. Quedan dos bytes de carga y debes pasar ese tamaño por separado. |

### Sigue los valores a mano

a tiene 3 bytes. n − 1 vale 2 y coincide con la cabecera. b tiene 2 bytes y solo uno es carga útil.

### Decisión de diseño

La cabecera es un dato recibido y el tamaño es una garantía del llamador. Si se pasa un tamaño mayor que la memoria disponible, el puntero no puede corregirlo. En un flujo TCP una lectura corta puede requerir esperar más bytes.

## 3. Comprueba los límites

Prueba `{0}` → 1 y `{1,65,66}` → 0. Una llamada con NULL y 0 debe devolver 0. Si una trama truncada pasa, revisa si contaste la cabecera dos veces.

En el archivo original ubica `{2, 65, 66}`. Para cada fila comienza desde el original y cambia únicamente ese fragmento. El símbolo ↵ representa un salto de línea.

| Prueba | Sustitución | Salida esperada |
| --- | --- | --- |
| Control | `{2, 65, 66}` | `1 0` |
| A | `{0}` | `1 0` |
| B | `{1, 65, 66}` | `0 0` |

El [verificador](../../verificar.py) automatiza las tres ejecuciones a partir de [casos.json](../../casos.json). Usa Python 3.10+ como herramienta auxiliar. Ejecuta desde la carpeta de esta guía.

```bash
# ../.. sube dos niveles. El argumento final selecciona la clave del archivo de casos.
python3 ../../verificar.py C
```

Espera tres líneas que comienzan por `OK`. Si editaste la entrada de forma manual, restaura el fragmento de control antes de ejecutar las pruebas. Un error de coincidencia indica que cambió el texto que el verificador busca.

## 4. Practica con las herramientas

### Primera comprobación

```bash
gcc -std=c17 -fsyntax-only informe.c
```

-fsyntax-only comprueba el código sin enlazar ni crear un binario. No detecta por sí solo lecturas fuera de límites.

### Siguiente paso

```bash
gcc -std=c17 -g -fsanitize=address,undefined informe.c -o revision
```

Genera revision con símbolos de depuración (-g) y comprobaciones de memoria y comportamiento indefinido. Ejecuta ./revision para activar los controles en los caminos recorridos.

## 5. Aplica el ejercicio a tu perfil

### QA y automatización

**Unity** · crea pruebas separadas para puntero nulo, cabecera sola, carga exacta y longitud sobrante.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**GCC** · mueve la firma a un encabezado y separa el lector del validador para reutilizarlo en un proceso de ingestión.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**AddressSanitizer** · compila las pruebas con -fsanitize=address y verifica que no accedan fuera del arreglo.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**Wireshark** · compara el tamaño capturado de una trama de laboratorio con su longitud declarada. Distingue captura incompleta de paquete inválido.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con C

Distingue tres estados mediante enum, trama correcta, truncada y con sobrantes. Valida la presencia de la cabecera antes de comparar tamaños. Prueba {0}, {2,65} y {1,65,66} y documenta cada resultado.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Duración de almacenamiento, arreglos y punteros, límites de buffers, tipos de stdint.h, propiedad de memoria y liberación de recursos.

[Volver al índice de las 14 guías](../../README.md)
