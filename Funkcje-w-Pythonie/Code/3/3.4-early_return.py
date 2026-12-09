def accepted_reading(reading: int) -> int:
    if reading < 0:
        return 0
    print("Odczyt dopuszczony")
    return reading


print(accepted_reading(-2))
print(accepted_reading(12))
