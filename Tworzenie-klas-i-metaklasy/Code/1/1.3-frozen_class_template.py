import sys
from types import MappingProxyType


template = MappingProxyType({"unit": "V", "__module__": __name__})
if sys.version_info >= (3, 15):
    namespace = frozendict(template)
else:
    namespace = dict(template)

Readout = type("Readout", (), namespace)
assert Readout.unit == "V"
Readout.unit = "mV"
assert Readout.unit == "mV" and template["unit"] == "V"
print("Szablon V, gotowa klasa mV")
