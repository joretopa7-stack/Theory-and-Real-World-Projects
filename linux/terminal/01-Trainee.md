# Linux · Trainee · Tu primera terminal

[Índice](README.md) · [Distribuciones](Distribuciones.md) · [Junior](02-Junior.md)

**Meta.** Abrir una terminal, saber dónde estás, leer un archivo, guardar una copia de práctica y explicar qué hizo cada orden. No necesitas permisos de administrador.

## 1. Desde el primer clic

En Ubuntu o Fedora abre el menú de aplicaciones y busca Terminal o Consola. En KDE puede llamarse Konsole. En Windows con WSL abre el perfil de tu distribución. Si el indicador muestra PS y una ruta de Windows, sigue [Windows Trainee](../../windows/terminal/01-Trainee.md) hasta poder distinguir los perfiles.

La terminal presenta texto y recibe el teclado. Dentro trabaja un intérprete como Bash, Zsh o ash. Cuando aparece algo parecido a `ana@equipo:~$`, ana es el usuario, equipo identifica la máquina, ~ suele representar tu carpeta personal y $ marca el final del indicador. La apariencia se puede personalizar. Escribe solo la orden que aparece en el bloque y pulsa Enter.

```sh
# Imprime tu nombre de usuario efectivo.
whoami
# Muestra la ruta completa donde se interpretan los nombres relativos.
pwd
# Muestra el nombre con el que se inició este intérprete o script.
printf '%s\n' "$0"
# Presenta la identidad de la distribución.
cat /etc/os-release
```

La primera palabra suele ser la orden. Lo que sigue se divide en **argumentos**. En `cat /etc/os-release`, cat lee el archivo y escribe su contenido en la pantalla. La barra inicial indica una ruta absoluta. El resultado de pwd no cambia el significado de esa ruta. `$0` depende de cómo se lanzó la sesión. La variable SHELL suele indicar el intérprete configurado para la cuenta y puede diferir de la sesión actual.

**Teclas útiles.** Tab intenta completar un nombre, la flecha arriba recupera la orden anterior y Ctrl+C suele interrumpir el proceso que ocupa la terminal. En muchos emuladores Ctrl+Mayús+C copia y Ctrl+Mayús+V pega. Antes de pulsar Enter revisa todas las líneas pegadas.

## 2. Ubícate en el árbol de carpetas

| Ruta | Qué contiene | Qué practicar |
| --- | --- | --- |
| `/` | Punto de partida del árbol | Diferenciarlo de la cuenta administradora root. |
| `/home` | Directorios de muchas cuentas personales | Tu propia carpeta se obtiene con `"$HOME"`. |
| `/etc` | Configuración del sistema | Leer metadatos sin editar archivos. |
| `/var/log` | Archivos de registros de algunas aplicaciones | Puede haber restricciones y registros binarios. |
| `/tmp` | Datos temporales | No es un sitio para archivos que quieras conservar. |
| `/usr/bin` | Muchos programas instalados | Averigua la ubicación real con `command -v sort`. |
| `/proc` | Información de procesos y del núcleo | El contenido puede variar entre lecturas. |

Si todavía no tienes el repositorio, sigue la [descarga explicada](../../Desde-cero.md). Para el resto de la sesión empieza en su raíz, donde ves README.md y laboratorio.

```sh
# Lista entradas, incluidas las ocultas (-a), con detalles (-l).
ls -la
# Recorre dos carpetas desde la ubicación actual.
cd linux/terminal
# Verifica que el final de la ruta sea linux/terminal.
pwd
# Cada .. significa subir un nivel. Dos niveles llevan de vuelta a la raíz.
cd ../..
# Guarda el nombre del archivo en una variable de esta sesión.
datos='laboratorio/eventos-terminal.txt'
# Las comillas dobles conservan el valor como un argumento.
cat "$datos"
```

Un punto representa el directorio actual. Linux suele distinguir mayúsculas, así que Linux y linux pueden nombrar carpetas diferentes. El signo igual va pegado al nombre de la variable. Las comillas simples guardan texto literal. Con `cat '$datos'` el intérprete buscaría un archivo que se llama literalmente $datos.

## 3. Crea una copia sin tocar el original

Continúa en la misma terminal. Si la cerraste, vuelve a la raíz y define datos otra vez.

```sh
# mktemp crea un directorio nuevo con nombre único. -d pide una carpeta.
practica=$(mktemp -d)
# Verifica que se haya creado y que la ruta sea válida antes de seguir.
printf 'Carpeta de trabajo: %s\n' "$practica"
# Copia el archivo. Las comillas conservan el espacio dentro del nombre.
cp "$datos" "$practica/mi copia.txt"
# Cambia el nombre de la copia dentro de la misma carpeta.
mv "$practica/mi copia.txt" "$practica/eventos.txt"
# Lee las primeras dos líneas. -n indica la cantidad.
head -n 2 "$practica/eventos.txt"
# Lee la última línea para inspeccionar una entrada atípica.
tail -n 1 "$practica/eventos.txt"
```

`$(...)` ejecuta una orden y utiliza su salida como valor. Si mktemp falla o imprime una ruta vacía, detente y revisa el error. head muestra api 200 80 y web 404 30. tail muestra api 200 desconocido. Las tres columnas representan servicio, estado HTTP y duración en milisegundos. Desconocido es un dato de práctica deliberadamente inválido.

## 4. Conecta órdenes pequeñas

```sh
# Cuenta saltos de línea. Aquí cada fila termina en uno.
wc -l < "$datos"
# Conserva las líneas que empiezan por api y un espacio.
grep '^api ' "$datos"
# Extrae la primera columna, ordena y cuenta repeticiones consecutivas.
cut -d ' ' -f 1 "$datos" | sort | uniq -c
```

El signo < hace que el intérprete abra el archivo como entrada de wc. En grep, ^ exige que la coincidencia empiece al principio de la línea. En cut, -d elige el separador y -f 1 la primera columna. La barra vertical conecta la salida de un proceso con la entrada del siguiente. sort aproxima líneas iguales porque las ordena. uniq -c agrupa repeticiones contiguas y escribe su cantidad. En este archivo hay cuatro filas api y dos web. Si aparecen separadores mezclados, cut con un único espacio deja de ser suficiente.

```sh
# > crea el archivo de salida o reemplaza su contenido si ya existe.
grep '^web ' "$datos" > "$practica/web.txt"
# >> conserva lo anterior y añade una nueva línea ficticia.
printf '%s\n' 'web 200 100' >> "$practica/web.txt"
# Comprueba que solo la copia tiene tres líneas.
wc -l < "$practica/web.txt"
```

Usa > solo sobre una ruta de práctica. Redirigir la salida al mismo archivo que estás leyendo puede vaciarlo antes de que empiece la lectura.

## 5. Elige una misión

- **QA.** Predice el resultado de contar las filas de web antes y después de añadir la tercera. Guarda la orden, el resultado esperado y el observado.
- **Backend.** Documenta las tres columnas y decide si una duración desconocida debe contar como cero. Explica cómo afectaría al promedio.
- **Ciberseguridad defensiva.** Usa `ls -ld "$practica"`. La d de la opción pide mostrar el directorio mismo. Comprueba si otros usuarios pueden entrar antes de guardar datos. Mantén el ejercicio libre de credenciales.
- **Redes.** Explica por qué la respuesta 503 es evidencia de que hubo una respuesta HTTP. El archivo no contiene tiempos de DNS ni direcciones de origen.

**Para avanzar.** Repite la práctica desde una nueva terminal sin copiar el bloque completo. Describe qué se perdería al quitar las comillas, el ordenamiento o el segundo signo >. [Continuar con Junior](02-Junior.md).
