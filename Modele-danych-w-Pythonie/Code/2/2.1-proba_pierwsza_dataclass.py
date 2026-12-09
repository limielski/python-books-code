from dataclasses import dataclass

@dataclass
class Reading:
    sensor: str
    value: int

a = Reading("A", 12)
b = Reading("A", 12)
print(a)
print(a == b, a is b)
