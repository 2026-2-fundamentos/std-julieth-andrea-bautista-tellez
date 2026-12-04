def pregunta_06():
    """
    La quinta columna (`metrics`) contiene pares `clave:valor` separados por
    comas. Para cada clave, encuentre el valor mínimo y el valor máximo que
    aparecen en todo el archivo. Retorne una lista de tuplas
    `(clave, mínimo, máximo)` ordenada alfabéticamente por la clave.

    Observe que el orden es mínimo y luego máximo, al contrario de la
    pregunta 5.

    Ejemplo del formato de la respuesta:

        [("aaa", 1, 9), ("bbb", 1, 9), ...]
    """

    import gzip

    register = {}
    result = []

    with gzip.open("data/data.csv.gz", "rt") as archive:
        for line in archive:

            column = line.split("\t")
            metrics = column[4].strip().split(",")
            

            for metric in metrics:
                key, value = metric.split(":")
                value = int(value)

                if (key not in register):
                    register[key] = [value, value]
                else:
                    register[key][0] = min(value, register[key][0])
                    register[key][1] = max(value, register[key][1])

    for letter, value in sorted(register.items()):
        result.append((letter, value[0], value[1]))


    return (result)

