<img src="../../recursos/PowerShell.svg" width="78" alt="PowerShell">

# PowerShell · Auditar reglas de un inventario

[Inicio](../../README.md) · [Código fuente](informe.ps1) · [Referencia técnica](https://learn.microsoft.com/es-es/powershell/) · [Proyectos integradores](../../Proyectos.md)

Revisamos una copia simulada de reglas entrantes. Solo interesan las activas con origen universal. El resultado pide revisión humana.

## 1. Prepara la sesión

**Entorno de referencia** — PowerShell 7.4+. Usa pwsh para PowerShell moderno. Ejecuta el comando principal desde Bash y los comandos con Verbo-Sustantivo dentro de PowerShell.

En una copia del repositorio abre Bash en la raíz. Usa una carpeta de práctica sin binarios previos llamados informe o revision.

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

## 5. Aplica el ejercicio a tu perfil

### QA y automatización

**Pester** · extrae el filtro en una función y usa Should -HaveCount para verificar 0, 1 y 2 coincidencias.

[Ver requisitos y criterios de entrega del proyecto 1](../../Proyectos.md#p1)

### Desarrollo backend

**ConvertTo-Json** · devuelve objetos con nombre y puerto para que un servicio consuma campos sin dividir texto.

[Ver requisitos y criterios de entrega del proyecto 2](../../Proyectos.md#p2)

### Ciberseguridad defensiva

**PSScriptAnalyzer** · revisa el script y genera un informe de excepciones con responsable y fecha de revisión, sin cambiar reglas.

[Ver requisitos y criterios de entrega del proyecto 3](../../Proyectos.md#p3)

### Redes y diagnóstico

**Import-Csv** · compara dos inventarios exportados por un administrador. Distingue origen Any de un prefijo específico y añade el protocolo.

[Ver requisitos y criterios de entrega del proyecto 4](../../Proyectos.md#p4)

## 6. Proyecto individual con PowerShell

Guarda el resultado del filtro antes de aplicar formato. Expórtalo con Export-Csv -NoTypeInformation -Path revision.csv en una carpeta de práctica. Verifica con Import-Csv que el archivo tenga un solo registro de datos.

Entrega el archivo modificado en una carpeta propia, una prueba que falle con la versión inicial y pase con la nueva, y un ejemplo de salida. Explica qué dato cambia el resultado y qué propiedad de la solución original quieres conservar.

**Temas para profundizar** — Objetos, propiedades, bloques de script, parámetros tipados, tuberías, try/catch y serialización.

[Volver al índice de las 14 guías](../../README.md)
