class Reading:
    def __init__(self, value):
        self.value = value

    def __eq__(self, other):
        if type(other) is not type(self):
            return NotImplemented
        return self.value == other.value


reading = Reading(12)
foreign = 12

assert reading.__eq__(foreign) is NotImplemented
assert (reading == foreign) is False
assert reading == Reading(12)
assert reading is not Reading(12)
print("Wynik wywołania metody:", reading.__eq__(foreign))
print("Wynik porównania operatorem:", reading == foreign)
