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


assert FilterSettings is not seen[0]
assert FilterSettings("V").unit == "V"
assert not hasattr(FilterSettings("V"), "__dict__")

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
assert "local" not in catalog
print("Dekorator zastąpił klasę; słaby katalog nie utrzymał wpisu")
