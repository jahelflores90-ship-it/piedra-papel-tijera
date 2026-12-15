"""Capa de presentación: lo que el jugador ve y escribe en la consola."""

MENSAJES = {
    "gana": "¡Ganaste la ronda!",
    "pierde": "Gana el computador.",
    "empate": "Empate.",
}


def mostrar_menu():
    """Muestra las opciones principales (RF1)."""
    print("\n=== PIEDRA, PAPEL O TIJERA ===")
    print("1. Jugar ronda")
    print("2. Ver marcador")
    print("3. Salir")


def pedir_opcion():
    return input("Elige una opción: ").strip()


def pedir_jugada():
    """Lee la jugada del jugador (RF2)."""
    return input("Tu jugada (1 piedra, 2 papel, 3 tijera): ")


def pedir_otra_ronda():
    """Pregunta si se juega otra ronda (RF7)."""
    while True:
        respuesta = input("¿Jugar otra ronda? (s/n): ").strip().lower()
        if respuesta in ("s", "n"):
            return respuesta == "s"
        mostrar_error("Responde s o n.")


def mostrar_error(mensaje):
    print("Error:", mensaje)


def mostrar_marcador(marcador):
    print("Marcador -> Victorias: {victorias} | Derrotas: {derrotas} "
          "| Empates: {empates}".format(**marcador))


def mostrar_resultado(jugador, computador, resultado, marcador):
    """Muestra jugadas, resultado y marcador (RF6)."""
    print(f"Tú: {jugador}  |  Computador: {computador}")
    print(MENSAJES[resultado])
    mostrar_marcador(marcador)
