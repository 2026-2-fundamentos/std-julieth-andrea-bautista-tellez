def pregunta_12():
    """
    Para cada letra de la primera columna (`letter`), sume todos los valores
    numéricos de los pares `clave:valor` de la quinta columna (`metrics`).
    Retorne un diccionario `{letra: suma}` con las letras en orden alfabético.

    Ejemplo del formato de la respuesta:

        {"A": 177, "B": 187, "C": 114, ...}
    """
    import gzip

    results = {}

    with gzip.open("data/data.csv.gz", "rt") as archive:
        for line in archive:

            column = line.split("\t")

            letter = column[0]
            metrics = column[4].strip().split(",")
            
            for metric in metrics:
                key, value = metric.split(":")
                value = int(value)
                if letter not in results:
                    results[letter] = value
                else:
                    results[letter] += value
    return (dict(sorted(results.items())))
            
print(pregunta_12())

