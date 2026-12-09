from typing import Protocol

class CanSave(Protocol):
    def save(self, state: dict[str, object]) -> None:
        ...

class DiskStorage:
    def save(self, state: dict[str, object]) -> None:
        print("Zapis na dysk:", state)

def checkpoint(storage: CanSave) -> None:
    storage.save({"level": 5})

checkpoint(DiskStorage())
