def run_session(commands):
    ready = False
    samples = []
    screen = []
    for command in commands:
        if command == "wyjdź":
            if ready:
                screen.append("Zakończono")
                break
            screen.append("Najpierw kalibracja")
        elif command == "kalibruj":
            ready = True
            screen.append("Skalibrowano")
        elif command == "pobierz":
            if samples:
                screen.append("Próbka już pobrana")
            else:
                samples.append("K-1")
                screen.append("Pobrano próbkę")
        else:
            screen.append("Nieznane polecenie")
    return screen, samples


def check():
    if not __debug__:
        raise RuntimeError("Uruchom kontrolę bez opcji -O")
    data = ["wyjdź", "kalibruj", "pobierz", "pobierz", "wyjdź"]
    first_screen, first_samples = run_session(data)
    second_screen, second_samples = run_session(data)
    assert first_screen == [
        "Najpierw kalibracja", "Skalibrowano", "Pobrano próbkę",
        "Próbka już pobrana", "Zakończono",
    ]
    assert first_screen == second_screen
    assert first_samples == second_samples == ["K-1"]
    assert first_samples is not second_samples
    first_samples.clear()
    assert second_samples == ["K-1"]
    assert run_session(["wyjdź"]) == (["Najpierw kalibracja"], [])


if __name__ == "__main__":
    check()
    print("E01–E02 OK")
