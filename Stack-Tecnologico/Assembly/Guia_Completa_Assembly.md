<img src="../../recursos/Assembly.svg" width="78" alt="Assembly">

# Assembly · Interpretar un puerto en orden de red

[Inicio](../../README.md) · [Código fuente](informe.s) · [Referencia técnica](https://sourceware.org/binutils/docs/as/) · [Proyectos integradores](../../Proyectos.md)

Dos bytes 0x01 y 0xbb representan 443 porque 1 × 256 + 187 = 443. El programa imprime 1 si coincide y 0 si difiere.

## 1. Prepara la sesión

**Entorno de referencia** — GNU binutils en Linux x86-64. Comprueba que uname -m imprima x86_64. Usa GNU as y ld dentro de Linux o WSL x86-64. La convención de llamadas cambia en otros sistemas.

En una copia del repositorio abre Bash en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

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

## 5. Aplica el ejercicio a tu perfil

### QA y automatización

**GDB** · avanza instrucción a instrucción con stepi y anota EAX tras cada movimiento y desplazamiento.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**GNU as** · separa el decodificador de la impresión. Define qué registros recibe y devuelve bajo la ABI System V antes de llamarlo desde C.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**readelf** · verifica qué sección contiene cada dato y por qué el búfer modificable requiere permiso de escritura.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**Wireshark** · compara los dos bytes de un puerto en una captura de práctica con el decimal mostrado por el decodificador.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con Assembly

Adapta la comparación para el puerto 8080. Divide por 256 para obtener 31 y resto 144. Escribe los bytes 0x1f y 0x90, cambia el inmediato de cmp y verifica que invertirlos produce 0.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Binario y hexadecimal, registros parciales, banderas, saltos, pila, ABI, alineación y diferencias entre direcciones y valores.

[Volver al índice de las 14 guías](../../README.md)
