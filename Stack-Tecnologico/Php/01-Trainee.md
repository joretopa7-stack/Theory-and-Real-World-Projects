<img src="../../recursos/Php.svg" width="78" alt="PHP">

# PHP · Trainee

[Índice de PHP](Guia_Completa_Php.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Empieza aquí

PHP puede ejecutar archivos desde una terminal y atender solicitudes en un servidor. Primero aprenderás a guardar valores, recorrer una lista y escribir una respuesta sin configurar una web.

Si es tu primera vez, aprende [cómo abrir el editor, guardar un archivo y usar una terminal](../../Desde-cero.md). No necesitas conocer las otras tecnologías del repositorio. En esta sesión usa datos inventados y trabaja en una copia.

## 1. Prepara una sola herramienta

[Instalación y distribución oficial](https://www.php.net/manual/es/install.php)

En Ubuntu 24.04 puedes instalar los paquetes con `sudo apt install php-cli php-sqlite3`. CLI es la interfaz para ejecutar archivos desde la terminal. El segundo paquete proporciona soporte SQLite para la ampliación. Comprueba `php --version` y confirma con `php -m` que aparecen filter y pdo_sqlite.

## 2. Escribe tu primer programa

Abre la carpeta **Stack-Tecnologico/Php/** en el editor. Encontrarás [inicio.php](inicio.php) con el ejemplo resuelto. Para aprender a escribirlo, abre otra pestaña en blanco y reproduce cada línea sin copiar los números. Conserva el original para comparar.

```php
<?php
$tiempos = [80, 120];
$suma = 0;
foreach ($tiempos as $ms) {
    $suma += $ms;
}
echo $suma, PHP_EOL;
```

## 3. Lee los símbolos y sigue los datos

**Línea 1** · `<?php`

La etiqueta abre el bloque de PHP. No añadas texto ni espacios antes de ella si después vas a enviar cabeceras HTTP.

**Línea 2** · `$tiempos = [80, 120];`

El signo dólar inicia el nombre de la variable. Los corchetes forman un arreglo con dos valores enteros. El punto y coma termina la asignación.

**Línea 3** · `$suma = 0;`

Crea un contador numérico que inicialmente vale cero.

**Línea 4** · `foreach ($tiempos as $ms) {`

foreach recorre el arreglo. as enlaza el elemento actual con la variable ms. La llave abre el bloque repetido.

**Línea 5** · `$suma += $ms;`

La asignación abreviada suma el valor actual. En la primera vuelta produce 80 y en la segunda 200.

**Línea 6** · `}`

Termina el cuerpo del recorrido.

**Línea 7** · `echo $suma, PHP_EOL;`

echo escribe dos argumentos separados por coma. El primero contiene el resultado y PHP_EOL representa el salto de línea del sistema.

## 4. Ejecútalo y comprueba tu predicción

Abre Bash en la raíz del repositorio. La primera orden cambia a la carpeta de esta tecnología. La segunda ejecuta el archivo de referencia.

```bash
cd "Stack-Tecnologico/Php"
php inicio.php
```

Usa la interfaz de consola de PHP para interpretar el archivo. La etiqueta de apertura indica dónde empieza el programa.

**Resultado esperado**

```text
200
```

**Tu turno.** Cambia el arreglo por [3, 4, 5] y espera 12. Para practicar sin cambiar el original, guarda una copia en otra carpeta con el mismo nombre. Abre una terminal en esa carpeta y repite la segunda orden.

## 5. Fundamentos para seguir practicando

Los fragmentos de esta sección se leen en el contexto del programa anterior o en una copia de práctica. Cuando un ejemplo utiliza un nombre nuevo, comprueba que lo hayas declarado antes de ejecutarlo.

### Valores y tipos

`int` describe enteros, `float` decimales, `string` texto y `bool` un valor lógico. En PHP el punto concatena texto y el signo más suma números.

### Cómo tomar una decisión

`if ($suma === 200) { echo "exacto"; }` exige coincidencia de valor y tipo. Si fuera el texto "200", la condición sería falsa.

### Cómo trabajar con varios datos

`count($tiempos)` cuenta elementos. `$tiempos[0]` lee el primero y `$tiempos[] = 90;` añade otro. Un arreglo también puede usar claves de texto.

### Cómo reutilizar una operación

`function doble(int $n): int { return $n * 2; }` declara un argumento entero y un retorno entero. `echo doble(3);` muestra 6.

### Prueba de comprensión

Con datos externos revisa presencia, tipo y rango por separado. Una clave ausente y una clave con null no se distinguen con isset. Usa array_key_exists si importa la diferencia.

## 6. Del primer programa al trabajo real

El próximo ejercicio trata sobre **cantidades solicitadas**. Antes de programar analiza estos datos de práctica, textos 1, 100 y 101. Elige uno de los cuatro perfiles. En este nivel basta con hacer las comprobaciones sobre papel.

### QA y automatización

Escribe una tabla con entrada, resultado esperado y observado. Empieza por el programa de arriba y después describe un caso límite para cantidades solicitadas. Explica qué requisito determina tu respuesta.

[Taller paso a paso](../../Herramientas.md#qa)

### Desarrollo backend

Dibuja tres columnas. Anota los datos que llegan, la regla que aplicarías y el resultado que entregarías. Usa como entrada textos 1, 100 y 101. Distingue un resultado válido de una entrada que deberías rechazar.

[Taller paso a paso](../../Herramientas.md#backend)

### Ciberseguridad defensiva

Marca qué datos de cantidades solicitadas podrían proceder de una persona o de un archivo externo. Pregúntate qué conservarías en un registro de diagnóstico. Ten presente esta precaución. Una petición puede enviar un arreglo en lugar de texto.

[Taller paso a paso](../../Herramientas.md#seguridad)

### Redes y diagnóstico

Distingue un dato ya guardado de una comunicación en vivo. En el ejercicio de cantidades solicitadas identifica qué se puede demostrar con la muestra y qué requeriría observar una conexión real.

[Taller paso a paso](../../Herramientas.md#redes)

## 7. Seguridad y criterio para avanzar

Evita depender de conversiones implícitas al sumar. Si el dato llega por HTTP, comprueba su tipo y valida el rango antes de usarlo.

- [ ] Puedo explicar el resultado `200` sin ejecutar el programa.
- [ ] Cambié una entrada, predije el efecto y comprobé el resultado.
- [ ] Puedo explicar por qué importa esta precaución. Una petición puede enviar un arreglo en lugar de texto.
- [ ] Resolví el reto de transición. Separa una función que reciba un arreglo y devuelva un entero. Practica la diferencia entre devolver un dato y escribirlo con echo.

[Siguiente nivel · Junior](02-Junior.md)
