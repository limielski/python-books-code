def report_station(name, voltage):
    print(f"{name}: {voltage}")
    if voltage >= 10:
        print("Gotowe")
    else:
        print("Wymaga kontroli")


measured = 8
report_station("A", measured)
report_station("B", measured + 4)
