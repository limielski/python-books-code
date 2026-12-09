import sys

print("B: start")
print("B: A in cache:", "cycle_a" in sys.modules)
module_a = sys.modules.get("cycle_a")
print("B: base bound:", module_a is not None and "base" in vars(module_a))
from cycle_a import base


def adjust(raw):
    return base(raw) * 2


print("B: ready")
