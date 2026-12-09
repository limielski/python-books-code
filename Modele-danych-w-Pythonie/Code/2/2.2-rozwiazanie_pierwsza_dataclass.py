from dataclasses import dataclass, fields
from typing import ClassVar

@dataclass(kw_only=True)
class Reading:
    sensor: str
    value: int
    unit: ClassVar[str] = "V"

r = Reading(sensor="A", value=12)
print([f.name for f in fields(r)])
print(r.unit)
