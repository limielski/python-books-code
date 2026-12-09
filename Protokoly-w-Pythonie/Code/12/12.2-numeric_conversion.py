class Experience:
    def __init__(self, points):
        self.points = points

    def __int__(self):
        return int(self.points)

    def __float__(self):
        return float(self.points)

xp = Experience(120)
print(int(xp))    # 120
print(float(xp))  # 120.0
