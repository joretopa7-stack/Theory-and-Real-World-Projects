<img src="../../recursos/Python.svg" width="78" alt="Python">

# Python · Trainee

[Índice de Python](Guia_Completa_Python.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Empieza aquí

Escribes instrucciones en un archivo .py. El intérprete de Python las ejecuta y determina el tipo de cada valor en tiempo de ejecución. Se usa mucho para automatizar tareas, probar servicios y procesar información.

Si es tu primera vez, aprende [cómo abrir el editor, guardar un archivo y usar una terminal](../../Desde-cero.md). No necesitas conocer las otras tecnologías del repositorio. En esta sesión usa datos inventados y trabaja en una copia.

## 1. Prepara una sola herramienta

[Instalación y distribución oficial](https://www.python.org/downloads/)

En Ubuntu puedes instalar los paquetes con `sudo apt install python3 python3-venv`. El primer paquete ejecuta programas y el segundo permite aislar bibliotecas. Una vez instalado Python, el primer programa no requiere bibliotecas adicionales. Si vas a instalar paquetes opcionales en Junior, dentro de la carpeta de la guía ejecuta `python3 -m venv .venv` y luego `source .venv/bin/activate`. source aplica los cambios de ruta a la terminal actual. Comprueba `python3 -m pip --version` y busca .venv en la ruta. Al acabar, `deactivate` vuelve al entorno anterior.

## 2. Escribe tu primer programa

Abre la carpeta **Stack-Tecnologico/Python/** en el editor. Encontrarás [inicio.py](inicio.py) con el ejemplo resuelto. Para aprender a escribirlo, abre otra pestaña en blanco y reproduce cada línea sin copiar los números. Conserva el original para comparar.

```python
tiempos = [80, 120]
total = 0
for ms in tiempos:
    total = total + ms
print(total)
```

## 3. Lee los símbolos y sigue los datos

**Línea 1** · `tiempos = [80, 120]`

Los corchetes agrupan dos enteros separados por una coma. El igual asigna esa lista al nombre tiempos. Una lista conserva el orden y admite repeticiones.

**Línea 2** · `total = 0`

Preparamos un acumulador, una variable que guarda el resultado parcial. Con cero mediciones procesadas la suma es cero.

**Línea 3** · `for ms in tiempos:`

for pide repetir. ms recibe primero 80 y después 120. in indica de dónde salen los valores. Los dos puntos abren un bloque.

**Línea 4** · `total = total + ms`

La sangría coloca la suma dentro del bucle. Se evalúa primero la derecha con el valor anterior y se vuelve a asignar. El total pasa de 0 a 80 y después a 200.

**Línea 5** · `print(total)`

La vuelta al margen izquierdo termina el bucle. print recibe el valor final. Si sangras esta línea al nivel de la suma, verás dos resultados parciales.

## 4. Ejecútalo y comprueba tu predicción

Abre Bash en la raíz del repositorio. La primera orden cambia a la carpeta de esta tecnología. La segunda ejecuta el archivo de referencia.

```bash
cd "Stack-Tecnologico/Python"
python3 inicio.py
```

Python lee el archivo indicado y ejecuta las instrucciones del nivel exterior en orden.

**Resultado esperado**

```text
200
```

**Tu turno.** Cambia la lista por [] y comprueba que sigue existiendo total y vale 0. Para practicar sin cambiar el original, guarda una copia en otra carpeta con el mismo nombre. Abre una terminal en esa carpeta y repite la segunda orden.

## 5. Fundamentos para seguir practicando

Los fragmentos de esta sección se leen en el contexto del programa anterior o en una copia de práctica. Cuando un ejemplo utiliza un nombre nuevo, comprueba que lo hayas declarado antes de ejecutarlo.

### Valores y tipos

`int` representa enteros, `float` decimales, `str` texto y `bool` valores True o False. `None` representa ausencia. `"2" + "3"` produce "23". `int("2") + 3` produce 5.

### Cómo tomar una decisión

`if ms > 100:` abre un bloque con sangría. `else:` elige el otro camino. `and` exige ambas condiciones y `or` acepta cualquiera.

### Cómo trabajar con varios datos

`tiempos[0]` obtiene el primer elemento. `len(tiempos)` cuenta elementos. Un diccionario como `{"api": 2}` relaciona una clave y un valor.

### Cómo reutilizar una operación

`def doble(n):` seguido de `return n * 2` con sangría permite llamar a `doble(3)` y obtener 6. Si falta return, la llamada devuelve None.

### Prueba de comprensión

Aísla la conversión de texto en un bloque try con except ValueError. Prueba texto vacío y el número cero. Solo el primero debería fallar.

## 6. Del primer programa al trabajo real

El próximo ejercicio trata sobre **errores HTTP**. Antes de programar analiza estos datos de práctica, 200, 499, 500 y 599. Elige uno de los cuatro perfiles. En este nivel basta con hacer las comprobaciones sobre papel.

### QA y automatización

Escribe una tabla con entrada, resultado esperado y observado. Empieza por el programa de arriba y después describe un caso límite para errores HTTP. Explica qué requisito determina tu respuesta.

[Taller paso a paso](../../Herramientas.md#qa)

### Desarrollo backend

Dibuja tres columnas. Anota los datos que llegan, la regla que aplicarías y el resultado que entregarías. Usa como entrada 200, 499, 500 y 599. Distingue un resultado válido de una entrada que deberías rechazar.

[Taller paso a paso](../../Herramientas.md#backend)

### Ciberseguridad defensiva

Marca qué datos de errores HTTP podrían proceder de una persona o de un archivo externo. Pregúntate qué conservarías en un registro de diagnóstico. Ten presente esta precaución. Una desconexión sin respuesta HTTP debe contarse aparte.

[Taller paso a paso](../../Herramientas.md#seguridad)

### Redes y diagnóstico

Distingue un dato ya guardado de una comunicación en vivo. En el ejercicio de errores HTTP identifica qué se puede demostrar con la muestra y qué requeriría observar una conexión real.

[Taller paso a paso](../../Herramientas.md#redes)

## 7. Seguridad y criterio para avanzar

Una cadena como "80" no se suma directamente a un entero. Decide cómo tratar un texto ilegible antes de convertirlo con int.

- [ ] Puedo explicar el resultado `200` sin ejecutar el programa.
- [ ] Cambié una entrada, predije el efecto y comprobé el resultado.
- [ ] Puedo explicar por qué importa esta precaución. Una desconexión sin respuesta HTTP debe contarse aparte.
- [ ] Resolví el reto de transición. Añade una función def sumar(tiempos) que devuelva el total con return. Llámala con dos listas distintas.

[Siguiente nivel · Junior](02-Junior.md)
