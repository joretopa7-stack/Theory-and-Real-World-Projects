.intel_syntax noprefix
.section .text
.global _start
_start:
    mov edi, 2
    add edi, 3
    mov eax, 60
    syscall
