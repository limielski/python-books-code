events = []


class Order:
    events.append("class body")

    def __new__(cls, code):
        instance = super().__new__(cls)
        events.append(("allocated", code))
        return instance

    def __init__(self, code):
        events.append(("initializing", code))
        self.code = code
        events.append(("ready", code))


a = Order("A")
b = Order("B")
assert events == [
    "class body",
    ("allocated", "A"), ("initializing", "A"), ("ready", "A"),
    ("allocated", "B"), ("initializing", "B"), ("ready", "B"),
]
assert a is not b and type(a) is type(b)
raw = Order.__new__(Order, "R")
assert type(raw) is Order and not hasattr(raw, "code")
assert events[-1] == ("allocated", "R")
Order.__init__(raw, "R")
assert raw.code == "R" and events[-1] == ("ready", "R")
print(events)
