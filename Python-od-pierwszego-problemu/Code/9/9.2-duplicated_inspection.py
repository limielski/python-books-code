initial_energy = 6

energy = initial_energy
reached = 0
for station in range(1, 4):
    if energy < 3:
        break
    energy -= 3
    reached += 1
print(f"Kontrola: {reached} stanowisk | energia: {energy}")

energy = initial_energy
reached = 0
for station in range(1, 4):
    if energy < 2:
        break
    energy -= 2
    reached += 1
print(f"Plan: {reached} stanowisk | energia: {energy}")
