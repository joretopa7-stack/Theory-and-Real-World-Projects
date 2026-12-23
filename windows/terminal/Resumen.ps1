# Compatible con Windows PowerShell 5.1 y PowerShell 7. Solo lee datos.
param([string]$Ruta)
$ErrorActionPreference = 'Stop'

if (-not $Ruta -or $args.Count -ne 0 -or
    -not (Test-Path -LiteralPath $Ruta -PathType Leaf)) {
    [Console]::Error.WriteLine('Uso: Resumen.ps1 -Ruta archivo')
    exit 2
}

$validos = $fallos = $lentos = $descartes = 0
try {
    # Leer por lineas evita guardar todo el archivo en una variable.
    Get-Content -LiteralPath $Ruta -Encoding UTF8 | ForEach-Object {
        # -cmatch distingue mayusculas. Los parentesis capturan estado y tiempo.
        if ($_ -cmatch '^[ \t]*[a-z]+[ \t]+([1-5][0-9]{2})[ \t]+([0-9]{1,5})[ \t]*$' -and
            [int]$Matches[2] -le 60000) {
            $validos++
            if ([int]$Matches[1] -ge 500) { $fallos++ }
            if ([int]$Matches[2] -gt 250) { $lentos++ }
        } else {
            $descartes++
        }
    }
} catch {
    [Console]::Error.WriteLine('No se pudo leer el archivo.')
    exit 2
}

"validos=$validos fallos=$fallos lentos=$lentos descartes=$descartes"
if ($validos -eq 0) { exit 3 }
exit 0
