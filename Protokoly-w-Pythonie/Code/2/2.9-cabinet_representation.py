class Item:
    def __init__(self, name, value):
        self.name = name
        self.value = value

    def __repr__(self):
        return f"{type(self).__name__}(name={self.name!r}, value={self.value!r})"

    def __str__(self):
        return f"{self.name} ({self.value} zł)"


class Cabinet:
    def __init__(self, items=None):
        self.items = list(items) if items else []

    def __repr__(self):
        return f"{type(self).__name__}(items={self.items!r})"

    def __str__(self):
        total = sum(item.value for item in self.items)
        return f"Szafa z {len(self.items)} przedmiotami (łączna wartość: {total} zł)"


class SampleCabinet(Cabinet):
    pass


cabinet = SampleCabinet([Item("Próbka kwarcu", 150), Item("Próbka granitu", 50)])
print(cabinet)        # Szafa z 2 przedmiotami (łączna wartość: 200 zł)
print(repr(cabinet))  # SampleCabinet(items=[Item(name='Próbka kwarcu', value=150), Item(name='Próbka granitu', value=50)])
