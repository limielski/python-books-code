def average_temperature():
    measurements = [18, 20, 22]
    return sum(measurements) / len(measurements)


def maximum_temperature():
    measurements = [18, 20, 22]
    return max(measurements)


def run_with_log(action, label, output_fn=print):
    output_fn(f"START {label}")
    result = action()
    output_fn(f"KONIEC {label}")
    return result


print("Wynik:", run_with_log(average_temperature, "średnia"))
print("Wynik:", run_with_log(maximum_temperature, "maksimum"))
