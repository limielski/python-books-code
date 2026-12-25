from dataclasses import dataclass
import gc
from weakref import WeakValueDictionary


seen = []


def capture(cls):
    seen.append(cls)
    return dataclass(slots=True)(cls)


@capture
class FilterSettings:
    unit: str


settings = FilterSettings("V")
if FilterSettings is seen[0] or hasattr(settings, "__dict__"):
    raise AssertionError("Oczekiwano nowej klasy ze slotami")
assert settings.unit == "V"

catalog = WeakValueDictionary()


def select_temporary():
    class LocalFilter:
        pass

    catalog["local"] = LocalFilter
    return LocalFilter


owned = select_temporary()
assert catalog["local"] is owned
del owned
gc.collect()
if "local" in catalog:
    raise AssertionError("Klasa pozostała w katalogu")
print("Dekorator zastąpił klasę; słaby katalog nie utrzymał wpisu")
