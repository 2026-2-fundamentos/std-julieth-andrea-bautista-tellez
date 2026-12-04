def pregunta_08():
    """
    Repita la pregunta 7, pero ahora cada lista de letras debe contener cada
    letra una sola vez y estar ordenada alfabéticamente. Retorne una lista de
    tuplas `(valor, letras)` ordenada por el valor.

    Ejemplo del formato de la respuesta:

        [(0, ["C"]), (1, ["B", "E"]), (2, ["A", "E"]), ...]
    """

    import gzip

    register = {}
    result =[]

    with gzip.open("data/data.csv.gz", "rt") as archive:

        for line in archive:

            column = line.split("\t")
            value = int(column[1])
            letter = column[0]

            if (value not in register):
                register[value] = [letter]
            else:
                if letter not in (register[value]):
                    register[value].append(letter)
    

    for key, lista in sorted(register.items()):
        result.append((key, sorted(lista)))
    
    return result

