# Windows · Senior · Migrar automatizaciones sin perder evidencia

[Índice](README.md) · [Intermedio](03-Intermedio.md) · [Ediciones y consolas](Entornos.md)

## 1. Identifica el contrato antes de cambiar el motor

Una tarea de informes usa Windows PowerShell 5.1 y se quiere migrar a PowerShell 7. La sesión del administrador tiene módulos y una unidad de red que la cuenta de la tarea no comparte. Una ejecución manual correcta solo demuestra que esa sesión funciona.

Registra la ruta del motor, versión, arquitectura, identidad, directorio inicial, codificación, entradas, salidas y límite de tiempo. Guarda los nombres de módulos y sus versiones. Evita exportar el entorno completo porque puede contener secretos.

```powershell
# Ejecuta estas consultas en cada motor para comparar la sesión real.
$PSVersionTable | Select-Object -ExpandProperty PSVersion
[Environment]::Is64BitProcess
Get-Location
Get-Module -ListAvailable -Name ScheduledTasks, NetTCPIP |
    Select-Object Name, Version, CompatiblePSEditions
```

ExpandProperty extrae el valor solicitado. Is64BitProcess describe el proceso actual, incluso si el sistema operativo admite más de una arquitectura. ListAvailable enumera módulos detectables. Comprueba también que las operaciones necesarias funcionan con los permisos de la cuenta. Si un módulo falta, identifica la herramienta de administración requerida antes de elegir una solución.

## 2. Compara los motores en un equipo Windows de práctica

Desde la raíz, con los dos motores instalados y ejecución autorizada, usa los mismos datos en ambos. Este bloque no cambia la configuración de las tareas.

```powershell
$Programa = (Resolve-Path '.\\windows\\terminal\\Resumen.ps1').Path
$Datos = (Resolve-Path '.\\laboratorio\\eventos-terminal.txt').Path
$Esperado = 'validos=5 fallos=2 lentos=2 descartes=1'
$Resultados = foreach ($Nombre in 'powershell.exe', 'pwsh.exe') {
    # Si un motor no existe, detén la comparación en lugar de simular el resultado.
    $Exe = (Get-Command $Nombre -CommandType Application -ErrorAction Stop |
        Select-Object -First 1).Source
    $Reloj = [Diagnostics.Stopwatch]::StartNew()
    $Lineas = @(& $Exe -NoProfile -NonInteractive -File $Programa -Ruta $Datos)
    $Codigo = $LASTEXITCODE
    $Reloj.Stop()
    [pscustomobject]@{
        Motor = $Nombre
        Estado = $Codigo
        Milisegundos = $Reloj.ElapsedMilliseconds
        Conforme = ($Codigo -eq 0 -and $Lineas.Count -eq 1 -and $Lineas[0] -ceq $Esperado)
    }
}
$Resultados | Format-Table
```

NonInteractive evita depender de respuestas manuales. El reloj incluye el inicio del proceso, de modo que mide lo que experimenta la tarea completa. La colección conserva todas las líneas para detectar mensajes adicionales que romperían un consumidor. -ceq compara con distinción de mayúsculas. Ambas filas deben mostrar Conforme igual a True. Repite con entradas vacías e inválidas adaptando el código y el texto esperados según [Junior](02-Junior.md).

## 3. Compara la programación y la ejecución

En el Programador de tareas identifica una tarea de laboratorio que puedas consultar. Sustituye el nombre de ejemplo y su carpeta por los reales. Estos comandos solo leen configuración.

```powershell
$Tarea = Get-ScheduledTask -TaskPath '\' -TaskName 'InformeLaboratorio'
$Tarea.Principal | Select-Object LogonType, RunLevel
$Tarea.Actions | Select-Object Execute, WorkingDirectory
$Tarea | Get-ScheduledTaskInfo |
    Select-Object LastRunTime, LastTaskResult, NextRunTime
```

LogonType condiciona cómo se inicia la sesión. RunLevel ayuda a detectar si se solicita elevación. WorkingDirectory permite contrastar las rutas relativas. LastTaskResult puede ser un resultado del programador o de la aplicación. Correlaciónalo con la hora de inicio y el registro de la tarea antes de atribuir un error al script. No publiques los argumentos completos de tareas reales.

## 4. Plan de cambio y recuperación por especialidad

- **QA.** Prueba ambos motores con rutas con espacios, datos con CRLF y LF, valores fuera de rango y permisos de lectura limitados. Compara también la codificación del archivo exportado si otro sistema lo consume.
- **Backend.** Durante el ensayo envía resultados a destinos separados. Mantén un único publicador efectivo para evitar dos informes del mismo periodo. Define cómo reconocer una repetición legítima tras un fallo.
- **Ciberseguridad defensiva.** Separa la cuenta que mantiene el script de la que lo ejecuta. La segunda necesita lectura del código y escritura solo donde genera resultados. Verifica la procedencia de módulos, las reglas de ejecución y los permisos efectivos sin desactivar políticas.
- **Redes.** Si la entrada depende de un recurso compartido, identifica la ruta UNC autorizada, la cuenta y la disponibilidad del recurso. Una letra de unidad de una sesión interactiva puede faltar en otra. Separa la resolución del nombre del permiso de lectura.

**Ensayo final.** Conserva la configuración anterior y su motor. Compara una tarea de prueba sin publicación con la referencia. Si cambia el estado, el número de líneas o el contenido, detén el cambio y repite con la configuración anterior. Verifica que se genera un solo informe, que los errores llegan al canal de soporte y que el responsable puede explicar la restauración.

[Documentación del Programador de tareas](https://learn.microsoft.com/en-us/powershell/module/scheduledtasks/) · [Cambios entre versiones de PowerShell](https://learn.microsoft.com/es-es/powershell/scripting/whats-new/differences-from-windows-powershell)
