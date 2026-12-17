import json
import sys
from types import MappingProxyType
from collections.abc import Mapping


def freeze(value):
    if isinstance(value, dict):
        return MappingProxyType({
            key: freeze(item) for key, item in value.items()
        })
    if isinstance(value, list):
        return tuple(freeze(item) for item in value)
    return value


def thaw(value):
    if isinstance(value, Mapping):
        return {key: thaw(item) for key, item in value.items()}
    if isinstance(value, tuple):
        return [thaw(item) for item in value]
    return value


text = '{"devices": [{"name": "M2", "voltage_mv": 735}]}'
if sys.version_info >= (3, 15):
    state = json.loads(text, object_pairs_hook=frozendict,
                       array_hook=tuple)
else:
    state = freeze(json.loads(text))

print(type(state).__name__)
print(type(state["devices"]).__name__)
print(type(state["devices"][0]).__name__)
try:
    state["devices"][0]["voltage_mv"] = 0
except TypeError:
    print("Mutation rejected")

try:
    hash(state)
except TypeError:
    print("Not hashable")
else:
    print("Hashable")

try:
    print("Encoded:", json.loads(json.dumps(state)) ==
          json.loads(text))
except TypeError:
    print("Needs conversion to dict")
    print("Converted:", json.loads(json.dumps(thaw(state))) ==
          json.loads(text))
