from dataclasses import dataclass, FrozenInstanceError

@dataclass(frozen=True)
class WorkOrder:
    code: str
    number: int

r = WorkOrder("A", 10)
print(r in {WorkOrder("A", 10)})
try:
    r.number = 20
except FrozenInstanceError:
    print("blocked")
