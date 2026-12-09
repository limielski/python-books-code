signal = 4
energy = 4
reached = 0

if signal < 4:
    reason = "Brak zgody na start."
else:
    reason = "Kontrola ukończona."
    for station in range(1, 4):
        if energy < 2:
            reason = "Za mało energii na kolejny punkt."
            break
        energy -= 2
        reached += 1

print(reason)
print(f"Stanowiska: {reached} | pozostała energia: {energy}")
