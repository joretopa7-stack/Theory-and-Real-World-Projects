$tiempos = @(80, 120)
$suma = 0
foreach ($ms in $tiempos) {
    $suma += $ms
}
Write-Output $suma
