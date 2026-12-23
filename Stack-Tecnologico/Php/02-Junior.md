<img src="../../recursos/Php.svg" width="78" alt="PHP">

# PHP · Junior

[Índice de PHP](Guia_Completa_Php.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Validar la paginación de una API

[Inicio](../../README.md) · [Código fuente](informe.php) · [Referencia técnica](https://www.php.net/manual/es/) · [Proyectos integradores](../../Proyectos.md)

Los parámetros HTTP suelen llegar como texto. Aceptamos cantidades enteras entre 1 y 100. Los valores rechazados se traducen aquí al estado 400.

## Antes de escribir código

Una API deja elegir cuántos resultados devuelve por página. Un cliente puede mandar el texto '25', un número excesivo o una lista inesperada. Antes de construir una consulta hay que decidir qué formatos acepta el servicio.

[Primeros pasos con la terminal](../../Desde-cero.md) · [Leer el programa por líneas](#recorrido) · [Seguridad](#seguridad) · [Prácticas profesionales](#perfiles)

## 1. Prepara la sesión

[Instalación y distribución oficial](https://www.php.net/manual/es/install.php)

En Ubuntu 24.04 puedes instalar los paquetes con `sudo apt install php-cli php-sqlite3`. CLI es la interfaz para ejecutar archivos desde la terminal. El segundo paquete proporciona soporte SQLite para la ampliación. Comprueba `php --version` y confirma con `php -m` que aparecen filter y pdo_sqlite.

**Entorno de referencia** — PHP 8.2+ CLI. Instala PHP CLI con la extensión filter. Un servidor web no es necesario para esta práctica.

En una copia del repositorio abre una terminal Bash nueva en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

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

Abre [informe.php](informe.php) en otra pestaña. Los números del recorrido corresponden a ese archivo, incluidos comentarios y espacios en blanco. En el código, `//` inicia un comentario de una línea. Primero intenta predecir la salida. Después sigue cada paso en el orden indicado.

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

<a id="recorrido"></a>
### Qué ocurre desde el inicio hasta la salida

**Paso 1 · [Líneas 1-2](informe.php#L1-L2)**

La etiqueta de apertura indica que comienza código PHP. declare activa tipos escalares estrictos para llamadas realizadas desde este archivo. Las líneas terminan con punto y coma. No hace falta una etiqueta final en un archivo que contiene solo PHP.

**Paso 2 · [Línea 5](informe.php#L5)**

function declara una función. El dólar distingue variables de nombres de funciones. mixed permite inspeccionar cualquier tipo recibido. Los dos puntos separan el nombre y sus parámetros del tipo devuelto. El interrogante de ?int admite tanto un entero como null.

**Paso 3 · [Líneas 15-16](informe.php#L15-L16)**

El programa inicializa salida como un arreglo vacío. foreach recorre tres elementos. Los primeros son textos. El tercero es otro arreglo porque '5' está rodeado por corchetes internos. En cada vuelta as asigna el elemento completo a entrada.

**Paso 4 · [Línea 17](informe.php#L17)**

Primero se llama a limite con la entrada de esa vuelta. Si devuelve null, el operador ?? elige 400. Los corchetes vacíos a la izquierda añaden el resultado al final, sin reemplazar el anterior. 400 representa un error didáctico en este listado.

**Paso 5 · [Líneas 6-8](informe.php#L6-L8)**

is_string pregunta por el tipo. El signo ! invierte la respuesta. La lista que contiene '5' no se admite aunque el texto de su interior parezca un número. El retorno temprano protege a las instrucciones que esperan un único valor.

**Paso 6 · [Línea 10](informe.php#L10)**

Las flechas relacionan claves con valores de un arreglo asociativo. La clave options apunta a un segundo arreglo. min_range y max_range tienen significado para el filtro de enteros. Tanto 1 como 100 están incluidos.

**Paso 7 · [Líneas 11-13](informe.php#L11-L13)**

filter_var recibe dato, tipo de filtro y configuración. Con '25' produce el entero 25. Con '101' devuelve el booleano false. Los tres signos igual exigen coincidencia de valor y tipo. El operador ternario elige null si hubo fallo o el entero convertido en caso contrario.

**Paso 8 · [Línea 19](informe.php#L19)**

implode une los valores con un espacio. echo escribe esa cadena y PHP_EOL añade el final de línea que corresponde al sistema operativo. Este programa de consola no envía una respuesta HTTP real.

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

<a id="seguridad"></a>
### Seguridad · Tipos de parámetros y consultas

**Qué podría salir mal.** Convertir una entrada a entero antes de validarla puede aceptar parcialmente un formato que querías rechazar. Distingue un campo ausente de un campo presente con valor inválido. El límite evita peticiones excesivas por página, pero no impide muchas peticiones seguidas.

**Cómo comprobarlo en una copia.** Añade los textos '1', '100', '0' y '5.5' al arreglo. Debes ver 1, 100 y dos rechazos. Añade un entero 25 sin comillas para comprobar que el contrato actual exige texto. Documenta esa diferencia si aceptas también JSON.

**Qué queda por proteger.** Utiliza sentencias preparadas para valores SQL y una lista explícita para nombres de columnas. Si amplías el rango a 400, el marcador de error sería ambiguo. Devuelve por separado el estado HTTP y el dato validado.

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

<a id="perfiles"></a>
## 5. Aplica el ejercicio a tu perfil

Elige un perfil. Empieza por su taller común con herramientas básicas y pasa después a la práctica específica. Los ejemplos de integración presuponen el proyecto o paquete que se menciona. Las pruebas de la sección 3 son independientes de estas ampliaciones.

### QA y automatización

**PHPUnit** · construye un proveedor de datos y usa assertSame para detectar diferencias entre cadenas y enteros.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#qa)

**Práctica con PHPUnit.** Mueve la función a un archivo independiente para cargarla sin imprimir la demostración. En un caso de prueba usa `$this->assertSame(25, limite('25'));` y `$this->assertNull(limite(['25']));`. Con PHPUnit instalado en el proyecto ejecuta `vendor/bin/phpunit tests`. assertSame detecta si devuelves texto en lugar de entero.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**PDO** · enlaza el límite validado con PDO::PARAM_INT y ordena por una columna fija antes de paginar.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#backend)

**Práctica con PDO.** En una conexión SQLite de prueba prepara `SELECT id FROM eventos ORDER BY id LIMIT :n` con prepare. Tras validar, usa `$consulta->bindValue(':n', $n, PDO::PARAM_INT);` y luego `$consulta->execute();`. Con cuatro filas y límite dos espera los dos primeros identificadores.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**PHPStan** · obliga a tratar el retorno nullable y rechaza arreglos en parámetros escalares antes de acceder a datos.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#seguridad)

**Práctica con PHPStan.** Con la dependencia de desarrollo instalada ejecuta `vendor/bin/phpstan analyse --level=8 informe.php`. Revisa primero cualquier uso de mixed y las ramas donde puede quedar null. El nivel controla la exigencia del análisis. Contrasta los resultados con las pruebas de entradas reales.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**curl** · compara una petición local con parámetro ausente y otra con valor vacío. Documenta el código HTTP de cada una.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#redes)

**Práctica con curl.** Pide al laboratorio `/salud?limite=25` y `/salud?limite=` con curl -i y las URL completas entre comillas. Ambos casos devuelven 200 porque el servicio de demostración descarta la consulta. Al crear tu propia API PHP exige un rechazo para el segundo caso y comprueba el estado, además del cuerpo.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con PHP

Distingue parámetro ausente de parámetro inválido. Usa array_key_exists para aplicar 25 solo cuando falte la clave. Si llega null o una lista, devuelve error. Comprueba que 100 sigue siendo válido.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Arrays asociativos, tipos de retorno, excepciones, espacios de nombres, Composer, PDO y separación de controladores y servicios.

[Volver al índice de las 14 guías](../../README.md)

## Antes de pasar a Intermedio

- [ ] Expliqué cada paso y reproduje los tres casos sin cambiar el archivo de referencia.
- [ ] Completé la práctica de mi perfil y guardé el resultado junto con la versión de la herramienta.
- [ ] Puedo justificar la siguiente decisión. Una petición puede enviar un arreglo en lugar de texto.

[Continuar con Paginación de registros](03-Intermedio.md)
