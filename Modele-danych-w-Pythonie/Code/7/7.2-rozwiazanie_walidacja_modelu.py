from dataclasses import dataclass, InitVar, fields

@dataclass
class Reading:
    value: int
    limit: InitVar[int]
    def __post_init__(self, limit):
        if not 0 <= self.value <= limit:
            raise ValueError("range")

r = Reading(5, 10)
print([f.name for f in fields(r)])
print(r.value)
