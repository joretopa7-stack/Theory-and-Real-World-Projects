"""Pruebas de salida con entradas alternativas en directorios temporales."""
import argparse
import json
import shlex
import sqlite3
import subprocess
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
CASOS = json.loads((RAIZ / "casos.json").read_text(encoding="utf-8"))


def ejecutar(ruta, fuente, comando):
    # SQL se ejecuta en memoria mediante el módulo estándar de Python.
    if ruta.suffix == ".sql":
        sql = "\n".join(s for s in fuente.splitlines() if not s.startswith("."))
        inicio, consulta = sql.split("SELECT", 1)
        conexion = sqlite3.connect(":memory:")
        try:
            conexion.executescript(inicio)
            filas = conexion.execute("SELECT" + consulta)
            return "\n".join(",".join(map(str, fila)) for fila in filas)
        finally:
            conexion.close()

    # Cada variante compila y ejecuta una copia sin alterar el original.
    with tempfile.TemporaryDirectory() as directorio:
        (Path(directorio) / ruta.name).write_text(fuente, encoding="utf-8")
        for paso in comando.split(" && "):
            # Se pasan argumentos separados y se detiene al primer fallo.
            proceso = subprocess.run(shlex.split(paso), cwd=directorio,
                                     stdout=subprocess.PIPE, check=True,
                                     timeout=120, encoding="utf-8")
        return proceso.stdout.rstrip("\n")


def verificar(nombre):
    archivo, comando, base, dato, a, esperado_a, b, esperado_b = CASOS[nombre]
    ruta = RAIZ / archivo
    fuente = ruta.read_text(encoding="utf-8")
    if fuente.count(dato) != 1:
        raise ValueError(f"{nombre}: actualiza el dato de prueba en casos.json")
    for etiqueta, valor, esperado in [
        ("original", dato, base), ("A", a, esperado_a), ("B", b, esperado_b)
    ]:
        salida = ejecutar(ruta, fuente.replace(dato, valor), comando)
        if salida != esperado:
            raise AssertionError(f"{nombre} {etiqueta}: {salida!r} != {esperado!r}")
        print(f"OK {nombre} {etiqueta}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tecnologias", nargs="+", choices=sorted(CASOS))
    for nombre in parser.parse_args().tecnologias:
        verificar(nombre)
