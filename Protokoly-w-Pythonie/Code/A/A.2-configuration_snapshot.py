from copy import replace
from dataclasses import dataclass

@dataclass(frozen=True)
class Config:
    rate: int
    inputs: tuple[str, ...]

old = Config(10, ("A", "B"))
new = replace(old, rate=20)
if new is old:
    raise AssertionError("Oczekiwano nowego rekordu")
if (old.rate, new.rate) != (10, 20):
    raise AssertionError("Niewłaściwe ustawienia")
if new.inputs is not old.inputs:
    raise AssertionError("Nieoczekiwana kopia krotki")
try:
    replace(old, unknown=2)
except TypeError:
    print("Pole spoza umowy zostało odrzucone")
else:
    raise AssertionError("Oczekiwano TypeError")
