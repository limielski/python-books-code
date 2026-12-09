from dataclasses import dataclass
import json

@dataclass(frozen=True)
class Part:
    code: str
    amount: int
    def __post_init__(self):
        if type(self.code) is not str or not self.code.strip() or type(self.amount) is not int or self.amount < 0:
            raise ValueError("part")

def encode(p):
    return json.dumps({"version": 1, "code": p.code, "amount": p.amount})

def decode(text):
    data = json.loads(text)
    if type(data) is not dict or set(data) != {"version", "code", "amount"}:
        raise ValueError("shape")
    if type(data["version"]) is not int or data["version"] != 1 or type(data["code"]) is not str:
        raise ValueError("schema")
    return Part(data["code"], data["amount"])

p = Part("A", 2)
print(decode(encode(p)) == p)
