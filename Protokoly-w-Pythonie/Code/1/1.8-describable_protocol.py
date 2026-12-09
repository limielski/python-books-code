from typing import Protocol


class Describable(Protocol):
    def describe(self) -> str:
        ...


class Device:
    def __init__(self, name):
        self.name = name

    def describe(self) -> str:
        return f"Urządzenie: {self.name}"


def show_description(obj: Describable) -> None:
    print(obj.describe())


show_description(Device("Stanowisko A"))
# Urządzenie: Stanowisko A
