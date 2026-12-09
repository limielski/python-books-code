from dataclasses import dataclass
from typing import NamedTuple


class Coordinate(NamedTuple):
    x: int
    y: int


class Dimensions(NamedTuple):
    width: int
    height: int


@dataclass(frozen=True)
class Position:
    x: int
    y: int


point = Coordinate(1, 2)
x, y = point
assert point.x == point[0] == x
assert point.y == point[1] == y
assert point == (1, 2) == Dimensions(1, 2)
position = Position(1, 2)
assert position.__eq__(point) is NotImplemented
assert position != point
print("Krotka współrzędnych:", point)
print("Odrębny typ wartości:", position)
