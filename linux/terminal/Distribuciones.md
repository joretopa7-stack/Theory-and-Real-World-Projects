# Linux · Cómo elegir una distribución y adaptar un tutorial

[Inicio de Linux](README.md) · [Primeros pasos](01-Trainee.md) · [Paquetes y servicios](02-Junior.md)

## 1. ¿Qué estás instalando?

**Linux** es el núcleo que gestiona procesos, memoria, dispositivos y llamadas del sistema. Una **distribución** reúne ese núcleo con bibliotecas, programas, un instalador, fuentes de paquetes, políticas de actualización y herramientas de administración. También decide quién mantiene cada componente y durante cuánto tiempo.

Una distribución puede tener distintas **ediciones**. Ubuntu Server y Ubuntu Desktop comparten buena parte de sus paquetes, pero tienen selecciones iniciales diferentes. Un **entorno de escritorio** como GNOME, KDE Plasma o Xfce controla ventanas, paneles y aplicaciones gráficas. Cambiar de escritorio no convierte Ubuntu en Fedora.

Una **familia** comparte parte de su historia o de sus herramientas. Una derivada puede cambiar calendarios, repositorios e incluso el sistema de inicio. Un archivo .deb o .rpm es un formato de paquete. El formato compatible no asegura que sus bibliotecas, versiones o firmas sean adecuadas para tu equipo.

## 2. Identifica el entorno antes de instalar

Abre una terminal y escribe estas órdenes de solo lectura, una cada vez.

```sh
# Metadatos de la distribución que proporciona este entorno de usuario.
cat /etc/os-release
# Versión del núcleo que está ejecutando los procesos.
uname -r
# Arquitectura expuesta al sistema, por ejemplo x86_64 o aarch64.
uname -m
# Nombre del proceso que ocupa el identificador 1 en este entorno.
cat /proc/1/comm
```

| Campo | Pregunta que resuelve | Ejemplo de interpretación |
| --- | --- | --- |
| PRETTY_NAME | ¿Cómo se presenta el sistema? | Nombre legible para un informe de soporte. |
| ID | ¿Qué distribución tengo? | ubuntu, debian, fedora, arch, alpine. |
| ID_LIKE | ¿Con qué familia declara parentesco? | Ubuntu puede indicar debian. El campo es opcional. |
| VERSION_ID | ¿Qué versión debo buscar en la documentación? | 24.04 en una instalación de esa versión de Ubuntu. Puede faltar en sistemas de actualización continua. |
| VERSION_CODENAME | ¿Qué nombre utiliza esta versión? | noble corresponde a Ubuntu 24.04. No mezcles nombres de versiones al configurar repositorios. |

Si falta /etc/os-release, comprueba /usr/lib/os-release. En una imagen mínima incluso cat puede faltar. En un contenedor, uname puede mostrar el núcleo del anfitrión mientras os-release corresponde a la imagen. En WSL 2 se usa un núcleo Linux gestionado por WSL. El proceso 1 puede ser systemd, un programa de aplicación o un sistema de inicio distinto. La presencia del archivo systemctl por sí sola no demuestra que systemd esté gestionando la sesión.

## 3. Mapa de familias

| Familia o proyecto | Ejemplos y diferencias importantes | Paquetes y servicios habituales | Qué conviene practicar |
| --- | --- | --- | --- |
| Debian | Debian Stable prioriza un conjunto conservador. Testing y Unstable son ramas de desarrollo con ritmos y garantías diferentes. | APT, dpkg, .deb y normalmente systemd | Dependencias, actualizaciones de seguridad y servidores reproducibles. |
| Derivadas de Debian | Ubuntu tiene versiones LTS e intermedias. Linux Mint suele basarse en Ubuntu, mientras LMDE parte de Debian. Raspberry Pi OS adapta Debian al hardware de Raspberry Pi. | APT y dpkg. Ubuntu también distribuye aplicaciones mediante Snap. | Identificar origen de paquetes, arquitectura y duración de soporte por componente. |
| Debian especializada | Kali se orienta a laboratorios de seguridad autorizados y usa su propio repositorio. Devuan ofrece una base Debian con alternativas a systemd. | APT, con políticas e inicio según el proyecto | Entender por qué dos sistemas con APT pueden necesitar instrucciones de servicios diferentes. |
| Arch | Arch Linux mantiene una actualización continua. EndeavourOS facilita la instalación. Manjaro utiliza repositorios y tiempos de integración propios. | pacman, paquetes .pkg.tar.zst y systemd en Arch | Leer avisos previos, mantener el sistema completo coherente y distinguir paquetes oficiales de recetas comunitarias. |
| Fedora | Workstation incluye escritorio, Server se orienta a servicios. Fedora publica versiones numeradas de ciclo relativamente corto. | RPM, DNF o DNF5 según la versión, systemd y SELinux habitualmente activo | Etiquetas de seguridad, servicios y cambios recientes en herramientas de desarrollo. |
| Ecosistema empresarial RPM | CentOS Stream anticipa cambios de próximas actualizaciones de RHEL. RHEL tiene su propio ciclo y soporte. Rocky Linux y AlmaLinux buscan compatibilidad empresarial con políticas propias. | DNF, RPM, systemd y frecuentemente SELinux | Repositorios habilitados, soporte de fabricantes y migraciones entre versiones principales. |
| SUSE | openSUSE Leap sigue versiones y Tumbleweed publica instantáneas continuas. SUSE Linux Enterprise tiene su propio soporte. | Zypper, RPM, systemd, herramientas como YaST y Snapper cuando están disponibles | Resolver dependencias y distinguir actualización normal de cambio de instantánea. |
| Alpine | Distribución ligera común en imágenes de contenedores. Usa musl como biblioteca C y muchas utilidades de BusyBox. | apk, ash y habitualmente OpenRC en sistemas completos | Portabilidad de scripts y compatibilidad de binarios diseñados para glibc. |
| Gentoo | El administrador puede ajustar opciones de compilación mediante indicadores USE. También existen paquetes binarios. | Portage, emerge, OpenRC o systemd según el perfil | Relación entre opciones de compilación, dependencias y coste de mantenimiento. |
| Void | Proyecto independiente de actualización continua con variantes glibc y musl. | XBPS y runit | Supervisión de procesos y distinción entre biblioteca de sistema y gestor de paquetes. |
| NixOS | La configuración declarativa describe paquetes y servicios. Las generaciones permiten seleccionar configuraciones anteriores. | Nix y systemd | Revisar cambios de configuración, fijar entradas y comprobar qué datos quedan fuera de una generación. |
| Fedora Atomic Desktops | Silverblue y Kinoite gestionan la base mediante despliegues de sistema. El escritorio predeterminado varía. | rpm-ostree en estas variantes, Flatpak para aplicaciones y Toolbx para entornos de desarrollo | Distinguir la base del sistema de las herramientas instaladas en un contenedor de trabajo. |

**Relación entre Fedora y RHEL.** Fedora aporta innovaciones al ecosistema. CentOS Stream sirve de espacio de desarrollo para futuras actualizaciones de RHEL. Una aplicación compilada para la última Fedora puede exigir bibliotecas posteriores a las de un servidor RHEL. Comprueba siempre la matriz de soporte del proveedor.

## 4. Qué cambia al actualizar

- **Versión estable o fija.** Una distribución elige un conjunto base de versiones y aplica correcciones durante un periodo. Un mantenedor puede incorporar una corrección de seguridad a una versión anterior. Para evaluar el estado consulta el aviso de la distribución y la revisión completa del paquete.
- **LTS.** Significa soporte prolongado dentro de la política de ese proyecto. Comprueba edición, repositorio y componente cubierto. No deduzcas la cobertura de todos los paquetes por el nombre de la edición.
- **Actualización continua.** Los cambios llegan de forma sucesiva. Antes de actualizar revisa avisos de intervención manual, espacio disponible, copias de datos y una forma de recuperación. Arch y Tumbleweed distribuyen cambios de manera diferente.
- **Sistema por despliegues o generaciones.** Puedes preparar otra base y seleccionarla al arrancar o activar una configuración. Volver a una generación puede dejar intactos archivos personales y bases de datos que ya han cambiado.

### Ejemplo de elección razonada

Tu equipo mantiene una API con una biblioteca nativa y un contrato de soporte de tres años. Averigua primero las versiones y arquitecturas que certifica el proveedor. Si exige glibc, una imagen Alpine necesita una evaluación adicional aunque ocupe menos espacio. Instala la aplicación en una instancia de prueba de cada opción admitida, ejecuta el mismo conjunto de pruebas y mide tiempo de arranque, consumo y trabajo de actualización. Comprueba la recuperación antes de recomendar una opción.

## 5. Cómo traducir una guía de paquetes

Busca primero el programa, luego averigua si está instalado y por último revisa qué cambiaría. La tabla utiliza curl como ejemplo. Las búsquedas y consultas de la izquierda no instalan software. Las órdenes de la derecha **sí cambian el equipo**. Úsalas solo en una máquina propia de práctica, con el repositorio oficial configurado y tras revisar la transacción. Si curl ya está instalado, continúa sin reinstalarlo.

| Sistema | Buscar en fuentes configuradas | ¿Está instalado? | Instalar en un laboratorio administrado por ti |
| --- | --- | --- | --- |
| Debian, Ubuntu, Mint | `apt search '^curl$'` | `dpkg-query -W curl` | `sudo apt update` y después `sudo apt install curl` |
| Arch | `pacman -Ss '^curl$'` | `pacman -Q curl` | `sudo pacman -S curl` si el sistema está actualizado y sincronizado |
| Fedora y RHEL compatibles | `dnf search curl` | `rpm -q curl` | `sudo dnf install curl` |
| openSUSE | `zypper search -s curl` | `rpm -q curl` | `sudo zypper install curl` |
| Alpine | `apk search -x curl` | `apk info -e curl` | `doas apk add curl` si doas ya está configurado |
| Void | `xbps-query -Rs curl` | `xbps-query curl` | `sudo xbps-install curl` con índices al día |
| Gentoo | `emerge --search curl` | `portageq match / net-misc/curl` | `sudo emerge --ask net-misc/curl` |
| NixOS | `nix search nixpkgs curl` | `command -v curl` comprueba disponibilidad en la sesión | `nix shell nixpkgs#curl` crea un entorno temporal con la interfaz moderna y flakes habilitados |

### Qué hace cada herramienta

- **APT y dpkg.** update descarga índices, install resuelve dependencias e instala el paquete, upgrade propone actualizar los instalados. dpkg-query consulta la base local. La opción -W muestra el nombre y la versión registrada. Si el paquete fue retirado parcialmente, confirma su estado con `dpkg-query -s curl`.
- **pacman.** -S trabaja con repositorios, la s minúscula busca y -Q consulta la base local. En -Syu, y renueva índices y u actualiza el sistema completo. Evita renovar solo el índice e instalar un paquete aislado sobre una base antigua. Arch no admite actualizaciones parciales. Revisa avisos antes de una actualización completa.
- **DNF y RPM.** DNF resuelve versiones y dependencias entre repositorios. RPM consulta o manipula paquetes individuales. -q pregunta por el nombre instalado. Una imagen puede llevar curl-minimal, que ya proporciona el comando curl. Comprueba el propietario del ejecutable antes de intentar sustituirlo.
- **Zypper.** search localiza candidatos, -s muestra detalles de versiones y repositorios. En Tumbleweed se utiliza normalmente `zypper dup` para actualizar la distribución completa. Esa operación puede reemplazar o retirar paquetes. No forma parte del ejercicio de consulta.
- **apk.** search -x pide la coincidencia exacta, info -e consulta instalación y add incorpora el paquete. En Alpine mínimo pueden faltar tanto sudo como doas. Para practicar sin privilegios mantente en las consultas.
- **XBPS, Portage y Nix.** En XBPS -R selecciona repositorios remotos y -s busca por patrón. En Portage --ask solicita revisar las acciones y net-misc es la categoría. En Nix el texto tras # identifica el atributo del paquete. Salir del entorno temporal con exit deja de exponer esa versión mediante el entorno creado.

En expresiones de búsqueda que admiten patrones, ^ indica inicio y $ final. Las comillas simples evitan que el intérprete modifique el patrón. En un equipo sin índices locales una búsqueda vacía no demuestra que el paquete no exista.

## 6. El mismo objetivo con servicios diferentes

Antes de copiar un nombre, busca cómo se llama la unidad instalada. Para observar el servicio SSH de **tu propia máquina** sin activarlo, usa la fila que corresponda. Es normal que el servidor SSH no esté instalado.

| Entorno | Inventario | Consulta puntual |
| --- | --- | --- |
| systemd | `systemctl list-unit-files --type=service` | `systemctl status ssh.service --no-pager` en muchos Debian o `systemctl status sshd.service --no-pager` en Fedora y Arch |
| OpenRC | `rc-status -a` | `rc-service sshd status` |
| runit en Void | `ls /var/service` | `sv status /var/service/sshd` si está registrado |
| Contenedor de aplicación | `cat /proc/1/comm` | Comprueba el proceso principal y los registros del entorno que lo lanzó. |

En systemd **active** describe el estado actual y **enabled** la configuración de activación. Un servicio puede arrancar bajo demanda mediante un socket. En OpenRC un nivel de ejecución agrupa servicios y en runit un supervisor vigila procesos. No asumas que todos escriben en el mismo archivo de registro.

## 7. Otras diferencias que explican por qué falla un tutorial

| Síntoma | Posible causa | Cómo investigarla sin alterar el sistema |
| --- | --- | --- |
| El script funciona en Ubuntu y falla con sh en Alpine | Usa construcciones de Bash como arreglos o dobles corchetes. | Mira la primera línea del script y ejecuta `command -v bash`. Ejecutar sh archivo fuerza otro intérprete. |
| Un ejecutable existe, pero el sistema no logra iniciarlo | Arquitectura o cargador dinámico incompatible. | Compara `uname -m` con `file ./programa` y examina el intérprete con `readelf -l ./programa` si tienes esas utilidades. |
| Un programa tiene permisos Unix adecuados y aun así recibe acceso denegado | Una regla adicional de SELinux o AppArmor puede restringirlo. | Consulta `getenforce` o `aa-status` si están disponibles y revisa los registros autorizados. Conserva las protecciones activas. |
| Las opciones de una utilidad no existen | BusyBox y GNU coreutils ofrecen variantes distintas. | Consulta la ayuda de la implementación instalada y reduce el ejemplo a opciones comunes. |
| Un cambio manual de DNS desaparece | NetworkManager, systemd-resolved u otra herramienta genera la configuración. | Revisa `ls -l /etc/resolv.conf` y, donde corresponda, `resolvectl status` o `nmcli device show`. |
| Un paquete de un tutorial no aparece | El paquete tiene otro nombre, otro repositorio o la versión ya salió de soporte. | Consulta ID y VERSION_ID, identifica el repositorio y busca el nombre de tu versión. No añadas repositorios de otra distribución. |

## 8. Actividad por nivel

1. **Trainee.** Crea una ficha con ID, versión, arquitectura, intérprete y gestor. Explica qué dato obtuviste de cada orden.
2. **Junior.** Compara Debian y Fedora. Averigua cómo localizar curl, cómo consultar su versión y qué servicio gestiona los registros. Conserva las diferencias.
3. **Intermedio.** Ejecuta el [resumen portable](resumen.sh) con los mismos datos en una familia con GNU y en Alpine. Comprueba salida y estado. Distingue diferencias de usuario, bibliotecas y herramientas.
4. **Senior.** Recomienda una distribución para un servidor y otra para un grupo de prácticas. Incluye soporte, dependencias, plan de actualización y una prueba de recuperación.

## Fuentes para consultar la versión concreta

[Debian](https://www.debian.org/releases/) · [Ubuntu](https://ubuntu.com/about/release-cycle) · [Linux Mint](https://linuxmint.com/download_all.php) · [ArchWiki](https://wiki.archlinux.org/title/System_maintenance) · [Fedora](https://docs.fedoraproject.org/en-US/releases/lifecycle/) · [CentOS Stream](https://www.centos.org/centos-stream/) · [RHEL](https://access.redhat.com/support/policy/updates/errata) · [openSUSE](https://en.opensuse.org/Portal:Distribution) · [Alpine](https://wiki.alpinelinux.org/wiki/Alpine_Package_Keeper) · [Gentoo](https://wiki.gentoo.org/wiki/Handbook:Main_Page) · [Void](https://docs.voidlinux.org/) · [NixOS](https://nixos.org/manual/nixos/stable/) · [Formato os-release](https://www.freedesktop.org/software/systemd/man/latest/os-release.html)
