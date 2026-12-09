def first():
    yield 1
    yield 2

def second():
    yield 3
    yield 4

# first() + second() zgłosi TypeError.
