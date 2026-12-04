def pregunta_09():
    """
    Cuente cuántas veces aparece cada clave en la quinta columna (`metrics`)
    de todo el archivo. Retorne un diccionario `{clave: cantidad}` con las
    claves en orden alfabético.

    Ejemplo del formato de la respuesta:

        {"aaa": 13, "bbb": 16, "ccc": 23, ...}
    """
    import gzip

    register = {}

    with gzip.open("data/data.csv.gz", "rt") as archive:
        for line in archive:

            column = line.split("\t")
            metrics = column[4].strip().split(",")
            

            for metric in metrics:
                key, value = metric.split(":")

                if (key not in register):
                    register[key] = 1
                else:
                    register[key] += 1

    return (dict(sorted(register.items())))


    
    
