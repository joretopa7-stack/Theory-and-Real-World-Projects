"""Servicio de aprendizaje. Solo loopback y datos sintéticos."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit

# Solo se publican nombres de servicio y conteos. El inventario es fijo.
EVENTOS = {"api": [200, 500, 503], "web": [404]}


def resolver(destino):
    """Devuelve un par (estado HTTP, cuerpo) sin depender del servidor."""
    try:
        ruta = urlsplit(destino).path  # Descarta la consulta antes de clasificar.
    except ValueError:
        return 400, {"error": "ruta invalida"}
    if ruta == "/salud":
        return 200, {"ok": True}
    if ruta == "/resumen":
        # El total incluye cada respuesta. Un 404 pertenece a otra familia.
        return 200, {
            nombre: {"total": len(datos),
                     "fallos": sum(500 <= estado <= 599 for estado in datos)}
            for nombre, datos in EVENTOS.items()
        }
    return 404, {"error": "ruta desconocida"}  # No refleja texto del cliente.


class Servicio(BaseHTTPRequestHandler):
    def log_message(self, formato, *args):
        # Evita que el registro predeterminado imprima la URL completa.
        # En una aplicación real utiliza registros estructurados y mínimos.
        pass

    def do_GET(self):
        estado, cuerpo = resolver(self.path)
        datos = json.dumps(cuerpo, sort_keys=True).encode("utf-8")
        self.send_response(estado)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(datos)))  # Bytes, no caracteres.
        self.send_header("Cache-Control", "no-store")
        self.end_headers()  # Separa las cabeceras del cuerpo.
        self.wfile.write(datos)
        print(f"GET estado={estado}", flush=True)  # Solo valores controlados.


if __name__ == "__main__":
    # Loopback mantiene el ejercicio en la máquina local.
    with HTTPServer(("127.0.0.1", 8765), Servicio) as servidor:
        print("http://127.0.0.1:8765/salud", flush=True)
        try:
            servidor.serve_forever()
        except KeyboardInterrupt:  # Ctrl+C sale del bloque y cierra el socket.
            pass
