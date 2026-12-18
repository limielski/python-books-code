import t7r03_lab
from t7r03_lab.pomiar.czujnik import Sensor
from t7r03_lab.pomiar.rezerwa import ReserveSensor

sensor = ReserveSensor()
print("Subclass:", issubclass(ReserveSensor, Sensor))
print("Reading:", sensor.read(40))
print("Package label:", hasattr(sensor, "label"))
