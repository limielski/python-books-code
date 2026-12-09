from czujnik import Sensor

north = Sensor("North")
south = Sensor("South")
print(north.name, north.read(10))
print(south.name, south.read(20))
print("Same class:", type(north) is type(south))
print("Same instance:", north is south)
