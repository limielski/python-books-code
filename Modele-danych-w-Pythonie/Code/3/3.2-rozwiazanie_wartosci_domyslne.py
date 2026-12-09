from dataclasses import dataclass, field

@dataclass
class Buffer:
    items: list[str] = field(default_factory=list)

a = Buffer()
b = Buffer()
a.items.append("próbka")
print(a.items, b.items)
print(a.items is b.items)
