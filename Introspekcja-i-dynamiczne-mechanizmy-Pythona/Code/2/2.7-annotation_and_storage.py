class Station:
    serial: str
    status: str = "gotowe"

    def __init__(self):
        self.note = None


station = Station()
assert Station.__annotations__ == {"serial": str, "status": str}
assert "serial" not in vars(Station)
assert "serial" not in vars(station)
assert getattr(station, "serial", None) is None
assert station.status == "gotowe" and "status" not in vars(station)
assert vars(station) == {"note": None}
station.serial = "A-01"
assert vars(station) == {"note": None, "serial": "A-01"}
print("Deklaracje:", tuple(Station.__annotations__))
print("Wpisy instancji:", tuple(vars(station)))
