"""Generador de contraseñas seguras."""
import secrets
import string

MINIMO, MAXIMO = 8, 64
SIMBOLOS = "!@#$%&*?-_"


def generar(longitud=12):
    """Devuelve una contraseña con minúscula, mayúscula, dígito y símbolo."""
    if not isinstance(longitud, int) or not MINIMO <= longitud <= MAXIMO:
        raise ValueError(f"La longitud debe ser un entero entre {MINIMO} y {MAXIMO}")
    grupos = [string.ascii_lowercase, string.ascii_uppercase, string.digits, SIMBOLOS]
    clave = [secrets.choice(g) for g in grupos]
    todos = "".join(grupos)
    clave += [secrets.choice(todos) for _ in range(longitud - len(clave))]
    secrets.SystemRandom().shuffle(clave)
    return "".join(clave)
