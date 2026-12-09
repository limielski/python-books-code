import sys
from types import MappingProxyType


def make_snapshot(record):
    if sys.version_info >= (3, 15):
        return frozendict(record)
    return MappingProxyType(record.copy())


record = {"label": "A1", "stock": 100, "capacity": 120}
live_view = MappingProxyType(record)
snapshot = make_snapshot(record)
record["stock"] = 85

print(type(snapshot).__name__)
print("Bieżący rekord:", record["stock"])
print("Widok:", live_view["stock"])
print("Migawka:", snapshot["stock"])
try:
    snapshot["stock"] = 40
except TypeError:
    print("Odmowa zmiany migawki")
