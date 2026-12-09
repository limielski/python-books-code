for initial_energy in range(3, 7, 3):
    energy = initial_energy
    reached = 0

    for marker in range(1, 4):
        if energy < 2:
            break
        energy -= 2
        reached += 1

    if initial_energy == 3:
        expected_points = 1
        expected_energy = 1
    else:
        expected_points = 3
        expected_energy = 0

    assert reached == expected_points, f"Punkty: {reached}, oczekiwano {expected_points}"
    assert energy == expected_energy, f"Energia: {energy}, oczekiwano {expected_energy}"
    print(f"Start: {initial_energy} | punkty: {reached} | energia: {energy} | OK")
