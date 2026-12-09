class Counter:
    def __init__(self, value=0):
        self.value = value

    def __iadd__(self, amount):
        if not isinstance(amount, int):
            return NotImplemented
        self.value += amount
        return self

counter = Counter(3)
alias = counter
counter += 4
print(counter.value)    # 7
print(alias is counter)  # True
