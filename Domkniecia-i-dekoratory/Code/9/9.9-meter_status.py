class Meter:
    def __init__(self):
        self.ready = False
        self.reading = None


class MeterStatus:
    def __init__(self, meter):
        self._meter = meter

    @property
    def ready(self):
        return self._meter.ready

    @property
    def reading(self):
        return self._meter.reading


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Uruchom bez opcji -O i -OO.")

    first, second = Meter(), Meter()
    status, other = MeterStatus(first), MeterStatus(second)
    before = status.reading
    assert not status.ready and before is None
    first.ready, first.reading = True, 42
    assert (status.ready, status.reading) == (True, 42)
    assert before is None
    assert (other.ready, other.reading) == (False, None)
    descriptor = vars(MeterStatus)["reading"]
    assert isinstance(descriptor, property) and descriptor.fset is None
    assert descriptor.__name__ == "reading"
    try:
        status.reading = 100
    except AttributeError:
        assert first.reading == 42
    else:
        raise AssertionError("właściwość tylko do odczytu")
    print("E17 OK")
