class Station:
    def __init__(self):
        self.note = None


station = Station()
assert getattr(station, "note", None) is None
assert getattr(station, "operator", None) is None
print("Notatka i operator:", getattr(station, "note", None),
      getattr(station, "operator", None))
