def pregunta_03():
    """
    Sume los valores de la segunda columna (`value`) para cada letra de la
    primera columna (`letter`). Retorne una lista de tuplas `(letra, suma)`
    ordenada alfabéticamente por la letra.

    Ejemplo del formato de la respuesta:

        [("A", 53), ("B", 36), ("C", 27), ...]
    """

    import gzip

    register = {}

    with gzip.open("data/data.csv.gz", "rt") as archive:
        for line in archive:

            column = line.split("\t")
            letter = column[0]
            value = int(column[1])

            if (letter not in register):
                register[letter] = value
            else:
                register[letter] += value

    parther = register.items()

    return (sorted(parther))