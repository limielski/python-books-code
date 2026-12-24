class Rotor:
    __slots__ = ("speed",)


rotor = Rotor()
rotor.speed = 50
print(rotor.speed)              # 50
print(Rotor.__dict__["speed"]) # <member 'speed' of 'Rotor' objects>
print(type(Rotor.__dict__["speed"]).__name__)
# member_descriptor (w CPythonie)
