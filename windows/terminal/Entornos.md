# Windows · Qué sistema y qué consola estás usando

[Índice de Windows](README.md) · [Trainee](01-Trainee.md) · [Comparación con Linux](../../linux/terminal/Distribuciones.md)

## 1. Cuatro decisiones distintas

Alguien te pide «abre una terminal en Windows». Antes de copiar un comando, separa estos cuatro conceptos.

| Capa | Ejemplos | Qué cambia |
| --- | --- | --- |
| Sistema y edición | Windows 11 Home, Pro, Enterprise, Education, Windows Server | Funciones disponibles, administración centralizada, licencias y soporte. |
| Aplicación de terminal | Windows Terminal, consola clásica, terminal integrada de VS Code | Ventanas, pestañas, fuentes, atajos y perfiles. |
| Intérprete de órdenes | cmd.exe, Windows PowerShell, PowerShell 7, Bash | Gramática, variables, tuberías, tratamiento de errores y comandos disponibles. |
| Entorno de ejecución | Windows local, distribución WSL, sesión remota, contenedor | Dónde existen los archivos, qué cuenta ejecuta, qué red observa y qué servicios encuentra. |

En Windows Terminal abre el menú junto al botón de nueva pestaña. Selecciona un perfil y observa el indicador. El icono de la ventana no basta para identificar el intérprete.

## 2. Ediciones y escenarios

- **Home.** Permite aprender navegación, Git, desarrollo, PowerShell y WSL en equipos compatibles. No asumas que incluye las mismas herramientas de administración de dominios o virtualización que Pro.
- **Pro.** Añade funciones empresariales como unión a dominios de Active Directory y directivas locales de grupo. Algunas características requieren activación, hardware compatible y autorización.
- **Enterprise y Education.** Pueden incorporar controles corporativos adicionales según licencia, versión y configuración. Si una directiva bloquea una acción, averigua quién administra el equipo. No deshabilites protecciones para completar un ejercicio.
- **Windows Server.** Se administra por roles y características, por ejemplo servidor web o DNS. Server Core reduce los componentes gráficos. Desktop Experience aporta una interfaz gráfica más completa. Aprende a obtener la misma evidencia desde consola, incluso si no hay escritorio.
- **Versiones y soporte.** Una edición y un número de compilación responden a preguntas diferentes. Consulta el [ciclo de vida de Microsoft](https://learn.microsoft.com/es-es/lifecycle/) para tu edición y versión. La disponibilidad de un comando depende también del módulo instalado y de sus permisos.

### Identifica el entorno con PowerShell en Windows

```powershell
# Lee la edición del intérprete y su versión. No describe la edición de Windows.
$PSVersionTable.PSEdition
$PSVersionTable.PSVersion
# Consulta de solo lectura al sistema. Muestra únicamente los campos necesarios.
Get-CimInstance -ClassName Win32_OperatingSystem |
    Select-Object Caption, Version, BuildNumber, OSArchitecture
# Averigua qué programa responde a cada nombre, omitiendo los que falten.
Get-Command powershell.exe, pwsh.exe, cmd.exe, wsl.exe -ErrorAction SilentlyContinue
```

CIM es una interfaz de administración que presenta información del sistema en objetos. -ClassName elige la clase consultada. La barra envía el resultado al segundo comando. Select-Object limita las propiedades. Caption contiene el nombre del sistema, BuildNumber la compilación y OSArchitecture su arquitectura. SilentlyContinue oculta mensajes de error de esa consulta. Si dudas sobre un nombre, consúltalo de nuevo sin esa opción.

## 3. Qué perfil elegir

| Herramienta | Cómo reconocerla | Uso habitual | Límite que debes conocer |
| --- | --- | --- | --- |
| CMD | `echo %COMSPEC%` suele apuntar a cmd.exe | Archivos .bat y .cmd antiguos, utilidades clásicas | Trabaja normalmente con texto. Las variables se expanden de forma distinta a PowerShell. |
| Windows PowerShell 5.1 | `powershell.exe` y PSEdition Desktop | Módulos históricos de Windows y administración existente | Utiliza .NET Framework. Algunas opciones y codificaciones predeterminadas difieren de PowerShell moderno. |
| PowerShell 7 | `pwsh.exe` en Windows y PSEdition Core | Automatización moderna y tareas multiplataforma | Un módulo del sistema como NetTCPIP puede existir solo en Windows aunque el intérprete sea multiplataforma. |
| Git Bash | Incluido en instalaciones habituales de Git for Windows | Git y utilidades Unix en Windows | Usa un entorno de compatibilidad. No aporta un sistema Linux completo con su propio gestor de servicios. |
| WSL | `wsl.exe -l -v` desde Windows enumera distribuciones instaladas | Herramientas Linux, Bash y desarrollo | Cada distribución tiene paquetes y archivos propios. No confundas una herramienta instalada dentro de WSL con una aplicación de Windows. |

Windows PowerShell y PowerShell 7 pueden coexistir. Para instalar la versión moderna sigue la [guía de Microsoft](https://learn.microsoft.com/es-es/powershell/scripting/install/installing-powershell-on-windows). En equipos administrados usa el catálogo autorizado. El primer laboratorio funciona también con Windows PowerShell 5.1.

## 4. La misma intención en tres intérpretes

Utiliza una columna cada vez. El archivo de ejemplo se lee desde la raíz del repositorio.

| Acción | CMD | PowerShell | Bash en Linux |
| --- | --- | --- | --- |
| Carpeta actual | `cd` | `Get-Location` | `pwd` |
| Listar incluyendo ocultos | `dir /a` | `Get-ChildItem -Force` | `ls -la` |
| Entrar en una carpeta | `cd /d "C:\Mi proyecto"` | `Set-Location -LiteralPath 'C:\Mi proyecto'` | `cd "/home/ana/Mi proyecto"` |
| Usuario del proceso | `whoami` | `whoami.exe` | `id` |
| Carpeta personal | `echo %USERPROFILE%` | `$HOME` | `printf '%s\n' "$HOME"` |
| Leer archivo | `type laboratorio\eventos-terminal.txt` | `Get-Content .\laboratorio\eventos-terminal.txt` | `cat laboratorio/eventos-terminal.txt` |
| Localizar Git | `where.exe git` | `Get-Command git` | `command -v git` |
| Estado de un programa nativo | `echo %ERRORLEVEL%` en la siguiente línea | `$LASTEXITCODE` | `echo $?` |

En CMD /d permite cambiar también de unidad. En PowerShell el nombre dir suele ser un alias de Get-ChildItem y no acepta todos los modificadores de CMD. En Windows PowerShell 5.1 curl puede ser un alias de Invoke-WebRequest. Escribe `curl.exe` cuando quieras utilizar las opciones del ejecutable nativo.

## 5. WSL y rutas compartidas

```powershell
# Desde Windows, enumera nombre, estado y versión de cada distribución instalada.
wsl.exe --list --verbose
# Consulta el estado general de WSL si está disponible.
wsl.exe --status
```

Si aparece Ubuntu, `wsl.exe -d Ubuntu` abre esa distribución. Sustituye Ubuntu por el nombre exacto de tu lista. Dentro ejecuta `cat /etc/os-release` y `pwd`. Usa `exit` para volver a Windows. Si WSL no está instalado, puedes seguir todo el recorrido de Windows sin instalarlo.

- **WSL 1** utiliza una capa de traducción para las llamadas al sistema. **WSL 2** utiliza un núcleo Linux en una máquina virtual administrada. Hay diferencias en compatibilidad y red.
- La ruta `C:\Users\Ana\proyecto` se suele ver en WSL como `/mnt/c/Users/Ana/proyecto`. En Git Bash suele verse como `/c/Users/Ana/proyecto`. Comprueba la ruta real.
- Para proyectos cuyo desarrollo se realiza principalmente con herramientas Linux suele convenir guardar el árbol en el sistema de archivos de Linux. Los archivos montados desde Windows pueden tener reglas de permisos y rendimiento diferentes.
- El manejo de mayúsculas suele ser distinto entre NTFS y los sistemas Linux. Windows admite configuraciones por directorio. Respeta siempre los nombres originales de Git.
- Un archivo de texto puede terminar cada línea con CRLF en Windows y LF en Linux. Si el intérprete muestra un carácter extraño al final de la primera línea de un .sh, revisa la opción de fin de línea del editor. Para scripts .sh usa LF.

## 6. Instalar programas y mantenerlos

WinGet administra aplicaciones de Windows en sistemas compatibles. PowerShell Gallery distribuye módulos del intérprete. Windows Update y las soluciones corporativas mantienen componentes del sistema. Una instalación en uno de esos canales no actualiza automáticamente los demás.

```powershell
# Consulta la versión instalada de WinGet.
winget.exe --version
# Busca el identificador exacto de PowerShell en los catálogos configurados.
winget.exe search --id Microsoft.PowerShell --exact
# Muestra información del paquete antes de decidir una instalación.
winget.exe show --id Microsoft.PowerShell --exact
# Muestra módulos PowerShell disponibles sin importarlos.
Get-Module -ListAvailable -Name Pester, NetTCPIP, Microsoft.PowerShell.Management
```

--id indica el identificador del paquete. --exact exige coincidencia exacta. Una búsqueda puede necesitar conexión y solicitar la revisión de condiciones de la fuente. Si la herramienta no está disponible, consulta la documentación de tu versión. Antes de instalar revisa editor, procedencia, alcance y permisos.

## 7. Elige según el problema

- **QA.** Confirma si el fallo aparece en 5.1 y 7. Anota versión, codificación y carpeta de trabajo.
- **Backend.** Si el servidor final usa Linux, valida las rutas y scripts también en Linux. Un script que arranca en Git Bash puede depender de ejecutables de Windows.
- **Ciberseguridad defensiva.** Averigua qué cuenta ejecuta cada proceso. Ejecutar como administrador puede ocultar un error de permisos que sí sufrirá la cuenta real del servicio.
- **Redes.** Indica si la observación corresponde al anfitrión, a WSL o al contenedor. Prueba primero cliente y servidor en el mismo entorno antes de investigar el acceso entre entornos.

[Windows Terminal](https://learn.microsoft.com/es-es/windows/terminal/) · [PowerShell](https://learn.microsoft.com/es-es/powershell/) · [WSL](https://learn.microsoft.com/es-es/windows/wsl/) · [WinGet](https://learn.microsoft.com/es-es/windows/package-manager/winget/) · [Server Core](https://learn.microsoft.com/es-es/windows-server/administration/server-core/what-is-server-core)
