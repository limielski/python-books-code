class TimeStore:
    def __init__(self) -> None:
        self._values: list[int] = []

    def add(self, value: int) -> None:
        self._values.append(value)

    def snapshot(self) -> tuple[int, ...]:
        return tuple(self._values)
