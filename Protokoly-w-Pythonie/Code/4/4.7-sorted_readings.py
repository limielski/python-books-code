class ReadingTable:
    def __init__(self, readings=None):
        self._scores = sorted(readings, reverse=True) if readings else []

    def add_reading(self, reading):
        self._scores.append(reading)
        self._scores.sort(reverse=True)

    def __len__(self):
        return len(self._scores)

    def __getitem__(self, index):
        return self._scores[index]

    def __repr__(self):
        return f"{type(self).__name__}(readings={self._scores!r})"


table = ReadingTable([1200, 4500, 3100])
table.add_reading(5000)

print(len(table))      # 4
print(table[0])        # 5000 (najwyższy wynik)
print(table[0:2])      # [5000, 4500] (wycinek top 2 wyników)
print(table)           # ReadingTable(readings=[5000, 4500, 3100, 1200])
