<img src="../../recursos/Assembly.svg" width="78" alt="Assembly">

# Assembly x86-64 · Ruta de aprendizaje

[Inicio](../../README.md) · [Antes de programar](../../Desde-cero.md) · [Herramientas profesionales](../../Herramientas.md)

Una instrucción de máquina cambia un registro, lee memoria o solicita una operación del sistema. Antes de tratar bytes de red aprenderás a sumar dos números y a observar el resultado como estado del proceso en Linux x86-64.

## Elige el documento que corresponde a tu nivel

### [Trainee](01-Trainee.md)

Lee y modifica tu primer programa, [archivo de inicio](inicio.s). Distingue un registro de una dirección de memoria y compara el valor 5 con el carácter ASCII del dígito 5, que es 53.

### [Junior](02-Junior.md)

Interpretar un puerto en orden de red. Sigue el [código comentado](informe.s) línea por línea, comprueba límites y ejecuta tres pruebas.

### [Intermedio](03-Intermedio.md)

Decodificador como función de biblioteca. Define una interfaz System V x86-64 con puntero, tamaño disponible y un resultado que permita indicar error. Comprueba el tamaño antes de leer y deja la impresión a un programa C.

### [Senior](04-Senior.md)

Compara una rutina nativa con una implementación portable en C. Exige una ventaja medida que justifique mantener versiones por arquitectura y un mecanismo para seleccionar la versión portable.

## Qué practicarás por especialidad

- **QA y automatización.** Con GDB verifica los registros al inicio y al retorno y conserva una tabla de valores para las dos implementaciones.
- **Desarrollo backend.** Con GNU as y ld documenta símbolos y convención de llamada. Prueba el enlace desde un programa local.
- **Ciberseguridad defensiva.** Con readelf revisa permisos de segmentos y confirma que los datos de entrada permanecen en memoria de solo lectura.
- **Redes y diagnóstico.** Con Wireshark comprueba el orden alto y bajo de dos puertos distintos en una captura propia.

Los niveles son orientativos. Para empezar desde cero sigue [Trainee](01-Trainee.md) y elige un solo perfil.
