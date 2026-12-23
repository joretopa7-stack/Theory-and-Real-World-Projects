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
