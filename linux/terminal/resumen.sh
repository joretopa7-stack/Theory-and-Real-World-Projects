#!/bin/sh
# Contrato: un archivo de texto, un resumen en stdout y diagnosticos en stderr.
# No usamos opciones exclusivas de Bash para poder ejecutar tambien con ash y dash.
set -u
if [ "$#" -ne 1 ]; then
    printf '%s\n' 'Uso: sh resumen.sh archivo' >&2
    exit 2
fi
if [ ! -f "$1" ] || [ ! -r "$1" ]; then
    printf '%s\n' 'Se necesita un archivo regular legible.' >&2
    exit 2
fi

# La redireccion separa el nombre del archivo de las opciones y del programa awk.
# C fija las reglas de comparacion para etiquetas ASCII.
LC_ALL=C awk '
BEGIN { validos = fallos = lentos = descartes = 0 }
{
    sub(/\r$/, "")
    # Aceptamos tres campos, un servicio, un estado y una duracion de 0 a 60000.
    if (NF != 3 || $1 !~ /^[a-z]+$/ || $2 !~ /^[1-5][0-9][0-9]$/ ||
        $3 !~ /^[0-9]+$/ || length($3) > 5 || $3 + 0 > 60000) {
        descartes++
        next
    }
    validos++
    if ($2 + 0 >= 500) fallos++
    if ($3 + 0 > 250) lentos++
}
END {
    printf "validos=%d fallos=%d lentos=%d descartes=%d\n", validos, fallos, lentos, descartes
    if (!validos) exit 3
}' < "$1"
