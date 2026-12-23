"""Cliente de aprendizaje para el servicio local. Usa solo la biblioteca estándar."""
from http.client import HTTPConnection
from time import perf_counter


def observar(ruta):
    # Prepara un cliente sin abrir aún la conexión. El límite se aplica al socket.
    cliente = HTTPConnection("127.0.0.1", 8765, timeout=3)
    inicio = perf_counter()  # Reloj para medir duraciones en segundos.
    try:
        cliente.request("GET", ruta)  # Abre la conexión y envía la petición.
        respuesta = cliente.getresponse()  # Lee estado y cabeceras.
        datos = respuesta.read()  # Lee los bytes de esta respuesta pequeña.
        ms = (perf_counter() - inicio) * 1000
        # Solo mostramos metadatos. El cuerpo y la consulta quedan fuera del informe.
        print(f"HTTP {respuesta.status} | {len(datos)} bytes | {ms:.2f} ms")
    except ConnectionRefusedError:
        print("Conexión rechazada. Comprueba el servidor y el puerto.")
    except TimeoutError:
        print("Tiempo de espera agotado. No se completó la operación.")
    finally:
        cliente.close()  # También se ejecuta si se produce una excepción.


if __name__ == "__main__":
    for destino in ["/salud?nota=DEMO", "/otra", "/resumen"]:
        observar(destino)
