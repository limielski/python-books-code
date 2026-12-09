from dataclasses import dataclass
from inspect import Parameter, signature


@dataclass(kw_only=True)
class Delivery:
    code: str
    requested: int
    received: int


first = Delivery(code="A", requested=4, received=2)
second = Delivery(received=2, code="A", requested=4)
assert first == second and first is not second
assert all(p.kind is Parameter.KEYWORD_ONLY
           for p in signature(Delivery).parameters.values())
try:
    Delivery("A", 4, 2)
except TypeError:
    print("Parametry muszą mieć nazwy")
else:
    raise AssertionError("Oczekiwano odmowy wywołania pozycyjnego")

unchecked = Delivery(code="A", requested=4, received="dwa")
assert unchecked.received == "dwa"
print("Adnotacja nie zastąpiła walidacji danych")
