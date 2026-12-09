def check_station():
    print("Stanowisko: kontrola")
    voltage = 12
    if voltage >= 10:
        print("Gotowe")
    else:
        print("Wymaga kontroli")


check_station()
print("Przerwa techniczna")
check_station()
