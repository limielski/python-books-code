from typing import dataclass_transform


@dataclass_transform()
def annotated_model(cls):
    return cls


@annotated_model
class Settings:
    unit: str


assert "unit" in Settings.__annotations__
assert "__init__" not in vars(Settings)
try:
    Settings(unit="mV")
except TypeError:
    print("Sama deklaracja transformacji nie generuje inicjalizatora")
else:
    raise AssertionError("Potrzebna jest implementacja dekoratora")
