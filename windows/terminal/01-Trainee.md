# Windows · Trainee · Aprende a dar tus primeras órdenes

[Índice](README.md) · [Ediciones, perfiles y WSL](Entornos.md) · [Junior](02-Junior.md)

**Meta.** Encontrar un archivo, leerlo y contar sus registros desde PowerShell. Trabaja como usuario normal. No necesitas instalar Linux ni abrir la terminal como administrador.

## 1. Abre la carpeta correcta

1. En GitHub selecciona la rama Conocimento_de_lenguajes_. Usa Code → Download ZIP si no tienes Git. En el Explorador elige **Extraer todo** antes de trabajar.
2. Entra en la carpeta que contiene README.md, laboratorio, linux y windows. En Windows 11 puedes hacer clic derecho en un espacio vacío y elegir **Abrir en Terminal**. También puedes abrir Inicio, buscar PowerShell y elegirlo.
3. Si comenzaste en otro lugar, copia la ruta de la barra del Explorador y escribe `Set-Location -LiteralPath 'C:\ruta de tu proyecto'` sustituyendo el contenido entre comillas. Las comillas simples protegen los espacios. -LiteralPath evita que caracteres como corchetes se interpreten como patrones.
4. Comprueba la ubicación con las órdenes siguientes. El indicador de PowerShell suele empezar por PS. No escribas ese prefijo.

```powershell
# Muestra la carpeta actual del intérprete.
Get-Location
# Incluye entradas ocultas cuando el usuario tiene acceso.
Get-ChildItem -Force
# Comprueba que el archivo existe y es un archivo ordinario.
Test-Path -LiteralPath '.\laboratorio\eventos-terminal.txt' -PathType Leaf
```

La tercera orden debe indicar True. Si ves False comprueba si el ZIP creó otra carpeta dentro de la que abriste. `.\` comienza en el directorio actual. `..\` sube un nivel. `C:\` empieza en la raíz de esa unidad. El nombre completo que empieza por Get suele consultar información. Set cambia algo y New crea un objeto. Revisa la ayuda antes de usar órdenes que modifican datos.

## 2. Aprende a descubrir comandos

```powershell
# Busca órdenes cuyo sustantivo sea Content.
Get-Command -Noun Content
# Pide ejemplos de lectura. El contenido puede depender de la ayuda instalada.
Get-Help Get-Content -Examples
# Guarda una ruta como texto en una variable de la sesión.
$Datos = '.\laboratorio\eventos-terminal.txt'
# Lee el archivo por líneas y muestra solo las dos primeras.
Get-Content -LiteralPath $Datos -TotalCount 2
```

En el patrón **Verbo-Sustantivo**, Get expresa consulta y Content identifica contenido. Los parámetros empiezan por guion. En la última orden, -LiteralPath recibe la ruta y -TotalCount recibe el número 2. El signo dólar señala una variable. Las comillas simples guardan texto literal. En `"Voy a leer $Datos"` las comillas dobles sustituyen la variable por su valor.

Esperamos dos filas, api 200 80 y web 404 30. Cada fila representa servicio, estado HTTP y tiempo en milisegundos.

## 3. Entiende objetos y tuberías

```powershell
# Obtén el objeto archivo, sin leer todavía las líneas del texto.
$Archivo = Get-Item -LiteralPath $Datos
# El punto consulta una propiedad del objeto.
$Archivo.Name
$Archivo.Length
# Averigua el tipo de objeto y qué propiedades puedes consultar.
$Archivo | Get-Member -MemberType Property
# Obtén los renglones como colección, incluso si solo hubiera uno.
$Filas = @(Get-Content -LiteralPath $Datos)
$Filas.Count
# El índice cero señala el primer renglón.
$Filas[0]
```

Length en el archivo devuelve **bytes**. Count en la colección devuelve **seis filas**. El número de bytes puede variar por los finales de línea. La barra vertical envía objetos del comando izquierdo al derecho. Get-Member permite ver qué datos expone cada objeto antes de decidir qué hacer con él.

```powershell
# Cada vuelta asigna a $_ la fila actual. -match compara contra un patrón.
$Web = @($Filas | Where-Object { $_ -match '^web ' })
# Consulta cuántas coincidencias se conservaron y después muéstralas.
$Web.Count
$Web
```

El símbolo ^ del patrón exige que web aparezca al inicio. El espacio evita que coincida con webapp. Espera dos líneas. -match suele ignorar las mayúsculas. Para exigir minúsculas usa -cmatch.

## 4. Haz una copia y comprueba qué cambió

```powershell
# Un identificador nuevo evita reutilizar una carpeta anterior.
$Nombre = 'terminal-' + [guid]::NewGuid().ToString('N')
# Join-Path combina una ubicación con un nombre respetando el separador.
$Zona = Join-Path $env:TEMP $Nombre
# Crea el directorio. Stop convierte un error en una interrupción de esta orden.
New-Item -ItemType Directory -Path $Zona -ErrorAction Stop
# Define un nombre de archivo con un espacio incluido.
$Copia = Join-Path $Zona 'mi copia.txt'
# Copia los datos originales a la carpeta recién creada.
Copy-Item -LiteralPath $Datos -Destination $Copia
# Añade una muestra únicamente al final de la copia.
Add-Content -LiteralPath $Copia -Value 'web 200 100' -Encoding UTF8
# Cuenta la copia y el archivo original por separado.
@(Get-Content -LiteralPath $Copia).Count
@(Get-Content -LiteralPath $Datos).Count
```

Se esperan siete y seis filas. `$env:TEMP` identifica la carpeta temporal de tu cuenta y el operador :: llama a una operación del tipo Guid sin construir antes una instancia. Si New-Item falla, detente y revisa la ruta. Para abrir la carpeta escribe `explorer.exe $Zona`. Puedes borrar tu copia posteriormente desde el Explorador una vez confirmado el nombre.

## 5. Reconoce CMD

Abre otra pestaña con **Símbolo del sistema** y regresa a la raíz del proyecto. Estas órdenes se escriben en CMD.

```bat
rem Muestra la ubicación actual.
cd
rem Lista archivos y directorios, incluso ocultos.
dir /a
rem Lee el texto del archivo.
type laboratorio\eventos-terminal.txt
rem Busca líneas que comienzan por la cadena literal web seguida de espacio.
findstr /B /L /C:"web " laboratorio\eventos-terminal.txt
```

rem introduce comentarios. /B pide comienzo de línea, /L usa comparación literal y /C conserva una cadena con espacios. CMD procesa texto. En PowerShell conservaste una colección que podías consultar de nuevo. Tab completa nombres, flecha arriba recupera una orden y Ctrl+C suele interrumpir el programa activo.

## 6. Practica según tu objetivo

- **QA.** Predice cuántas líneas de web quedan en la copia y verifica que sean tres. Repite la comparación con el original.
- **Backend.** Describe los tres campos de cada registro. Explica por qué desconocido necesita una regla distinta de una duración igual a cero.
- **Ciberseguridad defensiva.** Compara tu carpeta personal y la temporal. Explica por qué una ubicación temporal no basta para proteger datos confidenciales.
- **Redes.** Señala qué filas tienen estado HTTP de servidor 5xx y qué otra evidencia haría falta para hablar de una conexión fallida.

**Para avanzar.** Debes poder explicar la diferencia entre Get-Item y Get-Content, entre Length y Count, y entre una ruta absoluta y una relativa. [Abrir Junior](02-Junior.md).
