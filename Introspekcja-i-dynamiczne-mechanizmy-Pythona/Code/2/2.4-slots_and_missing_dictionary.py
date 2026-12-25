def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 2.4")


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
check(compact.code == "X")
check("code" in vars(CompactSensor))
check(snapshot_fields(compact) is None)
check(snapshot_fields(EmptyConfig()) == {})
check(snapshot_fields(extended) == {})

extended.note = None
check(snapshot_fields(extended) == {"note": None})
check(extended.code == "Y" and "code" not in vars(extended))
print("Bez słownika:", snapshot_fields(compact), "kod:", compact.code)
print("Pusty słownik oraz słownik z wpisem:", snapshot_fields(EmptyConfig()),
      snapshot_fields(extended))
