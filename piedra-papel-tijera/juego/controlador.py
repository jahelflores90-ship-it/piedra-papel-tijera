"""Controlador del juego: coordina las capas y repite el ciclo."""
from juego import datos, interfaz, logica


def jugar_ronda(marcador):
    """Ejecuta una ronda completa, según el diagrama de flujo."""
    jugada = logica.validar_jugada(interfaz.pedir_jugada())
    while jugada is None:  # se repite hasta que la jugada sea válida
        interfaz.mostrar_error("jugada no válida, intenta de nuevo.")
        jugada = logica.validar_jugada(interfaz.pedir_jugada())

    computador = logica.generar_jugada()
    resultado = logica.evaluar(jugada, computador)
    logica.actualizar_marcador(marcador, resultado)
    interfaz.mostrar_resultado(jugada, computador, resultado, marcador)


def ejecutar():
    """Menú principal del juego."""
    marcador = datos.nuevo_marcador()
    while True:
        interfaz.mostrar_menu()
        opcion = interfaz.pedir_opcion()
        if opcion == "1":
            jugar_ronda(marcador)
            if not interfaz.pedir_otra_ronda():  # "No" termina el juego
                break
        elif opcion == "2":
            interfaz.mostrar_marcador(marcador)
        elif opcion == "3":
            break
        else:
            interfaz.mostrar_error("opción no válida.")
    print("\nResultado final:")
    interfaz.mostrar_marcador(marcador)
    print("¡Gracias por jugar!")
