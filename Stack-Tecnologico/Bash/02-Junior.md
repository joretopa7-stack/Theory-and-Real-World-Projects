<img src="../../recursos/Bash.svg" width="78" alt="Bash">

# Bash · Junior

[Índice de Bash](Guia_Completa_Bash.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Clasificar la salida de un proceso

[Inicio](../../README.md) · [Código fuente](informe.sh) · [Referencia técnica](https://www.gnu.org/software/bash/manual/) · [Proyectos integradores](../../Proyectos.md)

Una automatización debe distinguir una ejecución correcta, un tiempo agotado y un fallo general. Usamos estados simulados de GNU timeout.

## Antes de escribir código

Una automatización ejecuta cuatro trabajos. Cada uno devuelve un número al terminar. El objetivo es contar éxitos, esperas agotadas y otros resultados. Los cuatro números ya están escritos en el archivo para que puedas estudiar el flujo sin instalar servicios.

[Primeros pasos con la terminal](../../Desde-cero.md) · [Leer el programa por líneas](#recorrido) · [Seguridad](#seguridad) · [Prácticas profesionales](#perfiles)

## 1. Prepara la sesión

[Instalación y distribución oficial](https://www.gnu.org/software/bash/)

En Ubuntu puedes instalar los paquetes con `sudo apt install bash shellcheck`. Abre una terminal y usa `bash --version` para confirmar Bash 5. Si tu terminal usa otro intérprete, inicia Bash escribiendo `bash` y pulsa Enter. Con `exit` vuelves al intérprete anterior. Los archivos guardados en Windows deben usar finales de línea LF para evitar caracteres inesperados.

**Entorno de referencia** — Bash 5. Ejecuta el archivo con Bash. Algunos sistemas usan dash como sh, que interpreta otra gramática.

En una copia del repositorio abre una terminal Bash nueva en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

```bash
# cd cambia el directorio de trabajo. Las comillas mantienen la ruta unida.
cd "Stack-Tecnologico/Bash"
# Consulta la versión instalada antes de interpretar errores del código.
bash --version
# Ejecuta el ejemplo de esta carpeta.
bash informe.sh
```

`bash` lee el script en un proceso nuevo. El resultado esperado en la salida estándar es **ok=2 espera=1 otros=1**. Si el intérprete no encuentra el archivo, ejecuta `pwd` para mostrar el directorio actual y `ls` para comprobar el nombre exacto.

## 2. Lee la sintaxis antes de ejecutar

Abre [informe.sh](informe.sh) en otra pestaña. Los números del recorrido corresponden a ese archivo, incluidos comentarios y espacios en blanco. En este ejemplo, `#` introduce comentarios explicativos. Primero intenta predecir la salida. Después sigue cada paso en el orden indicado.

`comando opción argumento` separa palabras mediante espacios. `"$variable"` conserva el valor como una sola palabra. `((...))` evalúa aritmética y `;;` termina una alternativa. La primera línea elige el intérprete al ejecutar el archivo directamente.

```bash
#!/usr/bin/env bash
# -u detecta variables sin definir. pipefail conserva los fallos en tuberías.
set -u -o pipefail
# Sin espacios alrededor de =. Cada variable empieza en cero.
ok=0 espera=0 otros=0
# Cada palabra tras in se asigna a estado en una vuelta.
for estado in 0 124 2 0; do
  # case selecciona el primer patrón que coincide con el texto.
  case "$estado" in
    0)   ((ok += 1)) ;;      # El comando terminó correctamente.
    124) ((espera += 1)) ;;  # GNU timeout suele usar 124 al vencer.
    *)   ((otros += 1)) ;;   # * recoge cualquier otro texto.
  esac
done
# El formato es constante. Cada %d consume un entero en orden.
printf 'ok=%d espera=%d otros=%d\n' "$ok" "$espera" "$otros"
```

<a id="recorrido"></a>
### Qué ocurre desde el inicio hasta la salida

**Paso 1 · [Línea 1](informe.sh#L1)**

La primera línea se llama shebang. Cuando el sistema ejecuta directamente un archivo con permiso de ejecución, busca /usr/bin/env y este localiza bash en la ruta de programas. Al escribir `bash informe.sh` tú mismo ya elegiste el intérprete.

**Paso 2 · [Línea 3](informe.sh#L3)**

`set` cambia opciones del proceso que ejecuta el script. `-u` detecta referencias a variables no definidas. `-o pipefail` conserva un estado de fallo si una orden de una tubería falla aunque la última tenga éxito. Aquí no hay tuberías todavía. Ninguna de las dos opciones detiene por sí sola todos los comandos que devuelvan error.

**Paso 3 · [Línea 5](informe.sh#L5)**

Hay tres asignaciones separadas por espacios. En cada una el nombre toca al signo igual y al cero. Con `ok = 0` Bash buscaría un programa llamado ok. El cero inicial permite sumar incluso si la categoría nunca aparece.

**Paso 4 · [Línea 7](informe.sh#L7)**

`for` introduce una repetición, estado es el nombre asignado en cada vuelta e in presenta las cuatro palabras. El punto y coma termina la lista antes de do. El primer valor que recibe estado es el texto 0.

**Paso 5 · [Línea 9](informe.sh#L9)**

El dólar pide el contenido de la variable. Las comillas dobles conservan la expansión como una unidad. case compara ese valor con patrones en orden y ejecuta el primer brazo coincidente.

**Paso 6 · [Líneas 10-12](informe.sh#L10-L12)**

El paréntesis tras 0 cierra un patrón. Los dobles paréntesis activan aritmética. `ok += 1` lee, suma y vuelve a guardar. El doble punto y coma termina ese brazo. El asterisco admite cualquier valor restante y por eso ocupa el último lugar. Colocarlo primero impediría distinguir las categorías.

**Paso 7 · [Líneas 13-14](informe.sh#L13-L14)**

esac cierra case y done devuelve el control al bucle. Tras las cuatro vueltas los contadores son 2, 1 y 1. Ningún contador se reinicia dentro del bucle.

**Paso 8 · [Línea 16](informe.sh#L16)**

Las comillas simples protegen el formato. printf interpreta cada %d como un número decimal y el escape de nueva línea mueve el cursor a la línea siguiente. Los tres valores se sustituyen en el orden en que aparecen. Intercambiar dos argumentos imprimiría un encabezado equivocado sin error de sintaxis.

### Cinco expresiones para practicar

Lee cada fragmento en su contexto. Algunas filas usan variables declaradas en las anteriores. Son piezas de sintaxis para integrar en el ejemplo.

| Sintaxis | Qué hace y cuándo usarla |
| --- | --- |
| `estado=124` | La asignación no admite espacios alrededor del igual. |
| `printf '%s\n' "$estado"` | %s imprime texto y la secuencia de escape termina la línea. |
| `estados=(0 124 2)` | Los paréntesis construyen un arreglo indexado desde cero. |
| `printf '%s\n' "${estados[1]}"` | Selecciona el segundo elemento, 124. Las comillas conservan espacios. |
| `[[ "$estado" == 124 ]]` | Compara texto exacto y deja estado de proceso 0 si coincide. Para enteros usa (( estado == 124 )) tras validar la entrada. |

### Sigue los valores a mano

0 → ok=1. 124 → espera=1. 2 → otros=1. El último cero incrementa ok hasta 2.

### Decisión de diseño

La salida estándar lleva el informe y la salida de error lleva diagnósticos. Un comando puede producir texto y fallar. Guarda el estado justo al terminar y usa printf con formato fijo para que un texto externo nunca se interprete como formato.

## 3. Comprueba los límites

Sustituye la lista por `124 124` → 0, 2, 0. Prueba `0 1` → 1, 0, 1. Un 124 también puede proceder del propio programa. Documenta esa ambigüedad.

En el archivo original ubica `0 124 2 0`. Para cada fila comienza desde el original y cambia únicamente ese fragmento. El símbolo ↵ representa un salto de línea.

| Prueba | Sustitución | Salida esperada |
| --- | --- | --- |
| Control | `0 124 2 0` | `ok=2 espera=1 otros=1` |
| A | `124 124` | `ok=0 espera=2 otros=0` |
| B | `0 1` | `ok=1 espera=0 otros=1` |

El [verificador](../../verificar.py) automatiza las tres ejecuciones a partir de [casos.json](../../casos.json). Usa Python 3.10+ como herramienta auxiliar. Ejecuta desde la carpeta de esta guía.

```bash
# ../.. sube dos niveles. El argumento final selecciona la clave del archivo de casos.
python3 ../../verificar.py Bash
```

Espera tres líneas que comienzan por `OK`. Si editaste la entrada de forma manual, restaura el fragmento de control antes de ejecutar las pruebas. Un error de coincidencia indica que cambió el texto que el verificador busca.

<a id="seguridad"></a>
### Seguridad · Argumentos inesperados y expansión

**Qué podría salir mal.** Un nombre de archivo puede incluir espacios o empezar por un guion. Sin comillas, muchas expansiones se dividen en palabras o se expanden como patrones. Separar programa y datos evita que una ruta se convierta en varios argumentos.

**Cómo comprobarlo en una copia.** Ejecuta `nombre='informe de hoy'` y después `printf '<%s>\n' "$nombre"`. Debe aparecer una sola línea entre signos angulares. Usa un formato fijo aunque el texto incluya %. Para comandos que lo admitan coloca -- antes de rutas externas para indicar el fin de las opciones.

**Qué queda por proteger.** No uses eval para reconstruir una orden recibida. En un trabajo con privilegios limitados fija los ejecutables esperados y evita registrar secretos con trazas de shell. Verifica por separado el estado del proceso y lo que escribió.

## 4. Practica con las herramientas

### Primera comprobación

```bash
bash -n informe.sh
```

-n lee y comprueba la estructura sin ejecutar comandos. Quita temporalmente esac para ver qué error detecta.

### Siguiente paso

```bash
shellcheck -s bash informe.sh
```

Tras instalar ShellCheck, -s fija el dialecto. Lee el identificador de cada aviso y verifica si cambia la expansión de argumentos antes de corregirlo.

<a id="perfiles"></a>
## 5. Aplica el ejercicio a tu perfil

Elige un perfil. Empieza por su taller común con herramientas básicas y pasa después a la práctica específica. Los ejemplos de integración presuponen el proyecto o paquete que se menciona. Las pruebas de la sección 3 son independientes de estas ampliaciones.

### QA y automatización

**Bats** · captura la salida con run y compara status y output por separado. Añade una prueba para una lista vacía.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#qa)

**Práctica con Bats.** Con bats-core instalado crea informe.bats junto al script. En una prueba `@test "resumen" {` añade en líneas separadas `run bash informe.sh`, `[ "$status" -eq 0 ]` y `[ "$output" = "ok=2 espera=1 otros=1" ]`. Cierra con } y ejecuta `bats informe.bats`. Una aserción comprueba el proceso y otra el contenido.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**GNU coreutils** · envuelve un trabajo local en timeout y registra su estado inmediatamente con $? antes de imprimir nada.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#backend)

**Práctica con GNU timeout.** En la terminal ejecuta `timeout 1s sleep 2` y en la línea siguiente `printf '%d\n' "$?"`. sleep pide dos segundos y timeout solo concede uno. Espera 124 en GNU coreutils. Repite con sleep 0 y espera cero. Así puedes decidir qué trabajo merece un reintento.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**ShellCheck** · corrige expansiones sin comillas y pasa argumentos en un arreglo. Evita eval al procesar registros.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#seguridad)

**Práctica con ShellCheck.** Ejecuta `shellcheck -s bash informe.sh`. En una copia añade una línea con una variable que contenga espacios y pásala sin comillas a printf como argumento. Busca el aviso SC2086, restaura las comillas y repite. Las reglas estáticas no prueban que el cálculo sea correcto.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**curl** · compara su estado de salida con el código HTTP. Un 404 puede dejar estado cero si no se solicita --fail.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#redes)

**Práctica con curl.** Con el servicio local activo ejecuta `curl --noproxy 127.0.0.1 -sS -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8765/otra` y consulta $? inmediatamente. Espera 404 y estado de proceso cero. Con --fail cambia la política de curl ante errores HTTP.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con Bash

Acepta los estados como argumentos sustituyendo la lista fija por "$@". Ejecuta bash informe.sh 0 124 1 para obtener un caso de cada clase. Ejecuta sin argumentos y verifica que todos los contadores queden a cero.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Expansión de palabras, arrays, redirecciones, read -r, funciones, códigos de salida y limpieza con trap.

[Volver al índice de las 14 guías](../../README.md)

## Antes de pasar a Intermedio

- [ ] Expliqué cada paso y reproduje los tres casos sin cambiar el archivo de referencia.
- [ ] Completé la práctica de mi perfil y guardé el resultado junto con la versión de la herramienta.
- [ ] Puedo justificar la siguiente decisión. Un mismo número puede tener significados distintos según el programa.

[Continuar con Supervisor de tareas locales](03-Intermedio.md)
