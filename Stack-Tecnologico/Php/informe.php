<?php
declare(strict_types=1); // Activa llamadas escalares estrictas en este archivo.

// mixed permite examinar incluso entradas inesperadas. ?int admite null.
function limite(mixed $dato): ?int {
    if (!is_string($dato)) {
        return null; // Una petición podría enviar una lista.
    }
    // Las opciones internas fijan límites inclusivos.
    $rango = ['options' => ['min_range' => 1, 'max_range' => 100]];
    $n = filter_var($dato, FILTER_VALIDATE_INT, $rango);
    return $n === false ? null : $n; // Distingue el fallo de un número.
}

$salida = []; // Construye una lista para imprimir una sola línea.
foreach (['25', '101', ['5']] as $entrada) {
    $salida[] = limite($entrada) ?? 400; // Si es null, añade 400.
}
echo implode(' ', $salida), PHP_EOL; // Une con espacios y termina la línea.
