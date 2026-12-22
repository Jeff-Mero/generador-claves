#!/usr/bin/env bash
# Compila y empaqueta la aplicación en dist/generador.pyz
set -euo pipefail
rm -rf dist build_tmp
python3 -m compileall -q app
mkdir -p dist build_tmp
cp -R app build_tmp/
find build_tmp -name __pycache__ -exec rm -rf {} +
python3 -m zipapp build_tmp -m "app.__main__:main" -o dist/generador.pyz
rm -rf build_tmp
test -s dist/generador.pyz
echo "Artefacto creado: dist/generador.pyz"
