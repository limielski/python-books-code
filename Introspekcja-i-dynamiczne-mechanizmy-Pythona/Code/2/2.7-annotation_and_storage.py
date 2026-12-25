def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 2.7")


class Station:
    serial: str
    status: str = "gotowe"

    def __init__(self):
        self.note = None


station = Station()
check(Station.__annotations__ == {"serial": str, "status": str})
check("serial" not in vars(Station))
check("serial" not in vars(station))
check(getattr(station, "serial", None) is None)
check(station.status == "gotowe" and "status" not in vars(station))
check(vars(station) == {"note": None})
station.serial = "A-01"
check(vars(station) == {"note": None, "serial": "A-01"})
print("Deklaracje:", tuple(Station.__annotations__))
print("Wpisy instancji:", tuple(vars(station)))
