<img src="../../recursos/Bash.svg" width="78" alt="Bash">

# Bash · Trainee

[Índice de Bash](Guia_Completa_Bash.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Empieza aquí

Bash es un intérprete de órdenes. Una variable suele contener texto. Para calcular con números se usa un contexto aritmético. Para trabajar con archivos es especialmente importante distinguir un argumento de varios.

Si es tu primera vez, aprende [cómo abrir el editor, guardar un archivo y usar una terminal](../../Desde-cero.md). No necesitas conocer las otras tecnologías del repositorio. En esta sesión usa datos inventados y trabaja en una copia.

## 1. Prepara una sola herramienta

[Instalación y distribución oficial](https://www.gnu.org/software/bash/)

En Ubuntu puedes instalar los paquetes con `sudo apt install bash shellcheck`. Abre una terminal y usa `bash --version` para confirmar Bash 5. Si tu terminal usa otro intérprete, inicia Bash escribiendo `bash` y pulsa Enter. Con `exit` vuelves al intérprete anterior. Los archivos guardados en Windows deben usar finales de línea LF para evitar caracteres inesperados.

## 2. Escribe tu primer programa

Abre la carpeta **Stack-Tecnologico/Bash/** en el editor. Encontrarás [inicio.sh](inicio.sh) con el ejemplo resuelto. Para aprender a escribirlo, abre otra pestaña en blanco y reproduce cada línea sin copiar los números. Conserva el original para comparar.

```bash
servicio='mi api'
intentos=2
siguiente=$((intentos + 1))
printf '%s intento %d\n' "$servicio" "$siguiente"
```

## 3. Lee los símbolos y sigue los datos

**Línea 1** · `servicio='mi api'`

El nombre va pegado al igual. Las comillas simples agrupan el texto con espacio. La variable recibe mi api sin las comillas.

**Línea 2** · `intentos=2`

Guarda el texto 2. La siguiente línea lo interpretará como entero.

**Línea 3** · `siguiente=$((intentos + 1))`

El dólar y los paréntesis dobles hacen una expansión aritmética. Primero se calcula dos más uno y luego se guarda 3 en siguiente. intentos sigue valiendo 2.

**Línea 4** · `printf '%s intento %d\n' "$servicio" "$siguiente"`

printf toma primero un formato. %s recibe un texto y %d un entero decimal. El escape final añade un salto de línea. Las comillas dobles permiten obtener cada valor como un solo argumento.

## 4. Ejecútalo y comprueba tu predicción

Abre Bash en la raíz del repositorio. La primera orden cambia a la carpeta de esta tecnología. La segunda ejecuta el archivo de referencia.

```bash
cd "Stack-Tecnologico/Bash"
bash inicio.sh
```

Bash lee el archivo como una sucesión de órdenes. Esta forma de ejecución no requiere dar permiso de ejecución al archivo.

**Resultado esperado**

```text
mi api intento 3
```

**Tu turno.** Cambia intentos a 0. Espera mi api intento 1. Para practicar sin cambiar el original, guarda una copia en otra carpeta con el mismo nombre. Abre una terminal en esa carpeta y repite la segunda orden.

## 5. Fundamentos para seguir practicando

Los fragmentos de esta sección se leen en el contexto del programa anterior o en una copia de práctica. Cuando un ejemplo utiliza un nombre nuevo, comprueba que lo hayas declarado antes de ejecutarlo.

### Valores y tipos

Las variables suelen contener texto. `"2"` puede ser argumento de un programa o un valor numérico en un contexto aritmético. La cadena vacía y una variable nunca asignada requieren tratamientos diferentes.

### Cómo tomar una decisión

`if [[ "$servicio" == "mi api" ]]; then printf 'sí\n'; fi` comprueba texto y termina con fi. Los espacios alrededor de los corchetes separan palabras de la orden.

### Cómo trabajar con varios datos

`valores=(80 120)` crea un arreglo de Bash. `for ms in "${valores[@]}"; do printf '%s\n' "$ms"; done` conserva cada argumento incluso si contiene espacios.

### Cómo reutilizar una operación

`mostrar() { printf '%s\n' "$1"; }` define una función. `mostrar "mi api"` pasa un argumento. En una función return comunica estado y printf emite datos.

### Prueba de comprensión

`if comando; then` decide según el estado de salida de un programa. Sustituye comando por true o false y completa el bloque con una impresión y fi. En el shell cero significa éxito.

## 6. Del primer programa al trabajo real

El próximo ejercicio trata sobre **resultados de trabajos**. Antes de programar analiza estos datos de práctica, estados 0, 124 y 2. Elige uno de los cuatro perfiles. En este nivel basta con hacer las comprobaciones sobre papel.

### QA y automatización

Escribe una tabla con entrada, resultado esperado y observado. Empieza por el programa de arriba y después describe un caso límite para resultados de trabajos. Explica qué requisito determina tu respuesta.

[Taller paso a paso](../../Herramientas.md#qa)

### Desarrollo backend

Dibuja tres columnas. Anota los datos que llegan, la regla que aplicarías y el resultado que entregarías. Usa como entrada estados 0, 124 y 2. Distingue un resultado válido de una entrada que deberías rechazar.

[Taller paso a paso](../../Herramientas.md#backend)

### Ciberseguridad defensiva

Marca qué datos de resultados de trabajos podrían proceder de una persona o de un archivo externo. Pregúntate qué conservarías en un registro de diagnóstico. Ten presente esta precaución. Un mismo número puede tener significados distintos según el programa.

[Taller paso a paso](../../Herramientas.md#seguridad)

### Redes y diagnóstico

Distingue un dato ya guardado de una comunicación en vivo. En el ejercicio de resultados de trabajos identifica qué se puede demostrar con la muestra y qué requeriría observar una conexión real.

[Taller paso a paso](../../Herramientas.md#redes)

## 7. Seguridad y criterio para avanzar

Usa solo constantes controladas dentro de la aritmética al empezar. Para un valor externo exige primero dígitos decimales y un tamaño razonable.

- [ ] Puedo explicar el resultado `mi api intento 3` sin ejecutar el programa.
- [ ] Cambié una entrada, predije el efecto y comprobé el resultado.
- [ ] Puedo explicar por qué importa esta precaución. Un mismo número puede tener significados distintos según el programa.
- [ ] Resolví el reto de transición. Repite printf para una lista con for. Compara una variable vacía con otra sin definir y examina el estado de la última orden.

[Siguiente nivel · Junior](02-Junior.md)
