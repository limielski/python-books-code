for signal in range(3, 5):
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

    if signal == 3:
        expected_reached = 0
        expected_energy = 4
    else:
        expected_reached = 2
        expected_energy = 0

    assert reached == expected_reached, f"Sygnał {signal}: liczba stanowisk"
    assert energy == expected_energy, f"Sygnał {signal}: energia"
    print(f"Sygnał {signal}: {reached} | energia {energy} | {reason}")
