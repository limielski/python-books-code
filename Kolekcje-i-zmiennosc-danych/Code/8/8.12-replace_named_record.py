from collections import namedtuple
from copy import replace


Measurement = namedtuple("Measurement", "station unit readings")
original = Measurement("A", "V", [12, 9])
adjusted = replace(original, unit="mV")

print(original.station, original.unit)
print(adjusted.station, adjusted.unit)
print(original is adjusted, original.readings is adjusted.readings)

adjusted.readings.append(15)
print(original.readings, adjusted.readings)
