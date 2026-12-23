<img src="../../recursos/C.svg" width="78" alt="C">

# C · Trainee

[Índice de C](Guia_Completa_C.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Empieza aquí

C traduce código a instrucciones para una plataforma. Cada variable tiene un tipo. El programa comienza en main y devuelve un estado al sistema. Aprende a diferenciar el número impreso del código que indica si el proceso terminó bien.

Si es tu primera vez, aprende [cómo abrir el editor, guardar un archivo y usar una terminal](../../Desde-cero.md). No necesitas conocer las otras tecnologías del repositorio. En esta sesión usa datos inventados y trabaja en una copia.

## 1. Prepara una sola herramienta

[Instalación y distribución oficial](https://gcc.gnu.org/)

En Ubuntu puedes instalar los paquetes con `sudo apt install build-essential gdb`. El primero incluye el compilador y herramientas para enlazar. El segundo permite pausar un programa para mirar valores. Ejecuta `gcc --version`. El código fuente termina en .c, el objeto intermedio suele terminar en .o y el ejecutable de Linux puede no tener extensión.

## 2. Escribe tu primer programa

Abre la carpeta **Stack-Tecnologico/C/** en el editor. Encontrarás [inicio.c](inicio.c) con el ejemplo resuelto. Para aprender a escribirlo, abre otra pestaña en blanco y reproduce cada línea sin copiar los números. Conserva el original para comparar.

```c
#include <stdio.h>
int main(void) {
    int base = 80;
    int demora = 20;
    printf("%d\n", base + demora);
    return 0;
}
```

## 3. Lee los símbolos y sigue los datos

**Línea 1** · `#include <stdio.h>`

La directiva incluye las declaraciones de entrada y salida. Permite al compilador comprobar cómo llamas a printf.

**Línea 2** · `int main(void) {`

int al principio promete un entero al terminar. main es la entrada del programa. void entre paréntesis indica que no recibe argumentos. La llave abre el cuerpo.

**Línea 3** · `int base = 80;`

Reserva una variable local entera con valor 80. El punto y coma termina la declaración.

**Línea 4** · `int demora = 20;`

Crea un segundo entero independiente con valor 20.

**Línea 5** · `printf("%d\n", base + demora);`

Primero suma 80 y 20. printf utiliza %d para mostrar un int decimal. La barra invertida seguida de n añade un salto de línea.

**Línea 6** · `return 0;`

Devuelve al sistema el estado cero de ejecución correcta. El valor visible sigue siendo 100.

**Línea 7** · `}`

La llave termina el cuerpo y con él el ámbito de las dos variables.

## 4. Ejecútalo y comprueba tu predicción

Abre Bash en la raíz del repositorio. La primera orden cambia a la carpeta de esta tecnología. La segunda ejecuta el archivo de referencia.

```bash
cd "Stack-Tecnologico/C"
gcc -std=c17 -Wall -Wextra inicio.c -o inicio && ./inicio
```

gcc compila y enlaza. -std=c17 elige el estándar y -Wall y -Wextra activan advertencias. -o nombra el ejecutable. && continúa solo si la orden anterior tuvo éxito. ./ busca el archivo en esta carpeta.

**Resultado esperado**

```text
100
```

**Tu turno.** Sustituye 20 por 0 para obtener 80. Consulta el estado con echo $? inmediatamente después. Para practicar sin cambiar el original, guarda una copia en otra carpeta con el mismo nombre. Abre una terminal en esa carpeta y repite la segunda orden.

## 5. Fundamentos para seguir practicando

Los fragmentos de esta sección se leen en el contexto del programa anterior o en una copia de práctica. Cuando un ejemplo utiliza un nombre nuevo, comprueba que lo hayas declarado antes de ejecutarlo.

### Valores y tipos

`int` guarda enteros, `double` admite fracciones y `char` ocupa un byte. El carácter 'A' y la cadena "A" difieren. La cadena incluye un terminador cero.

### Cómo tomar una decisión

`if (base > 0) { printf("positivo\n"); }` comprueba una expresión. C trata el cero como falso y otros enteros como verdaderos. `==` compara y `=` asigna.

### Cómo trabajar con varios datos

`int datos[] = {80, 120};` define dos elementos. `for (int i = 0; i < 2; ++i)` inicia en cero, comprueba el límite y avanza tras cada vuelta. Añade un cuerpo entre llaves que imprima datos[i].

### Cómo reutilizar una operación

`int doble(int n) { return n * 2; }` declara retorno y parámetro enteros. Coloca la definición antes de main y llama a doble(3) desde main.

### Prueba de comprensión

Usa el operador & para obtener la dirección de una variable y * para acceder al valor de un puntero válido. Un arreglo solo permite índices desde cero hasta tamaño menos uno.

## 6. Del primer programa al trabajo real

El próximo ejercicio trata sobre **longitudes de mensajes**. Antes de programar analiza estos datos de práctica, una cabecera de 2 y dos bytes de datos. Elige uno de los cuatro perfiles. En este nivel basta con hacer las comprobaciones sobre papel.

### QA y automatización

Escribe una tabla con entrada, resultado esperado y observado. Empieza por el programa de arriba y después describe un caso límite para longitudes de mensajes. Explica qué requisito determina tu respuesta.

[Taller paso a paso](../../Herramientas.md#qa)

### Desarrollo backend

Dibuja tres columnas. Anota los datos que llegan, la regla que aplicarías y el resultado que entregarías. Usa como entrada una cabecera de 2 y dos bytes de datos. Distingue un resultado válido de una entrada que deberías rechazar.

[Taller paso a paso](../../Herramientas.md#backend)

### Ciberseguridad defensiva

Marca qué datos de longitudes de mensajes podrían proceder de una persona o de un archivo externo. Pregúntate qué conservarías en un registro de diagnóstico. Ten presente esta precaución. El tamaño entregado por el lector es el límite real de lectura.

[Taller paso a paso](../../Herramientas.md#seguridad)

### Redes y diagnóstico

Distingue un dato ya guardado de una comunicación en vivo. En el ejercicio de longitudes de mensajes identifica qué se puede demostrar con la muestra y qué requeriría observar una conexión real.

[Taller paso a paso](../../Herramientas.md#redes)

## 7. Seguridad y criterio para avanzar

Un int tiene un rango finito. No sumes mediciones externas sin fijar sus límites. Mantén el formato de printf constante y ajustado al tipo.

- [ ] Puedo explicar el resultado `100` sin ejecutar el programa.
- [ ] Cambié una entrada, predije el efecto y comprobé el resultado.
- [ ] Puedo explicar por qué importa esta precaución. El tamaño entregado por el lector es el límite real de lectura.
- [ ] Resolví el reto de transición. Agrupa tres enteros en un arreglo, recórrelo sin exceder el tamaño y crea una función que reciba el puntero y la cantidad.

[Siguiente nivel · Junior](02-Junior.md)
