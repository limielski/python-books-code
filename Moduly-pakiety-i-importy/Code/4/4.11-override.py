class Sensor:
    def read(self, raw):
        return raw + 2


class ReserveSensor(Sensor):
    def read(self, raw):
        return raw + 5


sensor = ReserveSensor()
read = "local name"
print("Local:", read)
print("Override:", sensor.read(40))
print("Base:", Sensor().read(40))
