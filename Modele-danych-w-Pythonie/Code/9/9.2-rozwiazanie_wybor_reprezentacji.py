class Store:
    def __init__(self):
        self._amount = 0
    @property
    def amount(self):
        return self._amount
    def add(self, count):
        if type(count) is not int or count <= 0:
            raise ValueError("count")
        self._amount += count

s = Store()
s.add(2)
print(s.amount)
