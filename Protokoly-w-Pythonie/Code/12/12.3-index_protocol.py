class Level:
    def __init__(self, value):
        if not isinstance(value, int):
            raise TypeError("Poziom musi być liczbą całkowitą")
        self.value = value

    def __index__(self):
        return self.value

level = Level(3)
print(list(range(level)))   # [0, 1, 2]
print([10, 20, 30, 40][level])  # 40
