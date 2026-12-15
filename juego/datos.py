"""Capa de datos: jugadas válidas, reglas y marcador (en memoria)."""

# Jugadas válidas, en el orden del menú
JUGADAS = ("piedra", "papel", "tijera")

# Cada clave le gana a su valor
REGLAS = {"piedra": "tijera", "papel": "piedra", "tijera": "papel"}


def nuevo_marcador():
    """Devuelve un marcador en cero."""
    return {"victorias": 0, "derrotas": 0, "empates": 0}
