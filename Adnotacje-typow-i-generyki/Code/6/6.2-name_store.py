class NameStore:
    def __init__(self) -> None:
        self._values: list[str] = []

    def add(self, value: str) -> None:
        self._values.append(value)

    def snapshot(self) -> tuple[str, ...]:
        return tuple(self._values)
