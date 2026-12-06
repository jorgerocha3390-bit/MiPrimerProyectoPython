import unittest
from matematicas import area_circulo, perimetro_circulo, es_primo, factorial
from validaciones import puede_votar, es_palindromo, es_email_valido

class TestFunciones(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(area_circulo(1), 3.1416, places=2)
    def test_perimetro(self):
        self.assertAlmostEqual(perimetro_circulo(1), 6.2831, places=2)
    def test_primo(self):
        self.assertTrue(es_primo(7))
        self.assertFalse(es_primo(8))
    def test_factorial(self):
        self.assertEqual(factorial(5), 120)
    def test_votar(self):
        self.assertTrue(puede_votar(18))
        self.assertFalse(puede_votar(17))
    def test_palindromo(self):
        self.assertTrue(es_palindromo("Anita lava la tina"))
    def test_email(self):
        self.assertTrue(es_email_valido("jorge@gmail.com"))
        self.assertFalse(es_email_valido("jorge@@gmail"))

if __name__ == "__main__":
    unittest.main()