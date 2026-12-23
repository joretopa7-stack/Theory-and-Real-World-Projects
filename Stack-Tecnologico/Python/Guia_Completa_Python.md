<img src="../../recursos/Python.svg" width="78" alt="Python">

# Python · Medir la tasa de errores HTTP

[Inicio](../../README.md) · [Código fuente](informe.py) · [Referencia técnica](https://docs.python.org/es/3/) · [Proyectos integradores](../../Proyectos.md)

Dos respuestas 5xx entre cinco peticiones equivalen al 40 %. Un 404 cuenta en el denominador porque hubo respuesta, pero pertenece a otra familia.

## 1. Prepara la sesión

**Entorno de referencia** — Python 3.10+. En un entorno virtual instala pytest con el mismo intérprete que ejecutará las pruebas.

En una copia del repositorio abre Bash en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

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

## 5. Aplica el ejercicio a tu perfil

### QA y automatización

**pytest** · parametriza los tres casos con @pytest.mark.parametrize y usa pytest.raises para entradas inválidas.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**FastAPI** · define un cuerpo con una lista de estados y devuelve el porcentaje numérico. Separa el redondeo de la respuesta.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**Bandit** · revisa el lector de registros. Impón un tamaño máximo y conserva solo el código, sin cabeceras de autorización.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**httpx** · separa TimeoutException de las respuestas 503. Mide cuántas solicitudes quedaron sin respuesta.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con Python

Establece un presupuesto de fallos del 2 %. Con 1 error en 50 peticiones no hay exceso. Con 2 en 50 sí. Compara enteros mediante fallos * 100 > total * 2 para evitar redondear antes de decidir.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Generadores, diccionarios, excepciones, gestores de contexto con with, entornos virtuales y tareas con asyncio.

[Volver al índice de las 14 guías](../../README.md)
