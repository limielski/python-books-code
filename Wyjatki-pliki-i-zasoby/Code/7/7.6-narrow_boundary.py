def read_text():
    return "12"


def parse(text):
    return int(text)


def broken_report(value):
    raise ValueError("report bug")


try:
    broken_report(parse(read_text()))
except ValueError:
    print("Wrong diagnosis: bad data")

try:
    try:
        value = parse(read_text())
    except ValueError:
        print("Bad data")
    else:
        broken_report(value)
except ValueError as error:
    print("Visible:", error)
