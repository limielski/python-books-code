trace = []


class Order:
    def __new__(cls, code, count):
        if not isinstance(code, str) or not code.strip():
            raise ValueError("Pusty kod")
        trace.append(("new", code))
        return super().__new__(cls)

    def __init__(self, code, count):
        trace.append(("attempt", code))
        if type(count) is not int:
            raise TypeError("Oczekiwano liczby całkowitej")
        if not 1 <= count <= 100:
            raise ValueError("Zakres to 1–100")
        self.code, self.count = code, count
        trace.append(("ready", code))


order = Order("A", 1)
previous = order
maximum = Order("MAX", 100)
assert maximum.count == 100
for code, count, error_type in (
    ("B", 0, ValueError), ("B", 101, ValueError), ("C", True, TypeError),
    ("D", "2", TypeError), ("", 1, ValueError),
):
    before = len(trace)
    try:
        order = Order(code, count)
    except error_type:
        assert order is previous
        assert ("ready", code) not in trace[before:]
        expected = [("new", code), ("attempt", code)] if code else []
        assert trace[before:] == expected
    else:
        raise AssertionError("Oczekiwano odmowy")
print("Poprzednie zlecenie:", order.code, order.count)
print("Próby zapisane:", [code for stage, code in trace if stage == "attempt"])
