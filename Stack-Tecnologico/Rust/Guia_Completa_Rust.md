<img src="../../recursos/Rust.svg" width="78" alt="Rust">

# Rust · Validar destinos TCP sin conectar

[Inicio](../../README.md) · [Código fuente](informe.rs) · [Referencia técnica](https://doc.rust-lang.org/book/) · [Proyectos integradores](../../Proyectos.md)

Los puertos de destino permitidos en esta práctica van de 1 a 65535. El tipo u16 limita el máximo, pero la política de negocio también excluye el cero.

## 1. Prepara la sesión

**Entorno de referencia** — Rust estable 1.70+. Instala el toolchain estable mediante rustup. Este programa se compila sin crates externos.

En una copia del repositorio abre Bash en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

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

## 5. Aplica el ejercicio a tu perfil

### QA y automatización

**Cargo test** · escribe pruebas con #[test] y assert_eq! para el mínimo, máximo y cada tipo de error.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**Serde** · convierte el puerto validado a NonZeroU16 dentro de una configuración y propaga Result al inicializar.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**Clippy** · evita unwrap en datos externos y distingue un número válido de un destino permitido por la configuración.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**std::net** · forma un SocketAddr con loopback y el puerto validado. Compara la representación IPv4 con la IPv6 entre corchetes.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con Rust

Modela dos variantes de error con enum, reservado y conversión. Separa el caso vacío antes del análisis si el consumidor necesita distinguirlo. Demuestra con match cómo presentar un mensaje diferente para cada variante.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Propiedad, préstamos, tiempos de vida, enums, pattern matching, iteradores, Result y pruebas con Cargo.

[Volver al índice de las 14 guías](../../README.md)
