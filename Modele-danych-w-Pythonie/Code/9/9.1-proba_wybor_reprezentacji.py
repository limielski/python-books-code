from typing import TypedDict, NamedTuple
from dataclasses import dataclass

class Payload(TypedDict):
    code: str
    amount: int

class Pair(NamedTuple):
    code: str
    amount: int

@dataclass(frozen=True)
class Value:
    code: str
    amount: int

p: Payload = {"code": "A", "amount": 2}
print(type(p).__name__, p["amount"])
print(Pair("A", 2)[1])
print(Value("A", 2).amount)
