def average(total, count):
    if count <= 0:
        raise ValueError("count must be positive")
    return total / count


for count in (3, 0, -1):
    try:
        print(average(12, count))
    except ValueError as error:
        print(type(error).__name__, str(error))
