# bookcode: python=3.15
from collections.abc import Mapping


settings = {"threshold": 12, "tags": ["wzorcowy"]}
snapshot = frozendict(settings)
settings["threshold"] = 9
settings["tags"].append("do kontroli")

assert isinstance(snapshot, Mapping)
assert not isinstance(snapshot, dict)
assert snapshot["threshold"] == 12
assert snapshot["tags"] is settings["tags"]

try:
    snapshot["threshold"] = 20
except TypeError:
    print("Przypisanie klucza odrzucone")
else:
    raise AssertionError("Oczekiwano TypeError")

try:
    hash(snapshot)
except TypeError:
    print("Lista w migawce uniemożliwia obliczenie skrótu")
else:
    raise AssertionError("Oczekiwano TypeError")

print(snapshot["threshold"], snapshot["tags"])
