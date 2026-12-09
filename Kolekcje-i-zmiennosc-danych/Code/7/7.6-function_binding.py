def add_reading(values):
    values.append(18)


def replace_locally(values):
    values = [99]
    return values


history = [12, 15]
add_reading(history)
print(history)
replacement = replace_locally(history)
print(history, replacement)
print(history is replacement)
