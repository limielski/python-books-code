import json
from importlib.resources import files

from .model import Meter


def validate_calibration(data):
    if not isinstance(data, dict):
        raise ValueError("Kalibracja powinna być obiektem JSON")
    station = data.get("station")
    offset = data.get("offset")
    if not isinstance(station, str) or not station.strip():
        raise ValueError("Nazwa stanowiska musi być niepusta")
    if type(offset) is not int or not -10 <= offset <= 10:
        raise ValueError("Poprawka musi być liczbą całkowitą od -10 do 10")
    return data


def make_meter():
    resource = files("t7r09_lab").joinpath("dane", "kalibracja.json")
    data = validate_calibration(json.loads(resource.read_text(encoding="utf-8")))
    return Meter(data["station"], data["offset"])
