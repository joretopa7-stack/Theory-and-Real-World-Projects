<img src="../../recursos/Java.svg" width="78" alt="Java">

# Java · Validar eventos antes de agregarlos

[Inicio](../../README.md) · [Código fuente](Informe.java) · [Referencia técnica](https://dev.java/learn/) · [Proyectos integradores](../../Proyectos.md)

Una respuesta tiene un estado y un tiempo no negativo. Contaremos respuestas exitosas que superan 250 ms. Una respuesta lenta con error se investiga aparte.

## 1. Prepara la sesión

**Entorno de referencia** — JDK 21. Instala un JDK completo y verifica que java y javac correspondan a la misma versión principal.

En una copia del repositorio abre Bash en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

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

## 5. Aplica el ejercicio a tu perfil

### QA y automatización

**JUnit 5** · combina @ParameterizedTest y @CsvSource para probar estados 199, 200, 299 y 300 con 251 ms.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**Spring Boot** · recibe un DTO y conviértelo a Evento tras validar campos obligatorios. Mapea entradas inválidas a 400.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**Maven** · inspecciona dependencias transitivas y prueba que el manejador de errores oculte trazas internas.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**java.net.http.HttpClient** · fija límites separados de conexión y solicitud contra un servicio local y registra duración con System.nanoTime.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con Java

Separa los eventos en tres grupos excluyentes, éxitos lentos, éxitos rápidos y otros estados. Usa un enum y prueba que el total de los grupos sea igual al tamaño de la lista incluso con 204 y 304.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Tipos primitivos, records, interfaces, genéricos, streams, excepciones, try-with-resources y concurrencia.

[Volver al índice de las 14 guías](../../README.md)
