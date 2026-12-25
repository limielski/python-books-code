class ReadingTable:
    def __init__(self, readings=None):
        self._readings = sorted(readings, reverse=True) if readings else []

    def add_reading(self, reading):
        updated = sorted([*self._readings, reading], reverse=True)
        self._readings = updated

    def __len__(self):
        return len(self._readings)

    def __getitem__(self, index):
        return self._readings[index]

    def __repr__(self):
        return f"{type(self).__name__}(readings={self._readings!r})"


table = ReadingTable([1200, 4500, 3100])
table.add_reading(5000)

print(len(table))      # 4
print(table[0])        # 5000 (najwyższy wynik)
print(table[0:2])      # [5000, 4500] (wycinek top 2 wyników)
print(table)           # ReadingTable(readings=[5000, 4500, 3100, 1200])
