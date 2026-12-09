step_cost = 3
for initial_energy in range(2, 5):
    energy = initial_energy
    moved = False
    if energy >= step_cost:
        energy -= step_cost
        moved = True
    print(f"{initial_energy} -> {energy} | ruch: {moved}")
