source = iter([12, 14, 16])

def make_readings():
    for value in source:
        yield value

print(list(make_readings()))
print(list(make_readings()))
