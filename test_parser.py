
# ============================================================
# PRUEBAS UNITARIAS DEL PARSER
# ============================================================

# Librería de Python para realizar pruebas automáticas.
import unittest

# Importamos nuestra función personalizada.
from parser import validar_vinetas


class TestParser(unittest.TestCase):

    # PRUEBA 1: Aceptar exactamente tres viñetas.
    def test_tres_vinetas(self):

        texto = "- Idea 1\n- Idea 2\n- Idea 3"

        resultado = validar_vinetas(texto)

        self.assertEqual(resultado, texto)


    # PRUEBA 2: Rechazar dos viñetas.
    def test_dos_vinetas(self):

        texto = "- Idea 1\n- Idea 2"

        with self.assertRaises(ValueError):
            validar_vinetas(texto)


    # PRUEBA 3: Rechazar cuatro viñetas.
    def test_cuatro_vinetas(self):

        texto = "- Idea 1\n- Idea 2\n- Idea 3\n- Idea 4"

        with self.assertRaises(ValueError):
            validar_vinetas(texto)


    # PRUEBA 4: Rechazar una introducción adicional.
    def test_texto_adicional(self):

        texto = "Aquí tienes el resumen:\n- Idea 1\n- Idea 2\n- Idea 3"

        with self.assertRaises(ValueError):
            validar_vinetas(texto)


    # PRUEBA 5: Normalizar diferentes símbolos.
    def test_normalizacion(self):

        texto = "– Idea 1\n− Idea 2\n• Idea 3"

        resultado = validar_vinetas(texto)

        esperado = "- Idea 1\n- Idea 2\n- Idea 3"

        self.assertEqual(resultado, esperado)


# Ejecutamos todas las pruebas unitarias.
if __name__ == "__main__":
    unittest.main(verbosity=2)
