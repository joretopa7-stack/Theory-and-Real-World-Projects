"""Pruebas unitarias y de integración con un puerto asignado por el sistema."""
import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from http.client import HTTPConnection
from http.server import HTTPServer
from threading import Thread

from servicio import Servicio, resolver


class Contrato(unittest.TestCase):
    def test_resumen(self):
        # Verifica todos los grupos y comprueba que 404 no se cuenta como 5xx.
        self.assertEqual(resolver("/resumen"), (200, {
            "api": {"total": 3, "fallos": 2},
            "web": {"total": 1, "fallos": 0},
        }))

    def test_ruta_exacta(self):
        # Una barra final cambia el contrato de este servidor.
        self.assertEqual(resolver("/salud/")[0], 404)

    def test_red_y_privacidad(self):
        # Captura ambos canales para detectar fugas por el registro por defecto.
        registro = io.StringIO()
        with redirect_stdout(registro), redirect_stderr(registro):
            with HTTPServer(("127.0.0.1", 0), Servicio) as servidor:
                servidor.timeout = 3
                hilo = Thread(target=servidor.handle_request)
                hilo.start()  # Procesará solo la petición de esta prueba.
                cliente = HTTPConnection(*servidor.server_address, timeout=3)
                try:
                    cliente.request("GET", "/salud?nota=PRUEBA_LOCAL")
                    respuesta = cliente.getresponse()
                    datos = respuesta.read()
                    self.assertEqual(respuesta.status, 200)
                    self.assertEqual(json.loads(datos), {"ok": True})
                    self.assertEqual(int(respuesta.getheader("Content-Length")), len(datos))
                    self.assertEqual(respuesta.getheader("Cache-Control"), "no-store")
                finally:
                    cliente.close()
                    hilo.join()
        self.assertNotIn("PRUEBA_LOCAL", registro.getvalue())
        self.assertIn("GET estado=200", registro.getvalue())


if __name__ == "__main__":
    unittest.main()
