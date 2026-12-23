<img src="../../recursos/Assembly.svg" width="78" alt="Assembly">

# Assembly x86-64 · Trainee

[Índice de Assembly x86-64](Guia_Completa_Assembly.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Empieza aquí

Una instrucción de máquina cambia un registro, lee memoria o solicita una operación del sistema. Antes de tratar bytes de red aprenderás a sumar dos números y a observar el resultado como estado del proceso en Linux x86-64.

Si es tu primera vez, aprende [cómo abrir el editor, guardar un archivo y usar una terminal](../../Desde-cero.md). No necesitas conocer las otras tecnologías del repositorio. En esta sesión usa datos inventados y trabaja en una copia.

## 1. Prepara una sola herramienta

[Instalación y distribución oficial](https://www.gnu.org/software/binutils/)

En Ubuntu x86-64 puedes instalar los paquetes con `sudo apt install binutils gdb`. Ejecuta `uname -m` para comprobar la arquitectura. binutils incluye as, ld, objdump y readelf. El primero traduce instrucciones, el segundo enlaza y los demás permiten examinar el resultado. En ARM utiliza un entorno Linux x86-64 de práctica para seguir exactamente este ejemplo.

## 2. Escribe tu primer programa

Abre la carpeta **Stack-Tecnologico/Assembly/** en el editor. Encontrarás [inicio.s](inicio.s) con el ejemplo resuelto. Para aprender a escribirlo, abre otra pestaña en blanco y reproduce cada línea sin copiar los números. Conserva el original para comparar.

```asm
.intel_syntax noprefix
.section .text
.global _start
_start:
    mov edi, 2
    add edi, 3
    mov eax, 60
    syscall
```

## 3. Lee los símbolos y sigue los datos

**Línea 1** · `.intel_syntax noprefix`

La directiva indica que usaremos sintaxis Intel. En las instrucciones de este ejemplo se escribe destino y después fuente.

**Línea 2** · `.section .text`

Abre la parte del archivo destinada a instrucciones ejecutables.

**Línea 3** · `.global _start`

Expone el símbolo de entrada para que el enlazador lo encuentre.

**Línea 4** · `_start:`

La etiqueta identifica la dirección de la primera instrucción. Los dos puntos forman parte de la definición de una etiqueta.

**Línea 5** · `mov edi, 2`

mov copia el número dos en el registro EDI. Es una pequeña zona de almacenamiento del procesador.

**Línea 6** · `add edi, 3`

add toma el valor anterior de EDI, añade tres y deja cinco en EDI. La coma separa los dos operandos.

**Línea 7** · `mov eax, 60`

El registro EAX recibe el número 60. En Linux x86-64 esto identifica la solicitud de terminar el proceso. EDI conserva el cinco.

**Línea 8** · `syscall`

syscall transfiere el control al núcleo. El primer argumento de salida ya está en EDI. El programa no imprime texto. El shell puede leer el estado que recibió.

## 4. Ejecútalo y comprueba tu predicción

Abre Bash en la raíz del repositorio. La primera orden cambia a la carpeta de esta tecnología. La segunda ejecuta el archivo de referencia.

```bash
cd "Stack-Tecnologico/Assembly"
as --64 inicio.s -o inicio.o && ld inicio.o -o inicio && ./inicio; echo "$?"
```

as --64 produce un objeto para 64 bits. ld construye el ejecutable. Cada -o señala la salida. && continúa tras un paso correcto. El punto y coma permite consultar con echo el estado del último proceso aunque sea distinto de cero. Comprueba que no hubo errores de compilación.

**Resultado esperado**

```text
5
```

**Tu turno.** Cambia el 3 por 1. Vuelve a ensamblar y enlazar. Espera 3. Si solo ejecutas el binario anterior, verás el valor antiguo. Para practicar sin cambiar el original, guarda una copia en otra carpeta con el mismo nombre. Abre una terminal en esa carpeta y repite la segunda orden.

## 5. Fundamentos para seguir practicando

Los fragmentos de esta sección se leen en el contexto del programa anterior o en una copia de práctica. Cuando un ejemplo utiliza un nombre nuevo, comprueba que lo hayas declarado antes de ejecutarlo.

### Valores y tipos

Los números se representan con bits. Cuatro bits forman una cifra hexadecimal. `0x0f` vale 15 y `0x10` vale 16. EDI y EAX son registros de 32 bits.

### Cómo tomar una decisión

`cmp edi, 5` prepara las banderas para comparar. `je igual` salta a una etiqueta llamada igual si coincidieron. Un salto solo funciona si la etiqueta existe.

### Cómo trabajar con varios datos

Para repetir, inicializa un contador, identifica el inicio con una etiqueta, resta una unidad con dec y usa jnz para volver mientras el resultado sea distinto de cero. Comprueba el caso de cero antes de entrar.

### Cómo reutilizar una operación

`call` guarda una dirección de retorno y salta a una rutina. `ret` usa la dirección guardada. El punto de entrada _start no se llamó de esa forma y aquí termina mediante syscall.

### Prueba de comprensión

Un registro guarda bits sin indicar por sí mismo si son texto, entero o dirección. Dibuja el estado de los registros antes y después de cada instrucción. Nunca leas una dirección sin justificar su validez.

## 6. Del primer programa al trabajo real

El próximo ejercicio trata sobre **representación de puertos**. Antes de programar analiza estos datos de práctica, bytes 01 y bb en hexadecimal. Elige uno de los cuatro perfiles. En este nivel basta con hacer las comprobaciones sobre papel.

### QA y automatización

Escribe una tabla con entrada, resultado esperado y observado. Empieza por el programa de arriba y después describe un caso límite para representación de puertos. Explica qué requisito determina tu respuesta.

[Taller paso a paso](../../Herramientas.md#qa)

### Desarrollo backend

Dibuja tres columnas. Anota los datos que llegan, la regla que aplicarías y el resultado que entregarías. Usa como entrada bytes 01 y bb en hexadecimal. Distingue un resultado válido de una entrada que deberías rechazar.

[Taller paso a paso](../../Herramientas.md#backend)

### Ciberseguridad defensiva

Marca qué datos de representación de puertos podrían proceder de una persona o de un archivo externo. Pregúntate qué conservarías en un registro de diagnóstico. Ten presente esta precaución. Una dirección de inicio no indica el tamaño de una región de memoria.

[Taller paso a paso](../../Herramientas.md#seguridad)

### Redes y diagnóstico

Distingue un dato ya guardado de una comunicación en vivo. En el ejercicio de representación de puertos identifica qué se puede demostrar con la muestra y qué requeriría observar una conexión real.

[Taller paso a paso](../../Herramientas.md#redes)

## 7. Seguridad y criterio para avanzar

El estado que muestra el shell para una salida normal conserva ocho bits. No lo uses para transmitir resultados arbitrarios. En aplicaciones convencionales un estado distinto de cero suele señalar fallo.

- [ ] Puedo explicar el resultado `5` sin ejecutar el programa.
- [ ] Cambié una entrada, predije el efecto y comprobé el resultado.
- [ ] Puedo explicar por qué importa esta precaución. Una dirección de inicio no indica el tamaño de una región de memoria.
- [ ] Resolví el reto de transición. Distingue un registro de una dirección de memoria y compara el valor 5 con el carácter ASCII del dígito 5, que es 53.

[Siguiente nivel · Junior](02-Junior.md)
