def reserve(capacity, amount):
    if not 0 <= amount <= capacity:
        raise ValueError("Brak wolnych miejsc")
    return capacity - amount


class Queue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.accepted = []

    def add(self, code):
        remaining = reserve(self.capacity, 1)
        self.accepted.append(code)
        self.capacity = remaining


initial = 5
inline = initial - 2
remaining = reserve(initial, 2)
assert inline == remaining == 3
first, second = Queue(initial), Queue(initial)
first.add("S-01")
first.add("S-02")
assert first.capacity == inline and second.capacity == initial
assert second.accepted == []
print(first.capacity, second.capacity)
