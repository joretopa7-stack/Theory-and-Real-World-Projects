<img src="../../recursos/JavaScript.svg" width="78" alt="JavaScript">

# JavaScript · Trainee

[Índice de JavaScript](Guia_Completa_JavaScript.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Empieza aquí

JavaScript permite transformar datos en el navegador o en un servidor. Aquí Node.js ejecuta un archivo .mjs sin página web. Los elementos de un arreglo pueden tener tipos diferentes, por lo que conviene conocer la forma de los datos.

Si es tu primera vez, aprende [cómo abrir el editor, guardar un archivo y usar una terminal](../../Desde-cero.md). No necesitas conocer las otras tecnologías del repositorio. En esta sesión usa datos inventados y trabaja en una copia.

## 1. Prepara una sola herramienta

[Instalación y distribución oficial](https://nodejs.org/en/download)

Instala la versión LTS de Node.js para tu sistema. Abre una terminal nueva y comprueba `node --version` y `npm --version`. Node ejecuta el programa y npm administra paquetes adicionales. Esta práctica usa las bibliotecas de Node. El sufijo .mjs selecciona módulos y permite usar import sin configuración adicional.

## 2. Escribe tu primer programa

Abre la carpeta **Stack-Tecnologico/JavaScript/** en el editor. Encontrarás [inicio.mjs](inicio.mjs) con el ejemplo resuelto. Para aprender a escribirlo, abre otra pestaña en blanco y reproduce cada línea sin copiar los números. Conserva el original para comparar.

```js
const tiempos = [80, 120];
let lentos = 0;
for (const ms of tiempos) {
  if (ms > 100) lentos += 1;
}
console.log(lentos);
```

## 3. Lee los símbolos y sigue los datos

**Línea 1** · `const tiempos = [80, 120];`

const crea una referencia que no se reasigna. Los corchetes contienen dos números y la coma separa posiciones. El punto y coma termina la instrucción.

**Línea 2** · `let lentos = 0;`

let permite volver a guardar un valor en el mismo nombre. Partimos de cero coincidencias.

**Línea 3** · `for (const ms of tiempos) {`

for y of recorren los valores. Los paréntesis delimitan la regla de recorrido. La llave abre el conjunto de instrucciones que se repite.

**Línea 4** · `if (ms > 100) lentos += 1;`

if evalúa lo que está entre paréntesis. 80 supera 100 es falso y 120 supera 100 es verdadero. El operador += suma uno y conserva el resultado.

**Línea 5** · `}`

La llave final cierra el cuerpo del recorrido. El contador está declarado fuera y sigue disponible.

**Línea 6** · `console.log(lentos);`

console identifica el objeto de consola. El punto accede a su método log y los paréntesis le pasan el contador.

## 4. Ejecútalo y comprueba tu predicción

Abre Bash en la raíz del repositorio. La primera orden cambia a la carpeta de esta tecnología. La segunda ejecuta el archivo de referencia.

```bash
cd "Stack-Tecnologico/JavaScript"
node inicio.mjs
```

Node interpreta el módulo y escribe en la terminal lo que recibe console.log.

**Resultado esperado**

```text
1
```

**Tu turno.** Cambia 120 por 100 y espera 0. Vuelve a obtener 1 incluyendo la igualdad con >=. Para practicar sin cambiar el original, guarda una copia en otra carpeta con el mismo nombre. Abre una terminal en esa carpeta y repite la segunda orden.

## 5. Fundamentos para seguir practicando

Los fragmentos de esta sección se leen en el contexto del programa anterior o en una copia de práctica. Cuando un ejemplo utiliza un nombre nuevo, comprueba que lo hayas declarado antes de ejecutarlo.

### Valores y tipos

`typeof 80` devuelve "number" y `typeof "80"` devuelve "string". true y false son booleanos. Una propiedad inexistente suele dar undefined y null expresa ausencia explícita.

### Cómo tomar una decisión

`if (ms === 100) { console.log("límite"); }` comprueba igualdad sin convertir tipos. Las llaves delimitan el cuerpo y la condición va entre paréntesis.

### Cómo trabajar con varios datos

`tiempos[0]` lee el primer dato y `tiempos.length` cuenta posiciones. Un objeto como `{ms: 80}` permite acceder a la propiedad con un punto.

### Cómo reutilizar una operación

`function doble(n) { return n * 2; }` crea una función. `const doble = n => n * 2;` es otra manera de definirla. Elige una sola de las dos declaraciones.

### Prueba de comprensión

Prueba `Number.isFinite("80")` y `Number.isFinite(80)`. La primera llamada devuelve false. En una operación asíncrona aprende a esperar una promesa con await y gestionar su rechazo.

## 6. Del primer programa al trabajo real

El próximo ejercicio trata sobre **rutas de una aplicación**. Antes de programar analiza estos datos de práctica, /pedidos, /pedidos?id=2 y /salud. Elige uno de los cuatro perfiles. En este nivel basta con hacer las comprobaciones sobre papel.

### QA y automatización

Escribe una tabla con entrada, resultado esperado y observado. Empieza por el programa de arriba y después describe un caso límite para rutas de una aplicación. Explica qué requisito determina tu respuesta.

[Taller paso a paso](../../Herramientas.md#qa)

### Desarrollo backend

Dibuja tres columnas. Anota los datos que llegan, la regla que aplicarías y el resultado que entregarías. Usa como entrada /pedidos, /pedidos?id=2 y /salud. Distingue un resultado válido de una entrada que deberías rechazar.

[Taller paso a paso](../../Herramientas.md#backend)

### Ciberseguridad defensiva

Marca qué datos de rutas de una aplicación podrían proceder de una persona o de un archivo externo. Pregúntate qué conservarías en un registro de diagnóstico. Ten presente esta precaución. Eliminar consultas no oculta un identificador incrustado en la ruta.

[Taller paso a paso](../../Herramientas.md#seguridad)

### Redes y diagnóstico

Distingue un dato ya guardado de una comunicación en vivo. En el ejercicio de rutas de una aplicación identifica qué se puede demostrar con la muestra y qué requeriría observar una conexión real.

[Taller paso a paso](../../Herramientas.md#redes)

## 7. Seguridad y criterio para avanzar

La comparación puede convertir automáticamente el texto "120" a número. Añade una comprobación Number.isFinite(ms) antes de comparar entradas externas.

- [ ] Puedo explicar el resultado `1` sin ejecutar el programa.
- [ ] Cambié una entrada, predije el efecto y comprobé el resultado.
- [ ] Puedo explicar por qué importa esta precaución. Eliminar consultas no oculta un identificador incrustado en la ruta.
- [ ] Resolví el reto de transición. Encierra el conteo en una función function contar(tiempos) y usa return lentos para reutilizar el resultado.

[Siguiente nivel · Junior](02-Junior.md)
