def pregunta_02():
    """
    Cuente cuántos registros hay para cada letra de la primera columna
    (`letter`). Retorne una lista de tuplas `(letra, cantidad)` ordenada
    alfabéticamente por la letra.

    Ejemplo del formato de la respuesta:

        [("A", 8), ("B", 7), ("C", 5), ...]
    """
    import gzip

    register = {}

    with gzip.open("data/data.csv.gz", "rt") as archive:
        for line in archive:
            column = line.split("\t")
            letter = column[0]
            if letter in register:
                register[letter] += 1
            else: 
                register[letter] = 1 

    parther = register.items()

    return (sorted(parther))

