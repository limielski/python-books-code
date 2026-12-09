def add_reading(readings):
    readings.append(30)
    print(f"W funkcji: {readings}")


measurements = [10, 20]
add_reading(measurements)
print(f"Po wywołaniu: {measurements}")
