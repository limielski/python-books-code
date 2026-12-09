def check_station(voltage):
    if voltage >= 10:
        print("Gotowe")
    else:
        print("Wymaga kontroli")


check_station(12)
check_station(8)
check_station(10)
