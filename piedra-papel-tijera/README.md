# Piedra, papel o tijera

**Integrante:** Patricio Jahel Flores Solórzano (Ingeniería en Sistemas, UIDE)
**Fecha:** 14 de diciembre de 2026

## Objetivo del sistema
Desarrollar un juego de consola en el que una persona juega piedra, papel o tijera contra el computador, aplicando diseño, estructuras lógicas y arquitectura por capas.

## Funcionalidades
- Menú: jugar ronda, ver marcador y salir.
- Validación de la jugada (palabra o número).
- Jugada del computador al azar.
- Determinación del ganador y marcador de victorias, derrotas y empates.
- Opción de jugar otra ronda o terminar.

## Cómo ejecutarlo
Requiere Python 3.8 o superior.

    python main.py
    python -m unittest

## Estructura
    main.py                 punto de entrada
    juego/interfaz.py       capa de presentación
    juego/controlador.py    capa de lógica: coordina la ronda
    juego/logica.py         capa de lógica: validar, generar, evaluar
    juego/datos.py          capa de datos (en memoria)
    tests/                  pruebas automáticas
    diagramas/              casos de uso, flujo y arquitectura

## Diagramas
![Casos de uso](diagramas/casos_de_uso.png)
![Diagrama de flujo](diagramas/diagrama_de_flujo.png)
![Arquitectura por capas](diagramas/arquitectura_capas.png)
