#!/usr/bin/env bash
# Despliegue simulado: copia el artefacto a producción y lo ejecuta desde allí
set -euo pipefail
test -f dist/generador.pyz || { echo "ERROR: no existe el artefacto del Build"; exit 1; }
rm -rf produccion
mkdir -p produccion
cp dist/generador.pyz produccion/
cd produccion
clave=$(python3 generador.pyz 16)
if [ "${#clave}" -ne 16 ]; then
  echo "RESULTADO: ERROR en el despliegue"
  exit 1
fi
ls -l
echo "Clave de prueba generada: $clave"
echo "RESULTADO: despliegue EXITOSO"
