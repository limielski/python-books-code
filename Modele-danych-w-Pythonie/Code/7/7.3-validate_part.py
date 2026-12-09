from dataclasses import dataclass


@dataclass(frozen=True)
class Part:
    code: str
    count: int

    def __post_init__(self):
        if type(self.code) is not str:
            raise TypeError("Kod musi być napisem")
        if not self.code.strip():
            raise ValueError("Kod nie może być pusty")
        if type(self.count) is not int:
            raise TypeError("Liczba sztuk musi być typu int")
        if self.count < 0:
            raise ValueError("Liczba sztuk nie może być ujemna")


assert Part("A", 0).count == 0
for args, expected in (
    ((" ", 2), ValueError), ((12, 2), TypeError),
    (("A", True), TypeError), (("A", "2"), TypeError),
    (("A", -1), ValueError),
):
    try:
        Part(*args)
    except expected:
        pass
    else:
        raise AssertionError(f"Nie odrzucono przypadku {args!r}")
print("Poprawny rekord pustego zapasu:", Part("A", 0))
