import unittest

from juego import datos, logica


class PruebasLogica(unittest.TestCase):
    def test_nueve_combinaciones(self):
        esperado = {
            ("piedra", "piedra"): "empate", ("piedra", "papel"): "pierde",
            ("piedra", "tijera"): "gana", ("papel", "piedra"): "gana",
            ("papel", "papel"): "empate", ("papel", "tijera"): "pierde",
            ("tijera", "piedra"): "pierde", ("tijera", "papel"): "gana",
            ("tijera", "tijera"): "empate",
        }
        for (j, c), r in esperado.items():
            self.assertEqual(logica.evaluar(j, c), r, (j, c))

    def test_validacion(self):
        self.assertEqual(logica.validar_jugada(" Papel "), "papel")
        self.assertEqual(logica.validar_jugada("3"), "tijera")
        for malo in ("", "4", "roca"):
            self.assertIsNone(logica.validar_jugada(malo))

    def test_computador(self):
        for _ in range(100):
            self.assertIn(logica.generar_jugada(), datos.JUGADAS)

    def test_marcador(self):
        m = datos.nuevo_marcador()
        for r in ("gana", "gana", "pierde", "empate"):
            logica.actualizar_marcador(m, r)
        self.assertEqual(m, {"victorias": 2, "derrotas": 1, "empates": 1})


if __name__ == "__main__":
    unittest.main()
