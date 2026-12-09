from copy import deepcopy
from dataclasses import asdict, dataclass


@dataclass
class Part:
    code: str
    count: int


@dataclass
class Stock:
    name: str
    parts: list[Part]


def export_stock(stock):
    return {
        "name": stock.name,
        "items": [{"code": p.code, "count": p.count} for p in stock.parts],
    }


part = Part("A", 2)
stock = Stock("laboratorium", [part, part])
exported = export_stock(stock)
generic = asdict(stock)
cloned = deepcopy(stock)
assert generic["parts"][0] is not generic["parts"][1]
assert cloned.parts[0] is cloned.parts[1] and cloned.parts[0] is not part
part.count = 7
stock.parts.append(Part("B", 1))
assert exported["items"] == [{"code": "A", "count": 2}] * 2
assert generic["parts"][0]["count"] == 2
print(exported)
