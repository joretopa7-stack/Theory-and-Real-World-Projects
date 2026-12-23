#!/usr/bin/env bash
# -u detecta variables sin definir. pipefail conserva los fallos en tuberías.
set -u -o pipefail
# Sin espacios alrededor de =. Cada variable empieza en cero.
ok=0 espera=0 otros=0
# Cada palabra tras in se asigna a estado en una vuelta.
for estado in 0 124 2 0; do
  # case selecciona el primer patrón que coincide con el texto.
  case "$estado" in
    0)   ((ok += 1)) ;;      # El comando terminó correctamente.
    124) ((espera += 1)) ;;  # GNU timeout suele usar 124 al vencer.
    *)   ((otros += 1)) ;;   # * recoge cualquier otro texto.
  esac
done
# El formato es constante. Cada %d consume un entero en orden.
printf 'ok=%d espera=%d otros=%d\n' "$ok" "$espera" "$otros"
