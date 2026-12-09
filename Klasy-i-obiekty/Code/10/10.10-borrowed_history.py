class Reservoir:
    def __init__(self, stock):
        self._history = []
        self.record(stock)

    def record(self, stock):
        if type(stock) is not int:
            raise TypeError("Zapas musi być liczbą całkowitą")
        if not 0 <= stock <= 100:
            raise ValueError("Zapas poza zakresem")
        self._history.append(stock)

    def history_view(self):
        return self._history

    def history_snapshot(self):
        return tuple(self._history)


reservoir = Reservoir(70)
try:
    reservoir.record(-1)
except ValueError:
    print(reservoir.history_snapshot())

snapshot = reservoir.history_snapshot()
borrowed = reservoir.history_view()
borrowed.append(-1)
print(reservoir.history_snapshot())
print(snapshot)
