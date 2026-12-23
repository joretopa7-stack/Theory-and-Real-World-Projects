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
