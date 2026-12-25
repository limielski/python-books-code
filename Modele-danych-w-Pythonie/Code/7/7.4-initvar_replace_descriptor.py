from dataclasses import InitVar, dataclass, field, fields, replace


@dataclass(frozen=True)
class Occupancy:
    used: int
    limit: InitVar[int]
    remaining: int = field(init=False)

    def __post_init__(self, limit):
        if type(self.used) is not int or type(limit) is not int:
            raise TypeError("Zajętość i limit muszą być całkowite")
        if not 0 <= self.used <= limit:
            raise ValueError("Zajętość poza zakresem")
        object.__setattr__(self, "remaining", limit - self.used)


record = Occupancy(3, 5)
assert [f.name for f in fields(record)] == ["used", "remaining"]
assert not hasattr(record, "limit")
empty = Occupancy(0, 0)
full = replace(record, used=5, limit=5)
if empty.remaining != 0 or full.remaining != 0 or record.remaining != 2:
    raise AssertionError("Niewłaściwa liczba wolnych miejsc")
for changes, expected in (
    ({"used": 2}, (TypeError, ValueError)),
    ({"used": 6, "limit": 5}, ValueError),
    ({"remaining": 3, "limit": 5}, (TypeError, ValueError)),
):
    try:
        replace(record, **changes)
    except expected:
        pass
    else:
        raise AssertionError(f"Nie odrzucono zmiany {changes!r}")


class NonNegative:
    def __set_name__(self, owner, name):
        self.storage = "_" + name

    def __get__(self, instance, owner=None):
        if instance is None:
            raise AttributeError(self.storage)
        return getattr(instance, self.storage)

    def __set__(self, instance, value):
        if type(value) is not int or value < 0:
            raise ValueError("Oczekiwano nieujemnej liczby całkowitej")
        setattr(instance, self.storage, value)


@dataclass
class Gauge:
    count: int = NonNegative()


gauge = Gauge(3)
try:
    gauge.count = -1
except ValueError:
    if gauge.count != 3:
        raise AssertionError("Błędne przypisanie zmieniło stan")
else:
    raise AssertionError("Nie odrzucono przypisania")
print("Limit działa przy konstrukcji, deskryptor także przy przypisaniu")
