"""Capa de lógica: validar, generar, evaluar y controlar la ronda."""
import random

from juego.datos import JUGADAS, REGLAS

# También se aceptan los números del menú
ATAJOS = {"1": "piedra", "2": "papel", "3": "tijera"}


def validar_jugada(texto):
    """Devuelve la jugada normalizada o None si no es válida (RF3)."""
    texto = texto.strip().lower()
    texto = ATAJOS.get(texto, texto)
    if texto in JUGADAS:
        return texto
    return None


def generar_jugada():
    """Elige al azar la jugada del computador (RF4)."""
    return random.choice(JUGADAS)


def evaluar(jugador, computador):
    """Decide el resultado: 'gana', 'pierde' o 'empate' (RF5)."""
    if jugador == computador:
        return "empate"
    elif REGLAS[jugador] == computador:
        return "gana"
    else:
        return "pierde"


def actualizar_marcador(marcador, resultado):
    """Suma el resultado de la ronda al marcador."""
    claves = {"gana": "victorias", "pierde": "derrotas", "empate": "empates"}
    marcador[claves[resultado]] += 1
