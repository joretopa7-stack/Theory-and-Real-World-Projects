servicio='mi api'
intentos=2
siguiente=$((intentos + 1))
printf '%s intento %d\n' "$servicio" "$siguiente"
