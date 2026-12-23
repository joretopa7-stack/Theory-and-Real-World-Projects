<img src="../../recursos/Java.svg" width="78" alt="Java">

# Java · Trainee

[Índice de Java](Guia_Completa_Java.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Empieza aquí

Java agrupa el código en clases. El JDK compila el archivo y la máquina virtual ejecuta sus instrucciones. Los tipos de variables y argumentos se verifican antes de usar los valores.

Si es tu primera vez, aprende [cómo abrir el editor, guardar un archivo y usar una terminal](../../Desde-cero.md). No necesitas conocer las otras tecnologías del repositorio. En esta sesión usa datos inventados y trabaja en una copia.

## 1. Prepara una sola herramienta

[Instalación y distribución oficial](https://dev.java/learn/getting-started/)

En Ubuntu puedes instalar los paquetes con `sudo apt install openjdk-21-jdk`. Comprueba `java --version` y `javac --version`. El JDK es el conjunto de herramientas para desarrollar. Incluye un compilador y la máquina virtual que ejecuta el resultado. En Linux Informe.java e informe.java son archivos distintos. Respeta la I mayúscula.

## 2. Escribe tu primer programa

Abre la carpeta **Stack-Tecnologico/Java/** en el editor. Encontrarás [Inicio.java](Inicio.java) con el ejemplo resuelto. Para aprender a escribirlo, abre otra pestaña en blanco y reproduce cada línea sin copiar los números. Conserva el original para comparar.

```java
public class Inicio {
    public static void main(String[] args) {
        int[] tiempos = {80, 120};
        int suma = 0;
        for (int ms : tiempos) {
            suma += ms;
        }
        System.out.println(suma);
    }
}
```

## 3. Lee los símbolos y sigue los datos

**Línea 1** · `public class Inicio {`

public hace visible la clase. class abre la definición de Inicio. Guarda el archivo con el mismo nombre seguido de .java.

**Línea 2** · `public static void main(String[] args) {`

El método de entrada es público. static permite ejecutarlo sin crear un objeto. void indica que no devuelve un valor. args agrupa las palabras que pudieran llegar desde la consola.

**Línea 3** · `int[] tiempos = {80, 120};`

Los corchetes tras int declaran un arreglo de enteros. Las llaves aportan los valores iniciales. Su longitud queda fijada en dos.

**Línea 4** · `int suma = 0;`

El signo igual inicializa el entero suma. El punto y coma termina la instrucción.

**Línea 5** · `for (int ms : tiempos) {`

El bucle toma cada entero de tiempos y lo copia en ms. Los dos puntos separan la variable y el arreglo.

**Línea 6** · `suma += ms;`

Equivale aquí a volver a asignar suma más ms. Los totales parciales son 80 y 200.

**Línea 7** · `}`

Cierra el bucle. La variable ms deja de estar disponible.

**Línea 8** · `System.out.println(suma);`

System identifica la clase del sistema, out la salida estándar y println la operación de imprimir y avanzar de línea.

**Línea 9** · `}`

Termina el método main.

**Línea 10** · `}`

Termina la definición de la clase Inicio.

## 4. Ejecútalo y comprueba tu predicción

Abre Bash en la raíz del repositorio. La primera orden cambia a la carpeta de esta tecnología. La segunda ejecuta el archivo de referencia.

```bash
cd "Stack-Tecnologico/Java"
java Inicio.java
```

Con el JDK 21, java reconoce un archivo fuente, lo compila para esta ejecución e invoca main. El nombre distingue mayúsculas.

**Resultado esperado**

```text
200
```

**Tu turno.** Sustituye el arreglo por {0, 1, 2}. El recorrido realiza tres vueltas y escribe 3. Para practicar sin cambiar el original, guarda una copia en otra carpeta con el mismo nombre. Abre una terminal en esa carpeta y repite la segunda orden.

## 5. Fundamentos para seguir practicando

Los fragmentos de esta sección se leen en el contexto del programa anterior o en una copia de práctica. Cuando un ejemplo utiliza un nombre nuevo, comprueba que lo hayas declarado antes de ejecutarlo.

### Valores y tipos

`int` almacena enteros, `double` fracciones, `boolean` valores lógicos y `String` texto. En Java los objetos se manipulan mediante referencias.

### Cómo tomar una decisión

`if (suma > 100) { System.out.println("alto"); }` decide una rama. Para comparar contenido de texto utiliza `"api".equals(nombre)` una vez declarada la variable nombre.

### Cómo trabajar con varios datos

`tiempos.length` indica el tamaño fijo. `tiempos[0]` obtiene el primer valor. Si necesitas aumentar la cantidad de posiciones estudia ArrayList.

### Cómo reutilizar una operación

`static int doble(int n) { return n * 2; }` va dentro de Inicio y fuera de main. Se usa con `doble(3)`. static permite llamarlo desde main sin crear una instancia.

### Prueba de comprensión

`Integer.parseInt("80")` produce 80. Con texto no numérico puede lanzar NumberFormatException. Diferencia ese error de un entero válido que exceda el máximo del servicio.

## 6. Del primer programa al trabajo real

El próximo ejercicio trata sobre **eventos de una API**. Antes de programar analiza estos datos de práctica, 200 en 250 ms y 201 en 251 ms. Elige uno de los cuatro perfiles. En este nivel basta con hacer las comprobaciones sobre papel.

### QA y automatización

Escribe una tabla con entrada, resultado esperado y observado. Empieza por el programa de arriba y después describe un caso límite para eventos de una API. Explica qué requisito determina tu respuesta.

[Taller paso a paso](../../Herramientas.md#qa)

### Desarrollo backend

Dibuja tres columnas. Anota los datos que llegan, la regla que aplicarías y el resultado que entregarías. Usa como entrada 200 en 250 ms y 201 en 251 ms. Distingue un resultado válido de una entrada que deberías rechazar.

[Taller paso a paso](../../Herramientas.md#backend)

### Ciberseguridad defensiva

Marca qué datos de eventos de una API podrían proceder de una persona o de un archivo externo. Pregúntate qué conservarías en un registro de diagnóstico. Ten presente esta precaución. Valida el rango antes de convertir una entrada en un objeto de dominio.

[Taller paso a paso](../../Herramientas.md#seguridad)

### Redes y diagnóstico

Distingue un dato ya guardado de una comunicación en vivo. En el ejercicio de eventos de una API identifica qué se puede demostrar con la muestra y qué requeriría observar una conexión real.

[Taller paso a paso](../../Herramientas.md#redes)

## 7. Seguridad y criterio para avanzar

Los enteros int pueden desbordarse. Para detectar una suma demasiado grande utiliza Math.addExact y trata la excepción en el límite de la aplicación.

- [ ] Puedo explicar el resultado `200` sin ejecutar el programa.
- [ ] Cambié una entrada, predije el efecto y comprobé el resultado.
- [ ] Puedo explicar por qué importa esta precaución. Valida el rango antes de convertir una entrada en un objeto de dominio.
- [ ] Resolví el reto de transición. Extrae un método static int sumar(int[] tiempos) y reutilízalo. Después aprende a agrupar el tiempo y el estado en un record.

[Siguiente nivel · Junior](02-Junior.md)
