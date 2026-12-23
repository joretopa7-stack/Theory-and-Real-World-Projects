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
