# Tu primera sesión de programación

[Inicio](README.md) · [Primera guía](Stack-Tecnologico/Python/01-Trainee.md) · [Taller de herramientas](Herramientas.md)

Al terminar podrás abrir una carpeta, leer un archivo de código, ejecutarlo, cambiar un dato, entender una prueba fallida y corregirla. Para hoy solo necesitas Python, una copia de esta rama y un editor de texto. El resto de las tecnologías puede esperar.

## 1. Dónde se escribe cada cosa

| Lugar | Para qué sirve | Cómo reconocerlo |
| --- | --- | --- |
| GitHub en el navegador | Leer la copia publicada y descargarla | La dirección empieza por github.com |
| Explorador de archivos | Ver carpetas y archivos en tu equipo | Puedes abrir una carpeta con doble clic |
| Editor, por ejemplo VS Code | Escribir y guardar código como texto | Una pestaña muestra el nombre del archivo y aparecen números de línea |
| Terminal | Escribir una orden y leer la respuesta | Hay una línea de entrada que suele terminar en $ o > |
| Bash | Interpretar las órdenes de la terminal en estas prácticas | Entiende órdenes como pwd y permite redirigir archivos con < |
| Intérprete de Python | Evaluar instrucciones de Python | Si ves >>>, estás dentro de Python. Escribe exit() y pulsa Enter para volver a la terminal |

Un **archivo** guarda contenido con un nombre. En `informe.py`, informe es el nombre base y .py la extensión. La extensión orienta al editor sobre cómo colorear el texto. Para ejecutarlo invocamos a Python. Una **carpeta** agrupa archivos. La **raíz del proyecto** es la carpeta que contiene README.md, verificar.py y Stack-Tecnologico.

## 2. Prepara un entorno

Las órdenes de estas guías se explican para Bash en Ubuntu 24.04. En Windows puedes instalar [Ubuntu con WSL](https://learn.microsoft.com/es-es/windows/wsl/install) y abrir Ubuntu desde Inicio. Si utilizas VS Code con WSL, abre la carpeta dentro de la ventana conectada a Ubuntu. De ese modo el editor y la terminal ven los mismos archivos. En macOS puedes usar Bash y los instaladores oficiales. Las órdenes de instalación con apt son exclusivas de distribuciones compatibles.

En un equipo Ubuntu propio, abre Terminal con Ctrl+Alt+T. Copia **una orden por vez**, sin copiar los delimitadores del bloque. Pulsa Enter y espera a que regrese la línea de entrada. Las líneas que empiezan por # explican lo que sigue.

```bash
# Muestra el directorio en el que estás. Puede ser /home/ana.
pwd
# Pregunta al intérprete instalado qué versión tiene.
python3 --version
# Comprueba que Git esté disponible.
git --version
```

Si aparece Python 3.10 o posterior y una versión de Git, puedes continuar. Si falta algún programa, en Ubuntu con autorización para instalar paquetes usa estas órdenes. Lee la lista de cambios que propone el sistema antes de aceptar.

```bash
# sudo eleva permisos solo para esta orden. apt update renueva el catálogo de paquetes.
sudo apt update
# install solicita Git, Python, soporte de entornos aislados y el cliente HTTP curl.
sudo apt install git python3 python3-venv curl
```

La contraseña que pida sudo se escribe en tu terminal local. Es normal que los caracteres no aparezcan. Los ejemplos del repositorio se ejecutan como usuario normal.

### Descarga la rama una sola vez

```bash
# cd sin argumentos vuelve a tu carpeta personal.
cd
# --branch selecciona la rama. --single-branch limita el historial descargado.
git clone --branch Conocimento_de_lenguajes_ --single-branch https://github.com/joretopa7-stack/Theory-and-Real-World-Projects.git
# Cambia el directorio actual a la carpeta que creó Git.
cd Theory-and-Real-World-Projects
# Comprueba la rama activa. Debe decir Conocimento_de_lenguajes_.
git branch --show-current
# Lista las entradas visibles. Busca README.md y verificar.py.
ls
```

Si ya existe la carpeta, abre tu copia y comprueba la rama antes de continuar. Si prefieres descargar el ZIP desde GitHub, selecciona la rama indicada y elige **Code → Download ZIP**. Descomprímelo y abre la carpeta que contiene verificar.py. En un ZIP se omiten las órdenes de Git porque falta el historial.

## 3. Escribe algo que puedas predecir

En el editor usa **Archivo → Abrir carpeta** y selecciona la raíz. Crea un archivo nuevo allí llamado `primer_paso.py`. Verifica que no termine en .txt. Copia estas tres líneas y guarda con Ctrl+S.

```python
tiempo = 251
limite = 250
print(tiempo > limite)
```

1. Python lee primero el valor a la derecha de `=`. El número 251 representa milisegundos, milésimas de segundo. El nombre tiempo permite volver a usarlo.
2. En la siguiente línea guarda 250 con el nombre limite. El programa distingue mayúsculas y minúsculas. Limite sería otro nombre.
3. En la última línea busca los valores de ambos nombres. La expresión `251 > 250` pregunta si el primero es mayor. Produce un **booleano**, uno de dos valores posibles, True o False.
4. Los paréntesis pasan ese resultado a la función print. Una **función** reúne instrucciones que puedes volver a utilizar. El dato que le pasas se llama argumento. print escribe el resultado y termina la línea.

Ahora abre **Terminal → Nueva terminal** en el editor. Comprueba con pwd que estás en la raíz.

```bash
# Primer término, programa que ejecuta. Segundo término, archivo que recibe.
python3 primer_paso.py
```

Debes ver `True`. Cambia 251 por 250, guarda y repite. Verás `False` porque los valores son iguales. Cambia solo `>` por `>=` y verás `True`. Has probado un **límite**. Si el requisito dice «más de 250», la primera comparación es la adecuada. Si dice «250 o más», corresponde la segunda.

### Convierte el ejemplo en una decisión reutilizable

Sustituye el contenido de tu archivo de práctica por este ejemplo y vuelve a ejecutarlo.

```python
# Define una regla que recibe un tiempo. El cuerpo empieza tras los dos puntos.
def clasificar(ms):
    if ms < 0:
        return "inválido"
    if ms > 250:
        return "lento"
    return "normal"

# La lista conserva el orden. Cada vuelta asigna un valor nuevo a lectura.
for lectura in [-1, 0, 250, 251]:
    print(lectura, clasificar(lectura))
```

| Entrada | ¿Es negativa? | ¿Supera 250? | Salida |
| --- | --- | --- | --- |
| -1 | Sí | No se evalúa | -1 inválido |
| 0 | No | No | 0 normal |
| 250 | No | No | 250 normal |
| 251 | No | Sí | 251 lento |

`ms` es el **parámetro**, el nombre local que recibe el argumento de cada llamada. `return` entrega un valor y termina esa llamada. Por eso -1 nunca llega a la segunda pregunta. Las comillas señalan texto literal. La sangría de cuatro espacios agrupa instrucciones. La línea for vuelve al margen izquierdo porque se ejecuta fuera de la función. Cada vuelta del bucle imprime dos valores separados por un espacio.

## 4. Entiende de qué hablan las guías

- **Dato y tipo.** El entero 25 permite calcular. El texto "25" conserva caracteres. En Python, sumar dos enteros 25 da 50 y concatenar dos textos "25" da "2525". Antes de convertir, decide qué formatos aceptar.
- **Sintaxis y comportamiento.** La sintaxis determina qué escritura reconoce el lenguaje. Tanto > como >= son válidos, pero solo uno puede satisfacer el requisito.
- **Proceso y salida.** Al arrancar un programa, el sistema le asigna recursos. Cuando termina puede devolver un número de estado. En Bash un cero suele indicar éxito. El texto que imprime es otra cosa. Un programa que imprime 0 puede haber funcionado perfectamente.
- **Biblioteca, paquete y dependencia.** Una biblioteca ofrece funciones reutilizables. Un paquete es una unidad que puedes instalar o importar según el ecosistema. Una dependencia es algo que tu proyecto necesita. Empieza por la biblioteca incluida en el lenguaje para conocer qué aporta cada instalación adicional.
- **Interpretar y compilar.** Python acepta directamente un archivo .py. Con C primero se traduce el código a instrucciones y se enlaza con bibliotecas para generar un ejecutable. Si falla la compilación, corrige el primer error antes de intentar ejecutar un archivo antiguo.
- **Bit, byte y memoria.** Un bit vale 0 o 1. En los equipos del laboratorio, ocho bits forman un byte. Un byte sin signo representa 0 a 255. Una dirección identifica una ubicación de memoria. Conocer el inicio de un bloque no dice cuántos bytes puedes leer.
- **Cliente, servidor y API.** Un cliente solicita algo. El servidor recibe la solicitud y responde. Una API define peticiones, resultados y errores permitidos. En `http://127.0.0.1:8765/salud`, http identifica las reglas de comunicación, 127.0.0.1 tu equipo, 8765 el puerto del servicio y /salud la ruta.
- **HTTP y JSON.** HTTP lleva un estado, cabeceras con metadatos y a veces un cuerpo. 200 indica éxito, 404 que el recurso no se encontró y 503 que el servicio no está disponible. JSON representa datos con texto, por ejemplo `{"ok": true}`. El estado 200 y el valor true son comprobaciones distintas.
- **Seguridad.** Validar es comprobar forma, tipo y rango. Autenticar es verificar identidad. Autorizar es decidir si esa identidad puede realizar una acción. Una IP válida o un número de puerto aceptable solo prueban formato o rango.
- **QA.** Aseguramiento de la calidad. Empieza antes de programar al precisar el requisito. Una prueba compara el resultado observado con el esperado. Una regresión aparece cuando un cambio rompe un comportamiento que ya funcionaba.

## 5. Practica con el repositorio

```bash
# Desde la raíz, abre la carpeta que guarda el ejercicio de Python.
cd Stack-Tecnologico/Python
# Ejecuta el archivo original. Debe mostrar 40.0%.
python3 informe.py
# Cada .. sube una carpeta. Dos niveles te devuelven a la raíz.
cd ../..
# Ejecuta tres comprobaciones sobre copias temporales.
python3 verificar.py Python
```

Para ver una prueba fallida, copia informe.py en una carpeta de práctica y cambia en la copia el límite 500 por 501 en la línea del conteo. Antes de ejecutarlo anota la predicción. Solo queda el 503 entre cinco respuestas, por lo que el resultado pasa a 20.0%. Explica por qué esa versión incumple el requisito de contar todos los 5xx. El verificador del repositorio sigue leyendo el original.

## 6. Cuando te bloquees

| Síntoma | Primera comprobación | Qué hacer |
| --- | --- | --- |
| command not found | ¿Escribiste la orden en Bash? | Comprueba la instalación y vuelve a abrir la terminal si acabas de instalar el programa. |
| No such file or directory | Ejecuta pwd y ls | Comprueba nombre, mayúsculas, extensión y carpeta. |
| SyntaxError | Lee la línea indicada y la anterior | Busca comillas, dos puntos o paréntesis pendientes. |
| IndentationError | Compara el inicio de cada línea de un bloque | Configura el editor para insertar cuatro espacios en Python. |
| NameError | Busca dónde se asigna el nombre | Corrige la ortografía o mueve la asignación antes del uso. |
| Salida inesperada | Comprueba que guardaste el archivo | Escribe una tabla de valores y encuentra la primera línea donde cambia tu predicción. |

**Siguiente sesión.** Abre el [nivel Trainee de Python](Stack-Tecnologico/Python/01-Trainee.md) y sigue los números de línea con el archivo de inicio al lado. Después pasa al [taller de QA](Herramientas.md#qa).
