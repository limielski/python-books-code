def difference(reading, threshold):
    result = reading - threshold
    print(f"Lokalnie: {result}")
    return result


def compare():
    first = difference(12, 10)
    second = difference(8, 10)
    print(first, second)


compare()
