energy = 3
reached = 0

for marker in range(1, 4):
    if energy < 2:
        break
    energy -= 2
    reached += 1
    print(f"Punkt {marker} | energia: {energy}")

print(f"Osiągnięte punkty: {reached}")
