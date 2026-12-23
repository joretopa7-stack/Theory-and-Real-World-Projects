// int? permite devolver un entero o null.
int? leer(String? texto) {
  if (texto == null) return null; // A partir de aquí texto es String.
  final ms = int.tryParse(texto.trim(), radix: 10); // Base decimal.
  if (ms == null || ms < 0) return null; // Filtra conversiones fallidas.
  return ms;
}

void main() {
  // El tipo de los elementos admite datos ausentes.
  final datos = <String?>[' 30 ', null, '0', '-1', 'error'];
  // map aplica leer. whereType conserva enteros. toList evalúa una vez.
  final tiempos = datos.map(leer).whereType<int>().toList();
  if (tiempos.isEmpty) {
    print('sin datos');
    return; // Evita dividir entre cero.
  }
  // fold empieza en cero y acumula cada lectura.
  final suma = tiempos.fold<int>(0, (total, ms) => total + ms);
  print('${suma / tiempos.length} ms'); // Interpola el resultado decimal.
}
