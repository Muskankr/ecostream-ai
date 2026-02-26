import pathway as pw
from pathway.demo import csv_lines

def load_stream():
    return csv_lines(
        "data/sensors.csv",
        schema=["time","temperature","humidity","air_quality"]
    )