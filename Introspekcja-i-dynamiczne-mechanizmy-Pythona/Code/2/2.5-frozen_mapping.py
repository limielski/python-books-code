# bookcode: python=3.15
from collections.abc import Mapping


def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 2.5")


settings = {"threshold": 12, "tags": ["wzorcowy"]}
snapshot = frozendict(settings)
settings["threshold"] = 9
settings["tags"].append("do kontroli")

check(isinstance(snapshot, Mapping))
check(not isinstance(snapshot, dict))
check(snapshot["threshold"] == 12)
check(snapshot["tags"] is settings["tags"])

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
