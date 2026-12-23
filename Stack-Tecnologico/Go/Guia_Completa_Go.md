<img src="../../recursos/Go.svg" width="78" alt="Go">

# Go · Contar direcciones privadas

[Inicio](../../README.md) · [Código fuente](informe.go) · [Referencia técnica](https://go.dev/doc/) · [Proyectos integradores](../../Proyectos.md)

La biblioteca netip distingue IPv4 e IPv6 y devuelve un error si el texto no representa una dirección. Hay dos privadas y una entrada inválida.

## 1. Prepara la sesión

**Entorno de referencia** — Go 1.22+. Instala la distribución de Go y comprueba que go version incluya go1 y el sistema objetivo. El ejemplo solo requiere la biblioteca estándar.

En una copia del repositorio abre Bash en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

```bash
# cd cambia el directorio de trabajo. Las comillas mantienen la ruta unida.
cd "Stack-Tecnologico/Go"
# Consulta la versión instalada antes de interpretar errores del código.
go version
# Ejecuta el ejemplo de esta carpeta.
go run informe.go
```

`go run` compila en un directorio temporal y ejecuta el paquete main. El resultado esperado en la salida estándar es **2 1**. Si el intérprete no encuentra el archivo, ejecuta `pwd` para mostrar el directorio actual y `ls` para comprobar el nombre exacto.

## 2. Lee la sintaxis antes de ejecutar

`nombre := expresión` declara e infiere el tipo dentro de una función. `=` reasigna. Los dos resultados de ParseAddr se reciben en el orden dirección, error. Un receptor va a la izquierda del punto. Go exige la llave inicial en la misma línea.

```go
// main indica que este paquete produce un ejecutable.
package main

import (
    "fmt"       // Formatea valores para la terminal.
    "net/netip" // Representa direcciones sin hacer consultas DNS.
)

func main() {
    // []string es una secuencia de cadenas de longitud variable.
    datos := []string{"10.0.0.7", "fd00::1", "192.0.2.1", "mal"}
    privadas, invalidas := 0, 0
    // _ descarta el índice. texto recibe una copia de cada cadena.
    for _, texto := range datos {
        ip, err := netip.ParseAddr(texto)
        if err != nil { // Comprueba el error antes de usar ip.
            invalidas++
            continue
        }
        // Unmap normaliza direcciones IPv4 representadas dentro de IPv6.
        if ip.Unmap().IsPrivate() {
            privadas++
        }
    }
    fmt.Println(privadas, invalidas) // Separa con espacio y añade salto.
}
```

### Cinco expresiones para practicar

Lee cada fragmento en su contexto. Algunas filas usan variables declaradas en las anteriores. Son piezas de sintaxis para integrar en el ejemplo.

| Sintaxis | Qué hace y cuándo usarla |
| --- | --- |
| `estado := 503` | Declara un entero local. Fuera de una función usa var o const. |
| `grupo := estado / 100` | Ambos operandos enteros producen 5. |
| `totales := make(map[int]int)` | Inicializa un mapa que admite escrituras con clave y valor enteros. |
| `totales[grupo]++` | La clave ausente comienza en cero. Después vale uno. |
| `valor, existe := totales[4]` | Distingue la ausencia de un cero registrado. Usa ambos resultados para evitar variables sin utilizar. |

### Sigue los valores a mano

10.0.0.7 → privada. fd00::1 → privada. 192.0.2.1 → documentación. mal → error de análisis.

### Decisión de diseño

Un slice contiene una referencia al almacenamiento, longitud y capacidad. range entrega índice y valor. ParseAddr no interpreta un nombre DNS ni una dirección con puerto. Usa ParseAddrPort si el formato pactado incluye ambos.

## 3. Comprueba los límites

Añade `::ffff:10.1.2.3` → 3 privadas. Añade `127.0.0.1` → sigue en 3 porque loopback es otra categoría. Evita tratar toda dirección no privada como pública.

En el archivo original ubica `"mal"`. Para cada fila comienza desde el original y cambia únicamente ese fragmento. El símbolo ↵ representa un salto de línea.

| Prueba | Sustitución | Salida esperada |
| --- | --- | --- |
| Control | `"mal"` | `2 1` |
| A | `"::ffff:10.1.2.3"` | `3 0` |
| B | `"127.0.0.1"` | `2 0` |

El [verificador](../../verificar.py) automatiza las tres ejecuciones a partir de [casos.json](../../casos.json). Usa Python 3.10+ como herramienta auxiliar. Ejecuta desde la carpeta de esta guía.

```bash
# ../.. sube dos niveles. El argumento final selecciona la clave del archivo de casos.
python3 ../../verificar.py Go
```

Espera tres líneas que comienzan por `OK`. Si editaste la entrada de forma manual, restaura el fragmento de control antes de ejecutar las pruebas. Un error de coincidencia indica que cambió el texto que el verificador busca.

## 4. Practica con las herramientas

### Primera comprobación

```bash
gofmt -d informe.go
```

-d muestra las diferencias de formato sin modificar el archivo. Revisa la sangría y los espacios entre campos.

### Siguiente paso

```bash
go test informe.go informe_test.go
```

Tras crear el segundo archivo con package main, compila ambos y ejecuta funciones TestXxx que reciben *testing.T. La lista de archivos permite practicar sin inicializar un módulo.

## 5. Aplica el ejercicio a tu perfil

### QA y automatización

**testing** · crea una tabla de entradas con el valor esperado de IsPrivate y ejecuta cada fila con t.Run.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**net/http** · crea un manejador local que acepte una dirección y responda 400 cuando ParseAddr falle.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**govulncheck** · revisa dependencias del módulo y define las redes de confianza mediante prefijos explícitos, sin equiparar privada con autorizada.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**netip** · utiliza ParsePrefix y Contains para clasificar direcciones dentro y fuera de 10.0.0.0/24.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con Go

Agrupa las direcciones válidas en un `map[netip.Addr]int` tras Unmap. Dos representaciones de la misma IPv4 deben sumar una sola clave con valor 2. Mantén el conteo de inválidas por separado.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Tipos por valor, slices, mapas, interfaces pequeñas, manejo explícito de errores, context y canales.

[Volver al índice de las 14 guías](../../README.md)
