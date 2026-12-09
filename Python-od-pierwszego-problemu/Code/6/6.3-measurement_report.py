round_number = 3
before = 10
after = 7

report = (
    f"Próba {round_number}: przed {before} l, "
    f"po {after} l, zmiana {after - before} l."
)
print(report)
print(f"Numer próby w tabeli: {round_number:02d}")
