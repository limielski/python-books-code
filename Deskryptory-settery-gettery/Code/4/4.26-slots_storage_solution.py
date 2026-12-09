class Rotor:
    __slots__ = ("speed", "_load")
    load = NonNegative()

    def __init__(self, speed, load):
        self.speed = speed
        self.load = load


small_rotor = Rotor(50, 10)
large_rotor = Rotor(30, 999)

print(small_rotor.load)   # 10
print(large_rotor.load)  # 999
