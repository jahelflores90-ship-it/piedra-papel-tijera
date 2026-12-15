"""Punto de entrada: python main.py"""
from juego.controlador import ejecutar

if __name__ == "__main__":
    try:
        ejecutar()
    except (KeyboardInterrupt, EOFError):
        print("\nJuego cerrado.")
