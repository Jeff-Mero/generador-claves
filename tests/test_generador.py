import string

import pytest

from app.generador import SIMBOLOS, generar


def test_caso_correcto():
    clave = generar(16)
    assert len(clave) == 16
    for grupo in (string.ascii_lowercase, string.ascii_uppercase, string.digits, SIMBOLOS):
        assert any(c in grupo for c in clave)


@pytest.mark.parametrize("longitud", [8, 64])
def test_caso_limite(longitud):
    assert len(generar(longitud)) == longitud


@pytest.mark.parametrize("longitud", [7, 65, -1, "doce", None])
def test_entrada_invalida(longitud):
    with pytest.raises(ValueError):
        generar(longitud)


def test_fallo_temporal():
    assert len(generar(10)) == 11
