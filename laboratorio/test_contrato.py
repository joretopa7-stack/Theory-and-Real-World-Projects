"""Pruebas para el taller. Solo usan la función local y datos inventados."""
import unittest

from servicio import resolver


class PruebasDelServicio(unittest.TestCase):
    def test_estados(self):
        # Cada pareja contiene una entrada y el resultado definido por el contrato.
        casos = [
            ("/salud", 200),
            ("/salud?nota=DEMO", 200),
            ("/salud/", 404),
            ("/otra?nota=DEMO", 404),
        ]
        for ruta, esperado in casos:
            # Si una fila falla, su nombre aparece en el informe.
            with self.subTest(ruta=ruta):
                estado, cuerpo = resolver(ruta)
                self.assertEqual(estado, esperado)
                # El texto de la petición no debe copiarse en la respuesta.
                self.assertNotIn("DEMO", str(cuerpo))

    def test_limites_de_negocio(self):
        # Separar las comprobaciones ayuda a localizar qué regla cambió.
        estado, resumen = resolver("/resumen")
        self.assertEqual(estado, 200)
        self.assertEqual(resumen["api"]["total"], 3)
        self.assertEqual(resumen["api"]["fallos"], 2)
        self.assertEqual(resumen["web"]["fallos"], 0)


if __name__ == "__main__":
    unittest.main()
