import pandas as pd


def pregunta_01() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Una entidad pública recibe peticiones, quejas, reclamos y sugerencias
    (PQRS) por dos canales, la página web y las cartas, y la ley le da 15 días
    hábiles para responder cada una. Su tarea es medir si la entidad cumple
    ese plazo.

    Los archivos `data/historical_requests_web.csv.gz` y
    `data/historical_requests_letter.csv.gz` tienen una fila por solicitud
    recibida entre 2016 y 2021 por cada canal, con su identificador
    (`record_id`), la fecha de entrada (`in_date`), el día de la semana de
    entrada (`day_name`) y la fecha de respuesta (`out_date`). Si `out_date`
    está vacía, la solicitud todavía no ha sido respondida.

    Tenga en cuenta lo siguiente:

    - Algunas solicitudes aparecen repetidas: elimine las filas idénticas
      dentro de cada canal, para contar cada solicitud una sola vez. Las
      filas sin `record_id` son solicitudes válidas.
    - Llame `letter` al canal de las cartas y `web` al de la página web.
    - Los días hábiles de respuesta son los días de lunes a viernes
      posteriores a la fecha de entrada, hasta la fecha de respuesta
      incluida. Por ejemplo, una solicitud que entra un viernes y se responde
      el lunes siguiente tardó 1 día hábil. No considere los festivos.
    - Los días calendario de respuesta son la diferencia entre la fecha de
      respuesta y la de entrada.
    - Una solicitud cumple el plazo si fue respondida en 15 días hábiles o
      menos. Una solicitud pendiente no ha cumplido el plazo.
    - `on_time_rate` es la proporción de solicitudes que cumplen el plazo,
      sobre el total de solicitudes, incluidas las pendientes.
    - Las medianas de días se calculan solamente con las solicitudes
      respondidas.

    Genere tres archivos en `submission/`, sin el índice de Pandas y con las
    columnas en el orden indicado:

    1. `channel_summary.csv`, con una fila por canal, en orden alfabético:
       `channel`, `requests`, `answered`, `pending`,
       `median_business_days` y `on_time_rate`.

    2. `yearly_summary.csv`, con una fila por año de entrada y canal,
       ordenada por año y luego por canal: `year`, `channel`, `requests`,
       `pending` y `on_time_rate`.

    3. `entry_day_summary.csv`, con una fila por día de entrada, de lunes a
       domingo, con los dos canales juntos: `day_name`, `requests`,
       `median_calendar_days` y `median_business_days`.

    Observe en el tercer archivo cómo cambia la lectura del tiempo de
    respuesta según se cuenten días calendario o días hábiles.

    La función también debe retornar las tres tablas, en el mismo orden.

    Ejemplo del formato de `channel_summary.csv`:

        channel,requests,answered,pending,median_business_days,on_time_rate
        letter,28138,...
        ...
    """

    from pathlib import Path

    import numpy as np

    frames = []
    for channel in ["letter", "web"]:
        data = pd.read_csv(
            f"data/historical_requests_{channel}.csv.gz",
            parse_dates=["in_date", "out_date"],
        ).drop_duplicates()
        data["channel"] = channel
        frames.append(data)

    df = pd.concat(frames, ignore_index=True)

    df["answered"] = df["out_date"].notna()
    df["calendar_days"] = (df["out_date"] - df["in_date"]).dt.days

    # Días hábiles posteriores a la entrada, incluyendo el día de respuesta
    one_day = pd.Timedelta(days=1)
    answered = df["answered"]
    df.loc[answered, "business_days"] = np.busday_count(
        (df.loc[answered, "in_date"] + one_day).values.astype("datetime64[D]"),
        (df.loc[answered, "out_date"] + one_day).values.astype("datetime64[D]"),
    )

    # Una solicitud pendiente (vacía) no cumple el plazo
    df["on_time"] = df["business_days"] <= 15
    df["pending"] = ~df["answered"]
    df["year"] = df["in_date"].dt.year

    channels = (
        df.groupby("channel")
        .agg(
            requests=("in_date", "size"),
            answered=("answered", "sum"),
            pending=("pending", "sum"),
            median_business_days=("business_days", "median"),
            on_time_rate=("on_time", "mean"),
        )
        .reset_index()
    )

    yearly = (
        df.groupby(["year", "channel"])
        .agg(
            requests=("in_date", "size"),
            pending=("pending", "sum"),
            on_time_rate=("on_time", "mean"),
        )
        .reset_index()
    )

    week = [
        "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday",
    ]
    days = (
        df.groupby("day_name")
        .agg(
            requests=("in_date", "size"),
            median_calendar_days=("calendar_days", "median"),
            median_business_days=("business_days", "median"),
        )
        .reindex(week)
        .reset_index()
    )

    Path("submission").mkdir(exist_ok=True)
    channels.to_csv("submission/channel_summary.csv", index=False)
    yearly.to_csv("submission/yearly_summary.csv", index=False)
    days.to_csv("submission/entry_day_summary.csv", index=False)

    return channels, yearly, days
