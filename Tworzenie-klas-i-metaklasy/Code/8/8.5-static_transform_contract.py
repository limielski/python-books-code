from typing import dataclass_transform


@dataclass_transform()
def annotated_model[T](cls: type[T]) -> type[T]:
    return cls


@annotated_model
class Settings:
    unit: str


if "unit" not in Settings.__annotations__ or "__init__" in vars(Settings):
    raise AssertionError("Oczekiwano adnotacji bez własnego inicjalizatora")
try:
    _ = Settings(unit="mV")
except TypeError:
    print("Sama deklaracja transformacji nie generuje inicjalizatora")
else:
    raise AssertionError("Potrzebna jest implementacja dekoratora")
