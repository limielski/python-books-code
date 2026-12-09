from dataclasses import dataclass, asdict, astuple
import json

@dataclass
class Part:
    code: str
    amount: int

@dataclass
class Stock:
    parts: list[Part]

s = Stock([Part("A", 2)])
print(json.dumps(asdict(s), sort_keys=True))
print(astuple(s))
