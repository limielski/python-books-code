def summary(meter):
    if not meter.readings:
        return "Brak pomiarów"
    count = len(meter.readings)
    average = sum(meter.readings) / count
    return f"Pomiary: {count}; średnia: {average:.1f}"


def total(meter):
    return f"Suma: {sum(meter.readings)}"
