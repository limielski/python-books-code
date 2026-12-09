def read_position(values, index):
    try:
        return values[index]
    except IndexError:
        return "missing position"
    except LookupError:
        return "other lookup problem"


print(read_position(["U"], 0))
print(read_position(["U"], 1))
print(read_position({"U": 12}, "I"))
