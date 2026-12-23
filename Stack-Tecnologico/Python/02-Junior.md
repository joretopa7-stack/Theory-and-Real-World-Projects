<img src="../../recursos/Python.svg" width="78" alt="Python">

# Python · Junior

[Índice de Python](Guia_Completa_Python.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Medir la tasa de errores HTTP

[Inicio](../../README.md) · [Código fuente](informe.py) · [Referencia técnica](https://docs.python.org/es/3/) · [Proyectos integradores](../../Proyectos.md)

Dos respuestas 5xx entre cinco peticiones equivalen al 40 %. Un 404 cuenta en el denominador porque hubo respuesta, pero pertenece a otra familia.

## Antes de escribir código

La pregunta es qué porcentaje de las solicitudes que obtuvieron respuesta terminó en un error de servidor. En una muestra de cinco, cada respuesta pesa veinte puntos porcentuales. Escribe cinco casillas y marca solo las que estén entre 500 y 599.

[Primeros pasos con la terminal](../../Desde-cero.md) · [Leer el programa por líneas](#recorrido) · [Seguridad](#seguridad) · [Prácticas profesionales](#perfiles)

## 1. Prepara la sesión

[Instalación y distribución oficial](https://www.python.org/downloads/)

En Ubuntu puedes instalar los paquetes con `sudo apt install python3 python3-venv`. El primer paquete ejecuta programas y el segundo permite aislar bibliotecas. Dentro de la carpeta de la guía ejecuta `python3 -m venv .venv` y luego `source .venv/bin/activate`. source aplica los cambios de ruta a la terminal actual. Comprueba `python3 -m pip --version` y busca .venv en la ruta. Al acabar, `deactivate` vuelve al entorno anterior.

**Entorno de referencia** — Python 3.10+. El ejercicio inicial solo necesita Python. Para las prácticas opcionales usa el mismo entorno virtual al instalar y ejecutar pytest.

En una copia del repositorio abre una terminal Bash nueva en la raíz. Si activaste un entorno virtual en la terminal actual, conserva esa terminal y vuelve a la raíz con cd ../.. desde la carpeta de la guía. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

```bash
# cd cambia el directorio de trabajo. Las comillas mantienen la ruta unida.
cd "Stack-Tecnologico/Python"
# Consulta la versión instalada antes de interpretar errores del código.
python3 --version
# Ejecuta el ejemplo de esta carpeta.
python3 informe.py
```

`python3` carga el archivo indicado como programa principal. El resultado esperado en la salida estándar es **40.0%**. Si el intérprete no encuentra el archivo, ejecuta `pwd` para mostrar el directorio actual y `ls` para comprobar el nombre exacto.

## 2. Lee la sintaxis antes de ejecutar

Abre [informe.py](informe.py) en otra pestaña. Los números del recorrido corresponden a ese archivo, incluidos comentarios y espacios en blanco. En este ejemplo, `#` introduce comentarios explicativos. Primero intenta predecir la salida. Después sigue cada paso en el orden indicado.

`def nombre(parámetro: tipo) -> retorno:` abre un bloque con sangría de cuatro espacios. Las anotaciones ayudan al editor, pero la validación ocurre dentro de la función. `type(c) is not int` también excluye booleanos. La evaluación de `or` evita comparar una cadena con números.

```python
# def inicia una función. La anotación describe una lista de enteros.
def tasa(codigos: list[int]) -> float:
    # Una lista vacía es falsa. Sin muestras no hay porcentaje.
    if not codigos:
        raise ValueError("sin muestras")
    # for extrae cada valor. any termina en el primer dato inválido.
    if any(type(c) is not int or not 100 <= c <= 599 for c in codigos):
        raise ValueError("estado inválido")
    # El generador entrega un 1 por cada coincidencia. sum los acumula.
    fallos = sum(1 for c in codigos if 500 <= c < 600)
    # len cuenta todos los elementos. / produce división real.
    return 100 * fallos / len(codigos)

# Esta condición evita ejecutar la demostración al importar el módulo.
if __name__ == "__main__":
    muestra = [200, 503, 404, 500, 204]
    # .1f redondea a un decimal para mostrarlo, sin alterar el cálculo.
    print(f"{tasa(muestra):.1f}%")
```

<a id="recorrido"></a>
### Qué ocurre desde el inicio hasta la salida

**Paso 1 · [Línea 2](informe.py#L2)**

Al encontrar `def`, Python registra una función llamada `tasa`. Aún no calcula nada. Entre paréntesis, `codigos` recibe la colección y `list[int]` describe una lista de enteros. La flecha indica el tipo de resultado previsto, un número con decimales. Los dos puntos finales abren el cuerpo. El primer cálculo empieza cuando otra línea llama a tasa.

**Paso 2 · [Líneas 15-16](informe.py#L15-L16)**

Lee estas instrucciones antes de volver al cuerpo. Python asigna al archivo ejecutado directamente el nombre especial `"__main__"`. El doble igual compara. Si importas el archivo en una prueba, esa condición es falsa y la demostración queda en silencio. Las comas separan los cinco elementos de una lista. Los corchetes permiten conservar su orden y los valores repetidos.

**Paso 3 · [Línea 18](informe.py#L18)**

Para construir el texto precedido por `f`, primero hay que resolver la expresión entre llaves. Al llamar a `tasa(muestra)`, el nombre local codigos se refiere a la misma lista. Mientras la función trabaja, print sigue esperando su resultado.

**Paso 4 · [Líneas 4-5](informe.py#L4-L5)**

Una lista vacía se interpreta como falsa dentro de if. `not` invierte esa respuesta. `raise` interrumpe la operación con una excepción, un aviso que el llamador puede gestionar. Informar cero errores con cero solicitudes haría parecer sano un servicio del que no tenemos datos.

**Paso 5 · [Líneas 7-8](informe.py#L7-L8)**

Empieza por leer `for c in codigos`. En cada vuelta, c recibe un valor. `type(c) is not int` pregunta por su tipo exacto. Si es texto, `or` ya tiene una respuesta verdadera y evita la comparación numérica. Con un entero se evalúa el intervalo inclusivo. `any` se detiene al primer dato inválido. Incluso True se rechaza, aunque Python permita usarlo en algunas operaciones numéricas.

**Paso 6 · [Línea 10](informe.py#L10)**

Vuelve a recorrer las muestras. Esta vez el if al final decide qué elementos contribuyen al conteo. El primer 200 no entrega nada. El 503 entrega un 1. El 404 se salta, el 500 entrega otro 1 y el 204 se salta. `sum` consume esos dos unos y devuelve 2. Sumar los códigos directamente daría 1003, una magnitud sin utilidad aquí.

**Paso 7 · [Línea 12](informe.py#L12)**

`len` cuenta las cinco posiciones. Multiplicación y división tienen la misma prioridad y se agrupan de izquierda a derecha. Primero 100 por 2, después 200 dividido por 5. `return` entrega 40.0 y finaliza la llamada.

**Paso 8 · [Línea 18](informe.py#L18)**

Ahora se aplica `:.1f`. Los dos puntos introducen el formato y .1f pide un decimal fijo. El signo % está fuera de las llaves y se imprime literalmente. El redondeo pertenece a la presentación. Una alerta debería usar el resultado sin redondear.

### Cinco expresiones para practicar

Lee cada fragmento en su contexto. Algunas filas usan variables declaradas en las anteriores. Son piezas de sintaxis para integrar en el ejemplo.

| Sintaxis | Qué hace y cuándo usarla |
| --- | --- |
| `estado = 503` | Asigna un entero. Usa == para comparar y = para guardar. |
| `grupo = estado // 100` | La división entera obtiene la familia 5. El operador / daría 5.03. |
| `conteo = {5: 2}` | El diccionario asocia la clave numérica 5 con dos respuestas. |
| `conteo.get(4, 0)` | Devuelve 0 si falta la clave y deja el diccionario intacto. |
| `for i, c in enumerate(codigos, start=1):` | Dentro de tasa, numera las muestras desde uno. Añade un cuerpo con sangría para informar la posición de una entrada inválida. |

### Sigue los valores a mano

[200, 503, 404, 500, 204] → [503, 500] → 2 / 5 → 40 %

### Decisión de diseño

Una lista almacena elementos en orden y admite repetidos. Un conjunto eliminaría el segundo 500 y sesgaría la tasa. Si procesas millones de eventos, recorre el archivo una vez acumulando dos contadores.

## 3. Comprueba los límites

Prueba `[499, 500, 599]` → 66.7 %, `[]` → ValueError y `[True]` → ValueError. Si obtienes 0 %, revisa que hayas usado división real.

En el archivo original ubica `200, 503, 404, 500, 204`. Para cada fila comienza desde el original y cambia únicamente ese fragmento. El símbolo ↵ representa un salto de línea.

| Prueba | Sustitución | Salida esperada |
| --- | --- | --- |
| Control | `200, 503, 404, 500, 204` | `40.0%` |
| A | `499, 500, 599` | `66.7%` |
| B | `200` | `0.0%` |

El [verificador](../../verificar.py) automatiza las tres ejecuciones a partir de [casos.json](../../casos.json). Usa Python 3.10+ como herramienta auxiliar. Ejecuta desde la carpeta de esta guía.

```bash
# ../.. sube dos niveles. El argumento final selecciona la clave del archivo de casos.
python3 ../../verificar.py Python
```

Espera tres líneas que comienzan por `OK`. Si editaste la entrada de forma manual, restaura el fragmento de control antes de ejecutar las pruebas. Un error de coincidencia indica que cambió el texto que el verificador busca.

<a id="seguridad"></a>
### Seguridad · Entradas enormes y registros privados

**Qué podría salir mal.** La anotación de tipo ayuda al editor pero no restringe el tamaño de una petición. Si la entrada procede de HTTP, limita los bytes antes de decodificar y después comprueba cuántos elementos hay. Una lista de diez millones de enteros ya ocupa memoria cuando comienza tasa.

**Cómo comprobarlo en una copia.** En una copia añade al inicio del cuerpo, con cuatro espacios, `if len(codigos) > 5: raise ValueError("demasiadas muestras")`. Usa cinco y seis valores. El sexto debe provocar el mensaje sin copiar toda la lista. El límite cinco solo facilita la prueba.

**Qué queda por proteger.** La función presupone una lista. Valida la estructura en la frontera HTTP antes de llamarla. Una excepción sin capturar imprime una traza local útil al programar. En un servicio tradúcela a una respuesta controlada y guarda solo la categoría de error.

## 4. Practica con las herramientas

### Primera comprobación

```bash
python3 -m unittest -v
```

El intérprete busca el módulo unittest con -m. El modo -v muestra el nombre de cada prueba descubierta. Crea test_informe.py antes de usarlo.

### Siguiente paso

```bash
python3 -m venv .venv
```

Crea un intérprete de proyecto en .venv. Usa .venv/bin/python -m pip install pytest en Linux para instalar el paquete sin cambiar el Python global.

<a id="perfiles"></a>
## 5. Aplica el ejercicio a tu perfil

Elige un perfil. Empieza por su taller común con herramientas básicas y pasa después a la práctica específica. Los ejemplos de integración presuponen el proyecto o paquete que se menciona. Las pruebas de la sección 3 son independientes de estas ampliaciones.

### QA y automatización

**pytest** · parametriza los tres casos con @pytest.mark.parametrize y usa pytest.raises para entradas inválidas.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#qa)

**Práctica con pytest.** En un entorno virtual de práctica instala pytest con `python3 -m pip install pytest`. En test_informe.py importa `from informe import tasa` y define `def test_limite():` con la línea sangrada `assert tasa([499, 500]) == 50.0`. Ejecuta `python3 -m pytest -q`. El modo breve debe indicar una prueba superada. Cambia 500 por 499 en los datos para ver el diagnóstico.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**FastAPI** · define un cuerpo con una lista de estados y devuelve el porcentaje numérico. Separa el redondeo de la respuesta.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#backend)

**Práctica con FastAPI.** Define un modelo de entrada con una lista de enteros estrictos y tamaño máximo. En una operación POST llama a tasa con el campo validado. Abre /docs en el servidor local de desarrollo, elige Try it out, introduce los cinco números y ejecuta. Comprueba que el JSON devuelve un número y que el caso vacío recibe un error previsto.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**Bandit** · revisa el lector de registros. Impón un tamaño máximo y conserva solo el código, sin cabeceras de autorización.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#seguridad)

**Práctica con Bandit.** Instálalo en el entorno de pruebas con `python3 -m pip install bandit` y ejecuta `python3 -m bandit informe.py`. Lee archivo, línea y gravedad de cada aviso. Aunque no aparezcan hallazgos, demuestra con la prueba anterior por qué sigue siendo necesario limitar tamaños.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**httpx** · separa TimeoutException de las respuestas 503. Mide cuántas solicitudes quedaron sin respuesta.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#redes)

**Práctica con httpx.** Con el laboratorio activo instala httpx en el entorno virtual. En una consola Python escribe `import httpx` y después `httpx.get("http://127.0.0.1:8765/salud", timeout=3, trust_env=False).status_code`. Obtendrás 200. Detén el servicio y repite. Una excepción de conexión debe anotarse aparte de la lista de códigos.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con Python

Establece un presupuesto de fallos del 2 %. Con 1 error en 50 peticiones no hay exceso. Con 2 en 50 sí. Compara enteros mediante fallos * 100 > total * 2 para evitar redondear antes de decidir.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Generadores, diccionarios, excepciones, gestores de contexto con with, entornos virtuales y tareas con asyncio.

[Volver al índice de las 14 guías](../../README.md)

## Antes de pasar a Intermedio

- [ ] Expliqué cada paso y reproduje los tres casos sin cambiar el archivo de referencia.
- [ ] Completé la práctica de mi perfil y guardé el resultado junto con la versión de la herramienta.
- [ ] Puedo justificar la siguiente decisión. Una desconexión sin respuesta HTTP debe contarse aparte.

[Continuar con Informe por ventanas de cinco minutos](03-Intermedio.md)
