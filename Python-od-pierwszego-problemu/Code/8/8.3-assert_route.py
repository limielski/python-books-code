energy = 2
reached = 0

for marker in range(1, 4):
    if energy < 2:
        break
    energy -= 2
    reached += 1

assert reached == 1, f"Oczekiwano 1 punktu, otrzymano {reached}"
print("Sprawdzono liczbę osiągniętych punktów.")
