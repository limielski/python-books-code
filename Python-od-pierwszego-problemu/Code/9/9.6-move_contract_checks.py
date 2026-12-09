step_cost = 3

for initial_energy in range(2, 5):
    energy = initial_energy
    moved = False

    if energy >= step_cost:
        energy -= step_cost
        moved = True

    if initial_energy == 2:
        expected_energy = 2
        expected_moved = False
    elif initial_energy == 3:
        expected_energy = 0
        expected_moved = True
    else:
        expected_energy = 1
        expected_moved = True

    assert moved == expected_moved, f"Start {initial_energy}: ruch"
    assert energy == expected_energy, f"Start {initial_energy}: energia"
    print(f"Start: {initial_energy} | energia: {energy} | ruch: {moved} | OK")
