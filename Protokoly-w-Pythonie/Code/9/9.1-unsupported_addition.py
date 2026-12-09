class Vector2:
    def __init__(self, x, y):
        self.x = x
        self.y = y

try:
    Vector2(2, 3) + Vector2(4, 1)
except TypeError as exc:
    print(type(exc).__name__)  # TypeError
