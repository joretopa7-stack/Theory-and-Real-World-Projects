// main indica que este paquete produce un ejecutable.
package main

import (
    "fmt"       // Formatea valores para la terminal.
    "net/netip" // Representa direcciones sin hacer consultas DNS.
)

func main() {
    // []string es una secuencia de cadenas de longitud variable.
    datos := []string{"10.0.0.7", "fd00::1", "192.0.2.1", "mal"}
    privadas, invalidas := 0, 0
    // _ descarta el índice. texto recibe una copia de cada cadena.
    for _, texto := range datos {
        ip, err := netip.ParseAddr(texto)
        if err != nil { // Comprueba el error antes de usar ip.
            invalidas++
            continue
        }
        // Unmap normaliza direcciones IPv4 representadas dentro de IPv6.
        if ip.Unmap().IsPrivate() {
            privadas++
        }
    }
    fmt.Println(privadas, invalidas) // Separa con espacio y añade salto.
}
