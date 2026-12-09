readings = [12, 15, 12, 18]
readings.remove(12)
print(readings)
removed = readings.pop(1)
print(removed, readings)
del readings[0]
print(readings)
readings.clear()
print(readings, len(readings))
