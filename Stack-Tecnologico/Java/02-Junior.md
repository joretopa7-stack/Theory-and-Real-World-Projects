<img src="../../recursos/Java.svg" width="78" alt="Java">

# Java · Junior

[Índice de Java](Guia_Completa_Java.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Validar eventos antes de agregarlos

[Inicio](../../README.md) · [Código fuente](Informe.java) · [Referencia técnica](https://dev.java/learn/) · [Proyectos integradores](../../Proyectos.md)

Una respuesta tiene un estado y un tiempo no negativo. Contaremos respuestas exitosas que superan 250 ms. Una respuesta lenta con error se investiga aparte.

## Antes de escribir código

Un servicio quiere saber cuántas respuestas correctas tardaron más de 250 milisegundos. La palabra «correctas» limita la familia a 200–299. La palabra «más» deja fuera el propio 250. Antes de programar hay que resolver ambas condiciones.

[Primeros pasos con la terminal](../../Desde-cero.md) · [Leer el programa por líneas](#recorrido) · [Seguridad](#seguridad) · [Prácticas profesionales](#perfiles)

## 1. Prepara la sesión

[Instalación y distribución oficial](https://dev.java/learn/getting-started/)

En Ubuntu puedes instalar los paquetes con `sudo apt install openjdk-21-jdk`. Comprueba `java --version` y `javac --version`. El JDK es el conjunto de herramientas para desarrollar. Incluye un compilador y la máquina virtual que ejecuta el resultado. En Linux Informe.java e informe.java son archivos distintos. Respeta la I mayúscula.

**Entorno de referencia** — JDK 21. Instala un JDK completo y verifica que java y javac correspondan a la misma versión principal.

En una copia del repositorio abre una terminal Bash nueva en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

```bash
# cd cambia el directorio de trabajo. Las comillas mantienen la ruta unida.
cd "Stack-Tecnologico/Java"
# Consulta la versión instalada antes de interpretar errores del código.
java --version
# Ejecuta el ejemplo de esta carpeta.
java Informe.java
```

El resultado esperado en la salida estándar es **1**. Si el intérprete no encuentra el archivo, ejecuta `pwd` para mostrar el directorio actual y `ls` para comprobar el nombre exacto.

## 2. Lee la sintaxis antes de ejecutar

Abre [Informe.java](Informe.java) en otra pestaña. Los números del recorrido corresponden a ese archivo, incluidos comentarios y espacios en blanco. En el código, `//` inicia un comentario de una línea. Primero intenta predecir la salida. Después sigue cada paso en el orden indicado.

`public static void main(String[] args)` indica visibilidad pública, llamada sin instancia, ausencia de retorno y argumentos de texto. `new` crea una instancia. `Evento::lento` representa una llamada al método de cada elemento. Con el nombre del archivo .java, el JDK compila y ejecuta el fuente directamente.

```java
import java.util.List; // Permite referirse a List por su nombre corto.

public class Informe {
    // record genera constructor, accesores y comparación por componentes.
    record Evento(int estado, long ms) {
        Evento { // El constructor compacto valida antes de asignar campos.
            if (estado < 100 || estado > 599 || ms < 0) {
                throw new IllegalArgumentException("evento inválido");
            }
        }

        boolean lento() {
            // && exige las tres condiciones. El límite de 250 queda fuera.
            return estado >= 200 && estado < 300 && ms > 250;
        }
    }

    public static void main(String[] args) {
        // List.of conserva el orden e impide modificar la lista.
        var eventos = List.of(new Evento(200, 250), new Evento(201, 251),
                              new Evento(503, 900));
        // filter conserva coincidencias y count ejecuta el recorrido.
        long total = eventos.stream().filter(Evento::lento).count();
        System.out.println(total); // Imprime el entero y un salto de línea.
    }
}
```

<a id="recorrido"></a>
### Qué ocurre desde el inicio hasta la salida

**Paso 1 · [Líneas 1-3](Informe.java#L1-L3)**

import permite escribir List en lugar de su nombre completo. Una clase agrupa datos y operaciones. La clase pública Informe vive en Informe.java y las mayúsculas importan. La llave de apertura inicia su contenido y la última llave del archivo lo cierra.

**Paso 2 · [Línea 5](Informe.java#L5)**

Un record describe un valor mediante componentes. El primero es un entero de 32 bits que guarda el estado. El segundo es un entero de 64 bits para el tiempo. Java genera operaciones para leerlos como estado() y ms(). Al construir un Evento el orden de argumentos importa.

**Paso 3 · [Línea 18](Informe.java#L18)**

La máquina virtual busca el método main para iniciar esta aplicación. public lo hace accesible, static permite llamarlo sin construir Informe y void indica que no entrega un valor. Los argumentos de terminal llegarían en el arreglo de cadenas args.

**Paso 4 · [Líneas 20-21](Informe.java#L20-L21)**

new llama al constructor tres veces antes de crear la lista. List.of devuelve una lista que no admite añadir ni quitar elementos. var permite inferir el tipo a partir de la expresión. En cada llamada se ejecuta primero la validación de las líneas 6 a 10.

**Paso 5 · [Líneas 6-10](Informe.java#L6-L10)**

El constructor compacto del record se escribe sin repetir la lista de parámetros. Las barras dobles expresan «o». Si una de las tres condiciones de invalidez es verdadera se lanza una excepción. Una instancia con duración negativa nunca llega a la colección. Si todo es correcto, Java completa la asignación de los componentes.

**Paso 6 · [Líneas 12-16](Informe.java#L12-L16)**

boolean permite dos respuestas. El método lento no recibe argumentos adicionales porque consulta el propio evento. Los dos signos & exigen que todas las comparaciones se cumplan. Si el estado es 503, falla la segunda y deja de evaluar. El nombre lento aquí significa específicamente «éxito lento».

**Paso 7 · [Línea 23](Informe.java#L23)**

stream prepara un recorrido. filter describe qué valores conservar. Evento::lento equivale aquí a pedir a cada evento que ejecute su método lento(). count inicia el recorrido y devuelve long. El primero falla por igualdad con el umbral, el segundo cuenta y el tercero se descarta por estado.

**Paso 8 · [Líneas 24-26](Informe.java#L24-L26)**

System.out representa la salida estándar y println imprime el contador y un salto. Las llaves finales cierran main y la clase. Si el constructor lanza una excepción sin capturar, esta línea no llega a ejecutarse.

### Cinco expresiones para practicar

Lee cada fragmento en su contexto. Algunas filas usan variables declaradas en las anteriores. Son piezas de sintaxis para integrar en el ejemplo.

| Sintaxis | Qué hace y cuándo usarla |
| --- | --- |
| `int estado = 503;` | Declara un entero primitivo de 32 bits con signo. |
| `int familia = estado / 100;` | La división entera trunca hacia cero y devuelve 5. |
| `var datos = List.of(200, 503);` | El compilador deduce `List<Integer>`. No admite agregar otro elemento. |
| `datos.get(1)` | Lee el segundo elemento. Un índice inexistente lanza IndexOutOfBoundsException. |
| `datos.stream().anyMatch(c -> c >= 500)` | Detiene la búsqueda en la primera coincidencia. Solo representa 5xx si validaste previamente el máximo. |

### Sigue los valores a mano

200 en 250 ms queda justo en el límite. 201 en 251 ms cumple las tres condiciones. 503 en 900 ms falla por la familia HTTP.

### Decisión de diseño

Un record resulta útil para valores inmutables simples. El constructor compacto protege cada instancia antes de incorporarla al flujo. Una operación terminal como count consume el stream. Crea otro si necesitas un recorrido posterior.

## 3. Comprueba los límites

Cambia 251 por 250 → 0. Cambia 503 por 299 → 2 desde el original. Usa -1 ms → IllegalArgumentException. Si la clase pública cambia, actualiza también el nombre del archivo.

En el archivo original ubica `201, 251`. Para cada fila comienza desde el original y cambia únicamente ese fragmento. El símbolo ↵ representa un salto de línea.

| Prueba | Sustitución | Salida esperada |
| --- | --- | --- |
| Control | `201, 251` | `1` |
| A | `201, 250` | `0` |
| B | `300, 251` | `0` |

El [verificador](../../verificar.py) automatiza las tres ejecuciones a partir de [casos.json](../../casos.json). Usa Python 3.10+ como herramienta auxiliar. Ejecuta desde la carpeta de esta guía.

```bash
# ../.. sube dos niveles. El argumento final selecciona la clave del archivo de casos.
python3 ../../verificar.py Java
```

Espera tres líneas que comienzan por `OK`. Si editaste la entrada de forma manual, restaura el fragmento de control antes de ejecutar las pruebas. Un error de coincidencia indica que cambió el texto que el verificador busca.

<a id="seguridad"></a>
### Seguridad · Protege los datos antes de crear objetos

**Qué podría salir mal.** La comprobación del constructor evita estados imposibles en el dominio. Un dato ausente en JSON puede convertirse en cero según la configuración del lector. Cero milisegundos es válido, por lo que ese valor por defecto podría ocultar un campo omitido.

**Cómo comprobarlo en una copia.** Cambia solo 251 por -1 y ejecuta de nuevo. Localiza IllegalArgumentException y la primera línea que menciona Informe.java. Después prueba un tiempo cero, que sí debe admitirse. Usa un tipo que admita ausencia al leer JSON y exige el campo antes de convertirlo a long.

**Qué queda por proteger.** En la API convierte errores de validación en una respuesta 400 con un identificador de campo. Evita enviar la traza o el contenido completo de la solicitud al cliente. Controla el tamaño de la lista antes de construir todos los eventos.

## 4. Practica con las herramientas

### Primera comprobación

```bash
javac -Xlint:all Informe.java
```

javac genera archivos .class en el directorio actual. -Xlint:all habilita avisos adicionales. Necesitas un JDK con compilador.

### Siguiente paso

```bash
java -ea Informe.java
```

Activa las aserciones con -ea durante la ejecución del fuente. Si añades assert total == 1, una regresión disparará AssertionError. Para datos externos conserva excepciones explícitas.

<a id="perfiles"></a>
## 5. Aplica el ejercicio a tu perfil

Elige un perfil. Empieza por su taller común con herramientas básicas y pasa después a la práctica específica. Los ejemplos de integración presuponen el proyecto o paquete que se menciona. Las pruebas de la sección 3 son independientes de estas ampliaciones.

### QA y automatización

**JUnit 5** · combina @ParameterizedTest y @CsvSource para probar estados 199, 200, 299 y 300 con 251 ms.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#qa)

**Práctica con JUnit Jupiter.** En un proyecto con JUnit 5 crea una prueba con @Test. En su cuerpo escribe `org.junit.jupiter.api.Assertions.assertFalse(new Informe.Evento(200, 250).lento());`. Ubícala en el mismo paquete para poder acceder al record. Ejecuta la prueba en el editor y añade otra con assertTrue para 251.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**Spring Boot** · recibe un DTO y conviértelo a Evento tras validar campos obligatorios. Mapea entradas inválidas a 400.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#backend)

**Práctica con Spring Boot.** Crea un proyecto de práctica con Spring Web y Validation. Recibe datos mediante @RequestBody y @Valid. Usa @NotNull en el tiempo de entrada de tipo Long. Convierte a Evento solo después de validar. Envía un JSON sin ms y otro con ms igual a cero y comprueba que el segundo sí llega al cálculo.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**Maven** · inspecciona dependencias transitivas y prueba que el manejador de errores oculte trazas internas.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#seguridad)

**Práctica con Maven.** En la carpeta con pom.xml usa `mvn dependency:tree`. La sangría distingue dependencias directas de las que llegan a través de otra biblioteca. Identifica qué componente introduce cada versión antes de actualizar y vuelve a ejecutar `mvn test`. El archivo individual de esta guía no requiere Maven.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**java.net.http.HttpClient** · fija límites separados de conexión y solicitud contra un servicio local y registra duración con System.nanoTime.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#redes)

**Práctica con JShell y HttpClient.** Con el servicio activo abre `jshell`. Ejecuta `import java.net.http.*;`, luego `var r = HttpRequest.newBuilder(java.net.URI.create("http://127.0.0.1:8765/salud")).timeout(java.time.Duration.ofSeconds(3)).build();` y `HttpClient.newHttpClient().send(r, HttpResponse.BodyHandlers.ofString()).statusCode()`. Espera 200. /exit cierra la consola.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con Java

Separa los eventos en tres grupos excluyentes, éxitos lentos, éxitos rápidos y otros estados. Usa un enum y prueba que el total de los grupos sea igual al tamaño de la lista incluso con 204 y 304.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Tipos primitivos, records, interfaces, genéricos, streams, excepciones, try-with-resources y concurrencia.

[Volver al índice de las 14 guías](../../README.md)

## Antes de pasar a Intermedio

- [ ] Expliqué cada paso y reproduje los tres casos sin cambiar el archivo de referencia.
- [ ] Completé la práctica de mi perfil y guardé el resultado junto con la versión de la herramienta.
- [ ] Puedo justificar la siguiente decisión. Valida el rango antes de convertir una entrada en un objeto de dominio.

[Continuar con Clasificador de eventos HTTP](03-Intermedio.md)
