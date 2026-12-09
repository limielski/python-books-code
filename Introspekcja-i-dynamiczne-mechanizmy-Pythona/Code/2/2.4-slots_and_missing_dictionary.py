class CompactSensor:
    __slots__ = ("code",)

    def __init__(self, code):
        self.code = code


class ExtendedSensor(CompactSensor):
    pass


class EmptyConfig:
    pass


def snapshot_fields(device):
    """Skopiuj przestrzeń instancji znanego modelu albo zwróć None."""
    try:
        fields = vars(device)
    except TypeError:
        return None
    return dict(fields)


compact = CompactSensor("X")
extended = ExtendedSensor("Y")
assert compact.code == "X"
assert "code" in vars(CompactSensor)
assert snapshot_fields(compact) is None
assert snapshot_fields(EmptyConfig()) == {}
assert snapshot_fields(extended) == {}

extended.note = None
assert snapshot_fields(extended) == {"note": None}
assert extended.code == "Y" and "code" not in vars(extended)
print("Bez słownika:", snapshot_fields(compact), "kod:", compact.code)
print("Pusty słownik oraz słownik z wpisem:", snapshot_fields(EmptyConfig()),
      snapshot_fields(extended))
