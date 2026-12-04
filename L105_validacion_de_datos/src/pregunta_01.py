def main():
    """
    Antes de limpiar o analizar un conjunto de datos, un analista debe
    documentar qué problemas tiene. En este laboratorio usted no va a limpiar
    `data/ventas.csv.gz`: va a construir un reporte de calidad que deje evidencia
    de sus problemas, tal como están en el archivo.

    Lea `data/ventas.csv.gz` sin modificar sus valores. Para trabajar con los
    encabezados, normalícelos: páselos a minúsculas, elimine los espacios al
    inicio y al final (y cualquier marca BOM) y reemplace los espacios
    internos por `_`. Las columnas requeridas son `supplier_id`, `supplier`,
    `country`, `city`, `purchase_date`, `amount`, `discount`, `weight`,
    `units`, `unit_price` y `contact_email`.

    Escriba el reporte en `submission/data_quality_report.json` con estas
    claves:

    - `row_count`: cantidad de filas de datos.
    - `column_count`: cantidad de columnas.
    - `missing_required_columns`: lista ordenada de columnas requeridas que no
      están en el archivo.
    - `unexpected_columns`: lista ordenada de columnas del archivo que no son
      requeridas.
    - `duplicate_row_count`: cantidad de filas idénticas a una fila anterior.
    - `duplicate_supplier_id_row_count`: cantidad de filas cuyo `supplier_id`
      aparece más de una vez (cuente todas esas filas, no solo las
      repetidas).
    - `missing_value_count_by_column`: diccionario con la cantidad de valores
      faltantes de cada columna. Considere faltantes las celdas vacías y las
      que contienen `N/A`.
    - `invalid_email_count`: cantidad de valores de `contact_email` que no
      tienen la forma `usuario@dominio.extension`.
    - `invalid_unit_count`: cantidad de valores numéricos de `units` que no son
      enteros positivos. Los valores faltantes no se cuentan aquí.
    - `country_values`: lista ordenada de los valores distintos de `country`,
      escritos exactamente como aparecen en el archivo.

    La función también debe retornar el reporte como un diccionario.

    Ejemplo del formato del reporte:

        {
          "row_count": 103,
          "column_count": 11,
          "missing_required_columns": [],
          ...
          "country_values": [" Colombia ", "CO", ...]
        }
    """

    import json
    from pathlib import Path

    import pandas as pd

    # Todo se lee como texto para no modificar los valores
    df = pd.read_csv(
        "data/ventas.csv.gz", dtype=str, keep_default_na=False, encoding="utf-8-sig"
    )
    df.columns = [
        "_".join(column.replace("\ufeff", "").strip().lower().split())
        for column in df.columns
    ]

    required = [
        "supplier_id", "supplier", "country", "city", "purchase_date", "amount",
        "discount", "weight", "units", "unit_price", "contact_email",
    ]
    missing = df.apply(lambda column: column.str.strip().isin(["", "N/A"]))
    valid_email = df["contact_email"].str.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+")
    units = pd.to_numeric(df["units"], errors="coerce").dropna()

    report = {
        "row_count": len(df),
        "column_count": len(df.columns),
        "missing_required_columns": sorted(set(required) - set(df.columns)),
        "unexpected_columns": sorted(set(df.columns) - set(required)),
        "duplicate_row_count": int(df.duplicated().sum()),
        "duplicate_supplier_id_row_count": int(
            df["supplier_id"].duplicated(keep=False).sum()
        ),
        "missing_value_count_by_column": {
            column: int(missing[column].sum()) for column in df.columns
        },
        "invalid_email_count": int((~valid_email).sum()),
        "invalid_unit_count": int(((units <= 0) | (units % 1 != 0)).sum()),
        "country_values": sorted(df["country"].unique().tolist()),
    }

    Path("submission").mkdir(exist_ok=True)
    with open("submission/data_quality_report.json", "w", encoding="utf-8") as file:
        json.dump(report, file, indent=2, ensure_ascii=False)

    return report
