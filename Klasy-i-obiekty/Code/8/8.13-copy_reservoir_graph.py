from copy import copy, deepcopy


class Reservoir:
    def __init__(self, label, stock):
        self.label = label
        self.stock = stock
        self.history = [stock]

    def withdraw(self, amount):
        self.stock = max(0, self.stock - amount)
        self.history.append(self.stock)


first = Reservoir("A1", 80)
second = Reservoir("B1", 45)
catalog = [first, first, second]

shallow = copy(first)
print("Kopia płytka zasobnika:", shallow is first,
      shallow.history is first.history)

trial = deepcopy(catalog)
print("Dwie pozycje w kopii katalogu:", trial[0] is trial[1])
print("Kopia katalogu a oryginał:", trial[0] is first,
      trial[0].history is first.history)
trial[0].withdraw(15)

print("Zapasy w próbie:", trial[1].stock, trial[2].stock)
print("Oryginał:", first.stock, first.history)
print("Historia w próbie:", trial[1].history)

one = deepcopy(first)
another = deepcopy(first)
print("Oddzielne wywołania:", one is another)
