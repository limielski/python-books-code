"""Tom 16 — studium D01: ABC, Protocol i duck typing.

Studium dotyczy interfejsu magazynu raportów. Obie implementacje przechowują dane w pamięci, więc przykład można uruchomić wielokrotnie.
"""

from abc import ABC, abstractmethod
from typing import Protocol, runtime_checkable


class Storage(ABC):
    @abstractmethod
    def save(self, key: str, value: str) -> None:
        """Zapisz wartość pod kluczem."""

    @abstractmethod
    def load(self, key: str) -> str:
        """Zwróć zapisany tekst."""


class MemoryStorage(Storage):
    def __init__(self) -> None:
        self.data: dict[str, str] = {}

    def save(self, key: str, value: str) -> None:
        self.data[key] = value

    def load(self, key: str) -> str:
        return self.data[key]


class ForeignStorage:
    """Nie dziedziczy po Storage, ale ma potrzebne operacje."""

    def __init__(self) -> None:
        self.data: dict[str, str] = {}

    def save(self, key: str, value: str) -> None:
        self.data[key] = value

    def load(self, key: str) -> str:
        return self.data[key]


@runtime_checkable
class CanStore(Protocol):
    def save(self, key: str, value: str) -> None: ...
    def load(self, key: str) -> str: ...


def round_trip(storage: CanStore) -> str:
    """Korzystaj z wymaganych metod magazynu."""
    storage.save("status", "Raport: gotowość")
    return storage.load("status")


def has_storage_methods(candidate: object) -> bool:
    """Próba w czasie działania nie sprawdza sygnatur metod."""
    return isinstance(candidate, CanStore)


def demonstrate() -> None:
    memory = MemoryStorage()
    foreign = ForeignStorage()
    print("ABC:", isinstance(memory, Storage))
    print("Obca klasa w ABC:", isinstance(foreign, Storage))
    print("Protocol:", isinstance(foreign, CanStore))
    print("Zapis ABC:", round_trip(memory))
    print("Zapis obcej klasy:", round_trip(foreign))

    class BrokenStorage(Storage):
        def save(self, key: str, value: str) -> None:
            pass

    class WrongSignature:
        def save(self, data: bytes) -> None:
            pass

        def load(self, key: str) -> bytes:
            return b"binary"

    if not has_storage_methods(WrongSignature()):
        raise AssertionError("Brak metod magazynu")
    try:
        BrokenStorage()  # type: ignore[abstract]
    except TypeError:
        print("ABC: brak wymaganej metody load")


if __name__ == "__main__":
    demonstrate()
