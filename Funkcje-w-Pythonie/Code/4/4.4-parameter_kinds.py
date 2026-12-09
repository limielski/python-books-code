def report(label: str, /, reading: int,
           *, threshold: int = 10) -> None:
    print(f"{label}: {reading - threshold}")


report("A", 12)
report("B", reading=12, threshold=15)
report("C", 12, threshold=8)
