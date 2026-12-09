from dataclasses import dataclass

@dataclass
class Plain:
    value: int

@dataclass(slots=True)
class Compact:
    value: int

a, b = Plain(1), Compact(1)
a.extra = 2
print(hasattr(a, "__dict__"), hasattr(b, "__dict__"))
try:
    b.extra = 2
except AttributeError:
    print("blocked")
