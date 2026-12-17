def read_value(text):
    return int(text)


def make_report(text):
    value = read_value(text)
    return value * 2


print("Początek")
print(make_report("12"))
print("Koniec")
