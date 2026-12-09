def difference(reading, threshold):
    print("B: difference", reading, threshold)
    result = reading - threshold
    print("C: return", result)
    return result


def report_value(reading, threshold):
    print("A: report_value")
    result = difference(reading, threshold)
    print("D: return", result)
    return result


print("E:", report_value(8, 10))
