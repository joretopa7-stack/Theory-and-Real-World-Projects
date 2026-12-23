<img src="../../recursos/Go.svg" width="78" alt="Go">

# Go · Trainee

[Índice de Go](Guia_Completa_Go.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Empieza aquí

Go agrupa funciones en paquetes y compila los programas. El tipo de un valor se decide al compilar aunque muchas veces no necesites escribirlo. Los nombres distinguen mayúsculas y minúsculas.

Si es tu primera vez, aprende [cómo abrir el editor, guardar un archivo y usar una terminal](../../Desde-cero.md). No necesitas conocer las otras tecnologías del repositorio. En esta sesión usa datos inventados y trabaja en una copia.

## 1. Prepara una sola herramienta

[Instalación y distribución oficial](https://go.dev/doc/install)

Instala Go desde su distribución oficial o ejecuta `sudo apt install golang-go` en Ubuntu 24.04. Confirma `go version` y comprueba que diga go1.22 o posterior. Si otra aplicación responde, `type -a go` lista los programas del mismo nombre encontrados por Bash. Busca el ejecutable de la distribución de Go.

## 2. Escribe tu primer programa

Abre la carpeta **Stack-Tecnologico/Go/** en el editor. Encontrarás [inicio.go](inicio.go) con el ejemplo resuelto. Para aprender a escribirlo, abre otra pestaña en blanco y reproduce cada línea sin copiar los números. Conserva el original para comparar.

```go
package main
import "fmt"
func main() {
    tiempos := []int{80, 120}
    suma := 0
    for _, ms := range tiempos {
        suma += ms
    }
    fmt.Println(suma)
}
```

## 3. Lee los símbolos y sigue los datos

**Línea 1** · `package main`

Un paquete main se puede convertir en programa ejecutable.

**Línea 2** · `import "fmt"`

Importa fmt, el paquete de formato de texto incluido en Go.

**Línea 3** · `func main() {`

func inicia la declaración. main es la función de entrada. La llave inicial debe permanecer en esta línea.

**Línea 4** · `tiempos := []int{80, 120}`

El operador corto declara tiempos. Los corchetes vacíos y el tipo int describen una secuencia de enteros llamada slice. Las llaves aportan dos datos.

**Línea 5** · `suma := 0`

El compilador deduce el tipo entero a partir del cero.

**Línea 6** · `for _, ms := range tiempos {`

range produce un índice y un valor. El guion bajo descarta el índice. ms recibe 80 y luego 120.

**Línea 7** · `suma += ms`

Suma y asigna al acumulador existente. Usar := dentro del bloque podría crear otro nombre local y dejar intacta la suma exterior.

**Línea 8** · `}`

La llave cierra el bucle.

**Línea 9** · `fmt.Println(suma)`

El punto elige la función exportada Println de fmt. Imprime el total y un salto.

**Línea 10** · `}`

Termina la función de entrada.

## 4. Ejecútalo y comprueba tu predicción

Abre Bash en la raíz del repositorio. La primera orden cambia a la carpeta de esta tecnología. La segunda ejecuta el archivo de referencia.

```bash
cd "Stack-Tecnologico/Go"
go run inicio.go
```

La herramienta go compila el archivo en un destino temporal y ejecuta su función main. run indica que quieres ver el resultado directamente.

**Resultado esperado**

```text
200
```

**Tu turno.** Prueba []int{} sin elementos. El bucle no se ejecuta y la salida es 0. Para practicar sin cambiar el original, guarda una copia en otra carpeta con el mismo nombre. Abre una terminal en esa carpeta y repite la segunda orden.

## 5. Fundamentos para seguir practicando

Los fragmentos de esta sección se leen en el contexto del programa anterior o en una copia de práctica. Cuando un ejemplo utiliza un nombre nuevo, comprueba que lo hayas declarado antes de ejecutarlo.

### Valores y tipos

`int` guarda enteros, `float64` decimales, `string` texto y `bool` true o false. Una declaración `var n int` inicializa n con cero.

### Cómo tomar una decisión

`if suma > 100 { fmt.Println("alto") }` no requiere paréntesis. La llave abre en la misma línea. `==` compara y `!=` pregunta por diferencia.

### Cómo trabajar con varios datos

`len(tiempos)` cuenta valores y `tiempos[0]` lee el primero. `tiempos = append(tiempos, 90)` conserva el slice que devuelve append al agregar un elemento.

### Cómo reutilizar una operación

`func doble(n int) int { return n * 2 }` pone el tipo de retorno después de los parámetros. Colócala fuera de main. Go permite devolver varios resultados.

### Prueba de comprensión

Al importar strconv, `n, err := strconv.Atoi("80")` devuelve entero y error. Usa ambos resultados y comprueba primero si err es distinto de nil.

## 6. Del primer programa al trabajo real

El próximo ejercicio trata sobre **direcciones IP**. Antes de programar analiza estos datos de práctica, 10.0.0.7, ::1 y mal. Elige uno de los cuatro perfiles. En este nivel basta con hacer las comprobaciones sobre papel.

### QA y automatización

Escribe una tabla con entrada, resultado esperado y observado. Empieza por el programa de arriba y después describe un caso límite para direcciones IP. Explica qué requisito determina tu respuesta.

[Taller paso a paso](../../Herramientas.md#qa)

### Desarrollo backend

Dibuja tres columnas. Anota los datos que llegan, la regla que aplicarías y el resultado que entregarías. Usa como entrada 10.0.0.7, ::1 y mal. Distingue un resultado válido de una entrada que deberías rechazar.

[Taller paso a paso](../../Herramientas.md#backend)

### Ciberseguridad defensiva

Marca qué datos de direcciones IP podrían proceder de una persona o de un archivo externo. Pregúntate qué conservarías en un registro de diagnóstico. Ten presente esta precaución. Una dirección privada no demuestra identidad ni permiso de acceso.

[Taller paso a paso](../../Herramientas.md#seguridad)

### Redes y diagnóstico

Distingue un dato ya guardado de una comunicación en vivo. En el ejercicio de direcciones IP identifica qué se puede demostrar con la muestra y qué requeriría observar una conexión real.

[Taller paso a paso](../../Herramientas.md#redes)

## 7. Seguridad y criterio para avanzar

Si los números proceden de texto, strconv.Atoi devuelve un valor y un error. Revisa el error antes de utilizar el valor.

- [ ] Puedo explicar el resultado `200` sin ejecutar el programa.
- [ ] Cambié una entrada, predije el efecto y comprobé el resultado.
- [ ] Puedo explicar por qué importa esta precaución. Una dirección privada no demuestra identidad ni permiso de acceso.
- [ ] Resolví el reto de transición. Crea una función que reciba []int y devuelva suma y cantidad. Define qué hacer si la cantidad es cero.

[Siguiente nivel · Junior](02-Junior.md)
