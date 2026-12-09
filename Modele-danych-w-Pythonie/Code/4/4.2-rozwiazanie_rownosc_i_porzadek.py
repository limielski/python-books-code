from typing import NamedTuple
from dataclasses import dataclass

class Pair(NamedTuple):
    x: int
    y: int

@dataclass
class Point:
    x: int
    y: int

print(Pair(1, 2) == (1, 2))
print(Point(1, 2) == (1, 2))
