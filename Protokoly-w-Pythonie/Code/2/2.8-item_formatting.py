class Item:
    def __init__(self, name, value):
        self.name = name
        self.value = value

    def __repr__(self):
        return f"Item(name={self.name!r}, value={self.value!r})"

    def __str__(self):
        return f"{self.name} ({self.value:.2f} zł)"

    def __format__(self, format_spec):
        if format_spec == "":
            return str(self)
        if format_spec == "short":
            return self.name
        if format_spec == "price":
            return f"{self.value:.2f} zł"
        raise ValueError(f"Nieznany format przedmiotu: {format_spec!r}")


item = Item("Próbka kwarcu", 150)
print(f"{item}")        # Próbka kwarcu (150.00 zł)
print(f"{item:short}")  # Próbka kwarcu
print(f"{item:price}")  # 150.00 zł
print(f"{item!r}")      # Item(name='Próbka kwarcu', value=150)
