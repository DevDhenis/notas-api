import unittest

from app import calcular_promedio, estado, validar_notas


class PruebasNotas(unittest.TestCase):
    def test_promedio(self):
        self.assertEqual(calcular_promedio([14, 16, 12, 18]), 15.0)

    def test_estado_aprobado(self):
        self.assertEqual(estado(11), "aprobado")

    def test_notas_fuera_de_rango(self):
        self.assertIsNone(validar_notas("12,25"))


if __name__ == "__main__":
    unittest.main()
