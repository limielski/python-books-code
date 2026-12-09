def report(**readings: int) -> None:
    for label in readings:
        print(f"{label}: {readings[label]}")


report(A=12, B=8)
report(C=10)
