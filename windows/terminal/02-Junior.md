# Windows · Junior · Diagnostica antes de modificar

[Índice](README.md) · [Trainee](01-Trainee.md) · [Intermedio](03-Intermedio.md)

**Problema.** Un proceso de backend parece fallar. Necesitas averiguar qué datos recibió, con qué cuenta se ejecutó y si el cliente consiguió comunicarse. Empieza en la raíz del repositorio desde PowerShell.

## 1. Ejecuta un programa y conserva el resultado

```powershell
# Comprueba el intérprete actual. Versiones modernas usan pwsh.
$PSVersionTable.PSVersion
# Selecciona un ejecutable hijo compatible con la sesión actual.
$Motor = if ($PSVersionTable.PSEdition -eq 'Core') { 'pwsh' } else { 'powershell.exe' }
# Conserva las dos rutas. No contienen instrucciones para ejecutar.
$ScriptLocal = '.\windows\terminal\Resumen.ps1'
$Datos = '.\laboratorio\eventos-terminal.txt'
# & llama al programa guardado en la variable. Cada argumento viaja separado.
$Informe = & $Motor -NoProfile -File $ScriptLocal -Ruta $Datos
# Guarda el número que devolvió el proceso antes de invocar otro programa nativo.
$Codigo = $LASTEXITCODE
$Informe
$Codigo
```

-NoProfile evita cargar las personalizaciones del perfil del usuario. -File señala un archivo de instrucciones y -Ruta pertenece a nuestro script. Iniciar un proceso hijo evita que el exit del script cierre tu sesión interactiva. La variable $LASTEXITCODE guarda un entero del programa nativo. En PowerShell $? representa si la última operación se consideró correcta y puede cambiar al ejecutar la siguiente orden.

```text
validos=5 fallos=2 lentos=2 descartes=1
0
```

Si Windows bloquea la ejecución, consulta `Get-ExecutionPolicy -List` para identificar el alcance de la directiva. Revisa el [archivo fuente](Resumen.ps1) y sigue el procedimiento de confianza de tu equipo. Puedes practicar las operaciones individuales de lectura en una sesión permitida. No necesitas desactivar la política de seguridad.

## 2. Desmonta el script en piezas pequeñas

1. `param([string]$Ruta)` declara el parámetro de entrada como texto. `$args.Count` permite rechazar argumentos sobrantes. El operador -or une motivos alternativos para rechazar una llamada.
2. `Test-Path -LiteralPath` comprueba la existencia sin expandir patrones y -PathType Leaf exige una entrada que no sea un directorio. Un archivo existente todavía puede ser ilegible. Por eso la lectura va dentro de try.
3. `$ErrorActionPreference = 'Stop'` hace que errores de lectura de Get-Content interrumpan el recorrido y puedan capturarse en catch. El mensaje de diagnóstico se envía por el canal de error.
4. `Get-Content` entrega una línea por turno. `ForEach-Object` ejecuta las instrucciones entre llaves para cada línea. `$_` nombra la línea actual. Así se puede recorrer una secuencia sin cargar todas las filas en un arreglo propio.
5. `-cmatch` comprueba un patrón y distingue minúsculas. Si coincide, la variable automática $Matches contiene el resultado. La primera captura es el estado y la segunda el tiempo. `[int]` convierte los dígitos a entero después de comprobar su forma.
6. `-le` significa menor o igual, `-ge` mayor o igual y `-gt` estrictamente mayor. El tiempo máximo aceptado es 60000 ms. La fila con 250 exactos no es lenta. Una respuesta 503 de 300 ms suma tanto a fallos como a lentos.
7. `++` incrementa un contador. Las comillas dobles de la última cadena insertan los valores. El proceso devuelve 0 si hay filas útiles, 3 cuando no hay ninguna válida y 2 para una ruta ausente o un error de lectura.

### Aprende a leer el patrón

| Parte | Qué acepta | Prueba de control |
| --- | --- | --- |
| `^` y `$` | Inicio y final de la línea | Un campo adicional invalida la fila. |
| `[a-z]+` | Una o más letras de servicio en minúscula | api cumple y API queda fuera. |
| `[ \t]+` | Uno o más espacios o tabuladores | Dos espacios consecutivos son válidos. |
| `([1-5][0-9]{2})` | Estado de tres cifras entre 100 y 599 | 099 y 600 fallan. |
| `([0-9]{1,5})` | Duración con una a cinco cifras | 60001 supera el máximo numérico aunque cumpla la forma. |

## 3. Permisos e identidad en Windows

Las siguientes órdenes son para Windows nativo. Una ACL es una lista de reglas de acceso. Una regla puede conceder o denegar derechos a una cuenta o grupo. Los permisos heredados proceden de una carpeta superior.

```powershell
# Nombre de la cuenta actual.
whoami.exe
# Guarda los permisos del archivo y muestra el propietario.
$Permisos = Get-Acl -LiteralPath $Datos
$Permisos.Owner
# Reduce la tabla a quién, derecho, tipo de regla y procedencia.
$Permisos.Access |
    Select-Object IdentityReference, FileSystemRights, AccessControlType, IsInherited
```

Una regla individual no indica por sí sola el acceso efectivo. Revisa grupos, herencia, denegaciones y, si es una carpeta compartida, permisos de red. Si la aplicación se ejecuta con una cuenta de servicio, los permisos de tu sesión no demuestran que esa cuenta pueda leer el archivo. Usa la pestaña Seguridad → Opciones avanzadas → Acceso efectivo cuando esté disponible.

## 4. Procesos y puertos

Con Python instalado en Windows, desde la raíz en la terminal A usa `py -3 -B .\laboratorio\servicio.py`. Si no tienes el lanzador py pero `python --version` informa Python 3.10 o posterior, usa `python -B .\laboratorio\servicio.py`. En B ejecuta las siguientes órdenes.

```powershell
# Encuentra sockets TCP en escucha para este puerto local.
$Escucha = Get-NetTCPConnection -LocalPort 8765 -State Listen
# Separa dirección local, puerto e identificador del proceso.
$Escucha | Select-Object LocalAddress, LocalPort, OwningProcess
# Resuelve el identificador a un nombre. Hazlo solo si apareció un resultado.
if ($Escucha) { Get-Process -Id $Escucha.OwningProcess }
# Comprueba si logra establecer una conexión TCP.
Test-NetConnection -ComputerName 127.0.0.1 -Port 8765 -InformationLevel Quiet
# Solicita el recurso y convierte su cuerpo JSON en un objeto.
$Salud = Invoke-RestMethod -Uri 'http://127.0.0.1:8765/salud' -Method Get -TimeoutSec 3
$Salud.ok
```

El primer True demuestra conectividad TCP y el segundo la regla de la API. Un servicio Windows se registra con el administrador de servicios. El programa lanzado en A es un proceso interactivo y no tiene por qué aparecer con Get-Service. Detén A con Ctrl+C al terminar.

## 5. Tareas para avanzar

- **QA.** Guarda una fila `api 500 250` en una copia de prueba. Espera un fallo y cero lentos. Cambia a 251 y comprueba que el total de lentos sube a uno.
- **Backend.** Prueba el recurso /resumen con Invoke-RestMethod. Consulta la propiedad api.fallos del resultado y compara con la especificación del [servicio](../../laboratorio/servicio.py). Usa su propio conjunto de datos.
- **Ciberseguridad defensiva.** Identifica una regla heredada y explica por qué revisarla antes de solicitar un permiso nuevo. No publiques nombres de usuario reales.
- **Redes.** Repite la comprobación TCP tras detener el servicio. Anota el resultado del cliente sin asignarle un código HTTP ficticio.

[Continuar con Intermedio](03-Intermedio.md).
