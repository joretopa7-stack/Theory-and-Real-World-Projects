<img src="../../recursos/PowerShell.svg" width="78" alt="PowerShell">

# PowerShell · Ruta de aprendizaje

[Inicio](../../README.md) · [Antes de programar](../../Desde-cero.md) · [Herramientas profesionales](../../Herramientas.md)

PowerShell ejecuta órdenes y permite pasar objetos con propiedades entre ellas. Antes de usar una tubería, aprende a guardar una colección y a recorrer los elementos por su nombre.

## Elige el documento que corresponde a tu nivel

### [Trainee](01-Trainee.md)

Lee y modifica tu primer programa, [archivo de inicio](inicio.ps1). Crea objetos con propiedades Nombre y Tiempo. Usa Where-Object para conservar tiempos mayores de cien y Select-Object para elegir las columnas que se ven.

### [Junior](02-Junior.md)

Auditar reglas de un inventario. Sigue el [código comentado](informe.ps1) línea por línea, comprueba límites y ejecuta tres pruebas.

### [Intermedio](03-Intermedio.md)

Comparador de inventarios. Importa dos CSV sintéticos. Normaliza tipos y compara por nombre, dirección, protocolo y puerto. Registra filas rechazadas aparte de las reglas nuevas o eliminadas.

### [Senior](04-Senior.md)

Diseña una auditoría distribuida de solo lectura. Distingue una máquina sin datos de una máquina sin cambios y decide cómo retener informes sin exponer información de red.

## Qué practicarás por especialidad

- **QA y automatización.** Con Pester comprueba inventarios vacíos, duplicados y cambios de una sola propiedad.
- **Desarrollo backend.** Con ConvertTo-Json preserva los booleanos y publica el resultado como contrato de datos para otro proceso.
- **Ciberseguridad defensiva.** Con PSScriptAnalyzer revisa el script y demuestra que no contiene instrucciones para modificar el firewall.
- **Redes y diagnóstico.** Con Get-Member verifica tipos y con Compare-Object contrasta protocolo y dirección antes de concluir que dos reglas son equivalentes.

Los niveles son orientativos. Para empezar desde cero sigue [Trainee](01-Trainee.md) y elige un solo perfil.
