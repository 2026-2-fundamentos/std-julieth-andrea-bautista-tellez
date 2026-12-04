def pregunta_05():
    """
    Para cada letra de la primera columna (`letter`), encuentre el valor
    máximo y el valor mínimo de la segunda columna (`value`). Retorne una lista
    de tuplas `(letra, máximo, mínimo)` ordenada alfabéticamente por la letra.

    Ejemplo del formato de la respuesta:

        [("A", 9, 2), ("B", 9, 1), ...]
    """

    import gzip

    register = {}
    result = []

    with gzip.open("data/data.csv.gz", "rt") as archive:
        for line in archive:

            column = line.split("\t")
            letter = column[0]
            value = int(column[1])

            if letter not in register:
                register[letter] = [value,value]
            else:
                register[letter][0] = max(register[letter][0], value)
                register[letter][1] = min(value, register[letter][1])
    
    for letter, value in sorted(register.items()):
        result.append((letter, value[0], value[1]))

    return (result)
