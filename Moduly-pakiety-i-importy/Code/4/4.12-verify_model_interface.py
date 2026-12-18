import sys

from t7r03_service import model
from t7r03_service.model import Station, make_group
from t7r03_service.model.stanowisko import Station as DefinedStation
from t7r03_service.model.zespol import Station as RegistryStation

if not __debug__:
    raise SystemExit("Uruchom bez -O i -OO")

group = make_group()
assert Station is DefinedStation is RegistryStation
assert type(group.members()[0]) is Station
assert "t7r03_service.raport" not in sys.modules

print("Jedna definicja:", Station is DefinedStation is RegistryStation)
print("Eksport:", ", ".join(sorted(model.__all__)))
print("Raport odroczony:", "t7r03_service.raport" not in sys.modules)
