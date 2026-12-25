from collections.abc import Mapping
from types import MappingProxyType


def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 2.6")


settings = {"threshold": 12, "tags": ["wzorcowy"]}
snapshot = MappingProxyType(dict(settings))
settings["threshold"] = 9
settings["tags"].append("do kontroli")

check(isinstance(snapshot, Mapping))
check(snapshot["threshold"] == 12)
check(snapshot["tags"] is settings["tags"])

try:
    snapshot["threshold"] = 20
except TypeError:
    print("Przypisanie klucza odrzucone")
else:
    raise AssertionError("Oczekiwano TypeError")

print(snapshot["threshold"], snapshot["tags"])
