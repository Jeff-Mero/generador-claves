# Guía (MacBook) y lista de capturas

## 0. Preparación
Crea en GitHub un repositorio `generador-claves` marcando "Add a README".
Descomprime el proyecto y, en Terminal:

    git clone https://github.com/TU_USUARIO/generador-claves.git repo
    cd repo
    git checkout -b feature/pipeline
    cp -R ~/Downloads/generador-claves/. .

Si git o python3 no están instalados: `xcode-select --install`.

## 1. Aplicación
    python3 -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    python3 -m app 16
    python3 -m app 3
    python3 -m pytest -v
    ./scripts/build.sh && ./scripts/deploy.sh

- [ ] C1: estructura (`find . -type f -not -path './.git/*' -not -path './.venv/*'`)
- [ ] C2: código de app/generador.py y tests/test_generador.py
- [ ] C3: ejecución local (clave válida y error con 3)
- [ ] C4: pruebas, build y deploy locales

## 2. Repositorio (commits separados)
    git add app requirements.txt .gitignore GUIA.md && git commit -m "feat: generador de contraseñas"
    git add tests && git commit -m "test: casos correcto, límite e inválido"
    git add scripts .github && git commit -m "ci: pipeline build, test y deploy"
    git push -u origin feature/pipeline

- [ ] C5: página principal del repositorio
- [ ] C6: rama feature/pipeline
- [ ] C7: historial (`git log --oneline --graph`)

## 3 y 4. Etapas y ejecución automática
El push activa el pipeline (pestaña Actions).

- [ ] C8: archivo pipeline.yml (disparadores y needs)
- [ ] C9: log de Build
- [ ] C10: log de Test
- [ ] C11: log de Deploy con "despliegue EXITOSO"

Commit nuevo para demostrar el disparador:

    echo "Pipeline activado por push." >> README.md
    git commit -am "docs: demostrar disparador automático" && git push

- [ ] C12: ejecución creada por ese push (se ve el evento y el commit)

## 5. Éxito, fallo y recuperación
- [ ] C13 (éxito): resumen con las tres etapas en verde

Fallo:

    printf '\n\ndef test_fallo_temporal():\n    assert len(generar(10)) == 11\n' >> tests/test_generador.py
    git commit -am "test: fallo temporal" && git push

- [ ] C14: resumen con Test en rojo y Deploy omitido (skipped)
- [ ] C15: log del error de la prueba

Recuperación:

    git revert --no-edit HEAD && git push

- [ ] C16 (recuperado): las tres etapas en verde
- [ ] C17: lista de Actions con éxito, fallo y recuperación

## Informe
Nombre: Apellido_Nombre_Actividad_CICD.pdf. Incluye portada, descripción,
capturas, enlace al repositorio y a las ejecuciones, y conclusión.
Puedes abrir un Pull Request hacia main como evidencia adicional.
