from dataclasses import dataclass

@dataclass(frozen=True)
class Record:
    values: list[int]

r = Record([1])
r.values.append(2)
print(r.values)
try:
    hash(r)
except TypeError:
    print("unhashable")
