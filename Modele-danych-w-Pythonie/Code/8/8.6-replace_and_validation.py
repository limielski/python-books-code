from copy import replace as copy_replace
from dataclasses import dataclass, replace
from typing import NamedTuple


@dataclass
class Stock:
    label: str
    parts: list[str]

    def __post_init__(self):
        if not self.label.strip():
            raise ValueError("Pusta etykieta")


class Point(NamedTuple):
    x: int
    y: int


original = Stock("północ", ["A"])
shallow = replace(original, label="region północny")
separate = copy_replace(original, label="kopia", parts=list(original.parts))
assert shallow is not original and shallow.parts is original.parts
assert separate.parts is not original.parts
shallow.parts.append("B")
assert original.parts == ["A", "B"] and separate.parts == ["A"]
assert original.label == "północ"
changed = copy_replace(Point(1, 2), y=3)
if changed != Point(1, 3):
    raise AssertionError("Niewłaściwa współrzędna po zmianie")
try:
    replace(original, label=" ")
except ValueError:
    print("Wymiana uruchomiła walidację etykiety")
else:
    raise AssertionError("Wymiana dopuściła pustą etykietę")
