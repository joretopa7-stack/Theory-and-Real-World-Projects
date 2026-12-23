<img src="../../recursos/MongoDB.svg" width="78" alt="MongoDB">

# MongoDB · Trainee

[Índice de MongoDB](Guia_Completa_MongoDB.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Empieza aquí

MongoDB organiza la información en documentos. Un documento se parece a una ficha con campos. Primero usarás la sintaxis de JavaScript que entiende mongosh para leer una ficha. El cálculo ocurre en el cliente. En Junior el servidor procesará muchos documentos.

Si es tu primera vez, aprende [cómo abrir el editor, guardar un archivo y usar una terminal](../../Desde-cero.md). No necesitas conocer las otras tecnologías del repositorio. En esta sesión usa datos inventados y trabaja en una copia.

## 1. Prepara una sola herramienta

[Instalación y distribución oficial](https://www.mongodb.com/docs/manual/installation/)

Instala MongoDB Community y mongosh desde el sitio oficial para tu sistema. mongod es el servidor que procesa las consultas y mongosh el cliente que las envía. Con la instalación oficial de paquetes sobre Linux con systemd consulta `systemctl status mongod`. Si es tu laboratorio local y el servicio está instalado pero detenido, `sudo systemctl start mongod` lo inicia. Comprueba el ping de la sección 4 antes de ejecutar el archivo. No abras el puerto a otras máquinas.

## 2. Escribe tu primer programa

Abre la carpeta **Stack-Tecnologico/MongoDB/** en el editor. Encontrarás [inicio.js](inicio.js) con el ejemplo resuelto. Para aprender a escribirlo, abre otra pestaña en blanco y reproduce cada línea sin copiar los números. Conserva el original para comparar.

```js
const lectura = { servicio: "api", ms: 80 };
const demora = 20;
const total = lectura.ms + demora;
print(total);
```

## 3. Lee los símbolos y sigue los datos

**Línea 1** · `const lectura = { servicio: "api", ms: 80 };`

const enlaza el nombre lectura con un objeto. Las llaves contienen campos. Los dos puntos separan nombre y valor. servicio contiene texto entre comillas y ms un número.

**Línea 2** · `const demora = 20;`

Guarda veinte como entero de ejemplo dentro de un valor numérico de JavaScript.

**Línea 3** · `const total = lectura.ms + demora;`

El punto consulta el campo ms del documento. Primero se recupera 80 y después el signo más añade 20. Se conserva el resultado bajo el nombre total.

**Línea 4** · `print(total);`

La función de mongosh imprime el valor que recibe entre paréntesis. El punto y coma termina la instrucción.

## 4. Ejecútalo y comprueba tu predicción

Abre Bash en la raíz del repositorio. La primera orden cambia a la carpeta de esta tecnología. La segunda ejecuta el archivo de referencia.

```bash
cd "Stack-Tecnologico/MongoDB"
mongosh "mongodb://127.0.0.1:27017/laboratorio" --quiet --file inicio.js
```

mongosh es el cliente. La dirección indica el servidor local, su puerto y el nombre de la base. --quiet reduce el texto de inicio y --file especifica el archivo. El cliente se conecta pero este primer ejercicio no guarda documentos.

**Resultado esperado**

```text
100
```

**Tu turno.** Sustituye 80 por el texto "80" con comillas. El signo más ahora concatena y produce 8020. Restablece el tipo numérico. Para practicar sin cambiar el original, guarda una copia en otra carpeta con el mismo nombre. Abre una terminal en esa carpeta y repite la segunda orden.

## 5. Fundamentos para seguir practicando

Los fragmentos de esta sección se leen en el contexto del programa anterior o en una copia de práctica. Cuando un ejemplo utiliza un nombre nuevo, comprueba que lo hayas declarado antes de ejecutarlo.

### Valores y tipos

Texto, números, booleanos, arreglos y documentos anidados conservan tipos. `{ms: 0}`, `{ms: null}` y `{}` expresan tres situaciones distintas.

### Cómo tomar una decisión

`if (lectura.ms > 50) { print("alto"); }` se evalúa en mongosh. Un filtro como `{ms: {$gt: 50}}` describe una condición para el servidor.

### Cómo trabajar con varios datos

`const lote = [lectura, lectura];` crea una lista local. `for (const item of lote) { print(item.ms); }` muestra dos veces la lectura. Una colección persistente vive en el servidor.

### Cómo reutilizar una operación

`function doble(n) { return n * 2; }` define una función local en el shell. Las operaciones de agregación del servidor se expresan como etapas separadas.

### Prueba de comprensión

Prueba `typeof lectura.ms` para obtener el tipo en JavaScript. En el servidor BSON permite tipos adicionales. Antes de calcular, acuerda cuáles se aceptan.

## 6. Del primer programa al trabajo real

El próximo ejercicio trata sobre **documentos de incidencias**. Antes de programar analiza estos datos de práctica, un caso abierto y otro cerrado. Elige uno de los cuatro perfiles. En este nivel basta con hacer las comprobaciones sobre papel.

### QA y automatización

Escribe una tabla con entrada, resultado esperado y observado. Empieza por el programa de arriba y después describe un caso límite para documentos de incidencias. Explica qué requisito determina tu respuesta.

[Taller paso a paso](../../Herramientas.md#qa)

### Desarrollo backend

Dibuja tres columnas. Anota los datos que llegan, la regla que aplicarías y el resultado que entregarías. Usa como entrada un caso abierto y otro cerrado. Distingue un resultado válido de una entrada que deberías rechazar.

[Taller paso a paso](../../Herramientas.md#backend)

### Ciberseguridad defensiva

Marca qué datos de documentos de incidencias podrían proceder de una persona o de un archivo externo. Pregúntate qué conservarías en un registro de diagnóstico. Ten presente esta precaución. Texto y booleanos requieren validación distinta.

[Taller paso a paso](../../Herramientas.md#seguridad)

### Redes y diagnóstico

Distingue un dato ya guardado de una comunicación en vivo. En el ejercicio de documentos de incidencias identifica qué se puede demostrar con la muestra y qué requeriría observar una conexión real.

[Taller paso a paso](../../Herramientas.md#redes)

## 7. Seguridad y criterio para avanzar

Comprueba que los campos que usarás sean del tipo acordado. Una cadena de dígitos y un número tienen comportamientos distintos al comparar y agrupar.

- [ ] Puedo explicar el resultado `100` sin ejecutar el programa.
- [ ] Cambié una entrada, predije el efecto y comprobé el resultado.
- [ ] Puedo explicar por qué importa esta precaución. Texto y booleanos requieren validación distinta.
- [ ] Resolví el reto de transición. Crea un arreglo de documentos. Inspecciona cada uno con printjson y decide qué campos usarás para agrupar en el servidor.

[Siguiente nivel · Junior](02-Junior.md)
