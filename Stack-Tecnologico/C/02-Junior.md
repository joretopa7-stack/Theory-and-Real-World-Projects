<img src="../../recursos/C.svg" width="78" alt="C">

# C · Junior

[Índice de C](Guia_Completa_C.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Leer un campo binario de longitud

[Inicio](../../README.md) · [Código fuente](informe.c) · [Referencia técnica](https://gcc.gnu.org/onlinedocs/) · [Proyectos integradores](../../Proyectos.md)

El primer byte de una trama indica cuántos bytes de datos siguen. Aceptamos exactamente una trama y rechazamos los datos incompletos.

## Antes de escribir código

Imagina que recibes un mensaje de tres bytes. El primero declara cuántos bytes vienen después. Los otros dos contienen datos. La pregunta es si la cantidad prometida coincide exactamente con la cantidad que ya tienes disponible.

[Primeros pasos con la terminal](../../Desde-cero.md) · [Leer el programa por líneas](#recorrido) · [Seguridad](#seguridad) · [Prácticas profesionales](#perfiles)

## 1. Prepara la sesión

[Instalación y distribución oficial](https://gcc.gnu.org/)

En Ubuntu puedes instalar los paquetes con `sudo apt install build-essential gdb`. El primero incluye el compilador y herramientas para enlazar. El segundo permite pausar un programa para mirar valores. Ejecuta `gcc --version`. El código fuente termina en .c, el objeto intermedio suele terminar en .o y el ejecutable de Linux puede no tener extensión.

**Entorno de referencia** — GCC con C17. Instala GCC con los encabezados de desarrollo de la biblioteca estándar. Guarda el fuente como .c.

En una copia del repositorio abre una terminal Bash nueva en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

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

Abre [informe.c](informe.c) en otra pestaña. Los números del recorrido corresponden a ese archivo, incluidos comentarios y espacios en blanco. En el código, `//` inicia un comentario de una línea. Primero intenta predecir la salida. Después sigue cada paso en el orden indicado.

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

<a id="recorrido"></a>
### Qué ocurre desde el inicio hasta la salida

**Paso 1 · [Líneas 1-2](informe.c#L1-L2)**

Las directivas #include hacen visibles declaraciones antes de compilar. stddef.h aporta size_t, un tipo entero sin signo usado para tamaños, y stdio.h declara printf. Los ángulos indican que se buscan encabezados en las rutas de inclusión del compilador.

**Paso 2 · [Líneas 14-16](informe.c#L14-L16)**

El programa comienza en main. `int` indica que entregará un código de salida y void dentro de paréntesis indica que no espera argumentos. Los corchetes vacíos permiten deducir el número de elementos. Las llaves con valores inicializan arreglos de tres y dos bytes. const impide cambiarlos mediante esos nombres.

**Paso 3 · [Línea 18](informe.c#L18)**

Antes de imprimir deben calcularse las dos llamadas a valida. C no exige que se evalúen en orden de izquierda a derecha. Cada llamada recibe la dirección del primer elemento y un tamaño en bytes. Aquí sizeof se aplica al arreglo original, por lo que da 3 para a y 2 para b.

**Paso 4 · [Línea 5](informe.c#L5)**

`static` limita el nombre de la función a este archivo. El siguiente int anuncia el tipo devuelto. Dentro de los paréntesis, `const unsigned char *p` indica que p apunta a bytes sin signo y que no se escribirá sobre ellos por medio de p. El parámetro n contiene el tamaño. El asterisco forma parte de la declaración del puntero.

**Paso 5 · [Líneas 7-9](informe.c#L7-L9)**

NULL significa que no hay una dirección utilizable. El operador de dos barras expresa «o». Basta un puntero nulo o un tamaño cero para terminar con 0. En este punto aún no hemos leído la cabecera. Comprobar después de leerla sería demasiado tarde.

**Paso 6 · [Líneas 11-12](informe.c#L11-L12)**

El índice 0 es la primera posición. Con a, p[0] vale 2 y n menos 1 vale 2. La igualdad produce el entero 1. Con b, p[0] sigue siendo 2 pero n menos 1 es 1, así que devuelve 0. El retorno termina solo esta llamada.

**Paso 7 · [Líneas 18-20](informe.c#L18-L20)**

El primer %d corresponde al resultado de a y el segundo al de b. El salto final termina la línea. El 0 de main indica que el proceso acabó correctamente, incluso si una de las tramas era inválida. Son dos contratos diferentes.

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

<a id="seguridad"></a>
### Seguridad · Lectura fuera de memoria

**Qué podría salir mal.** Una dirección puede ser distinta de NULL y aun así apuntar a memoria que ya no existe. Conserva la propiedad del arreglo durante toda la llamada y transmite su tamaño real. La longitud anunciada por una trama nunca acredita la cantidad de memoria disponible.

**Cómo comprobarlo en una copia.** Añade dentro de main `printf("%d\n", valida(NULL, 0));` y espera cero. Repite con `valida(a, 0)`. La comprobación evita restar uno a un tamaño sin signo igual a cero y evita leer incluso una cabecera cuando no se autorizó ningún byte.

**Qué queda por proteger.** Este control no conoce el tamaño real si el llamador miente. En una aplicación usa la cantidad efectivamente leída por el sistema y distingue una lectura parcial de un mensaje completo.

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

<a id="perfiles"></a>
## 5. Aplica el ejercicio a tu perfil

Elige un perfil. Empieza por su taller común con herramientas básicas y pasa después a la práctica específica. Los ejemplos de integración presuponen el proyecto o paquete que se menciona. Las pruebas de la sección 3 son independientes de estas ampliaciones.

### QA y automatización

**Unity** · crea pruebas separadas para puntero nulo, cabecera sola, carga exacta y longitud sobrante.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#qa)

**Práctica con Unity.** Crea un archivo de pruebas del módulo y registra una prueba con `TEST_ASSERT_EQUAL_INT(0, valida(NULL, 0))`. Para invocar una función static desde otra unidad de compilación expón una interfaz pública en un encabezado y mueve main a otro archivo. Comprueba que una trama exacta devuelva 1.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**GCC** · mueve la firma a un encabezado y separa el lector del validador para reutilizarlo en un proceso de ingestión.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#backend)

**Práctica con GCC.** Ejecuta `gcc -std=c17 -Wall -Wextra -c informe.c -o informe.o`. La opción -c traduce sin enlazar y deja un objeto. Usa `gcc informe.o -o lector` y luego `./lector`. Distingue un error de declaración en el primer paso de un símbolo sin definición en el segundo.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**AddressSanitizer** · compila las pruebas con -fsanitize=address y verifica que no accedan fuera del arreglo.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#seguridad)

**Práctica con AddressSanitizer.** Compila con las opciones de la sección 4 y ejecuta ./revision con los casos de tamaño cero y trama corta. Un diagnóstico de memoria obliga a detenerse y revisar la primera referencia al código propio. Una ejecución limpia cubre solo los caminos recorridos.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**Wireshark** · compara el tamaño capturado de una trama de laboratorio con su longitud declarada. Distingue captura incompleta de paquete inválido.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#redes)

**Práctica con Wireshark.** En una captura propia selecciona una trama en la lista superior y despliega Frame. Compara bytes en el medio con bytes capturados. Si la captura está recortada, informa de datos incompletos antes de culpar al emisor. La cabecera de un byte del ejercicio es un formato didáctico.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con C

Distingue tres estados mediante enum, trama correcta, truncada y con sobrantes. Valida la presencia de la cabecera antes de comparar tamaños. Prueba {0}, {2,65} y {1,65,66} y documenta cada resultado.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Duración de almacenamiento, arreglos y punteros, límites de buffers, tipos de stdint.h, propiedad de memoria y liberación de recursos.

[Volver al índice de las 14 guías](../../README.md)

## Antes de pasar a Intermedio

- [ ] Expliqué cada paso y reproduje los tres casos sin cambiar el archivo de referencia.
- [ ] Completé la práctica de mi perfil y guardé el resultado junto con la versión de la herramienta.
- [ ] Puedo justificar la siguiente decisión. El tamaño entregado por el lector es el límite real de lectura.

[Continuar con Lector de tramas parciales](03-Intermedio.md)
