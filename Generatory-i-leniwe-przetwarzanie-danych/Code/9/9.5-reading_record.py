from dataclasses import dataclass

@dataclass(frozen=True)
class Reading:
    source: str
    position: int
    value: int

def selected(source, values):
    for position, value in enumerate(values, 1):
        if value > 5:
            yield Reading(source, position, value)
