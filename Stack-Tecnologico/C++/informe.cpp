#include <algorithm>  // sort ordena un intervalo.
#include <iostream>   // cout representa la salida estándar.
#include <optional>   // optional expresa que puede faltar el resultado.
#include <vector>     // vector administra su memoria.

// Se recibe una copia para preservar el orden de las muestras originales.
std::optional<double> mediana(std::vector<int> ms) {
    if (ms.empty()) return std::nullopt; // Evita índices inexistentes.
    std::sort(ms.begin(), ms.end());     // end apunta después del último.
    const auto i = ms.size() / 2;         // División entera.
    if (ms.size() % 2 != 0) return ms[i]; // Tamaño impar.
    // La conversión antes de sumar evita desbordar la suma de dos int.
    return (static_cast<double>(ms[i - 1]) + ms[i]) / 2;
}

int main() {
    const auto valor = mediana({900, 8, 12, 10});
    if (valor) std::cout << *valor << " ms\n"; // Lee solo si hay resultado.
}
