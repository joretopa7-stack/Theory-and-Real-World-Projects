<img src="../../recursos/Rust.svg" width="78" alt="Rust">

# Rust · Trainee

[Índice de Rust](Guia_Completa_Rust.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Empieza aquí

Rust comprueba los tipos y el acceso a los datos al compilar. Una variable es inmutable de forma predeterminada. Para cambiar un contador necesitas declararlo expresamente.

Si es tu primera vez, aprende [cómo abrir el editor, guardar un archivo y usar una terminal](../../Desde-cero.md). No necesitas conocer las otras tecnologías del repositorio. En esta sesión usa datos inventados y trabaja en una copia.

## 1. Prepara una sola herramienta

[Instalación y distribución oficial](https://www.rust-lang.org/tools/install)

Instala el compilador estable mediante el instalador oficial rustup. Abre otra terminal y comprueba `rustc --version` y `cargo --version`. rustc traduce un archivo y Cargo organiza paquetes, pruebas y dependencias. La primera ejecución usa solo rustc. Si necesitas Clippy en rustup, usa `rustup component add clippy`.

## 2. Escribe tu primer programa

Abre la carpeta **Stack-Tecnologico/Rust/** en el editor. Encontrarás [inicio.rs](inicio.rs) con el ejemplo resuelto. Para aprender a escribirlo, abre otra pestaña en blanco y reproduce cada línea sin copiar los números. Conserva el original para comparar.

```rust
fn main() {
    let tiempos = [80, 120];
    let mut suma = 0;
    for ms in tiempos {
        suma += ms;
    }
    println!("{}", suma);
}
```

## 3. Lee los símbolos y sigue los datos

**Línea 1** · `fn main() {`

fn declara una función. main es la entrada y sus paréntesis vacíos indican que no recibe parámetros directos.

**Línea 2** · `let tiempos = [80, 120];`

let introduce un nombre. El arreglo tiene dos posiciones del mismo tipo. Los enteros de este ejemplo se infieren como i32.

**Línea 3** · `let mut suma = 0;`

mut permite que la variable suma cambie después de inicializarse.

**Línea 4** · `for ms in tiempos {`

for toma cada valor del arreglo en orden. El nombre ms solo existe en el bloque.

**Línea 5** · `suma += ms;`

El operador += lee la suma, añade ms y guarda el resultado. Sin mut el compilador rechazaría esta línea.

**Línea 6** · `}`

Termina la repetición.

**Línea 7** · `println!("{}", suma);`

El signo de exclamación identifica una macro. El par de llaves dentro del texto marca dónde insertar el siguiente argumento y println añade un salto de línea.

**Línea 8** · `}`

La última llave cierra main.

## 4. Ejecútalo y comprueba tu predicción

Abre Bash en la raíz del repositorio. La primera orden cambia a la carpeta de esta tecnología. La segunda ejecuta el archivo de referencia.

```bash
cd "Stack-Tecnologico/Rust"
rustc --edition=2021 inicio.rs -o inicio && ./inicio
```

rustc traduce el código. --edition elige las reglas de la edición. -o fija el nombre de salida y && ejecuta ese archivo local solo si la compilación terminó bien.

**Resultado esperado**

```text
200
```

**Tu turno.** Quita mut y lee el diagnóstico del compilador. Restáuralo y cambia 120 por 20. Espera 100. Para practicar sin cambiar el original, guarda una copia en otra carpeta con el mismo nombre. Abre una terminal en esa carpeta y repite la segunda orden.

## 5. Fundamentos para seguir practicando

Los fragmentos de esta sección se leen en el contexto del programa anterior o en una copia de práctica. Cuando un ejemplo utiliza un nombre nuevo, comprueba que lo hayas declarado antes de ejecutarlo.

### Valores y tipos

`i32` admite enteros con signo, `u16` solo de 0 a 65535, `bool` verdadero o falso y `&str` texto prestado. let crea un enlace inmutable salvo que añadas mut.

### Cómo tomar una decisión

`if suma > 100 { println!("alto"); }` requiere una condición booleana. Una expresión if con else también puede devolver un valor si ambas ramas tienen tipos compatibles.

### Cómo trabajar con varios datos

`tiempos.len()` cuenta elementos. `tiempos.get(0)` devuelve Some si existe y None si falta. Un Vec permite crecer durante la ejecución.

### Cómo reutilizar una operación

`fn doble(n: i32) -> i32 { n * 2 }` declara el tipo tras los dos puntos y el retorno tras la flecha. La expresión final entrega el resultado sin punto y coma.

### Prueba de comprensión

Usa match para distinguir alternativas. Por ejemplo, `match tiempos.get(0) { Some(n) => println!("{n}"), None => println!("vacío") }` evita suponer que hay un primer dato.

## 6. Del primer programa al trabajo real

El próximo ejercicio trata sobre **puertos de destino**. Antes de programar analiza estos datos de práctica, 0, 443 y 65536. Elige uno de los cuatro perfiles. En este nivel basta con hacer las comprobaciones sobre papel.

### QA y automatización

Escribe una tabla con entrada, resultado esperado y observado. Empieza por el programa de arriba y después describe un caso límite para puertos de destino. Explica qué requisito determina tu respuesta.

[Taller paso a paso](../../Herramientas.md#qa)

### Desarrollo backend

Dibuja tres columnas. Anota los datos que llegan, la regla que aplicarías y el resultado que entregarías. Usa como entrada 0, 443 y 65536. Distingue un resultado válido de una entrada que deberías rechazar.

[Taller paso a paso](../../Herramientas.md#backend)

### Ciberseguridad defensiva

Marca qué datos de puertos de destino podrían proceder de una persona o de un archivo externo. Pregúntate qué conservarías en un registro de diagnóstico. Ten presente esta precaución. Un número representable puede estar prohibido por la política de conexión.

[Taller paso a paso](../../Herramientas.md#seguridad)

### Redes y diagnóstico

Distingue un dato ya guardado de una comunicación en vivo. En el ejercicio de puertos de destino identifica qué se puede demostrar con la muestra y qué requeriría observar una conexión real.

[Taller paso a paso](../../Herramientas.md#redes)

## 7. Seguridad y criterio para avanzar

La protección de memoria no garantiza que una suma quepa en el tipo. Estudia checked_add para detectar resultados fuera de rango.

- [ ] Puedo explicar el resultado `200` sin ejecutar el programa.
- [ ] Cambié una entrada, predije el efecto y comprobé el resultado.
- [ ] Puedo explicar por qué importa esta precaución. Un número representable puede estar prohibido por la política de conexión.
- [ ] Resolví el reto de transición. Escribe una función que tome prestado un segmento de enteros con &[i32]. Compara Option para ausencia con Result para explicar errores.

[Siguiente nivel · Junior](02-Junior.md)
