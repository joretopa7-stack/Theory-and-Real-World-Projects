#include <iostream>
#include <vector>
int main() {
    const std::vector<int> tiempos{80, 120};
    int suma = 0;
    for (int ms : tiempos) {
        suma += ms;
    }
    std::cout << suma << '\n';
}
