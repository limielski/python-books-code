class Delivery:
    def __init__(self, code, count):
        self.code = code
        self.count = count

    def __eq__(self, other):
        if type(other) is not type(self):
            return NotImplemented
        return (self.code, self.count) == (other.code, other.count)


class PlannedDelivery(Delivery):
    pass


first = Delivery("A", 2)
second = Delivery("A", 2)
other_type = PlannedDelivery("A", 2)
assert first == second and first is not second
assert first != Delivery("A", 3)
assert first.__eq__(other_type) is NotImplemented
assert first != other_type
assert first != ("A", 2)
print("Równość dotyczy typu i wartości dwóch pól")
