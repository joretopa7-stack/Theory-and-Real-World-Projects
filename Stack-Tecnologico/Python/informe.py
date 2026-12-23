# def inicia una función. La anotación describe una lista de enteros.
def tasa(codigos: list[int]) -> float:
    # Una lista vacía es falsa. Sin muestras no hay porcentaje.
    if not codigos:
        raise ValueError("sin muestras")
    # for extrae cada valor. any termina en el primer dato inválido.
    if any(type(c) is not int or not 100 <= c <= 599 for c in codigos):
        raise ValueError("estado inválido")
    # El generador entrega un 1 por cada coincidencia. sum los acumula.
    fallos = sum(1 for c in codigos if 500 <= c < 600)
    # len cuenta todos los elementos. / produce división real.
    return 100 * fallos / len(codigos)

# Esta condición evita ejecutar la demostración al importar el módulo.
if __name__ == "__main__":
    muestra = [200, 503, 404, 500, 204]
    # .1f redondea a un decimal para mostrarlo, sin alterar el cálculo.
    print(f"{tasa(muestra):.1f}%")
