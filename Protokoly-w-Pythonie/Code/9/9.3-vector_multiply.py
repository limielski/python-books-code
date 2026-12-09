class Vector2:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __mul__(self, factor):
        if not isinstance(factor, (int, float)):
            return NotImplemented
        return Vector2(self.x * factor, self.y * factor)

    def __rmul__(self, factor):
        return self.__mul__(factor)

    def __repr__(self):
        return f"Vector2({self.x}, {self.y})"

v = Vector2(3, 5)
print(v * 2)  # Vector2(6, 10)
print(2 * v)  # Vector2(6, 10)
