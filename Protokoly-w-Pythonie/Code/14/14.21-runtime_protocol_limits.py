from typing import Protocol, runtime_checkable

@runtime_checkable
class CanSave(Protocol):
    def save(self, state: dict[str, object]) -> None:
        ...

class LooksCompatible:
    save = "to nie jest metoda"

obj = LooksCompatible()
print(isinstance(obj, CanSave))  # True
print(callable(obj.save))        # False
