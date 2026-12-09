import copy
import sys

if sys.version_info >= (3, 15):
    MISSING = sentinel("MISSING")
    print("sentinel")
else:
    MISSING = object()
    print("object")

record = {"note": None, "count": 0}
for key in ("note", "count", "unknown"):
    value = record.get(key, MISSING)
    print(key, value is MISSING)

print("Copy identity:", copy.copy(MISSING) is MISSING)
print("Same name is not identity:",
      (sentinel("MISSING") if sys.version_info >= (3, 15)
       else object()) is MISSING)
