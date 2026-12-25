class Station:
    def __init__(self):
        self.note = None


station = Station()
if not (getattr(station, "note", None) is None):
    raise AssertionError("Nieoczekiwany wynik próby 3.1")
if not (getattr(station, "operator", None) is None):
    raise AssertionError("Nieoczekiwany wynik próby 3.1")
print("Notatka i operator:", getattr(station, "note", None),
      getattr(station, "operator", None))
