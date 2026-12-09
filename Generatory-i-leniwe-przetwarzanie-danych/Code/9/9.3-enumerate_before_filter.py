def selected(values):
    for position, value in enumerate(values, 1):
        if value > 5:
            yield position, value

print(list(selected([2, 8, 3, 9])))
