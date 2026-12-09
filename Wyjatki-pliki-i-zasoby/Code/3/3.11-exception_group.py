def read_sources():
    raise ExceptionGroup("Niezależne źródła", [
        ValueError("Źródło A: uszkodzona liczba"),
        OSError("Źródło B: brak odczytu"),
    ])


try:
    try:
        read_sources()
    except* ValueError as group:
        for error in group.exceptions:
            print("Obsłużono:", str(error))
except ExceptionGroup as remaining:
    for error in remaining.exceptions:
        print("Pozostał:", type(error).__name__)
