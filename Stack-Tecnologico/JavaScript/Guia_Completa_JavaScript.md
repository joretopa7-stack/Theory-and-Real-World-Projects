<img src="../../recursos/JavaScript.svg" width="78" alt="JavaScript">

# JavaScript · Separar rutas públicas de parámetros privados

[Inicio](../../README.md) · [Código fuente](informe.mjs) · [Referencia técnica](https://nodejs.org/api/) · [Proyectos integradores](../../Proyectos.md)

Dos consultas sobre pedidos comparten ruta. Una URL externa no debe entrar en la estadística del servicio local.

## 1. Prepara la sesión

**Entorno de referencia** — Node.js 22 LTS. Node incluye un ejecutor de pruebas y la clase URL. El sufijo .mjs activa módulos ECMAScript.

En una copia del repositorio abre Bash en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

```bash
# cd cambia el directorio de trabajo. Las comillas mantienen la ruta unida.
cd "Stack-Tecnologico/JavaScript"
# Consulta la versión instalada antes de interpretar errores del código.
node --version
# Ejecuta el ejemplo de esta carpeta.
node informe.mjs
```

`node` carga y evalúa el módulo desde su primera instrucción. El resultado esperado en la salida estándar es **/pedidos 2**. Si el intérprete no encuentra el archivo, ejecuta `pwd` para mostrar el directorio actual y `ls` para comprobar el nombre exacto.

## 2. Lee la sintaxis antes de ejecutar

`objeto.método(argumentos)` busca una operación en el objeto y la llama. Los paréntesis de la suma fuerzan a resolver primero el valor por defecto. `const` impide reasignar el mapa, aunque sus entradas siguen siendo mutables.

```js
// const fija la referencia. El arreglo conserva el orden de llegada.
const entradas = ["/pedidos?id=1", "/pedidos?id=2", "https://example.org/x"];
// Map permite usar rutas como claves sin heredar propiedades de objetos.
const visitas = new Map();
for (const texto of entradas) {
  // URL resuelve referencias relativas localmente. No abre conexiones.
  const url = new URL(texto, "http://localhost");
  // !== compara sin convertir tipos. continue salta a la siguiente entrada.
  if (url.origin !== "http://localhost") continue;
  // Extrae únicamente la ruta. Se descartan la consulta y el fragmento.
  const ruta = url.pathname;
  // ?? usa cero cuando get devuelve undefined por una clave ausente.
  visitas.set(ruta, (visitas.get(ruta) ?? 0) + 1);
}
// Cada entrada contiene una clave y un valor. Los corchetes los separan.
for (const [ruta, total] of visitas) console.log(ruta, total);
```

### Cinco expresiones para practicar

Lee cada fragmento en su contexto. Algunas filas usan variables declaradas en las anteriores. Son piezas de sintaxis para integrar en el ejemplo.

| Sintaxis | Qué hace y cuándo usarla |
| --- | --- |
| `const estado = 503;` | La referencia solo se inicializa una vez. let permite reasignación. |
| `Math.trunc(estado / 100)` | Devuelve el número 5. Para entradas de texto valida antes de convertir. |
| `const rutas = new Set(["/a", "/a"]);` | Set guarda una sola copia de cada ruta. Sirve para contar rutas distintas. |
| `rutas.has("/a")` | Devuelve true. has consulta pertenencia y no cambia el conjunto. |
| `entradas.filter(t => t.startsWith("/"))` | Crea un arreglo de referencias con barra inicial. No valida el origen porque también admite dos barras. |

### Sigue los valores a mano

/pedidos?id=1 → origen local → /pedidos → 1 → 2. La tercera entrada se omite.

### Decisión de diseño

Una URL relativa necesita una base. Un origen incluye esquema, host y puerto. pathname aún puede contener datos privados. Para un registro de producción utiliza la plantilla declarada por el servidor y limita el número de claves.

## 3. Comprueba los límites

Añade `/pedidos#fin` → 3 visitas. Añade `//example.org/pedidos` → sigue en 3. Una URL mal formada puede lanzar TypeError. Decide dónde capturarlo.

En el archivo original ubica `"/pedidos?id=1"`. Para cada fila comienza desde el original y cambia únicamente ese fragmento. El símbolo ↵ representa un salto de línea.

| Prueba | Sustitución | Salida esperada |
| --- | --- | --- |
| Control | `"/pedidos?id=1"` | `/pedidos 2` |
| A | `"/pedidos#fin"` | `/pedidos 2` |
| B | `"//example.org/pedidos"` | `/pedidos 1` |

El [verificador](../../verificar.py) automatiza las tres ejecuciones a partir de [casos.json](../../casos.json). Usa Python 3.10+ como herramienta auxiliar. Ejecuta desde la carpeta de esta guía.

```bash
# ../.. sube dos niveles. El argumento final selecciona la clave del archivo de casos.
python3 ../../verificar.py JavaScript
```

Espera tres líneas que comienzan por `OK`. Si editaste la entrada de forma manual, restaura el fragmento de control antes de ejecutar las pruebas. Un error de coincidencia indica que cambió el texto que el verificador busca.

## 4. Practica con las herramientas

### Primera comprobación

```bash
node --check informe.mjs
```

--check pide a Node validar la gramática sin ejecutar el módulo. Un mapa con un total equivocado puede superar esta revisión.

### Siguiente paso

```bash
node --test
```

Busca archivos de prueba como informe.test.mjs y ejecuta sus casos. Importa test desde node:test y assert desde node:assert/strict. Un resumen de cero casos indica que falta una prueba detectable.

## 5. Aplica el ejercicio a tu perfil

### QA y automatización

**node:test** · exporta una función que devuelva el mapa y usa assert.deepStrictEqual para comparar rutas y totales.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**Express** · registra el patrón de la ruta al finalizar la respuesta para evitar una clave por cliente.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**ESLint** · comprueba que los mensajes nunca incluyan la consulta y sustituye identificadores de ruta por marcadores.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**DevTools** · compara Path, Query String y Origin en una solicitud local. Cambia el puerto y verifica que cambia el origen.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con JavaScript

Añade una lista de rutas permitidas. Agrupa /pedidos/42 y /pedidos/57 como /pedidos/:id solo si el último segmento contiene dígitos. /pedidos/nuevo debe seguir siendo otra ruta. Comprueba que el informe nunca incluya consultas.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Objetos y desestructuración, módulos ESM, promesas, await, captura de errores y cancelación con AbortController.

[Volver al índice de las 14 guías](../../README.md)
