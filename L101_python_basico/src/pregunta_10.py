def pregunta_10():
    """
    Para cada registro del archivo, en el mismo orden en que aparecen,
    retorne una tupla con la letra de la primera columna (`letter`), la
    cantidad de elementos de la cuarta columna (`codes`) y la cantidad de
    pares de la quinta columna (`metrics`). El resultado es una lista con una
    tupla por registro.

    Ejemplo del formato de la respuesta:

        [("E", 3, 5), ("A", 3, 4), ("B", 4, 4), ...]
    """

    import gzip

    results = []

    with gzip.open("data/data.csv.gz", "rt") as archive:
        for line in archive:

            column = line.split("\t")
            letter = column[0]
            cant_codes = len(column[3].split(","))
            metrics = len(column[4].split(","))

            results.append((letter, cant_codes, metrics ))

    return results
