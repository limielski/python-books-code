from dataclasses import dataclass
from weakref import ref

@dataclass(slots=True, weakref_slot=True)
class Sensor:
    name: str

s = Sensor("Czujnik A")
r = ref(s)
print(r() is s)
print(hasattr(s, "__dict__"))
