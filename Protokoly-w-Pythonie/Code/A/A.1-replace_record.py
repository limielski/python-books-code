from copy import replace
class Record:
    def __init__(self, value):
        self.value = value
    def __replace__(self, **changes):
        if changes.keys() - {"value"}:
            raise TypeError("unknown field")
        return type(self)(changes.get("value", self.value))
old = Record(1)
new = replace(old, value=2)
if not (old.value == 1 and new.value == 2):
    raise AssertionError("Niepoprawna wymiana pola")
print("OK")
