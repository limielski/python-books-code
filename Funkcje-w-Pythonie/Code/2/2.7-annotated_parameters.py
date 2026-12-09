def report_station(name: str, voltage: int):
    print(f"{name}: {voltage}")
    if voltage >= 10:
        print("Gotowe")
    else:
        print("Wymaga kontroli")


report_station("A", 12)
report_station("B", 8)
