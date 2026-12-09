"""
test_charfun.py
Pruebas unitarias de la función esPalindromo (charfun.py) con unittest.

Ejecución:  python -m unittest -v test_charfun.py
"""
import unittest

from src.modulo1.charfun import esPalindromo


class TestEsPalindromo(unittest.TestCase):
    """Batería de pruebas para esPalindromo."""

    # Para añadir más pruebas basta con añadir una tupla a cada lista:
    # (entrada, resultado_esperado)

    CASOS_PALINDROMOS = [
        ("ana", True),
        ("Ana", True),
        ("reconocer", True),
        ("a", True),                                # un solo carácter
        ("aa", True),
        ("12321", True),                            # números
        ("Anita lava la tina", True),               # espacios
        ("Dábale arroz a la zorra el abad", True),  # tildes
        ("Átale, demoníaco Caín, o me delata", True),  # tildes y comas
        ("¿Acaso hubo búhos acá?", True),           # signos y diéresis/tildes
        ("A man, a plan, a canal: Panama", True),   # inglés
        ("Güeg", False),
        ("  ana  ", True),                          # espacios extremos
        ("a\tn\na", True),                          # tabuladores y saltos
        ("Ñoño", False),
        ("ñandú ú dnañ", True),                     # la ñ se conserva
    ]

    CASOS_NO_PALINDROMOS = [
        ("hola", False),
        ("python", False),
        ("ab", False),
        ("Esto no es un palíndromo", False),
        ("12345", False),
        ("anaa", False),
        ("ñana", False),                            # ñ distinta de n
        ("canal", False),
    ]

    CASOS_LIMITE = [
        ("", False),                                # vacía
        (" ", False),                               # solo espacio
        ("     ", False),
        ("!!!", False),                             # solo puntuación
        ("¿?¡!", False),
        ("...,,,;;;", False),
    ]

    def _comprobar(self, casos):
        """Ejecuta todos los casos con subTest para ver cada fallo."""
        for entrada, esperado in casos:
            with self.subTest(entrada=entrada):
                self.assertEqual(esPalindromo(entrada), esperado)

    def test_frases_palindromas(self):
        self._comprobar(self.CASOS_PALINDROMOS)

    def test_frases_no_palindromas(self):
        self._comprobar(self.CASOS_NO_PALINDROMOS)

    def test_casos_limite(self):
        self._comprobar(self.CASOS_LIMITE)

    def test_mayusculas_minusculas_equivalentes(self):
        for texto in ("Reconocer", "RECONOCER", "reconocer", "ReCoNoCeR"):
            with self.subTest(texto=texto):
                self.assertEqual(esPalindromo(texto), True)

    def test_tildes_no_cambian_resultado(self):
        self.assertEqual(esPalindromo("Sé verlas al revés"), True)
        self.assertEqual(esPalindromo("Se verlas al reves"), True)

    def test_devuelve_booleano(self):
        for entrada in ("ana", "hola", ""):
            with self.subTest(entrada=entrada):
                self.assertIsInstance(esPalindromo(entrada), bool)

    def test_cadena_muy_larga(self):
        self.assertEqual(esPalindromo("a" * 100000), True)
        self.assertEqual(esPalindromo("a" * 100000 + "b"), False)

    def test_entradas_de_tipo_incorrecto(self):
        """Un mal uso de la función debe lanzar TypeError, no fallar mal."""
        for entrada in (None, 123, 12.5, True, ["a", "n", "a"],
                        ("ana",), {"a": 1}, b"ana"):
            with self.subTest(entrada=entrada):
                with self.assertRaises(TypeError):
                    esPalindromo(entrada)


if __name__ == "__main__":
    unittest.main(verbosity=2)
