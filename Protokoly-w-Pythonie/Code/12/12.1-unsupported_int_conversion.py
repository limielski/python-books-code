class Experience:
    def __init__(self, points):
        self.points = points

xp = Experience(120)
try:
    print(int(xp))
except TypeError as exc:
    print(type(exc).__name__)  # TypeError
