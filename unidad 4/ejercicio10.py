import unittest
"""convertir grados celcius a farengheit"""
def celcius_a_farengheit(celcius):
    return celcius*9/5+32
    class PruevaTemperatura(unittest.TestCase):
        def test_cero_grados(self):
            self.assertEqual(celcius_a_farengheit(0),32)
        def test_temperatura_decimal(self):
            self.assertAlmostEqual(celcius a farengheit())    