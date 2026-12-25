from dataclasses import dataclass
from weakref import ref


@dataclass(slots=True)
class Reading:
    code: str
    value: int


@dataclass(slots=True, weakref_slot=True)
class TaggedReading(Reading):
    value: int
    label: str = "pomiar"


class ExtendedReading(Reading):
    pass


plain = Reading("A", 12)
compact = TaggedReading("A", 12)
flexible = ExtendedReading("A", 12)
assert not hasattr(compact, "__dict__")
assert hasattr(flexible, "__dict__")
assert "value" in Reading.__slots__ and "value" not in TaggedReading.__slots__
reference = ref(compact)
if reference() is not compact:
    raise AssertionError("Referencja nie wskazuje na odczyt")
try:
    compact.extra = True
except AttributeError:
    print("Dodatkowe pole odrzucone")
else:
    raise AssertionError("Oczekiwano AttributeError")
try:
    ref(plain)
except TypeError:
    print("W tej klasie nie ma slotu na słabe referencje")
else:
    raise AssertionError("Oczekiwano TypeError")
