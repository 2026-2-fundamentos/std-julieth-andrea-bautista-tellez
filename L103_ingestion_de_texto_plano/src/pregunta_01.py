def pregunta_01():
    """
    El archivo `data/clusters_report.txt` es un reporte de clústeres de
    palabras clave pensado para ser leído por una persona, no por un programa:
    los encabezados ocupan varias líneas, las columnas están alineadas con
    espacios y la lista de palabras clave de un clúster continúa en las líneas
    siguientes.

    Su tarea es convertir ese reporte en un DataFrame de Pandas con una fila
    por clúster y las columnas:

    - `cluster`: número del clúster, como entero.
    - `cantidad_de_palabras_clave`: como entero.
    - `porcentaje_de_palabras_clave`: como número decimal; por ejemplo, el
      texto `15,9 %` debe quedar como `15.9`.
    - `principales_palabras_clave`: todas las palabras clave del clúster en un
      solo texto, separadas por una coma y un único espacio.

    Retorne el DataFrame.

    Ejemplo del formato de la respuesta (se omite la última columna):

           cluster  cantidad_de_palabras_clave  porcentaje_de_palabras_clave
        0        1                         105                          15.9
        1        2                         102                          15.4
        ...
    """

    import re

    import pandas as pd

    with open("data/clusters_report.txt", encoding="utf-8") as file:
        lines = file.read().splitlines()

    # Una fila de clúster empieza con: número, cantidad y porcentaje
    pattern = re.compile(r"^\s*(\d+)\s+(\d+)\s+(\d+,\d+)\s*%\s+(.*)$")
    rows = []

    for line in lines:
        match = pattern.match(line)
        if match:
            cluster, amount, percentage, words = match.groups()
            rows.append(
                [int(cluster), int(amount), float(percentage.replace(",", ".")), words]
            )
        elif rows and line.strip():
            # Continuación de las palabras clave del clúster anterior
            rows[-1][3] += " " + line

    for row in rows:
        text = " ".join(row[3].split()).rstrip(".")
        row[3] = ", ".join(word.strip() for word in text.split(","))

    return pd.DataFrame(
        rows,
        columns=[
            "cluster",
            "cantidad_de_palabras_clave",
            "porcentaje_de_palabras_clave",
            "principales_palabras_clave",
        ],
    )
