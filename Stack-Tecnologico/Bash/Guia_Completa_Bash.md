<img src="../../recursos/Bash.svg" width="78" alt="Bash">

# Bash · Clasificar la salida de un proceso

[Inicio](../../README.md) · [Código fuente](informe.sh) · [Referencia técnica](https://www.gnu.org/software/bash/manual/) · [Proyectos integradores](../../Proyectos.md)

Una automatización debe distinguir una ejecución correcta, un tiempo agotado y un fallo general. Usamos estados simulados de GNU timeout.

## 1. Prepara la sesión

**Entorno de referencia** — Bash 5. Ejecuta el archivo con Bash. Algunos sistemas usan dash como sh, que interpreta otra gramática.

En una copia del repositorio abre Bash en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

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

## 5. Aplica el ejercicio a tu perfil

### QA y automatización

**Bats** · captura la salida con run y compara status y output por separado. Añade una prueba para una lista vacía.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**GNU coreutils** · envuelve un trabajo local en timeout y registra su estado inmediatamente con $? antes de imprimir nada.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**ShellCheck** · corrige expansiones sin comillas y pasa argumentos en un arreglo. Evita eval al procesar registros.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**curl** · compara su estado de salida con el código HTTP. Un 404 puede dejar estado cero si no se solicita --fail.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con Bash

Acepta los estados como argumentos sustituyendo la lista fija por "$@". Ejecuta bash informe.sh 0 124 1 para obtener un caso de cada clase. Ejecuta sin argumentos y verifica que todos los contadores queden a cero.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Expansión de palabras, arrays, redirecciones, read -r, funciones, códigos de salida y limpieza con trap.

[Volver al índice de las 14 guías](../../README.md)
