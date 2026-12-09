from collections.abc import Hashable

class Value:
    def __eq__(self, other):
        return isinstance(other, Value)

print(Value.__hash__ is None)   # True
print(isinstance(Value(), Hashable))  # False
