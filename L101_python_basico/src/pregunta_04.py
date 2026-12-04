def pregunta_04():
    """
    Cuente cuántos registros hay en cada mes, usando la fecha de la tercera
    columna (`date`). Represente el mes como un texto de dos dígitos y retorne
    una lista de tuplas `(mes, cantidad)` ordenada por el mes.

    Ejemplo del formato de la respuesta:

        [("01", 3), ("02", 4), ("03", 2), ...]
    """

    import gzip

    register = {}

    with gzip.open("data/data.csv.gz", "rt") as archive:
        for line in archive:

            column = line.split("\t")

            date = column[2]
            month = (date.split("-"))[1]


            if (month not in register):
                register[month] = 1

            else:
                register[month] += 1

    parther = register.items()

    return (sorted(parther))

