<img src="../../recursos/PowerShell.svg" width="78" alt="PowerShell">

# PowerShell · Junior

[Índice de PowerShell](Guia_Completa_PowerShell.md) · [Trainee](01-Trainee.md) · [Junior](02-Junior.md) · [Intermedio](03-Intermedio.md) · [Senior](04-Senior.md)

## Auditar reglas de un inventario

[Inicio](../../README.md) · [Código fuente](informe.ps1) · [Referencia técnica](https://learn.microsoft.com/es-es/powershell/) · [Proyectos integradores](../../Proyectos.md)

Revisamos una copia simulada de reglas entrantes. Solo interesan las activas con origen universal. El resultado pide revisión humana.

## Antes de escribir código

Un equipo entrega una lista de reglas de red para revisión. Cada fila tiene nombre, puerto, estado y origen. Queremos ver solo las reglas activas que permiten cualquier origen. Trabajarás sobre objetos inventados en memoria. No se modifica el firewall del equipo.

[Primeros pasos con la terminal](../../Desde-cero.md) · [Leer el programa por líneas](#recorrido) · [Seguridad](#seguridad) · [Prácticas profesionales](#perfiles)

## 1. Prepara la sesión

[Instalación y distribución oficial](https://learn.microsoft.com/es-es/powershell/scripting/install/installing-powershell)

Instala PowerShell 7 siguiendo las instrucciones de Microsoft. En Bash comprueba `pwsh --version`. Usa `pwsh -NoProfile` para entrar en una sesión limpia. El indicador PS avisa que ya puedes escribir Get-Help y otras órdenes de PowerShell. Escribe `exit` antes de volver a las órdenes de Bash.

**Entorno de referencia** — PowerShell 7.4+. Usa pwsh para PowerShell moderno. Ejecuta el comando principal desde Bash y los comandos con Verbo-Sustantivo dentro de PowerShell.

En una copia del repositorio abre una terminal Bash nueva en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

```bash
# cd cambia el directorio de trabajo. Las comillas mantienen la ruta unida.
cd "Stack-Tecnologico/PowerShell"
# Consulta la versión instalada antes de interpretar errores del código.
pwsh --version
# Ejecuta el ejemplo de esta carpeta.
pwsh -NoProfile -File informe.ps1
```

El resultado esperado en la salida estándar es **web 443**. Si el intérprete no encuentra el archivo, ejecuta `pwd` para mostrar el directorio actual y `ls` para comprobar el nombre exacto.

## 2. Lee la sintaxis antes de ejecutar

Abre [informe.ps1](informe.ps1) en otra pestaña. Los números del recorrido corresponden a ese archivo, incluidos comentarios y espacios en blanco. En este ejemplo, `#` introduce comentarios explicativos. Primero intenta predecir la salida. Después sigue cada paso en el orden indicado.

`Verbo-Sustantivo -Parámetro valor` es el patrón habitual. -NoProfile omite personalizaciones del usuario y -File señala el script. `@{}` declara pares clave-valor y el molde pscustomobject los convierte en propiedades. -eq compara texto sin distinguir mayúsculas por defecto.

```powershell
# Ante errores no terminantes compatibles, detén el script.
$ErrorActionPreference = 'Stop'
# @() conserva la colección aunque luego quede una sola fila.
$reglas = @(
    [pscustomobject]@{Nombre='web'; Puerto=443; Activa=$true; Origen='Any'}
    [pscustomobject]@{Nombre='api'; Puerto=8080; Activa=$true; Origen='Local'}
    [pscustomobject]@{Nombre='old'; Puerto=80; Activa=$false; Origen='Any'}
)
# La tubería pasa objetos completos. $_ representa la regla actual.
$reglas | Where-Object {
    $_.Activa -and $_.Origen -eq 'Any' # Exige ambas condiciones.
} | ForEach-Object {
    # -f coloca las propiedades en los marcadores numerados desde cero.
    '{0} {1}' -f $_.Nombre, $_.Puerto
}
```

<a id="recorrido"></a>
### Qué ocurre desde el inicio hasta la salida

**Paso 1 · [Línea 2](informe.ps1#L2)**

El signo dólar introduce una variable. ErrorActionPreference es una preferencia de PowerShell. El texto Stop hace que muchos errores que permitirían continuar detengan el script. Para programas externos también hay que revisar su código de salida mediante $LASTEXITCODE.

**Paso 2 · [Línea 4](informe.ps1#L4)**

El signo arroba seguido por paréntesis reúne los resultados en un arreglo. Esto mantiene una colección aunque se reciba un único objeto. El igual asigna ese arreglo a reglas cuando termina de evaluarse.

**Paso 3 · [Líneas 5-8](informe.ps1#L5-L8)**

Cada par de llaves precedido de arroba asocia nombres con valores. Los puntos y coma separan las propiedades. La conversión pscustomobject permite acceder a ellas con un punto. El nombre es texto, el puerto un número y Activa contiene el booleano real $true o $false.

**Paso 4 · [Línea 10](informe.ps1#L10)**

La barra vertical forma una tubería. PowerShell envía objetos al siguiente comando conservando sus propiedades. En Where-Object el verbo Where indica filtrado y las llaves contienen la condición que se aplicará a cada objeto.

**Paso 5 · [Línea 11](informe.ps1#L11)**

El nombre automático $_ representa la regla actual. El punto busca una propiedad. El operador -and exige dos condiciones verdaderas y -eq compara el origen con el texto Any. La regla web cumple las dos. api falla por origen. old ya falla por estado.

**Paso 6 · [Línea 12](informe.ps1#L12)**

La primera llave cierra el filtro. La tubería envía solo los objetos conservados a ForEach-Object. Su bloque se ejecuta una vez por coincidencia. Si no pasan reglas, este bloque no escribe ninguna línea.

**Paso 7 · [Líneas 14-15](informe.ps1#L14-L15)**

Las comillas simples conservan el formato literal. El operador -f sustituye la posición 0 por el nombre y la posición 1 por el puerto. Una expresión que produce texto entra en la salida del script aunque no se escriba Write-Host. Se obtiene web 443.

### Cinco expresiones para practicar

Lee cada fragmento en su contexto. Algunas filas usan variables declaradas en las anteriores. Son piezas de sintaxis para integrar en el ejemplo.

| Sintaxis | Qué hace y cuándo usarla |
| --- | --- |
| `$estado = 503` | Guarda un entero. Los nombres de variable empiezan con $. |
| `[math]::Floor($estado / 100)` | Invoca un método estático para redondear hacia abajo y obtener 5. |
| `$datos = @(200, 503)` | Construye una colección que se puede recorrer en la tubería. |
| `$datos[1]` | Selecciona el segundo elemento, 503. |
| `$datos -ge 500` | Sobre una colección, devuelve los elementos que cumplen la comparación. Sobre un solo número produce un booleano. |

### Sigue los valores a mano

web coincide por origen y estado. api está activa pero es local. old tiene alcance universal pero está desactivada.

### Decisión de diseño

Una tubería de PowerShell conserva propiedades hasta el formateo. Format-Table produce instrucciones de presentación. Si se ejecuta antes de exportar se pierde la forma original. Mantén objetos hasta la última etapa.

## 3. Comprueba los límites

Activa old → aparece otra línea, old 80. Cambia web a Local → sin líneas desde el original. Al importar CSV convierte explícitamente los booleanos, ya que la cadena 'False' tiene contenido y puede evaluarse como verdadera.

En el archivo original ubica `Activa=$true; Origen='Any'`. Para cada fila comienza desde el original y cambia únicamente ese fragmento. El símbolo ↵ representa un salto de línea.

| Prueba | Sustitución | Salida esperada |
| --- | --- | --- |
| Control | `Activa=$true; Origen='Any'` | `web 443` |
| A | `Activa=$false; Origen='Any'` | Sin líneas |
| B | `Activa=$true; Origen='Local'` | Sin líneas |

El [verificador](../../verificar.py) automatiza las tres ejecuciones a partir de [casos.json](../../casos.json). Usa Python 3.10+ como herramienta auxiliar. Ejecuta desde la carpeta de esta guía.

```bash
# ../.. sube dos niveles. El argumento final selecciona la clave del archivo de casos.
python3 ../../verificar.py PowerShell
```

Espera tres líneas que comienzan por `OK`. Si editaste la entrada de forma manual, restaura el fragmento de control antes de ejecutar las pruebas. Un error de coincidencia indica que cambió el texto que el verificador busca.

<a id="seguridad"></a>
### Seguridad · Booleanos en archivos importados

**Qué podría salir mal.** Import-Csv suele entregar texto. Convertir una cadena no vacía directamente a booleano puede producir verdadero incluso cuando el texto dice False. En un informe de permisos ese error puede cambiar qué reglas parecen habilitadas.

**Cómo comprobarlo en una copia.** En PowerShell evalúa `[bool]'False'` y compara con `[bool]::Parse('False')`. La primera expresión da True y la segunda False. Prueba `[bool]::Parse('quizá')` para observar el rechazo. En una importación real usa TryParse y separa las filas defectuosas.

**Qué queda por proteger.** No otorgues permisos administrativos para leer este ejemplo. Una regla marcada para revisión necesita contexto de protocolo, dirección y alcance antes de decidir un cambio. Mantén la revisión separada de cualquier escritura.

## 4. Practica con las herramientas

### Primera comprobación

```powershell
Get-Help Where-Object -Examples
```

Dentro de PowerShell, Get-Help consulta la ayuda y -Examples pide ejemplos. La cantidad depende de la ayuda instalada.

### Siguiente paso

```powershell
Get-Command Where-Object -Syntax
```

-Syntax muestra combinaciones de parámetros aceptadas. Busca FilterScript para relacionarlo con el bloque delimitado por llaves.

<a id="perfiles"></a>
## 5. Aplica el ejercicio a tu perfil

Elige un perfil. Empieza por su taller común con herramientas básicas y pasa después a la práctica específica. Los ejemplos de integración presuponen el proyecto o paquete que se menciona. Las pruebas de la sección 3 son independientes de estas ampliaciones.

### QA y automatización

**Pester** · extrae el filtro en una función y usa Should -HaveCount para verificar 0, 1 y 2 coincidencias.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#qa)

**Práctica con Pester.** Crea informe.Tests.ps1 con una línea `Describe 'filtro' { It 'muestra solo web' { (& "$PSScriptRoot/informe.ps1") | Should -Be 'web 443' } }`. PSScriptRoot localiza el script, & lo ejecuta y Should compara la salida. Con Pester 5 instalado ejecuta `Invoke-Pester ./informe.Tests.ps1` desde pwsh.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**ConvertTo-Json** · devuelve objetos con nombre y puerto para que un servicio consuma campos sin dividir texto.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#backend)

**Práctica con ConvertTo-Json.** En la carpeta de práctica ejecuta `. ./informe.ps1`. El punto separado por un espacio carga las variables en tu sesión. Prueba `$reglas[0] | ConvertTo-Json` y localiza el booleano sin comillas. Repite con el texto formateado y explica por qué a un consumidor de API le conviene recibir propiedades.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**PSScriptAnalyzer** · revisa el script y genera un informe de excepciones con responsable y fecha de revisión, sin cambiar reglas.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#seguridad)

**Práctica con PSScriptAnalyzer.** Desde una sesión con el módulo instalado usa `Invoke-ScriptAnalyzer -Path ./informe.ps1`. Lee RuleName, Line y Message. Corrige un aviso por vez en una copia y ejecuta Pester después. No cambies la política de ejecución del equipo para este ejercicio.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**Import-Csv** · compara dos inventarios exportados por un administrador. Distingue origen Any de un prefijo específico y añade el protocolo.

[Aprender el flujo de trabajo desde cero](../../Herramientas.md#redes)

**Práctica con Get-Member.** Tras cargar las reglas con punto y espacio, ejecuta `$reglas | Get-Member -MemberType NoteProperty`. Compara los tipos de Puerto y Activa. Para una auditoría de red añade Protocolo y Dirección a los objetos de práctica antes de comparar puertos de servicios diferentes.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con PowerShell

Guarda el resultado del filtro antes de aplicar formato. Expórtalo con Export-Csv -NoTypeInformation -Path revision.csv en una carpeta de práctica. Verifica con Import-Csv que el archivo tenga un solo registro de datos.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Objetos, propiedades, bloques de script, parámetros tipados, tuberías, try/catch y serialización.

[Volver al índice de las 14 guías](../../README.md)

## Antes de pasar a Intermedio

- [ ] Expliqué cada paso y reproduje los tres casos sin cambiar el archivo de referencia.
- [ ] Completé la práctica de mi perfil y guardé el resultado junto con la versión de la herramienta.
- [ ] Puedo justificar la siguiente decisión. La cadena False y el booleano falso representan valores distintos al convertir de forma implícita.

[Continuar con Comparador de inventarios](03-Intermedio.md)
