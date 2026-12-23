<img src="../../recursos/Go.svg" width="78" alt="Go">

# Go · Junior

[Índice de Go](Guia_Completa_Go.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Contar direcciones privadas

[Inicio](../../README.md) · [Código fuente](informe.go) · [Referencia técnica](https://go.dev/doc/) · [Proyectos integradores](../../Proyectos.md)

La biblioteca netip distingue IPv4 e IPv6 y devuelve un error si el texto no representa una dirección. Hay dos privadas y una entrada inválida.

## Antes de escribir código

Una dirección IP identifica una interfaz en una red. IPv4 usa cuatro grupos decimales y IPv6 admite grupos hexadecimales separados por dos puntos. Clasificaremos textos ya disponibles. Una dirección con forma correcta puede pertenecer a muchas categorías diferentes.

[Primeros pasos con la terminal](../../Desde-cero.md) · [Leer el programa por líneas](#recorrido) · [Seguridad](#seguridad) · [Prácticas profesionales](#perfiles)

## 1. Prepara la sesión

[Instalación y distribución oficial](https://go.dev/doc/install)

Instala Go desde su distribución oficial o instala `golang-go` en Ubuntu 24.04. Confirma `go version` y comprueba que diga go1.22 o posterior. Si otra aplicación responde, `type -a go` lista los programas del mismo nombre encontrados por Bash. Busca el ejecutable de la distribución de Go.

**Entorno de referencia** — Go 1.22+. Instala la distribución de Go y comprueba que go version incluya go1 y el sistema objetivo. El ejemplo solo requiere la biblioteca estándar.

En una copia del repositorio abre una terminal Bash nueva en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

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

Abre [informe.go](informe.go) en otra pestaña. Los números del recorrido corresponden a ese archivo, incluidos comentarios y espacios en blanco. En el código, `//` inicia un comentario de una línea. Primero intenta predecir la salida. Después sigue cada paso en el orden indicado.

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

<a id="recorrido"></a>
### Qué ocurre desde el inicio hasta la salida

**Paso 1 · [Líneas 2-7](informe.go#L2-L7)**

package main indica que construirás un programa ejecutable. El bloque import enumera paquetes necesarios. fmt imprime datos y net/netip interpreta direcciones. Las comillas contienen las rutas de importación. El nombre usado en el programa es netip.

**Paso 2 · [Líneas 9-11](informe.go#L9-L11)**

func declara una función y main es el punto de entrada. Los corchetes vacíos seguidos de string expresan una secuencia de cadenas de longitud variable, llamada slice. Las llaves inicializan cuatro valores. El operador := declara datos y deduce su tipo.

**Paso 3 · [Línea 12](informe.go#L12)**

Hay dos nombres y dos valores. Se asignan por posición. El primer cero corresponde a privadas y el segundo a invalidas. Declarar los contadores antes de for conserva los avances de todas las vueltas.

**Paso 4 · [Línea 14](informe.go#L14)**

range produce posición y valor. El guion bajo descarta la posición, mientras texto conserva la cadena de la vuelta. La primera es 10.0.0.7. Go no necesita paréntesis alrededor de la condición ni del recorrido.

**Paso 5 · [Líneas 15-19](informe.go#L15-L19)**

ParseAddr devuelve dos resultados. Si err es distinto de nil hay un error. El incremento añade uno y continue salta a la siguiente vuelta. En la última entrada, mal, esta ruta evita clasificar un dato que no pudo analizarse.

**Paso 6 · [Líneas 21-24](informe.go#L21-L24)**

Los métodos se llaman en cadena. Primero Unmap transforma una IPv4 representada dentro de IPv6 en una IPv4 ordinaria. Después IsPrivate responde verdadero para bloques privados como 10.0.0.0/8 y para direcciones locales únicas de IPv6. 192.0.2.1 es de documentación y no incrementa ningún contador.

**Paso 7 · [Líneas 25-26](informe.go#L25-L26)**

Println recibe dos enteros separados por coma y añade un espacio entre ambos en la salida. Dos privadas más una entrada inválida suman tres. La cuarta entrada era válida pero ajena a las categorías contadas.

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

<a id="seguridad"></a>
### Seguridad · Clasificar no concede permisos

**Qué podría salir mal.** Un origen privado puede pertenecer a una red diferente de la autorizada. Un campo recibido desde un cliente tampoco demuestra qué equipo estableció la conexión. Una regla de acceso requiere identificar la fuente confiable y la red concreta.

**Cómo comprobarlo en una copia.** En una copia declara antes del bucle `red := netip.MustParsePrefix("10.0.0.0/24")`. Sustituye la condición por `if red.Contains(ip.Unmap()) {`. Prueba 10.0.0.7 y 10.0.1.7. Solo la primera comparte los 24 bits iniciales. Cambia el nombre del contador para reflejar la nueva regla.

**Qué queda por proteger.** MustParsePrefix se reserva aquí para una constante controlada. Si llega texto externo usa ParsePrefix y trata su error. No concluyas que una dirección es pública solo porque IsPrivate devuelve falso.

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

<a id="perfiles"></a>
## 5. Aplica el ejercicio a tu perfil

Elige un perfil. Empieza por su taller común con herramientas básicas y pasa después a la práctica específica. Los ejemplos de integración presuponen el proyecto o paquete que se menciona. Las pruebas de la sección 3 son independientes de estas ampliaciones.

### QA y automatización

**testing** · crea una tabla de entradas con el valor esperado de IsPrivate y ejecuta cada fila con t.Run.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#qa)

**Práctica con testing.** Crea informe_test.go con `package main`, luego `import ("testing"; "net/netip")` y `func TestPrivada(t *testing.T) { if !netip.MustParseAddr("10.0.0.7").IsPrivate() { t.Error("se esperaba privada") } }`. Ejecuta la orden de la sección 4 con -v después de test para ver el nombre. Después extrae la lógica propia a una función y prueba el conteo completo.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**net/http** · crea un manejador local que acepte una dirección y responda 400 cuando ParseAddr falle.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#backend)

**Práctica con net/http.** En un proyecto local usa httptest.NewRequest para construir una petición y httptest.NewRecorder para simular la respuesta. Pasa ambos a un manejador que llame a ParseAddr. Comprueba que el campo Code del grabador sea 400 para mal. Así pruebas el contrato sin abrir un puerto.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**govulncheck** · revisa dependencias del módulo y define las redes de confianza mediante prefijos explícitos, sin equiparar privada con autorizada.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#seguridad)

**Práctica con govulncheck.** En una carpeta de práctica con el fuente crea un módulo mediante `go mod init ejemplo.local/direcciones`. Con govulncheck instalado ejecuta `govulncheck ./...` desde esa raíz. Revisa versión afectada y versión corregida. Esta herramienta consulta avisos publicados y no valida tu lista de redes de confianza.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**netip** · utiliza ParsePrefix y Contains para clasificar direcciones dentro y fuera de 10.0.0.0/24.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#redes)

**Práctica con netip.** Prueba en la lista 127.0.0.1, ::1 y 10.0.0.1. Sustituye temporalmente IsPrivate por IsLoopback. Las primeras dos identifican la propia máquina y la tercera no. Documenta por qué las dos clasificaciones conducen a resultados distintos.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con Go

Agrupa las direcciones válidas en un `map[netip.Addr]int` tras Unmap. Dos representaciones de la misma IPv4 deben sumar una sola clave con valor 2. Mantén el conteo de inválidas por separado.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Tipos por valor, slices, mapas, interfaces pequeñas, manejo explícito de errores, context y canales.

[Volver al índice de las 14 guías](../../README.md)

## Antes de pasar a Intermedio

- [ ] Expliqué cada paso y reproduje los tres casos sin cambiar el archivo de referencia.
- [ ] Completé la práctica de mi perfil y guardé el resultado junto con la versión de la herramienta.
- [ ] Puedo justificar la siguiente decisión. Una dirección privada no demuestra identidad ni permiso de acceso.

[Continuar con Clasificador por prefijos](03-Intermedio.md)
