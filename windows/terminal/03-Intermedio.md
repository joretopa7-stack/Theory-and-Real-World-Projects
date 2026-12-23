# Windows · Intermedio · Automatización, registros y pruebas

[Índice](README.md) · [Junior](02-Junior.md) · [Senior](04-Senior.md)

Un informe se genera bien en la sesión de desarrollo y falla en una tarea programada. Vas a comparar el archivo de entrada, la cuenta, la ruta de trabajo y el intérprete. Los ejercicios centrales usan PowerShell. Las consultas al registro de eventos y a las tareas requieren Windows nativo.

## 1. Evita depender de una carpeta de inicio

Empieza en la raíz de la copia. Una tarea programada puede comenzar en otra carpeta. Las rutas absolutas permiten definir el trabajo sin depender del lugar desde el que se abre la terminal.

```powershell
# Resolve-Path exige que el archivo exista. Path extrae su ubicación como texto.
$Programa = (Resolve-Path -LiteralPath '.\windows\terminal\Resumen.ps1').Path
$Entrada = (Resolve-Path -LiteralPath '.\laboratorio\eventos-terminal.txt').Path
# Detecta el motor de la sesión. Guarda su ruta real antes de cambiar de carpeta.
$NombreMotor = if ($PSVersionTable.PSEdition -eq 'Core') { 'pwsh' } else { 'powershell.exe' }
$Motor = (Get-Command $NombreMotor -CommandType Application | Select-Object -First 1).Source
# Guarda la ubicación actual en una pila y pasa a la carpeta personal.
Push-Location -LiteralPath $HOME
try {
    $Salida = & $Motor -NoProfile -File $Programa -Ruta $Entrada
    $Estado = $LASTEXITCODE
} finally {
    # Recupera el directorio anterior incluso si algo falla.
    Pop-Location
}
$Estado
$Salida
```

El motor hijo puede devolver un código distinto de cero sin que PowerShell lance automáticamente una excepción. Compara siempre el estado esperado. -NoProfile evita depender de alias o variables creados por el perfil interactivo.

## 2. Conserva datos estructurados

```powershell
# Crea un objeto con propiedades nombradas y tipos explícitos.
$Evidencia = [pscustomobject]@{
    MomentoUtc = [DateTime]::UtcNow.ToString('o')
    Motor = $PSVersionTable.PSVersion.ToString()
    Estado = [int]$Estado
    Resumen = [string]$Salida
}
# Muestra los tipos disponibles para saber qué puede consumir otro programa.
$Evidencia | Get-Member -MemberType NoteProperty
# Convierte el objeto en JSON y vuelve a leerlo.
$Texto = $Evidencia | ConvertTo-Json -Depth 3
$Recuperado = $Texto | ConvertFrom-Json
$Recuperado.Estado -eq 0
```

Las llaves precedidas de arroba definen pares de clave y valor. El molde pscustomobject los convierte en propiedades. UtcNow obtiene una fecha con referencia universal y el formato o conserva información de precisión y zona. -Depth fija la profundidad de objetos serializados. Conserva las propiedades hasta el final. Format-Table crea instrucciones de presentación y no debe alimentar una exportación de datos.

## 3. Convierte los ejemplos en una prueba de regresión

Reutiliza las variables del primer bloque. Crea el archivo [solo con datos sintéticos](../../laboratorio/eventos-terminal.txt) en una carpeta temporal distinta a la del proyecto. El bloque siguiente genera automáticamente tres entradas.

```powershell
$Zona = Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $Zona -ErrorAction Stop | Out-Null
# Los límites de 250 y 251 ms deben producir resultados diferentes.
$Casos = @(
    @{ Nombre='limite'; Linea='api 500 250'; Codigo=0; Texto='validos=1 fallos=1 lentos=0 descartes=0' }
    @{ Nombre='lento'; Linea='api 200 251'; Codigo=0; Texto='validos=1 fallos=0 lentos=1 descartes=0' }
    @{ Nombre='invalido'; Linea='api 600 0'; Codigo=3; Texto='validos=0 fallos=0 lentos=0 descartes=1' }
)
foreach ($Caso in $Casos) {
    # Cada caso obtiene un archivo propio para poder reproducir un fallo.
    $Ruta = Join-Path $Zona ($Caso.Nombre + '.txt')
    Set-Content -LiteralPath $Ruta -Value $Caso.Linea -Encoding Ascii
    $Real = & $Motor -NoProfile -File $Programa -Ruta $Ruta
    $Codigo = $LASTEXITCODE
    # Una diferencia de código o de contenido impide aprobar el caso.
    if ($Codigo -ne $Caso.Codigo -or $Real -cne $Caso.Texto) {
        throw "No coincide el caso $($Caso.Nombre)"
    }
    "OK $($Caso.Nombre)"
}
```

Out-Null descarta la representación del directorio recién creado. Set-Content reemplaza el contenido de ese archivo temporal. Ascii es suficiente para los caracteres de estos casos y evita diferencias de marca de inicio de archivo entre versiones. -cne compara texto con distinción de mayúsculas. throw interrumpe la prueba. Deberías ver tres líneas OK. Cambia únicamente una expectativa en memoria y ejecuta de nuevo para observar el fallo.

## 4. Consulta las evidencias del sistema

```powershell
# Construye un filtro local para los últimos quince minutos del registro de aplicaciones.
$Filtro = @{ LogName='Application'; StartTime=(Get-Date).AddMinutes(-15) }
# Obtén como máximo veinte eventos y muestra metadatos, sin mensajes privados.
Get-WinEvent -FilterHashtable $Filtro -MaxEvents 20 |
    Select-Object TimeCreated, ProviderName, Id, LevelDisplayName
# Inspecciona un número limitado de tareas registradas sin ejecutarlas.
Get-ScheduledTask | Select-Object -First 5 TaskName, State
```

El filtro reduce los eventos en el origen. Id se interpreta junto a ProviderName. Si no se encuentran eventos, busca primero en qué canal escribe realmente la aplicación. Nuestro script de terminal imprime texto y no crea por sí mismo un evento en Application. En Programador de tareas consulta las propiedades de una tarea de práctica autorizada, especialmente programa, argumentos, directorio inicial y cuenta de ejecución. No guardes cambios durante esta inspección.

## 5. Proyecto por perfil

- **QA.** Lleva los tres casos a Pester. Comprueba que una alteración del umbral haga fallar la prueba correcta y registra la versión del motor utilizado.
- **Backend.** Propón una tarea que pueda ejecutarse sin sesión interactiva. Separa ruta del motor, argumentos del script y carpeta de inicio. Elige un destino que permita verificar si el informe se completó.
- **Ciberseguridad defensiva.** Define permisos mínimos de lectura sobre entrada y script y de escritura sobre la carpeta de informes. Explica por qué permitir escribir en el script a cualquier lector sería un riesgo.
- **Redes.** Relaciona la hora del fallo con el estado del puerto local. Si trabajas con WSL, repite el cliente en el mismo entorno que el servidor antes de comparar la conectividad entre entornos.

**Para avanzar.** Debes poder reproducir el informe desde dos carpetas distintas, separar un error de entrada de uno del proceso y explicar cómo conservar un registro útil sin capturar datos privados. [Continuar con Senior](04-Senior.md).
