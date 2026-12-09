def numbered(values):
    result = []
    number = 1
    for value in values:
        result.append((number, value))
        number += 1
    return result

print(numbered(["a", "b", "c"]))
