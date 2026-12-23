package main
import "fmt"
func main() {
    tiempos := []int{80, 120}
    suma := 0
    for _, ms := range tiempos {
        suma += ms
    }
    fmt.Println(suma)
}
