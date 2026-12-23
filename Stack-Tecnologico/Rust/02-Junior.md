<img src="../../recursos/Rust.svg" width="78" alt="Rust">

# Rust · Junior

[Índice de Rust](Guia_Completa_Rust.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Validar destinos TCP sin conectar

[Inicio](../../README.md) · [Código fuente](informe.rs) · [Referencia técnica](https://doc.rust-lang.org/book/) · [Proyectos integradores](../../Proyectos.md)

Los puertos de destino permitidos en esta práctica van de 1 a 65535. El tipo u16 limita el máximo, pero la política de negocio también excluye el cero.

## Antes de escribir código

El usuario escribe un puerto como texto. El programa debe reconocer números entre 1 y 65535. Hay dos decisiones sucesivas. Primero comprueba si el dato cabe en el tipo elegido y luego si satisface la regla del servicio.

[Primeros pasos con la terminal](../../Desde-cero.md) · [Leer el programa por líneas](#recorrido) · [Seguridad](#seguridad) · [Prácticas profesionales](#perfiles)

## 1. Prepara la sesión

[Instalación y distribución oficial](https://www.rust-lang.org/tools/install)

Instala el compilador estable mediante el instalador oficial rustup. Abre otra terminal y comprueba `rustc --version` y `cargo --version`. rustc traduce un archivo y Cargo organiza paquetes, pruebas y dependencias. La primera ejecución usa solo rustc. Si necesitas Clippy en rustup, usa `rustup component add clippy`.

**Entorno de referencia** — Rust estable 1.70+. Instala el toolchain estable mediante rustup. Este programa se compila sin crates externos.

En una copia del repositorio abre una terminal Bash nueva en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

```bash
# cd cambia el directorio de trabajo. Las comillas mantienen la ruta unida.
cd "Stack-Tecnologico/Rust"
# Consulta la versión instalada antes de interpretar errores del código.
rustc --version
# Ejecuta el ejemplo de esta carpeta.
rustc --edition=2021 informe.rs -o informe && ./informe
```

El resultado esperado en la salida estándar es **2**. Si el intérprete no encuentra el archivo, ejecuta `pwd` para mostrar el directorio actual y `ls` para comprobar el nombre exacto.

## 2. Lee la sintaxis antes de ejecutar

Abre [informe.rs](informe.rs) en otra pestaña. Los números del recorrido corresponden a ese archivo, incluidos comentarios y espacios en blanco. En el código, `//` inicia un comentario de una línea. Primero intenta predecir la salida. Después sigue cada paso en el orden indicado.

`fn nombre(argumento: tipo) -> retorno` separa entradas y salida. El préstamo evita copiar las cadenas. `'static` indica que los mensajes literales viven durante todo el programa. Las barras delimitan argumentos del cierre. --edition=2021 fija la semántica de iteración, -o elige el nombre y && ejecuta tras compilar.

```rust
// &str toma prestado el texto. Result distingue éxito de error.
fn puerto(texto: &str) -> Result<u16, &'static str> {
    // parse intenta convertir. map_err traduce el error y ? lo propaga.
    let n = texto.parse::<u16>().map_err(|_| "fuera de rango")?;
    if n == 0 {
        return Err("puerto reservado");
    }
    Ok(n) // Sin punto y coma, esta expresión es el retorno.
}

fn main() {
    let datos = ["443", "0", "65535", "65536", "x"];
    // into_iter entrega cada elemento. filter presta cada elemento al cierre.
    let total = datos.into_iter().filter(|s| puerto(s).is_ok()).count();
    println!("{}", total); // {} inserta el valor mediante Display.
}
```

<a id="recorrido"></a>
### Qué ocurre desde el inicio hasta la salida

**Paso 1 · [Líneas 11-12](informe.rs#L11-L12)**

fn declara una función. main inicia el programa. let enlaza un nombre con un valor inmutable por defecto. El arreglo tiene cinco cadenas. Las comillas conservan los caracteres de entrada para que sea posible estudiar también el caso x.

**Paso 2 · [Línea 14](informe.rs#L14)**

into_iter entrega un elemento por turno. filter llama al bloque delimitado por barras para decidir si conserva el elemento. La variable s se refiere al elemento que se está evaluando. Para resolver puerto(s) se entra en la línea 2.

**Paso 3 · [Línea 2](informe.rs#L2)**

texto recibe un préstamo de una cadena. El signo & permite leerla sin adquirir su propiedad. Result tiene un tipo para el éxito y otro para el error. u16 significa entero sin signo de 16 bits, con valores de 0 a 65535. Los mensajes de error son literales que viven durante el programa.

**Paso 4 · [Línea 4](informe.rs#L4)**

parse intenta convertir la cadena. Los signos :: y los ángulos indican el tipo de destino. map_err cambia solo la parte del error. El guion bajo indica que no usaremos el detalle original. El interrogante entrega inmediatamente el error al llamador si algo falla. Cuando la operación va bien, n contiene el entero.

**Paso 5 · [Líneas 5-7](informe.rs#L5-L7)**

La comparación usa doble igual. Cero sí cabe en u16 y llega hasta este punto, donde la política del ejemplo lo rechaza como puerto de destino. return sale anticipadamente con un Err.

**Paso 6 · [Líneas 8-9](informe.rs#L8-L9)**

Ok envuelve el entero aceptado. Al faltar el punto y coma, esta expresión final se convierte en el resultado de la función. Añadirlo sin un return explícito haría que el cuerpo terminara sin el Result requerido.

**Paso 7 · [Líneas 14-16](informe.rs#L14-L16)**

is_ok convierte cada resultado en una respuesta booleana. Para las cinco entradas obtienes verdadero, falso, verdadero, falso y falso. count consume el recorrido y cuenta dos elementos. println! es una macro que sustituye las llaves por el total.

### Cinco expresiones para practicar

Lee cada fragmento en su contexto. Algunas filas usan variables declaradas en las anteriores. Son piezas de sintaxis para integrar en el ejemplo.

| Sintaxis | Qué hace y cuándo usarla |
| --- | --- |
| `let estado: u16 = 503;` | Declara un entero sin signo de 16 bits. Es inmutable por defecto. |
| `let grupo = estado / 100;` | El resultado entero es 5. El literal se infiere del otro operando. |
| `let mut lista = vec![80u16];` | Crea un vector modificable con un elemento. |
| `lista.push(443);` | Añade un segundo puerto. push necesita acceso mutable. |
| `lista.get(2)` | Devuelve None porque solo existen las posiciones 0 y 1. Usa match para decidir cómo responder. |

### Sigue los valores a mano

443 y 65535 caben en u16. Cero entra en el tipo pero falla la política. 65536 y x no se convierten.

### Decisión de diseño

`Result<T,E>` exige decidir qué hacer con cada alternativa. El operador ? devuelve el error al llamador. Aquí is_ok descarta el motivo al contar. En una herramienta de diagnóstico conviene conservarlo sin registrar la entrada completa.

## 3. Comprueba los límites

Añade "1" → 3. Añade "-1" o " 80" → sigue en 2 desde el original. Si necesitas aceptar espacios haz trim antes de convertir y prueba ambas políticas.

En el archivo original ubica `"443"`. Para cada fila comienza desde el original y cambia únicamente ese fragmento. El símbolo ↵ representa un salto de línea.

| Prueba | Sustitución | Salida esperada |
| --- | --- | --- |
| Control | `"443"` | `2` |
| A | `"0"` | `1` |
| B | `" 80"` | `1` |

El [verificador](../../verificar.py) automatiza las tres ejecuciones a partir de [casos.json](../../casos.json). Usa Python 3.10+ como herramienta auxiliar. Ejecuta desde la carpeta de esta guía.

```bash
# ../.. sube dos niveles. El argumento final selecciona la clave del archivo de casos.
python3 ../../verificar.py Rust
```

Espera tres líneas que comienzan por `OK`. Si editaste la entrada de forma manual, restaura el fragmento de control antes de ejecutar las pruebas. Un error de coincidencia indica que cambió el texto que el verificador busca.

<a id="seguridad"></a>
### Seguridad · Errores recuperables y permisos de destino

**Qué podría salir mal.** El compilador comprueba el uso de tipos y préstamos. La decisión de permitir un destino sigue siendo de la aplicación. Un número de puerto perfectamente válido puede identificar un servicio que el usuario no debería utilizar.

**Cómo comprobarlo en una copia.** Después del rechazo del cero añade `if n != 443 { return Err("destino no permitido"); }`. Ahora solo una entrada pasa. Prueba por separado 65535, que se convierte pero no está permitido, y 65536, que ni siquiera cabe en el tipo.

**Qué queda por proteger.** El mensaje de conversión actual agrupa texto no numérico y valores demasiado grandes. Usa variantes de error separadas si los consumidores necesitan distinguirlos. Evita unwrap sobre entradas externas para no interrumpir la ejecución ante un dato inválido.

## 4. Practica con las herramientas

### Primera comprobación

```bash
rustc --edition=2021 --emit=metadata informe.rs
```

--emit=metadata comprueba el programa y genera metadatos sin enlazar un ejecutable. Sirve para investigar errores de tipos.

### Siguiente paso

```bash
rustc --edition=2021 --test informe.rs -o pruebas
```

--test genera un ejecutable de pruebas. Añade funciones con #[test] y ejecuta ./pruebas. Comprueba el número de casos descubiertos.

<a id="perfiles"></a>
## 5. Aplica el ejercicio a tu perfil

Elige un perfil. Empieza por su taller común con herramientas básicas y pasa después a la práctica específica. Los ejemplos de integración presuponen el proyecto o paquete que se menciona. Las pruebas de la sección 3 son independientes de estas ampliaciones.

### QA y automatización

**Cargo test** · escribe pruebas con #[test] y assert_eq! para el mínimo, máximo y cada tipo de error.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#qa)

**Práctica con Pruebas integradas.** En una copia añade al final `#[test] fn rechaza_cero() { assert_eq!(puerto("0"), Err("puerto reservado")); }`. Compila con la orden --test de la sección 4 y ejecuta ./pruebas. El macro compara tanto la variante como el mensaje. Cambiarlo también puede romper el contrato.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**Serde** · convierte el puerto validado a NonZeroU16 dentro de una configuración y propaga Result al inicializar.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#backend)

**Práctica con Serde.** En una aplicación Cargo crea una estructura para datos de configuración y conserva el texto original hasta llamar a puerto. Tras la validación usa `std::num::NonZeroU16::new(n)` para representar el valor en el dominio. Comprueba qué sucede si el JSON omite el campo o lo entrega como lista.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**Clippy** · evita unwrap en datos externos y distingue un número válido de un destino permitido por la configuración.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#seguridad)

**Práctica con Clippy.** En una carpeta de prueba crea un paquete con `cargo new --bin puertos`. Sustituye su src/main.rs de ejemplo por una copia de informe.rs y dentro de puertos ejecuta `cargo clippy --all-targets`. Lee la propuesta antes de aplicarla y vuelve a correr `cargo test`. Comprueba que exista al menos una prueba.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**std::net** · forma un SocketAddr con loopback y el puerto validado. Compara la representación IPv4 con la IPv6 entre corchetes.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#redes)

**Práctica con std::net.** Dentro de main crea `let destino = std::net::SocketAddr::from(([127, 0, 0, 1], 443));` y muestra `println!("{destino}");`. Espera 127.0.0.1:443. Construir la dirección es una operación local y no informa de si el servicio está escuchando.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con Rust

Modela dos variantes de error con enum, reservado y conversión. Separa el caso vacío antes del análisis si el consumidor necesita distinguirlo. Demuestra con match cómo presentar un mensaje diferente para cada variante.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Propiedad, préstamos, tiempos de vida, enums, pattern matching, iteradores, Result y pruebas con Cargo.

[Volver al índice de las 14 guías](../../README.md)

## Antes de pasar a Intermedio

- [ ] Expliqué cada paso y reproduje los tres casos sin cambiar el archivo de referencia.
- [ ] Completé la práctica de mi perfil y guardé el resultado junto con la versión de la herramienta.
- [ ] Puedo justificar la siguiente decisión. Un número representable puede estar prohibido por la política de conexión.

[Continuar con Configuración tipada de destinos](03-Intermedio.md)
