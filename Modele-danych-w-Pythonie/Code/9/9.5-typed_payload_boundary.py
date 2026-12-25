from dataclasses import dataclass
from typing import ReadOnly, TypedDict


class PartPayload(TypedDict):
    code: ReadOnly[str]
    count: int


@dataclass(frozen=True)
class Part:
    code: str
    count: int

    def __post_init__(self):
        if type(self.code) is not str or type(self.count) is not int:
            raise TypeError("Kod musi być napisem, a liczba sztuk liczbą całkowitą")
        if not self.code.strip() or self.count < 0:
            raise ValueError("Wymagany kod i nieujemna liczba sztuk")


def parse_part(raw: object) -> Part:
    if type(raw) is not dict or set(raw) != {"code", "count"}:
        raise ValueError("Oczekiwano słownika z polami code i count")
    code, count = raw["code"], raw["count"]
    if type(code) is not str or type(count) is not int:
        raise TypeError("Nieprawidłowe typy danych wejściowych")
    return Part(code, count)


payload: PartPayload = {"code": "A", "count": 2}
part = parse_part(payload)
if part != Part("A", 2):
    raise AssertionError("Zmieniono treść rekordu")
for raw, expected in (
    (["A", 2], ValueError), ({"code": "A"}, ValueError),
    ({"code": "A", "count": 2, "date": "dziś"}, ValueError),
    ({"code": "A", "count": True}, TypeError),
    ({"code": "A", "count": -1}, ValueError),
):
    try:
        parse_part(raw)
    except expected:
        pass
    else:
        raise AssertionError(f"Przyjęto wadliwe dane {raw!r}")
print(part)
