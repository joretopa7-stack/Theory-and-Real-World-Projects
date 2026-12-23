# Theory and Real-World Projects

**14 guías en español para aprender con código, pruebas y proyectos**

Escoge un perfil y empieza por una guía. Cada carpeta contiene el código de un ejercicio, una explicación de su sintaxis, tres casos reproducibles y un proyecto para extenderlo. El [laboratorio común](Proyectos.md) conecta las cuatro especialidades en una API local.

## Elige una ruta

| Perfil | Primer ejercicio | Después | Qué debes poder demostrar |
| --- | --- | --- | --- |
| QA | Python y Bash | JavaScript, Java, SQL y Dart | Convertir un requisito en ejemplos, automatizar límites y reproducir un defecto. |
| Backend | Python, Java, PHP, Go o JavaScript | SQL y MongoDB, luego Rust | Validar entradas, distinguir errores de infraestructura y dominio, probar una API y modelar datos. |
| Ciberseguridad defensiva | Bash y PowerShell | Python, C, Rust y Assembly | Revisar registros sin divulgar datos, validar tamaños y comprobar permisos con inventarios propios. |
| Redes | Go y Bash | C, C++, Assembly y Dart | Leer direcciones y puertos, interpretar bytes, medir tiempos y separar problemas de transporte y aplicación. |

## Guías y archivos de práctica

| | Tecnología | Ejercicio resuelto | Fuente |
| --- | --- | --- | --- |
| <img src="recursos/Python.svg" width="32" alt=""> | [Python](Stack-Tecnologico/Python/Guia_Completa_Python.md) | Medir la tasa de errores HTTP | [Código](Stack-Tecnologico/Python/informe.py) |
| <img src="recursos/JavaScript.svg" width="32" alt=""> | [JavaScript](Stack-Tecnologico/JavaScript/Guia_Completa_JavaScript.md) | Separar rutas públicas de parámetros privados | [Código](Stack-Tecnologico/JavaScript/informe.mjs) |
| <img src="recursos/Bash.svg" width="32" alt=""> | [Bash](Stack-Tecnologico/Bash/Guia_Completa_Bash.md) | Clasificar la salida de un proceso | [Código](Stack-Tecnologico/Bash/informe.sh) |
| <img src="recursos/Go.svg" width="32" alt=""> | [Go](Stack-Tecnologico/Go/Guia_Completa_Go.md) | Contar direcciones privadas | [Código](Stack-Tecnologico/Go/informe.go) |
| <img src="recursos/C.svg" width="32" alt=""> | [C](Stack-Tecnologico/C/Guia_Completa_C.md) | Leer un campo binario de longitud | [Código](Stack-Tecnologico/C/informe.c) |
| <img src="recursos/C++.svg" width="32" alt=""> | [C++](Stack-Tecnologico/C++/Guia_Completa_Cpp.md) | Calcular la mediana de latencia | [Código](Stack-Tecnologico/C++/informe.cpp) |
| <img src="recursos/Assembly.svg" width="32" alt=""> | [Assembly](Stack-Tecnologico/Assembly/Guia_Completa_Assembly.md) | Interpretar un puerto en orden de red | [Código](Stack-Tecnologico/Assembly/informe.s) |
| <img src="recursos/Java.svg" width="32" alt=""> | [Java](Stack-Tecnologico/Java/Guia_Completa_Java.md) | Validar eventos antes de agregarlos | [Código](Stack-Tecnologico/Java/Informe.java) |
| <img src="recursos/Dart.svg" width="32" alt=""> | [Dart](Stack-Tecnologico/Dart/Guia_Completa_Dart.md) | Distinguir datos ausentes de tiempos reales | [Código](Stack-Tecnologico/Dart/informe.dart) |
| <img src="recursos/Php.svg" width="32" alt=""> | [PHP](Stack-Tecnologico/Php/Guia_Completa_Php.md) | Validar la paginación de una API | [Código](Stack-Tecnologico/Php/informe.php) |
| <img src="recursos/Rust.svg" width="32" alt=""> | [Rust](Stack-Tecnologico/Rust/Guia_Completa_Rust.md) | Validar destinos TCP sin conectar | [Código](Stack-Tecnologico/Rust/informe.rs) |
| <img src="recursos/PowerShell.svg" width="32" alt=""> | [PowerShell](Stack-Tecnologico/PowerShell/Guia_Completa_PowerShell.md) | Auditar reglas de un inventario | [Código](Stack-Tecnologico/PowerShell/informe.ps1) |
| <img src="recursos/Sql.svg" width="32" alt=""> | [SQL con SQLite](Stack-Tecnologico/Sql/Guia_Completa_SQL.md) | Detectar errores por servicio | [Código](Stack-Tecnologico/Sql/informe.sql) |
| <img src="recursos/MongoDB.svg" width="32" alt=""> | [MongoDB](Stack-Tecnologico/MongoDB/Guia_Completa_MongoDB.md) | Resumir incidencias sin guardar datos | [Código](Stack-Tecnologico/MongoDB/informe.js) |

## Primer día

1. Instala Git y Python 3.10 o posterior. Las instrucciones de terminal suponen Bash en Linux, macOS o WSL. Assembly requiere Linux x86-64.
2. Abre una terminal en una carpeta de trabajo y descarga la rama. Si ya tienes una copia actualizada, entra en su raíz y pasa a la prueba.
3. Antes de modificar una entrada, escribe en papel qué salida esperas y por qué.

```bash
# --branch elige la rama. --single-branch limita la descarga a su historial.
git clone --branch Conocimento_de_lenguajes_ --single-branch https://github.com/joretopa7-stack/Theory-and-Real-World-Projects.git
# Entra en la copia que acaba de crear Git.
cd Theory-and-Real-World-Projects
# Ejecuta original, A y B de Python. Se detiene si una salida difiere.
python3 verificar.py Python
# Puedes seleccionar varias carpetas en el mismo orden que quieras probar.
python3 verificar.py Bash Python Sql
```

Para Sql, Python debe incluir SQLite 3.37 o posterior. Las demás guías indican el entorno correspondiente. Para MongoDB inicia antes un servidor de laboratorio en loopback. Las herramientas de ampliación como JUnit, pytest o ShellCheck son opcionales para el ejercicio resuelto.

### Cómo funciona el verificador

[verificar.py](verificar.py) lee [casos.json](casos.json). Cada fila contiene la ruta, el comando, la salida original, el fragmento que se reemplaza y dos pares de sustitución y resultado. El verificador copia el código a una carpeta temporal, cambia solo ese fragmento y compara la salida exacta salvo el salto final. Para SQLite ejecuta el SQL en memoria y omite las directivas de consola. Revisa los comandos antes de ejecutar casos modificados por terceros. Las carpetas temporales aíslan archivos, pero los programas conservan los permisos de tu usuario.

### Herramientas y recursos

- [Git](https://git-scm.com/book/es/v2) para revisar cambios y crear una rama por ejercicio.
- [VS Code](https://code.visualstudio.com/docs) para editar en UTF-8 y abrir una terminal en el proyecto.
- [curl](https://curl.se/docs/manpage.html) y [Wireshark](https://www.wireshark.org/docs/) para estudiar solicitudes y capturas propias.
- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) para convertir controles defensivos en pruebas verificables.

Los iconos locales proceden de [Devicon](https://github.com/devicons/devicon) bajo [licencia MIT](recursos/LICENSE-devicon). SQL usa el icono de SQLite. El distintivo ASM se creó para esta guía. Las marcas pertenecen a sus respectivos titulares.
