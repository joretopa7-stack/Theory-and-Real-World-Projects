<img src="../../recursos/Rust.svg" width="78" alt="Rust">

# Rust · Ruta de aprendizaje

[Inicio](../../README.md) · [Antes de programar](../../Desde-cero.md) · [Herramientas profesionales](../../Herramientas.md)

Rust comprueba los tipos y el acceso a los datos al compilar. Una variable es inmutable de forma predeterminada. Para cambiar un contador necesitas declararlo expresamente.

## Elige el documento que corresponde a tu nivel

### [Trainee](01-Trainee.md)

Lee y modifica tu primer programa, [archivo de inicio](inicio.rs). Escribe una función que tome prestado un segmento de enteros con &[i32]. Compara Option para ausencia con Result para explicar errores.

### [Junior](02-Junior.md)

Validar destinos TCP sin conectar. Sigue el [código comentado](informe.rs) línea por línea, comprueba límites y ejecuta tres pruebas.

### [Intermedio](03-Intermedio.md)

Configuración tipada de destinos. Usa un enum para distinguir ausencia, formato, rango y permiso. Convierte a NonZeroU16 solo después del análisis y conserva el error original para diagnóstico interno.

### [Senior](04-Senior.md)

Compara rechazar toda la configuración con activar únicamente reglas correctas. Define cómo conservar la última configuración válida y cómo informar de una nueva versión rechazada.

## Qué practicarás por especialidad

- **QA y automatización.** Con cargo test prueba cada variante de error y confirma que ninguna entrada inesperada termina en pánico.
- **Desarrollo backend.** Con Serde separa la estructura de entrada de la configuración validada que usa el servicio.
- **Ciberseguridad defensiva.** Con Clippy revisa llamadas que puedan provocar pánico y documenta por qué cada destino requiere una regla explícita.
- **Redes y diagnóstico.** Con SocketAddr muestra IPv4 e IPv6 y distingue la creación del objeto de la disponibilidad del servicio.

Los niveles son orientativos. Para empezar desde cero sigue [Trainee](01-Trainee.md) y elige un solo perfil.
