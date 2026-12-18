from typing import get_type_hints


def project(value: int, correction: int) -> int:
    return value + correction


class Meter:
    def __init__(self, value: int) -> None:
        self.value = self.validate(value)

    @staticmethod
    def validate(value: object) -> int:
        if type(value) is not int:
            raise TypeError("Odczyt musi być dokładnie typu int")
        if not 0 <= value <= 100:
            raise ValueError("Odczyt poza zakresem 0–100")
        return value

    def apply(self, correction: int) -> None:
        if type(correction) is not int:
            raise TypeError("Poprawka musi być dokładnie typu int")
        candidate = project(self.value, correction)
        self.value = self.validate(candidate)


if __name__ == "__main__":
    print(get_type_hints(project))
    meter = Meter(40)
    expected = project(meter.value, 2)
    assert meter.value == 40
    meter.apply(2)
    assert meter.value == expected == 42
    try:
        meter.apply(100)
    except ValueError:
        assert meter.value == 42
    else:
        raise AssertionError("wartość spoza zakresu powinna zostać odrzucona")
