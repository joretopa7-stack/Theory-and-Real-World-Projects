<img src="../../recursos/JavaScript.svg" width="78" alt="JavaScript">

# JavaScript · Junior

[Índice de JavaScript](Guia_Completa_JavaScript.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Separar rutas públicas de parámetros privados

[Inicio](../../README.md) · [Código fuente](informe.mjs) · [Referencia técnica](https://nodejs.org/api/) · [Proyectos integradores](../../Proyectos.md)

Dos consultas sobre pedidos comparten ruta. Una URL externa no debe entrar en la estadística del servicio local.

## Antes de escribir código

Quieres saber cuántas veces se consultó cada ruta de una aplicación. Si dos usuarios solicitan pedidos distintos, el contador de la ruta debe subir dos veces. Guardar el identificador de cada usuario produciría una estadística poco útil y revelaría información innecesaria.

[Primeros pasos con la terminal](../../Desde-cero.md) · [Leer el programa por líneas](#recorrido) · [Seguridad](#seguridad) · [Prácticas profesionales](#perfiles)

## 1. Prepara la sesión

[Instalación y distribución oficial](https://nodejs.org/en/download)

Instala la versión LTS de Node.js para tu sistema. Abre una terminal nueva y comprueba `node --version` y `npm --version`. Node ejecuta el programa y npm administra paquetes adicionales. Esta práctica usa las bibliotecas de Node. El sufijo .mjs selecciona módulos y permite usar import sin configuración adicional.

**Entorno de referencia** — Node.js 22 LTS. Node incluye un ejecutor de pruebas y la clase URL. El sufijo .mjs activa módulos ECMAScript.

En una copia del repositorio abre una terminal Bash nueva en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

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

Abre [informe.mjs](informe.mjs) en otra pestaña. Los números del recorrido corresponden a ese archivo, incluidos comentarios y espacios en blanco. En el código, `//` inicia un comentario de una línea. Primero intenta predecir la salida. Después sigue cada paso en el orden indicado.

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

<a id="recorrido"></a>
### Qué ocurre desde el inicio hasta la salida

**Paso 1 · [Línea 2](informe.mjs#L2)**

`const` crea un nombre que no se puede reasignar. El signo igual enlaza el nombre con el arreglo delimitado por corchetes. Cada par de comillas delimita una cadena. Dentro de la primera, el signo ? separa la ruta de la consulta. El punto y coma termina la instrucción.

**Paso 2 · [Línea 4](informe.mjs#L4)**

`new` construye un objeto. Un Map asocia una clave con un valor. Al inicio no contiene claves. La primera vez que veas /pedidos tendrás que dar un valor inicial al contador. Aunque visitas sea const, su contenido admite cambios.

**Paso 3 · [Línea 5](informe.mjs#L5)**

`for ... of` toma los valores en orden. En la primera vuelta texto vale `/pedidos?id=1`. Las llaves incluyen las instrucciones que se repiten. Declarar texto dentro del bucle da a cada vuelta su propia referencia.

**Paso 4 · [Línea 7](informe.mjs#L7)**

El constructor URL recibe dos argumentos. El primero puede ser relativo. El segundo aporta una base que contiene esquema y host. El resultado de la primera vuelta equivale a `http://localhost/pedidos?id=1`. Crear el objeto analiza texto sin solicitar páginas por la red.

**Paso 5 · [Línea 9](informe.mjs#L9)**

El punto consulta la propiedad origin. `!==` significa desigualdad estricta. Si los orígenes difieren, continue salta el resto de la vuelta. Así se descarta el dominio externo. En una URL absoluta el segundo argumento no sustituye el origen original.

**Paso 6 · [Línea 11](informe.mjs#L11)**

`pathname` devuelve /pedidos. La consulta estaría en search y el fragmento en hash. Una ruta como /personas/123 aún contendría el 123. Extraer pathname no garantiza anonimato.

**Paso 7 · [Línea 13](informe.mjs#L13)**

Resuelve de dentro hacia fuera. `get` devuelve undefined si la clave falta. El operador `??` elige cero cuando recibe undefined o null. Después se suma uno y `set` guarda el nuevo par. En la segunda vuelta get devuelve 1 y set escribe 2. Los paréntesis impiden que la suma quede dentro del valor alternativo.

**Paso 8 · [Líneas 14-16](informe.mjs#L14-L16)**

La llave cierra el primer bucle. Iterar un mapa entrega pares. `[ruta, total]` asigna el primer elemento a ruta y el segundo a total. console.log imprime ambos separados por un espacio. El segundo bucle se ejecuta después de terminar todas las entradas.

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

<a id="seguridad"></a>
### Seguridad · Rutas privadas y crecimiento de memoria

**Qué podría salir mal.** Incluso dentro del origen local, una ruta por identificador personal puede crear miles de claves distintas. Define qué nombres de ruta tienen significado operativo y usa un único grupo para el resto.

**Cómo comprobarlo en una copia.** En una copia cambia la línea 11 por `const ruta = url.pathname === "/pedidos" ? "/pedidos" : "/otras";`. La expresión antes de ? elige entre los dos textos. Añade /personas/123 y /personas/456. Debe aparecer /otras 2 sin los números.

**Qué queda por proteger.** Si URL lanza TypeError, gestiona esa entrada con un bloque try/catch y cuenta el rechazo sin imprimir el texto original. Esta comparación de orígenes solo sirve para clasificar registros. No autoriza conexiones salientes.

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

<a id="perfiles"></a>
## 5. Aplica el ejercicio a tu perfil

Elige un perfil. Empieza por su taller común con herramientas básicas y pasa después a la práctica específica. Los ejemplos de integración presuponen el proyecto o paquete que se menciona. Las pruebas de la sección 3 son independientes de estas ampliaciones.

### QA y automatización

**node:test** · exporta una función que devuelva el mapa y usa assert.deepStrictEqual para comparar rutas y totales.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#qa)

**Práctica con node:test.** En informe.test.mjs importa `import test from "node:test";` y `import assert from "node:assert/strict";`. Añade `test("ruta", () => assert.equal(new URL("/a?x=1", "http://localhost").pathname, "/a"));`. Ejecuta `node --test informe.test.mjs` y busca una prueba aprobada. Esta prueba aísla URL. Para cubrir tu aplicación exporta también la función que cuenta.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**Express** · registra el patrón de la ruta al finalizar la respuesta para evitar una clave por cliente.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#backend)

**Práctica con Express.** En un proyecto local registra una ruta GET /pedidos/:id. Dentro del manejador compara req.route.path con req.path usando solo identificadores de prueba. Solicita dos números distintos. Usa el patrón para la métrica y comprueba que hay una sola clave.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**ESLint** · comprueba que los mensajes nunca incluyan la consulta y sustituye identificadores de ruta por marcadores.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#seguridad)

**Práctica con ESLint.** En un proyecto con ESLint configurado habilita la regla no-eval y ejecuta `npx --no-install eslint informe.mjs`. La orden usa la instalación local. Revisa cualquier aviso y después verifica por separado que la salida no incluye parámetros. El analizador no conoce tu política de privacidad.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**DevTools** · compara Path, Query String y Origin en una solicitud local. Cambia el puerto y verifica que cambia el origen.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#redes)

**Práctica con DevTools.** Abre el servicio local en el navegador, entra en Herramientas para desarrolladores → Red y recarga /salud?nota=demo. Selecciona la solicitud y compara la URL completa con los parámetros de consulta. Identifica la parte que conservaría pathname.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con JavaScript

Añade una lista de rutas permitidas. Agrupa /pedidos/42 y /pedidos/57 como /pedidos/:id solo si el último segmento contiene dígitos. /pedidos/nuevo debe seguir siendo otra ruta. Comprueba que el informe nunca incluya consultas.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Objetos y desestructuración, módulos ESM, promesas, await, captura de errores y cancelación con AbortController.

[Volver al índice de las 14 guías](../../README.md)

## Antes de pasar a Intermedio

- [ ] Expliqué cada paso y reproduje los tres casos sin cambiar el archivo de referencia.
- [ ] Completé la práctica de mi perfil y guardé el resultado junto con la versión de la herramienta.
- [ ] Puedo justificar la siguiente decisión. Eliminar consultas no oculta un identificador incrustado en la ruta.

[Continuar con Contador por ruta normalizada](03-Intermedio.md)
