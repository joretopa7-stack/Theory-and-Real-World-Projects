<img src="../../recursos/PowerShell.svg" width="78" alt="PowerShell">

# PowerShell · Trainee

[Índice de PowerShell](Guia_Completa_PowerShell.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Empieza aquí

PowerShell ejecuta órdenes y permite pasar objetos con propiedades entre ellas. Antes de usar una tubería, aprende a guardar una colección y a recorrer los elementos por su nombre.

Si es tu primera vez, aprende [cómo abrir el editor, guardar un archivo y usar una terminal](../../Desde-cero.md). No necesitas conocer las otras tecnologías del repositorio. En esta sesión usa datos inventados y trabaja en una copia.

## 1. Prepara una sola herramienta

[Instalación y distribución oficial](https://learn.microsoft.com/es-es/powershell/scripting/install/installing-powershell)

Instala PowerShell 7 siguiendo las instrucciones de Microsoft. En Bash comprueba `pwsh --version`. Usa `pwsh -NoProfile` para entrar en una sesión limpia. El indicador PS avisa que ya puedes escribir Get-Help y otras órdenes de PowerShell. Escribe `exit` antes de volver a las órdenes de Bash.

## 2. Escribe tu primer programa

Abre la carpeta **Stack-Tecnologico/PowerShell/** en el editor. Encontrarás [inicio.ps1](inicio.ps1) con el ejemplo resuelto. Para aprender a escribirlo, abre otra pestaña en blanco y reproduce cada línea sin copiar los números. Conserva el original para comparar.

```powershell
$tiempos = @(80, 120)
$suma = 0
foreach ($ms in $tiempos) {
    $suma += $ms
}
Write-Output $suma
```

## 3. Lee los símbolos y sigue los datos

**Línea 1** · `$tiempos = @(80, 120)`

Los nombres de variable comienzan con dólar. El signo arroba seguido de paréntesis genera un arreglo. La coma separa las dos lecturas.

**Línea 2** · `$suma = 0`

La asignación da un valor inicial al acumulador.

**Línea 3** · `foreach ($ms in $tiempos) {`

foreach ejecuta el bloque para cada elemento. En cada vuelta ms recibe un valor. La palabra in precede a la colección.

**Línea 4** · `$suma += $ms`

La suma actual se actualiza con el número recibido. El tipo inicial numérico importa porque sumar texto puede concatenarlo.

**Línea 5** · `}`

Cierra el bloque. Una nueva línea basta para separar las órdenes de este ejemplo.

**Línea 6** · `Write-Output $suma`

Write-Output envía el objeto numérico a la salida. Al no haber otra operación que lo recoja, la consola lo presenta como texto.

## 4. Ejecútalo y comprueba tu predicción

Abre Bash en la raíz del repositorio. La primera orden cambia a la carpeta de esta tecnología. La segunda ejecuta el archivo de referencia.

```bash
cd "Stack-Tecnologico/PowerShell"
pwsh -NoProfile -File inicio.ps1
```

pwsh inicia PowerShell moderno, -NoProfile omite personalizaciones y -File identifica el archivo de entrada. Escribe la orden en Bash.

**Resultado esperado**

```text
200
```

**Tu turno.** Cambia el arreglo a @(80). Debe imprimir 80. Prueba después un arreglo vacío @() y espera cero. Para practicar sin cambiar el original, guarda una copia en otra carpeta con el mismo nombre. Abre una terminal en esa carpeta y repite la segunda orden.

## 5. Fundamentos para seguir practicando

Los fragmentos de esta sección se leen en el contexto del programa anterior o en una copia de práctica. Cuando un ejemplo utiliza un nombre nuevo, comprueba que lo hayas declarado antes de ejecutarlo.

### Valores y tipos

`[int]` representa enteros y `[string]` cadenas. Los booleanos son $true y $false. `$suma.GetType().Name` permite preguntar qué tipo tiene el valor.

### Cómo tomar una decisión

`if ($suma -gt 100) { Write-Output 'alto' }` usa -gt para mayor que. -eq significa igualdad y -ne diferencia.

### Cómo trabajar con varios datos

`$tiempos.Count` devuelve la cantidad y `$tiempos[0]` el primer valor. La tubería puede entregar cada miembro a otra orden que lea propiedades.

### Cómo reutilizar una operación

`function Get-Doble { param([int]$Numero) $Numero * 2 }` declara un parámetro. `Get-Doble -Numero 3` devuelve 6. Las expresiones sin capturar también se envían a la salida.

### Prueba de comprensión

Distingue resultados de mensajes de diagnóstico. Para información opcional usa Write-Verbose en funciones avanzadas. Prueba los tipos de los objetos antes de exportarlos.

## 6. Del primer programa al trabajo real

El próximo ejercicio trata sobre **inventarios de reglas**. Antes de programar analiza estos datos de práctica, web activa y old inactiva. Elige uno de los cuatro perfiles. En este nivel basta con hacer las comprobaciones sobre papel.

### QA y automatización

Escribe una tabla con entrada, resultado esperado y observado. Empieza por el programa de arriba y después describe un caso límite para inventarios de reglas. Explica qué requisito determina tu respuesta.

[Taller paso a paso](../../Herramientas.md#qa)

### Desarrollo backend

Dibuja tres columnas. Anota los datos que llegan, la regla que aplicarías y el resultado que entregarías. Usa como entrada web activa y old inactiva. Distingue un resultado válido de una entrada que deberías rechazar.

[Taller paso a paso](../../Herramientas.md#backend)

### Ciberseguridad defensiva

Marca qué datos de inventarios de reglas podrían proceder de una persona o de un archivo externo. Pregúntate qué conservarías en un registro de diagnóstico. Ten presente esta precaución. La cadena False y el booleano falso representan valores distintos al convertir de forma implícita.

[Taller paso a paso](../../Herramientas.md#seguridad)

### Redes y diagnóstico

Distingue un dato ya guardado de una comunicación en vivo. En el ejercicio de inventarios de reglas identifica qué se puede demostrar con la muestra y qué requeriría observar una conexión real.

[Taller paso a paso](../../Herramientas.md#redes)

## 7. Seguridad y criterio para avanzar

Si importas un archivo CSV, revisa el tipo con Get-Member. Convierte solo formatos válidos y descarta los valores que no puedas interpretar.

- [ ] Puedo explicar el resultado `200` sin ejecutar el programa.
- [ ] Cambié una entrada, predije el efecto y comprobé el resultado.
- [ ] Puedo explicar por qué importa esta precaución. La cadena False y el booleano falso representan valores distintos al convertir de forma implícita.
- [ ] Resolví el reto de transición. Crea objetos con propiedades Nombre y Tiempo. Usa Where-Object para conservar tiempos mayores de cien y Select-Object para elegir las columnas que se ven.

[Siguiente nivel · Junior](02-Junior.md)
