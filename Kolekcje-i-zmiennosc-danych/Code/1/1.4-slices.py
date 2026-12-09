readings = [12, 15, 12, 18, 20]
print(readings[1:4])
print(readings[:2])
print(readings[-2:])
print(readings[3:9])
print(readings[2:2])
print(readings[::2])

preview = readings[:2]
preview[0] = 99
print(preview)
print(readings)
