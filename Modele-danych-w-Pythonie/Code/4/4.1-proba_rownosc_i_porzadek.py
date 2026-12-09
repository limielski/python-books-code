from dataclasses import dataclass, field

@dataclass(order=True)
class Ticket:
    priority: int
    text: str = field(compare=False)

a = Ticket(2, "alpha")
b = Ticket(2, "beta")
print(a == b)
print([x.priority for x in sorted([a, Ticket(1, "new")])])
