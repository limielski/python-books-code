from dataclasses import dataclass


@dataclass
class Ticket:
    code: str
    priority: int


arrivals = [Ticket("A", 2), Ticket("B", 1), Ticket("C", 2)]
assert arrivals[0] != arrivals[2]
assert arrivals[0].priority == arrivals[2].priority
ranked = sorted(arrivals, key=lambda ticket: ticket.priority)
assert [ticket.code for ticket in ranked] == ["B", "A", "C"]
assert [ticket.code for ticket in arrivals] == ["A", "B", "C"]
try:
    sorted(arrivals)
except TypeError:
    print("Model nie definiuje porządku operatorów")
else:
    raise AssertionError("Powinien być potrzebny jawny klucz")
print("Kolejność obsługi:", [ticket.code for ticket in ranked])
