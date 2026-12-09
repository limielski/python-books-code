step_cost = 3
start_threshold = 4

for signal in range(3, 5):
    energy = 6
    reached = 0
    if signal >= start_threshold:
        for station in range(1, 4):
            if energy < step_cost:
                break
            energy -= step_cost
            reached += 1

    if signal == 3:
        expected_reached = 0
        expected_energy = 6
    else:
        expected_reached = 2
        expected_energy = 0

    assert reached == expected_reached, f"Sygnał {signal}: liczba stanowisk"
    assert energy == expected_energy, f"Sygnał {signal}: energia"
    print(f"Sygnał {signal}: {reached} | energia {energy}")
