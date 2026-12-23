<img src="../../recursos/Assembly.svg" width="78" alt="Assembly">

# Assembly x86-64 · Junior

[Índice de Assembly x86-64](Guia_Completa_Assembly.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Interpretar un puerto en orden de red

[Inicio](../../README.md) · [Código fuente](informe.s) · [Referencia técnica](https://sourceware.org/binutils/docs/as/) · [Proyectos integradores](../../Proyectos.md)

Dos bytes 0x01 y 0xbb representan 443 porque 1 × 256 + 187 = 443. El programa imprime 1 si coincide y 0 si difiere.

## Antes de escribir código

Un puerto es un número que identifica un extremo de transporte dentro de un equipo. El número 443 suele utilizarse con HTTPS. Este programa solo reconoce el número guardado en dos bytes. No abre conexiones ni comprueba que exista cifrado.

[Primeros pasos con la terminal](../../Desde-cero.md) · [Leer el programa por líneas](#recorrido) · [Seguridad](#seguridad) · [Prácticas profesionales](#perfiles)

## 1. Prepara la sesión

[Instalación y distribución oficial](https://www.gnu.org/software/binutils/)

En Ubuntu x86-64 puedes instalar los paquetes con `sudo apt install binutils gdb`. Ejecuta `uname -m` para comprobar la arquitectura. binutils incluye as, ld, objdump y readelf. El primero traduce instrucciones, el segundo enlaza y los demás permiten examinar el resultado. En ARM utiliza un entorno Linux x86-64 de práctica para seguir exactamente este ejemplo.

**Entorno de referencia** — GNU binutils en Linux x86-64. Comprueba que uname -m imprima x86_64. Usa GNU as y ld dentro de Linux o WSL x86-64. La convención de llamadas cambia en otros sistemas.

En una copia del repositorio abre una terminal Bash nueva en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

```bash
# cd cambia el directorio de trabajo. Las comillas mantienen la ruta unida.
cd "Stack-Tecnologico/Assembly"
# Consulta la versión instalada antes de interpretar errores del código.
as --version
# Ejecuta el ejemplo de esta carpeta.
as --64 informe.s -o informe.o && ld informe.o -o informe && ./informe
```

El resultado esperado en la salida estándar es **1**. Si el intérprete no encuentra el archivo, ejecuta `pwd` para mostrar el directorio actual y `ls` para comprobar el nombre exacto.

## 2. Lee la sintaxis antes de ejecutar

Abre [informe.s](informe.s) en otra pestaña. Los números del recorrido corresponden a ese archivo, incluidos comentarios y espacios en blanco. En este ejemplo, `#` introduce comentarios explicativos. Primero intenta predecir la salida. Después sigue cada paso en el orden indicado.

En sintaxis Intel se escribe `operación destino, fuente`. Los corchetes designan memoria y BYTE PTR fija el tamaño de lectura. RIP permite localizar datos respecto de la instrucción siguiente. AL son los ocho bits bajos de EAX. as --64 genera un objeto de 64 bits. ld resuelve símbolos y crea el ejecutable. Cada -o nombra la salida. && detiene la cadena ante un error.

```asm
.intel_syntax noprefix       # Destino primero, fuente después.
.section .rodata             # Datos que el programa solo lee.
puerto: .byte 0x01, 0xbb     # Byte alto seguido del bajo.
.section .data               # Memoria modificable.
salida: .ascii "0\n"         # Dos bytes, dígito y salto de línea.
.section .text               # Instrucciones de la CPU.
.global _start               # Expone el punto de entrada al enlazador.
_start:
    movzx eax, BYTE PTR [rip + puerto]     # Extiende el byte alto con ceros.
    shl eax, 8                             # Lo desplaza ocho bits a la izquierda.
    mov al, BYTE PTR [rip + puerto + 1]    # Rellena los ocho bits inferiores.
    cmp eax, 443                           # Actualiza banderas sin cambiar eax.
    jne escribir                           # Si difiere, conserva el carácter 0.
    mov BYTE PTR [rip + salida], 49        # 49 es el código ASCII del dígito 1.
escribir:
    mov eax, 1                  # Linux x86-64 identifica write con el número 1.
    mov edi, 1                  # Primer argumento, salida estándar.
    lea rsi, [rip + salida]     # Segundo argumento, dirección del texto.
    mov edx, 2                  # Tercer argumento, cantidad de bytes.
    syscall                     # Solicita la escritura al núcleo.
    cmp rax, 2                  # write debe devolver dos bytes escritos.
    setne dil                   # Si no coincide, el estado será 1.
    movzx edi, dil              # Extiende a 32 bits sin conservar basura.
    mov eax, 60                 # Número de exit en esta plataforma.
    syscall                     # Termina el proceso con el estado de edi.
```

<a id="recorrido"></a>
### Qué ocurre desde el inicio hasta la salida

**Paso 1 · [Líneas 1-3](informe.s#L1-L3)**

Una directiva con punto da instrucciones al ensamblador. intel_syntax noprefix elige el orden destino, fuente y registros sin prefijo. rodata almacena constantes. La etiqueta puerto da nombre a una dirección. La directiva byte escribe 1 y 187 en posiciones sucesivas. El prefijo 0x indica hexadecimal y la letra b vale once, de modo que bb equivale a 11 × 16 + 11.

**Paso 2 · [Líneas 4-5](informe.s#L4-L5)**

data permite escribir. La etiqueta salida apunta a dos bytes. El carácter 0 se codifica como 48 y el salto de línea como 10. Esta cadena comienza con la respuesta negativa. Solo hará falta cambiar un byte si el puerto coincide.

**Paso 3 · [Líneas 6-8](informe.s#L6-L8)**

text contiene las instrucciones. global hace visible el símbolo al enlazador. El punto de entrada _start es donde empieza a trabajar el procesador en este ejecutable. Las declaraciones anteriores prepararon el archivo y sus datos.

**Paso 4 · [Línea 9](informe.s#L9)**

Un registro es un espacio de trabajo dentro del procesador. EAX tiene 32 bits. RIP permite referirse a la ubicación de las instrucciones. La expresión entre corchetes identifica memoria, BYTE PTR limita la lectura a un byte y movzx completa los demás bits con ceros. Ahora EAX vale 1.

**Paso 5 · [Líneas 10-11](informe.s#L10-L11)**

shl desplaza el 1 ocho posiciones, lo que aquí equivale a multiplicar por 256. AL designa los ocho bits inferiores de EAX. El +1 de la dirección avanza al segundo byte. Al cargar 187 allí conservamos el byte superior y obtenemos 256 + 187 = 443.

**Paso 6 · [Líneas 12-15](informe.s#L12-L15)**

cmp compara mediante una resta cuyo resultado no se almacena. La bandera de cero se activa cuando ambos números coinciden. jne salta a escribir si son diferentes. En este caso se continúa en la línea 14, que guarda el valor ASCII 49, es decir, el carácter 1. La etiqueta escribir sirve a las dos rutas.

**Paso 7 · [Líneas 16-20](informe.s#L16-L20)**

La convención de Linux x86-64 usa el registro RAX para elegir el servicio. Escribir en EAX pone a cero los bits altos de RAX. El número 1 pide write. EDI fija el destino 1, la salida estándar. lea calcula la dirección del búfer, sin leer su contenido. EDX vale 2 por los dos bytes. syscall pide al núcleo que realice la operación.

**Paso 8 · [Líneas 21-25](informe.s#L21-L25)**

La escritura devuelve en RAX el número de bytes escritos o un error. Si difiere de 2, setne deja 1 en DIL. movzx extiende ese valor a EDI. El número 60 selecciona exit. El proceso devuelve cero si escribió ambos bytes, independientemente del dígito mostrado.

### Cinco expresiones para practicar

Lee cada fragmento en su contexto. Algunas filas usan variables declaradas en las anteriores. Son piezas de sintaxis para integrar en el ejemplo.

| Sintaxis | Qué hace y cuándo usarla |
| --- | --- |
| `mov eax, 1` | Copia el inmediato 1 en EAX y limpia la mitad superior de RAX. |
| `shl eax, 8` | Desplaza ocho posiciones. En este caso 1 se convierte en 256. |
| `mov al, 187` | Reemplaza solo el byte bajo, dejando 443 en EAX. |
| `cmp eax, 443` | Calcula banderas como una resta sin guardar la diferencia. |
| `sete dl` | Escribe 1 en DL si ZF vale uno. El resto de RDX permanece igual. |

### Sigue los valores a mano

EAX pasa de 1 a 256 tras shl. Escribir 187 en AL deja 443. cmp activa ZF y jne no salta. El búfer pasa de 48 a 49.

### Decisión de diseño

La CPU x86-64 almacena enteros multibyte en little-endian. Cargar una palabra de red directamente invertiría la interpretación. Leer cada byte con extensión a cero hace explícita la reconstrucción. Este ejemplo lee exactamente dos bytes estáticos.

## 3. Comprueba los límites

Invierte los bytes → 0. Usa 0x01 y 0xbc → 0. Si obtienes 0 con la entrada original, comprueba EAX después de mov al. Debe valer 0x01bb.

En el archivo original ubica `0x01, 0xbb`. Para cada fila comienza desde el original y cambia únicamente ese fragmento. El símbolo ↵ representa un salto de línea.

| Prueba | Sustitución | Salida esperada |
| --- | --- | --- |
| Control | `0x01, 0xbb` | `1` |
| A | `0xbb, 0x01` | `0` |
| B | `0x01, 0xbc` | `0` |

El [verificador](../../verificar.py) automatiza las tres ejecuciones a partir de [casos.json](../../casos.json). Usa Python 3.10+ como herramienta auxiliar. Ejecuta desde la carpeta de esta guía.

```bash
# ../.. sube dos niveles. El argumento final selecciona la clave del archivo de casos.
python3 ../../verificar.py Assembly
```

Espera tres líneas que comienzan por `OK`. Si editaste la entrada de forma manual, restaura el fragmento de control antes de ejecutar las pruebas. Un error de coincidencia indica que cambió el texto que el verificador busca.

<a id="seguridad"></a>
### Seguridad · Direcciones, tamaños y permisos

**Qué podría salir mal.** La CPU ejecuta el tamaño que indicas. El segundo acceso solo está justificado porque el archivo declara exactamente dos bytes de entrada. Si reemplazas esos datos por una lectura variable, comprueba la cantidad recibida antes de interpretar campos.

**Cómo comprobarlo en una copia.** Sin cambiar el tamaño del arreglo, sustituye los bytes por 0x00 y 0x00. Ensambla y ejecuta. Debe aparecer 0 y el proceso terminar correctamente. Revisa en readelf que la salida modificable y el código estén en secciones distintas.

**Qué queda por proteger.** La etiqueta no impone límites. Tampoco garantiza que el sistema haya escrito todos los bytes. Aquí se detecta la escritura incompleta y se comunica fallo. Un servicio real tendría que decidir cuándo reintentar.

## 4. Practica con las herramientas

### Primera comprobación

```bash
objdump -d -Mintel informe
```

-d desensambla las secciones ejecutables. -Mintel muestra destino antes que fuente. Compara las direcciones con las etiquetas del archivo fuente.

### Siguiente paso

```bash
readelf -S informe
```

-S enumera las secciones del ejecutable ELF. Localiza .text, .rodata y .data. La marca W indica escritura y X ejecución.

<a id="perfiles"></a>
## 5. Aplica el ejercicio a tu perfil

Elige un perfil. Empieza por su taller común con herramientas básicas y pasa después a la práctica específica. Los ejemplos de integración presuponen el proyecto o paquete que se menciona. Las pruebas de la sección 3 son independientes de estas ampliaciones.

### QA y automatización

**GDB** · avanza instrucción a instrucción con stepi y anota EAX tras cada movimiento y desplazamiento.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#qa)

**Práctica con GDB.** Abre `gdb ./informe`, escribe `starti` para detenerte al inicio y `display /x $eax` para mostrar el registro en hexadecimal. Avanza con `stepi` y comprueba 0x1, 0x100 y 0x1bb tras las tres instrucciones. `continue` prosigue y `quit` sale.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**GNU as** · separa el decodificador de la impresión. Define qué registros recibe y devuelve bajo la ABI System V antes de llamarlo desde C.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#backend)

**Práctica con GNU ld.** Tras ensamblar, ejecuta `nm informe.o` y localiza _start. Ejecuta `ld informe.o -o informe` y comprueba el punto de entrada con `readelf -h informe`. Así separas la traducción de instrucciones de la construcción del ejecutable. En backend sirve para diagnosticar componentes nativos.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**readelf** · verifica qué sección contiene cada dato y por qué el búfer modificable requiere permiso de escritura.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#seguridad)

**Práctica con readelf.** Ejecuta `readelf -lW informe`. La ele minúscula muestra segmentos cargables y W evita partir líneas. Busca las marcas R, W y E de lectura, escritura y ejecución. Investiga si algún segmento permite escribir y ejecutar a la vez. Revisa el binario propio sin alterar permisos.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**Wireshark** · compara los dos bytes de un puerto en una captura de práctica con el decimal mostrado por el decodificador.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#redes)

**Práctica con Wireshark.** Abre una captura de práctica, despliega TCP y selecciona Destination Port. Observa los bytes resaltados. Para 443 deberían verse 01 bb. Para otro puerto multiplica el primer byte por 256 y añade el segundo. Compara con el número que muestra el analizador.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con Assembly

Adapta la comparación para el puerto 8080. Divide por 256 para obtener 31 y resto 144. Escribe los bytes 0x1f y 0x90, cambia el inmediato de cmp y verifica que invertirlos produce 0.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Binario y hexadecimal, registros parciales, banderas, saltos, pila, ABI, alineación y diferencias entre direcciones y valores.

[Volver al índice de las 14 guías](../../README.md)

## Antes de pasar a Intermedio

- [ ] Expliqué cada paso y reproduje los tres casos sin cambiar el archivo de referencia.
- [ ] Completé la práctica de mi perfil y guardé el resultado junto con la versión de la herramienta.
- [ ] Puedo justificar la siguiente decisión. Una dirección de inicio no indica el tamaño de una región de memoria.

[Continuar con Decodificador como función de biblioteca](03-Intermedio.md)
