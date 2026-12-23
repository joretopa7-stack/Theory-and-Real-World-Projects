<img src="../../recursos/Php.svg" width="78" alt="PHP">

# PHP · Validar la paginación de una API

[Inicio](../../README.md) · [Código fuente](informe.php) · [Referencia técnica](https://www.php.net/manual/es/) · [Proyectos integradores](../../Proyectos.md)

Los parámetros HTTP suelen llegar como texto. Aceptamos cantidades enteras entre 1 y 100. Los valores rechazados se traducen aquí al estado 400.

## 1. Prepara la sesión

**Entorno de referencia** — PHP 8.2+ CLI. Instala PHP CLI con la extensión filter. Un servidor web no es necesario para esta práctica.

En una copia del repositorio abre Bash en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

```bash
# cd cambia el directorio de trabajo. Las comillas mantienen la ruta unida.
cd "Stack-Tecnologico/Php"
# Consulta la versión instalada antes de interpretar errores del código.
php --version
# Ejecuta el ejemplo de esta carpeta.
php informe.php
```

`php` interpreta el archivo mediante la interfaz de línea de comandos. El resultado esperado en la salida estándar es **25 400 400**. Si el intérprete no encuentra el archivo, ejecuta `pwd` para mostrar el directorio actual y `ls` para comprobar el nombre exacto.

## 2. Lee la sintaxis antes de ejecutar

`function nombre(tipo $dato): retorno` escribe el tipo de salida después del paréntesis. `=>` relaciona clave y valor en el arreglo. `condición ? a : b` elige una rama. La línea de comandos muestra números para practicar. En HTTP se envía el estado por separado del cuerpo.

```php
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
```

### Cinco expresiones para practicar

Lee cada fragmento en su contexto. Algunas filas usan variables declaradas en las anteriores. Son piezas de sintaxis para integrar en el ejemplo.

| Sintaxis | Qué hace y cuándo usarla |
| --- | --- |
| `$estado = 503;` | El prefijo $ forma parte de la referencia a la variable. |
| `$familia = intdiv($estado, 100);` | La división entera devuelve 5. |
| `$datos = ['limite' => '25'];` | El arreglo contiene una clave de texto y un valor de texto. |
| `$datos['limite'] ?? '10'` | Devuelve '25'. El respaldo cubre tanto ausencia como null. |
| `array_key_exists('limite', $datos)` | Comprueba presencia incluso cuando el valor es null. |

### Sigue los valores a mano

'25' se valida y se convierte al entero 25. '101' excede el máximo. El tercer valor es un arreglo y se rechaza antes de convertirlo.

### Decisión de diseño

strict_types controla conversiones en llamadas tipadas. Los datos HTTP todavía exigen validación. Convertir primero con un molde entero puede perder parte del texto y aceptar entradas que incumplen el contrato.

## 3. Comprueba los límites

Prueba '1' y '100' → ambos válidos. '0', '3.5' y null → 400. Si aparece el código como texto comprueba la apertura con <?php y que uses PHP CLI.

En el archivo original ubica `'25', '101', ['5']`. Para cada fila comienza desde el original y cambia únicamente ese fragmento. El símbolo ↵ representa un salto de línea.

| Prueba | Sustitución | Salida esperada |
| --- | --- | --- |
| Control | `'25', '101', ['5']` | `25 400 400` |
| A | `'1', '100'` | `1 100` |
| B | `'0', '3.5', null` | `400 400 400` |

El [verificador](../../verificar.py) automatiza las tres ejecuciones a partir de [casos.json](../../casos.json). Usa Python 3.10+ como herramienta auxiliar. Ejecuta desde la carpeta de esta guía.

```bash
# ../.. sube dos niveles. El argumento final selecciona la clave del archivo de casos.
python3 ../../verificar.py Php
```

Espera tres líneas que comienzan por `OK`. Si editaste la entrada de forma manual, restaura el fragmento de control antes de ejecutar las pruebas. Un error de coincidencia indica que cambió el texto que el verificador busca.

## 4. Practica con las herramientas

### Primera comprobación

```bash
php -l informe.php
```

-l activa la revisión sintáctica sin ejecutar el archivo. Una regla de negocio mal definida seguirá pasando.

### Siguiente paso

```bash
php -m
```

-m enumera los módulos activos del intérprete CLI. Busca filter. Una instalación de servidor puede cargar una configuración distinta.

## 5. Aplica el ejercicio a tu perfil

### QA y automatización

**PHPUnit** · construye un proveedor de datos y usa assertSame para detectar diferencias entre cadenas y enteros.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**PDO** · enlaza el límite validado con PDO::PARAM_INT y ordena por una columna fija antes de paginar.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**PHPStan** · obliga a tratar el retorno nullable y rechaza arreglos en parámetros escalares antes de acceder a datos.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**curl** · compara una petición local con parámetro ausente y otra con valor vacío. Documenta el código HTTP de cada una.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con PHP

Distingue parámetro ausente de parámetro inválido. Usa array_key_exists para aplicar 25 solo cuando falte la clave. Si llega null o una lista, devuelve error. Comprueba que 100 sigue siendo válido.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Arrays asociativos, tipos de retorno, excepciones, espacios de nombres, Composer, PDO y separación de controladores y servicios.

[Volver al índice de las 14 guías](../../README.md)
