from typing import Generic, TypeVar

T = TypeVar("T")

class Store(Generic[T]):
    def __init__(self) -> None:
        self._values: list[T] = []

    def add(self, value: T) -> None:
        self._values.append(value)

    def snapshot(self) -> tuple[T, ...]:
        return tuple(self._values)
