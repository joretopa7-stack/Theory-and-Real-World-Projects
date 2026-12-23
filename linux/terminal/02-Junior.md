# Linux · Junior · Permisos, procesos y diagnóstico

[Índice](README.md) · [Distribuciones](Distribuciones.md) · [Intermedio](03-Intermedio.md)

**Objetivo.** Investigar por qué una aplicación local no entrega el resultado esperado. Empieza por lo observable, cambia una cosa por vez y conserva el estado inicial. Las prácticas usan una copia del repositorio y una cuenta normal.

## 1. ¿Puedo leer el archivo?

```sh
# Desde la raíz, inspecciona la identidad y los grupos del proceso actual.
id
# -l presenta permisos, enlaces, propietario, grupo, tamaño y fecha.
ls -l laboratorio/eventos-terminal.txt
# -d muestra los permisos de la carpeta sin listar todo su contenido.
ls -ld laboratorio
# Consulta la máscara usada para archivos y carpetas nuevos.
umask
```

En `-rw-r-----` el primer carácter indica un archivo ordinario. Los tres grupos siguientes corresponden a propietario, grupo y otros. El propietario puede leer y escribir, el grupo leer y los demás carecen de permisos ordinarios. En directorios, r deja listar nombres, x permite atravesar la ruta y w junto con x permite modificar sus entradas, sujeto a controles adicionales. Tener lectura del archivo puede ser insuficiente si falta acceso a una carpeta superior.

```sh
# Crea una carpeta aislada y continúa solo si la creación tuvo éxito.
zona=$(mktemp -d) && cp laboratorio/eventos-terminal.txt "$zona/copia.txt"
# Si la copia anterior existe, fija permisos solo en ella.
chmod 600 "$zona/copia.txt"
ls -l "$zona/copia.txt"
```

El valor 600 significa 4 de lectura más 2 de escritura para el dueño y cero para los otros grupos. El bit de ejecución vale 1. Al invocar `sh archivo`, el intérprete necesita leer el archivo. Para iniciar `./archivo` directamente se necesita permiso de ejecución y una primera línea válida. Si sigue fallando revisa ACL, montaje y políticas de seguridad antes de ampliar permisos.

## 2. Diferencia un programa ausente de un fallo en ejecución

```sh
# Busca cómo resolverá el intérprete cada nombre.
command -v sh
command -v awk
command -v curl
# Verifica la sintaxis del shell sin ejecutar el script.
sh -n linux/terminal/resumen.sh
# Guarda el estado anterior antes de lanzar otra orden.
estado=$?
printf 'Estado de sintaxis = %s\n' "$estado"
```

Si command -v no muestra una ruta, consulta la [tabla de paquetes](Distribuciones.md). Si sh -n termina con cero, la gramática de shell pasó la revisión. El bloque awk es texto para el shell y solo se comprueba al ejecutarlo.

## 3. Ejecuta un informe de calidad

```sh
# La ruta del archivo se pasa como primer argumento.
sh linux/terminal/resumen.sh laboratorio/eventos-terminal.txt
# Consulta inmediatamente el código que dejó el proceso.
printf 'Estado del proceso = %s\n' "$?"
```

Resultado esperado para el [archivo de seis filas](../../laboratorio/eventos-terminal.txt).

```text
validos=5 fallos=2 lentos=2 descartes=1
Estado del proceso = 0
```

| Entrada | Decisión | Razón |
| --- | --- | --- |
| api 200 80 | Válida | Estado de éxito y 80 ms. |
| web 404 30 | Válida | Un 404 es una respuesta HTTP y queda fuera de 5xx. |
| api 503 300 | Fallo y lenta | Cumple las dos condiciones. |
| api 500 250 | Fallo | Exactamente 250 no supera el umbral. |
| web 204 251 | Lenta | La duración supera 250 aunque el estado sea de éxito. |
| api 200 desconocido | Descartada | Convertir el texto a cero ocultaría que falta información. |

### Cómo leer [resumen.sh](resumen.sh)

1. `#!/bin/sh` selecciona un intérprete compatible. `set -u` señala variables sin definir. `$#` cuenta argumentos. `-ne 1` comprueba si la cantidad difiere de uno.
2. `$1` en la parte de shell es la ruta. Las pruebas -f y -r comprueban que corresponde a un archivo ordinario legible. La exclamación niega una comprobación. Las barras dobles expresan «o».
3. `>&2` dirige el mensaje al canal de errores. El estado 2 identifica argumentos o ruta inválidos. El canal habitual queda libre para el informe.
4. `LC_ALL=C` fija las reglas locales solo para awk. Las comillas simples evitan que el shell sustituya los dólares del programa interno. En awk, $1 identifica ahora la primera columna, $2 el estado y $3 la duración.
5. BEGIN inicializa los contadores. sub retira el retorno de carro final de archivos de Windows. NF cuenta campos. El operador !~ pregunta si el texto incumple el patrón. En `^[a-z]+$` se exige una o más letras ASCII minúsculas de principio a fin.
6. El estado debe tener tres dígitos con el primero entre 1 y 5. Se admiten de una a cinco cifras de duración y un máximo de 60000. next omite el resto de la vuelta para filas inválidas.
7. El sufijo ++ incrementa el contador. Los dos if son independientes. Por eso una fila puede ser lenta y fallida a la vez. END imprime el resumen una sola vez. Si no hay filas válidas, el proceso sale con estado 3.

## 4. Distingue proceso, puerto y respuesta

En una terminal desde la raíz ejecuta `python3 -B laboratorio/servicio.py`. En otra, también desde la raíz, realiza estas consultas en un Linux con procps e iproute2.

```sh
# -e incluye procesos visibles y -o limita las columnas para no imprimir argumentos privados.
ps -e -o pid,comm
# -l escucha, -t TCP, -n números sin traducir nombres. Filtra el puerto local del ejercicio.
ss -ltn 'sport = :8765'
# Pide solo el servicio local y limita la espera a tres segundos.
curl --noproxy 127.0.0.1 -i --max-time 3 http://127.0.0.1:8765/salud
```

Un proceso Python visible podría ser otro programa. Un puerto en escucha indica que un proceso espera conexiones, aunque su ruta HTTP podría fallar. Un 200 con el cuerpo correcto valida la operación probada. Pulsa Ctrl+C en la primera terminal y repite las dos últimas órdenes. Si el puerto queda libre, la conexión debería ser rechazada. Si no tienes ss, identifica la implementación instalada antes de elegir una alternativa.

## 5. Práctica por perfil

- **QA.** Crea un archivo vacío con `touch "$zona/vacio.txt"` dentro de la carpeta nueva. Ejecuta el resumen con esa ruta. Debes obtener cuatro ceros y estado 3. Con una ruta inexistente debe salir 2.
- **Backend.** Compara /salud y /otra. Identifica dónde termina la responsabilidad del proceso de escucha y dónde empieza el enrutamiento de la aplicación.
- **Ciberseguridad defensiva.** Compara el propietario y los permisos de la copia con el original. Documenta quién necesita lectura. Evita cambiar recursivamente toda una carpeta para arreglar un único archivo.
- **Redes.** Compara la dirección de escucha 127.0.0.1 con una dirección que representa todas las interfaces. Explica por qué el ejercicio usa solo loopback.

**Entrega.** Una tabla con cinco evidencias, ubicación del programa, permiso de lectura, estado de salida, puerto y respuesta. [Continúa con Intermedio](03-Intermedio.md).
