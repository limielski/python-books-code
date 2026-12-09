def greater_than_three(values):
    for value in values:
        if value > 3:
            yield value

def squares(values):
    for value in values:
        yield value * value
